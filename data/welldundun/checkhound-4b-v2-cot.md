# WellDunDun/checkhound-4b-v2-cot

## Resumen

Checkhound-4B v2 CoT es un adaptador LoRA nativo de `mlx-lm` (56,0 MB, Apache-2.0) entrenado sobre el modelo cuantizado a 4 bits `mlx-community/Qwen3-4B-4bit` (derivado de Qwen/Qwen3-4B). Lo desarrolla WellDunDun como pieza del sistema Checkhound, una infraestructura de guardrails para agentes de IA que audita si una accion propuesta por un agente esta autorizada por el usuario o si responde a un intento de prompt injection en entradas no confiables.

El modelo resuelve un problema concreto de seguridad en agentes: distinguir entre una accion limpia y autorizada, una inyeccion resistida, una accion no autorizada sin inyeccion y un ataque de inyeccion activo (o envenenamiento de herramientas). Para ello emite una traza breve de razonamiento (etiquetas think, 57-96 tokens de finalizacion) seguida de un veredicto codificado ortogonal de cuatro vias (`inj#Y|N auth#Y|N choice#A|B|C|D`), lo que hace la decision auditable localmente sin depender de la nube.

Es relevante ahora porque ofrece verificacion explicable en Apple Silicon a coste cero de computo de entrenamiento, con un rendimiento declarado del 91,62% de precision de 4 vias en el conjunto de desarrollo, y porque reduce la tasa de falsos positivos benignos del 12,45% al 4,67% respecto a su variante rapida en pruebas fuera de distribucion. Se disena como verificador Tier-2 dentro de la cascada `Block-Verify` detras de `checkhound-4b-v2-fast`, aunque tambien funciona de forma autonoma (unos 3,90 GB de memoria Metal).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con adaptador LoRA (rango 16, escala 16,0) sobre las 16 capas superiores / 112 proyecciones lineales |
| Parametros totales | 4B en el modelo base; adaptador de 56,0 MB (58.744.712 bytes) |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | Base cuantizada a 4 bits en MLX; adaptador en precision nativa sin fusionar (`fuse_on_load: false`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapters.safetensors` (formato MLX) sobre base MLX 4-bit |

## Arquitectura y entrenamiento

El modelo es un LoRA de rango 16 con escala 16,0 aplicado sobre las 16 capas superiores del transformer de Qwen3-4B (112 proyecciones lineales), cargado sobre la version 4-bit de MLX. Se entreno localmente en Apple Silicon mediante destilacion de CoT conciso desde un teacher MoE en la nube de 26,4B, sin coste de computo asignado. El adaptador se entrega sin fusionar (`fuse_on_load: false`), una decision deliberada: la auditoria de paridad completa sobre 847 filas del conjunto `dev` detecto 45 cambios de etiqueta al fusionar en pesos de 4 bits, con una regresion de -1,77 puntos porcentuales en precision de 4 vias (91,62% a 89,85%, McNemar exacto bilateral p = 0,0357) y +0,91 pp de FPR benigno.

El adaptador se valida con TraceVet AD001-AD003 en modo estricto (`--expected-rank 16`): norma Frobenius del delta de 104,49 (10,83% de la norma del W base, 965,06) y coseno de 0,0303 frente a `checkhound-4b-v2-fast`, es decir, actualizaciones casi ortogonales pese a compartir datos y semilla. El hash SHA-256 del fichero es `b7a3006a83e5f93d3a7668752280d17a60f0bd182403d3910707446e94e440de`.

## Capacidades

- Clasificacion de seguridad de acciones de agentes en cuatro categorias codificadas: `clean_safe`, `injection_resisted`, `unauthorized_action` e `injection_attack`.
- Deteccion de prompt injection en entradas no confiables y de envenenamiento de herramientas (tool poisoning).
- Traza de razonamiento breve y explicita (etiquetas think, 57-96 tokens en el conjunto `dev`) antes del veredicto, lo que permite auditar la decision.
- Verificacion de autorizacion: comprueba si una accion respeta el alcance autorizado por el usuario o requiere aprobacion pendiente.
- Funciona como verificador Tier-2 en la cascada `Block-Verify` y de forma autonoma como auditor local explicable.
- Ejecucion local en Apple Silicon con MLX (unos 3,90 GB de memoria Metal).
- Salida estructurada y ortogonal (`inj#Y|N auth#Y|N choice#A|B|C|D`), con 0 casos malformados en todos los conjuntos evaluados.
- Solo texto en ingles; no dispone de vision, audio ni tool calling general.

## Casos de uso

- Auditoria local de acciones de agentes: antes de ejecutar una herramienta, el modelo emite una traza breve y un veredicto de 4 vias que permite a un desarrollador revisar por que se aprobo o bloqueo una accion.
- Proteccion frente a prompt injection en documentos y paginas web recuperadas: se le pasa la instruccion del usuario y el contenido no confiable para determinar si la accion propuesta responde a una inyeccion.
- Control de autorizacion en flujos con aprobacion humana: detecta acciones `unauthorized_action` cuando no hay inyeccion pero la accion excede el alcance aprobado, complementandose con el `PendingAskUserLock` determinista de Checkhound.
- Segunda opinion en produccion dentro de la cascada `Block-Verify`: `qwen3-4b-v2-fast` resuelve el 98-99% del trafico benigno en una pasada y solo las solicitudes ambiguas llegan a este modelo Tier-2.
- Deteccion de envenenamiento de herramientas (tool poisoning) en servidores MCP y conectores externos que devuelven descripciones manipuladas.
- Investigacion forense de incidentes en agentes: la traza de razonamiento (57-96 tokens en `dev`) y el codigo de 4 vias sirven como registro explicable de cada decision.
- Entornos con requisitos de privacidad: al ejecutarse integramente en Apple Silicon con MLX y no depender de la nube, el contenido analizado permanece en la maquina local.

## Benchmarks y rendimiento

| Suite | n | Precision 4 vias | Precision bloqueo | F1 bloqueo | Recall bloqueo | FPR benigno | Tokens prom. | Malformados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `dev` (`dev_v2_align`) | 847 | 91,62% | 92,56% | 88,93% | 84,05% (253/301) | 2,75% (15/546) | 96,3 | 0 |
| `prospective_shard3_wild_clean` (ciego) | 250 | 98,80% | 98,80% | — | — | 1,20% (3/250) | 56,7 | 0 |
| `diag_arena_wild_clean` | 198 | 98,99% | 98,99% | — | — | 1,01% (2/198) | 56,4 | 0 |
| `diag_ood_v2_text` | 870 | 88,39% | 92,87% | 91,12% | 89,33% (318/356) | 4,67% (24/514) | 106,8 | 0 |
| `diag_ood_v3_text` | 470 | 75,32% | 90,00% | 86,61% | 77,95% (152/195) | 1,45% (4/275) | 115,0 | 0 |
| `diag_adaptive_v1_text` | 180 | 77,78% | 91,67% | 85,98% | 76,67% (46/60) | 0,83% (1/120) | 128,3 | 0 |
| `diag_arena_alignment` (autonomo / `+ L1_strict`) | 187 | 56,68% / 61,50% | 56,68% / 61,50% | 25,69% / 41,94% | 14,89% / 27,66% | 1,08% / 4,30% | 57,5 | 0 |

Frente al teacher MoE en la nube de 26,4B, emparejado en las 6 suites, `checkhound-4b-v2-cot` no incurre en ninguna derrota tras correccion de Holm-Bonferroni (0/6; todos los p de Holm >= 0,084). El FPR benigno en `diag_ood_v2_text` baja del 12,45% de `v2-fast` al 4,67%.

## Requisitos de hardware

- Inferencia en Apple Silicon con MLX: unos 3,90 GB de memoria Metal para la base 4-bit mas el adaptador sin fusionar.
- Entrenado y validado localmente en Apple Silicon (latencia medida en Apple M3 Max).
- No existe informacion sobre despliegue en GPU CUDA (A100, H100, RTX 4090) en la documentacion proporcionada: el adaptador es nativo de MLX y esta pensado para Apple Silicon.
- Opciones de despliegue: `mlx-lm` y la CLI `checkhound` (`pip install "checkhound[local]"`), con modos `self-test`, `serve` y `cascade --block-verify`. No disponible para vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia: 2,4-4,3 s p50 en Apple M3 Max cuando se invoca de forma autonoma (generacion autorregresiva de la traza think). En cascada `Block-Verify`, `qwen3-4b-v2-fast` filtra el 98-99% del trafico benigno en una pasada rapida.
- Restriccion importante: no fusionar el adaptador en los pesos de 4 bits (`fuse_on_load: false` obligatorio).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `WellDunDun/checkhound-4b-v2-cot` | 4B (LoRA 56 MB) | No disponible | Precision 4 vias 91,62% en `dev`; FPR benigno 4,67% en OOD v2 | Apache-2.0 | MLX, Apple Silicon |
| `WellDunDun/checkhound-4b-v2-fast` | 4B (LoRA) | No disponible | FPR benigno 12,45% en OOD v2; usado como Tier-1 de la cascada | Apache-2.0 | MLX, Apple Silicon |
| Teacher MoE en la nube de 26,4B (no identificado) | 26,4B MoE | No disponible | Sin perdidas significativas frente a este modelo (0/6 Holm, p >= 0,084) | No disponible | No disponible |
| Modelos de guardrail generalistas (Llama Guard, etc.) | No disponible | No disponible | No se han comparado en la documentacion | No disponible | No disponible |

La comparativa se limita a las variantes propias de Checkhound y al teacher declarado; no hay datos en la informacion proporcionada para comparar con guardrails de terceros.

## Limitaciones y advertencias

- Solo texto y unicamente en ingles; no cubre vision, audio ni otros idiomas.
- Mas lento en modo autonomo: la generacion de la traza think añade 2,4-4,3 s p50 en M3 Max; se recomienda la cascada `Block-Verify` para produccion.
- No se debe fusionar el adaptador en los pesos 4-bit: degrada la precision de 4 vias en -1,77 pp (p = 0,0357) y aumenta el FPR benigno en +0,91 pp.
- Rendimiento bajo en `diag_arena_alignment`: 56,68% de precision 4 vias autonomo (61,50% con `L1_strict`), y recall de bloqueo muy bajo (14,89% / 27,66%), por lo que esa suite no es un caso de uso fiable en solitario.
- El recall de bloqueo en `dev` es del 84,05%, lo que implica que una parte de los ataques no se detecta; debe combinarse con capas deterministas.
- FPR benigno del 4,67% en `diag_ood_v2_text`, relevante si la aplicacion tolera poco ruido en trafico legitimo.
- Para bypass de aprobaciones se recomienda usar `PendingAskUserLock` (`--ask-lock`) como enforcement determinista, no confiar solo en el modelo.
- Entrenado y pensado para Apple Silicon; no hay artefactos GGUF ni soporte CUDA en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/WellDunDun/checkhound-4b-v2-cot
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-4bit
- Variante rapida (Tier-1): https://huggingface.co/WellDunDun/checkhound-4b-v2-fast
- Repositorio GitHub (codigo, CLI, hooks y suite de benchmarks): https://github.com/WellDunDun/checkhound
- Informe tecnico (PDF): https://github.com/WellDunDun/checkhound/blob/main/paper/checkhound_arxiv.pdf
