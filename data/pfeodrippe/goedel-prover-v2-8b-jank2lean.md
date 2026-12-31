# pfeodrippe/goedel-prover-v2-8b-jank2lean

## Resumen

Goedel-Prover-V2-8B-jank2lean es un ajuste fino en dos etapas (LoRA sobre MLX) del modelo Goedel-LM/Goedel-Prover-V2-8B, que a su vez se construye sobre la arquitectura Qwen3-8B, orientado a la demostración automática de teoremas en Lean 4.38 para el ecosistema jank2lean (JankPrelude), es decir, Lean 4 core puro sin depender de Mathlib. Lo publica el usuario pfeodrippe con licencia Apache-2.0 y lo distribuye en formato de pesos cuantizados Q4 affine (group-64) para el motor Metal de Apple Silicon de jankifier, junto con un adaptador LoRA de rango 16 apto para fusionar o continuar entrenando con mlx-lm.

El modelo no genera demostraciones completas de una sola vez, sino el siguiente táctico atómico de Lean 4 dado un estado de objetivo (`⊢`) y un resumen relevante de definiciones de JankModel y firmas `jank_lemma_*`, pensado para búsqueda en árbol best-first sobre un REPL de Lean. El entrenamiento se hizo sobre 1.389 demostraciones `.lean` verificadas extraídas de las suites de jankifier (raft/, db/ y hitchhikers-guide/) mediante el InfoTree de Lean 4.38, con 132.607 pasos de táctico brutos y sin filtrar teoremas de benchmark.

Su relevancia actual reside en que demuestra un caso de ajuste fino local sobre Apple Silicon con alrededor de 20.000 pasos de táctico, pasando de 0/5 en una suite real de raft con el modelo base a 3/5 con búsqueda en árbol, y resolviendo teoremas modulares de 2 a 10 líneas en 2-15 segundos sin coste de API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3-8B con adaptador LoRA (rank 16, 36 capas) sobre el modelo base Goedel-Prover-V2-8B |
| Parametros totales | 8B (tamaño nominal del modelo base Goedel-Prover-V2-8B; el adaptador añade ~175 MB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 affine group-64 en formato `qwen3` fusionado (4.30 GB); adaptador LoRA en safetensors (175 MB) para fusionar a BF16 o GGUF |
| Idiomas soportados | en (inglés; los datos de entrenamiento son demostraciones Lean 4) |
| Licencia | Apache-2.0 |
| Formato de pesos | `goedel-prover-v2-8b-jank2lean-q4.qwen3` (Q4 affine, motor Metal de jankifier) y `adapter/adapters.safetensors` + `adapter/adapter_config.json` (MLX LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Goedel-Prover-V2-8B, que utiliza la arquitectura Qwen3-8B, y se ajusta con LoRA de rango 16 en las 36 capas mediante MLX en precisión BF16, con `mask_prompt: true` para que la pérdida se calcule solo sobre los tácticos generados y no sobre el prompt. Los datos se obtuvieron trazando 1.389 demostraciones `.lean` únicas y verificadas de las suites `raft/`, `db/` y `hitchhikers-guide/` de jankifier con el `InfoTree` de Lean 4.38, lo que produjo 132.607 pasos de táctico brutos, excluyendo cualquier teorema de benchmark held-out tanto a nivel de `jank_proved` como de `jank_lemma_*` embebidas.

El entrenamiento se estructuró en dos etapas. La etapa 1 (450 iteraciones) usó 20.512 pasos de táctico deduplicados de entrenamiento y 1.080 de validación agrupados por fichero, bajando la `val_loss` no vista de 4,154 a 0,884 (perplejidad de 63,7 a 2,42). La etapa 2, con warm start y 500 iteraciones adicionales sobre un conjunto filtrado, eliminó 21.958 pasos triviales `intro`/cierres de núcleo que el REPL de Lean maneja de forma determinista, reescribió `have h : T` en `(have h : T := ?_; rotate_left)` válido en Lean 4.38 core, priorizó nombres de definición con punto y `jank_lemma_*`, y sobre-muestreó tácticos estructurales y de lema poco frecuentes, con 19.907 pasos de entrenamiento y 820 de validación, alcanzando `val_loss` no vista de 0,636 (perplejidad 1,89).

El formato de prompt es ChatML estándar de Qwen3 en modo de paso sin pensamiento, con etiquetas think vacías en el ejemplo mostrado, y el modelo devuelve un único táctico Lean 4 atómico.

## Capacidades

- Predicción del siguiente táctico atómico de Lean 4.38 en modo step-level, pensado para búsqueda en árbol best-first sobre un REPL.
- Generación restringida a Lean 4 core y JankPrelude (sin Mathlib y sin `sorry` por instrucción de prompt).
- Manejo de estados de objetivo en formato `Meta.ppGoal` de Lean 4 y de resúmenes relevancia-ordenados de definiciones de JankModel y firmas `jank_lemma_*`.
- Cubre patrones de prueba de tipo unfolding de máquinas de estado, invariantes de Bloom/map, inducción con `List.foldl` y divisiones de casos, y reescrituras con un único lema.
- Soporte de tool calling y agentes: no disponible en la información.
- Capacidades multilingües: limitadas a inglés en la etiqueta de idioma; el contenido es código Lean 4.
- Capacidades especiales: ningún modo de visión, audio ni modo thinking activado (el prompt de ejemplo incluye etiquetas think vacías en modo paso).
- Integración con el motor `qwen3` en proceso de jankifier, con autodescarga del modelo cuantizado en el primer uso.

## Casos de uso

- Verificación formal de invariantes de estado en proyectos con Lean 4 sin Mathlib: el modelo resuelve teoremas modulares de 2 a 10 líneas (desplegado de máquinas de estado, invariantes de mapas y bitsets) en 2-15 segundos localmente, lo que permite integrarlo en bucles de verificación continua.
- Automatización de listas de lemas auxiliares en una base de código JankModel: dada la firma y el objetivo, propone el táctico siguiente que aplica un `jank_lemma_*` concreto, útil para cerrar obligaciones generadas por jankifier durante la traducción de Clojure a Lean.
- Búsqueda en árbol best-first sobre el REPL de Lean: el modelo se usa como política de expansión para explorar tácticos candidatos (`exp=1` hasta `exp=24`), resolviendo teoremas de distintos proyectos en 2,4-203 segundos según la profundidad de exploración.
- Formación y depuración de personal investigador en demostración interactiva: como ofrece tácticos atómicos verificables por Lean y sin pasos ambiguos, sirve para comparar estrategias de prueba paso a paso en un entorno reproducible.
- Coste cero de API en entornos de desarrollo local con Apple Silicon: el motor Metal de jankifier alcanza ~65-75 tok/s en un flujo y ~298 tok/s con `B=8` en M3 Max, lo que lo hace viable para ejecutar demostraciones en portátiles sin depender de servicios en la nube.
- Generación de datos de entrenamiento en bucle cerrado: reentrenar el adaptador LoRA con `mlx-lm` y fusionarlo a BF16 o GGUF permite generar y filtrar tácticos verificados para ampliar el conjunto de entrenamiento con fidelidad al entorno jank2lean.
- Evaluación comparativa de tácticos en entornos de investigación de pruebas formales: al estar documentado el formato de prompt y el modo de verificación con `#print axioms`, los resultados son reproducibles para comparar variantes del modelo en las suites `raft/` y `db/`.

## Benchmarks y rendimiento

Resultados publicados en la model card (verificación independiente con `leanprover/lean4:v4.38.0-rc2` y `#print axioms`, sin `sorry`, sin Mathlib, con axiomas estándar `propext`, `Classical.choice` y `Quot.sound`).

### Suite real de raft held-out en 5 niveles

| Modelo o metodo | #1 Easy (Figure 8) | #2 Medium (Uncommitted Read) | #3 Hard (`found_result`, inducción `List.foldl` de 20 líneas) | #4 VHard (Quorum 24 líneas) | #5 VHard (OOO RPC 19 líneas) | Puntuacion |
|---|---|---|---|---|---|---|
| Base Goedel-Prover-V2-8B (one-shot) | FAIL | FAIL | FAIL | FAIL | FAIL | 0 / 5 |
| Whole-proof SFT (519 demostraciones, one-shot) | 2,0 s | FAIL | FAIL | FAIL | FAIL | 1 / 5 |
| Este modelo + búsqueda en árbol sobre REPL de Lean 4 | 8,7 s (`exp=2`) | 9,5 s (`exp=3`) | 14,8 s (`exp=12`, prueba de 10 líneas) | FAIL | FAIL | 3 / 5 |

### Suite cruzada no vista `db/` + `raft/`

| Teorema | Resultado | Tiempo | Exploracion |
|---|---|---|---|
| `db.proof.bloom/bit-set-is-true` | SOLVED | 6,8 s | `exp=1` |
| `db.proof.bloom/bit-set-preserves-true` | SOLVED | 2,4 s | `exp=1` |
| `d2-cert-test/d2-composed-quorum-strict-majority` (108 declaraciones) | SOLVED | 203 s | `exp=24` |

La model card indica que el punto óptimo son pruebas modulares de 2 a 10 líneas en 2-15 segundos, y que las cadenas monolíticas de 15 a 24 líneas con múltiples lemas se benefician de dividirse en lemas auxiliares o de un respaldo en la nube.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto publicado es un Q4 affine group-64 de 4,30 GB, por lo que la inferencia requiere aproximadamente 4,5-5 GB de memoria unificada del sistema; el adaptador LoRA adicional (175 MB) solo se necesita para fusionar o continuar el entrenamiento.
- GPU recomendadas: no disponible; los datos publicados se refieren exclusivamente a Apple Silicon con Metal, con mediciones en M3 Max.
- Compatibilidad con GPU de consumo: sí, en Apple Silicon por encima de ~6 GB de memoria unificada (los 4,30 GB de pesos Q4 más buffers de contexto); no se han publicado datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: motor `qwen3` en proceso con Metal de jankifier (vía `jank2lean.prover` y `llm.prover`), descarga con `hf download` o `uvx --from huggingface_hub hf download`; fusión del adaptador con `mlx_lm fuse` para obtener BF16 o GGUF, lo que abre la puerta a otras pilas de inferencia (estas no se documentan en la model card).
- Latencia y throughput: ~65-75 tok/s en un único flujo y ~298 tok/s con `B=8` en M3 Max. En tareas de demostración, entre 2,4 y 203 segundos por teorema según el tamaño y el factor de exploración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Goedel-LM/Goedel-Prover-V2-8B (base) | 8B | no disponible | Demostrador Lean 4 general (con Mathlib) | Apache-2.0 | Hugging Face |
| pfeodrippe/goedel-prover-v2-8b-jank2lean | 8B + LoRA rank 16 | no disponible | Táctico atómico step-level para Lean 4 core + JankPrelude, sin Mathlib | Apache-2.0 | Hugging Face (Q4 `qwen3` + adaptador MLX) |
| Whole-proof SFT (519 demostraciones, one-shot) citado en la model card | no disponible | no disponible | Prueba completa de una sola vez sobre JankPrelude | no disponible | no disponible (referencia interna del autor) |

No se dispone de resultados de otros demostradores sobre la misma suite `raft/`/`db/` en la información proporcionada, por lo que la comparativa se limita a los tres puntos de referencia documentados por el autor.

## Limitaciones y advertencias

- Alcance restringido a Lean 4.38 core y JankPrelude: no genera Mathlib y se espera que falle en replanteamientos que dependan de bibliotecas estándar más amplias.
- Rendimiento limitado en pruebas complejas: no resolvió los niveles VHard (Quorum de 24 líneas y OOO RPC de 19 líneas) en la suite de evaluación; las cadenas monolíticas de 15 a 24 líneas requieren dividirse o un respaldo.
- Riesgo de tácticos inválidos o `sorry`: aunque el prompt prohíbe `sorry`, no hay garantía formal más allá de la verificación en Lean; en producción es imprescindible comprobar cada táctico con el REPL o `#print axioms`.
- Idiomas: etiqueta `en`; el formato de entrada es ChatML y el contenido de trabajo es Lean 4, así que no debe usarse como modelo multilingüe general.
- Longitud de contexto no documentada: no hay datos para prompts con resúmenes muy grandes de definiciones; conviene limitar el resumen relevancia-ordenado de firmas.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene conservar la atribución al modelo base Goedel-LM/Goedel-Prover-V2-8B y a Qwen3-8B.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la ficha, con creación y última actualización el 2026-12-31, por lo que la validación comunitaria es nula.
- Dependencia de Apple Silicon: los pesos están en el formato propietario `qwen3` del motor Metal de jankifier; usarlos fuera de MLX/Metal requiere fusionar el adaptador y convertir a BF16 o GGUF, sin documentación de la receta para terceros.
- Sesgos: no se documenta análisis de sesgos ni de datos de entrenamiento más allá de las demostraciones Lean de jankifier.

## Enlaces

- Hugging Face: https://huggingface.co/pfeodrippe/goedel-prover-v2-8b-jank2lean
- Modelo base: https://huggingface.co/Goedel-LM/Goedel-Prover-V2-8B
- Repositorio de jankifier y jank2lean: no disponible en la información proporcionada
- Artículo o paper: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
