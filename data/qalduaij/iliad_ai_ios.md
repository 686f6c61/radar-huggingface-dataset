# qalduaij/Iliad_AI_ios

## Resumen

`Iliad_AI_ios` es un checkpoint base congelado en formato Apple MLX derivado de `google/gemma-4-E2B-it` (variante solo texto, `gemma4_text`), publicado por el desarrollador individual Qusai Al-duaij (usuario `qalduaij`) bajo el marco de su familia de modelos `lolo AI` y el ecosistema `q8i`. Su propósito es servir de base compartida, verificada criptográficamente mediante `SHA-256`, sobre la que se aplican adaptadores LoRA ligeros y conmutables en caliente para las variantes lingüísticas `lOlO Q8` (árabe kuwaití) y `lOlO TR` (turco) dentro de la aplicación iOS `Iliad ai`.

El problema que resuelve es de ingeniería de despliegue en dispositivo: en lugar de obligar al usuario de iPhone a descargar dos modelos completos que superarían los 6,2 GB, se distribuye una única base de 2,67 GB y cada especialista aporta solo un adaptador LoRA de entre 48 y 97 MB, con conmutación verificada byte a byte y sin fugas de memoria. El repositorio incluye además un `catalog.json` maestro para el catálogo offline de la app.

La relevancia actual es doble: por un lado, demuestra un patrón de distribución de modelos en el borde (edge) con cuantización mixta 4-bit/8-bit y presupuesto de memoria ajustado a un iPhone 15 Pro; por otro, es un ejemplo de proyecto individual en fase temprana (0 descargas, 0 likes en el momento de la consulta) cuyas cifras de rendimiento proceden únicamente de la model card del autor y no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4, variante solo texto (`model_type: gemma4_text`); se eliminan las torres de visión y audio para reducir el consumo de RAM en iOS |
| Parametros totales | No disponible (el recuento de parámetros del repositorio figura como no verificado en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.096 tokens (valor de referencia usado en la medición de memoria y velocidad de la model card) |
| Tipos de cuantizacion | 4-bit afín con `group_size=64` en los pesos principales, más 8-bit en `per_layer_input_gate` y `per_layer_projection` (cuantización mixta) |
| Idiomas soportados | Árabe (`ar`), turco (`tr`) e inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato Apple MLX (`model.safetensors`, 2,64 GB) |

Datos adicionales del repositorio: tamaño total del repo 2,7 GB, versión `v1.0.0`, librería `mlx`, plantilla de chat Jinja heredada de Gemma 4, tokenizador canónico de Gemma 4 de 32,17 MB y manifiesto `SHA256SUMS` con los digests de todos los ficheros.

## Arquitectura y entrenamiento

El modelo es una derivación directa y congelada de `google/gemma-4-E2B-it`, sin reentrenamiento de los pesos base: el autor declara explícitamente que los pesos son "unmodified base weights" bajo Apache-2.0. Lo que se añade es una configuración de cuantización mixta específica para MLX: 4-bit afín con grupo de 64 en la mayor parte de las matrices y 8-bit en las puertas y proyecciones de entrada por capa (`per_layer_input_gate` y `per_layer_projection`), lo que eleva el tamaño de 2,05 GB (versión "Lite" con entradas por capa a 2-bit) hasta 2,67 GB. Según la model card, esta decisión se tomó porque cuantizar esas entradas a 2-bit incrementaba los errores numéricos y críticos en las baterías de evaluación internas de la app (120 casos kuwaitíes y 120 turcos), mientras que la versión de 2,67 GB conservó la precisión en cifras, monedas y nombres propios (98/120 en la base kuwaití y 85/120 en la base turca antes del ajuste fino).

Las capacidades multilingües especializadas no residen en esta base, sino en los adaptadores LoRA externos `qalduaij/lOlO-Q8` y `qalduaij/lOlO-TR`, entrenados sobre esta misma instantánea de tensores. El repositorio documenta una conmutación en caliente verificada "20x Byte-Identical Hot-Swap", es decir, veinte ciclos de intercambio de adaptador con resultado idéntico byte a byte y sin fugas de memoria. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si la base upstream empleó RLHF o DPO; esos detalles corresponderían a la model card de `google/gemma-4-E2B-it`, no a este repositorio.

## Capacidades

- Generación de texto conversacional multilingüe en árabe, turco e inglés, con plantilla de chat de Gemma 4 y tokens especiales `<turn|>`, `<end_of_turn>` y `<eos>`.
- Especialización lingüística mediante adaptadores LoRA conmutables: árabe kuwaití (`lOlO Q8`) y turco (`lOlO TR`), aplicables sobre la misma base sin recargar el modelo.
- Ejecución completamente offline en dispositivo, sin dependencia de red una vez descargados base y adaptador.
- Verificación de integridad criptográfica: `catalog.json` y `SHA256SUMS` permiten comprobar los digests de cada fichero antes de cargar el modelo o aplicar un adaptador.
- Compatibilidad con el ecosistema MLX: `mlx-lm >= 0.32.2` en Python y `mlx-swift-lm` (clase `Gemma4TextModel`, revisión `642f0f9` o superior) en iOS.
- No dispone de visión ni audio: esas torres se eliminaron deliberadamente del modelo upstream para ajustarse al presupuesto de RAM de iOS.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explícito ni capacidades de agente multi-paso en la información disponible.

## Casos de uso

- Aplicación de chat offline en iOS: la base de 2,67 GB más un adaptador de 48-97 MB se carga en `mlx-swift-lm` y permite conversación en árabe kuwaití o turco sin conexión, con un pico de memoria Metal de 3,46 GB a 4.096 tokens de contexto, lo que encaja en un iPhone 15 Pro de 8 GB.
- Distribución de un solo modelo con múltiples idiomas: en lugar de publicar dos checkpoints completos de más de 6,2 GB, la app descarga una base única y los adaptadores LoRA ligeros, reduciendo el ancho de banda de descarga y el almacenamiento en el dispositivo.
- Conmutación de idioma en caliente dentro de una misma sesión: el intercambio de adaptador verificado byte a byte permite que el usuario cambie entre árabe kuwaití y turco sin reiniciar la app ni recargar los pesos base.
- Verificación de integridad en cadena de suministro de modelos: el `SHA256SUMS` y el `catalog.json` permiten a la app rechazar bases o adaptadores manipulados antes de ejecutarlos, un requisito habitual en despliegues en el borde.
- Evaluación comparativa de cuantizaciones: la existencia de una variante Lite de 2,05 GB (entradas por capa a 2-bit) frente a esta de 2,67 GB (8-bit) permite medir el impacto de la precisión de las puertas por capa en tareas numéricas y de nombres propios, con las baterías de 120 casos por idioma ya construidas.
- Prototipado rápido en Python con `mlx-lm`: el ejemplo de la model card carga la base y un adaptador con `snapshot_download` y `load(..., adapter_path=...)`, útil para investigadores que quieran evaluar el efecto de un LoRA sobre una base Gemma 4 cuantizada en Apple Silicon.
- Integración en pipelines de aplicaciones móviles con presupuesto de memoria ajustado: el pico de 3,46 GB a 4.096 tokens sirve como referencia para decidir el contexto máximo configurable según el modelo de iPhone objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento que aparecen en la model card son internos y no comparables con benchmarks públicos:

| Metrica | Valor | Contexto |
|---|---|---|
| Pico de memoria Metal | 3,46 GB | A 4.096 tokens de contexto, en Apple Silicon |
| Velocidad de generacion | 104,9 tok/s | Apple Silicon (modelo de chip no especificado) |
| Ajuste en dispositivo | Si | iPhone 15 Pro (8 GB) |
| Evaluacion interna kuwaiti | 98/120 | Base antes de ajuste fino, bateria propia de 120 casos |
| Evaluacion interna turco | 85/120 | Base antes de ajuste fino, bateria propia de 120 casos |

Estas cifras proceden exclusivamente del autor y no han sido replicadas de forma independiente; el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Requisitos de hardware

- VRAM/RAM unificada estimada para inferencia: 3,46 GB de pico en Metal a 4.096 tokens de contexto, según la medición del autor; el fichero de pesos ocupa 2,64 GB.
- GPU recomendadas: Apple Silicon en general (el autor midió 104,9 tok/s sin especificar el chip); el objetivo declarado es iPhone 15 Pro o posterior con 8 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 8 GB de memoria unificada; no aplica a GPU NVIDIA porque el formato es MLX y no se distribuyen pesos GGUF ni safetensors estándar para CUDA.
- Opciones de despliegue: `mlx-lm >= 0.32.2` en Python y `mlx-swift-lm` (revisión `642f0f9` o superior, clase `Gemma4TextModel`) en iOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no son compatibles con este formato sin conversión.
- Latencia y throughput: 104,9 tok/s medidos por el autor en Apple Silicon a 4.096 tokens de contexto; no se proporcionan cifras de latencia de primer token ni mediciones en iPhone.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qalduaij/Iliad_AI_ios` | No disponible (base Gemma 4 E2B, cuantizada 4-bit/8-bit) | 4.096 tokens (valor de referencia) | 104,9 tok/s y 3,46 GB de pico en Apple Silicon (datos del autor) | Apache-2.0 | Hugging Face, formato MLX, 0 descargas |
| `google/gemma-4-E2B-it` (upstream) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face (modelo base declarado) |
| `qalduaij/lOlO-Q8` | Adaptador LoRA sobre esta base (~96,7 MB) | Hereda el de la base | No disponible | No disponible en la informacion proporcionada | Hugging Face |
| `qalduaij/lOlO-TR` | Adaptador LoRA sobre esta base (~48,4 MB) | Hereda el de la base | No disponible | No disponible en la informacion proporcionada | Hugging Face |

La comparación con alternativas de la misma categoría (modelos pequeños cuantizados para ejecución en dispositivo) no es posible con rigor porque la información disponible no incluye datos de parámetros, contexto ni benchmarks de los modelos comparables. La única comparación interna documentada es frente a la variante Lite de 2,05 GB del propio proyecto, que cuantiza las entradas por capa a 2-bit y obtiene peores resultados en las baterías internas de evaluación.

## Limitaciones y advertencias

- Proyecto individual en desarrollo: el autor declara explícitamente que no es un profesional y que los modelos "aún no son 100% perfectos"; no hay revisión por pares ni evaluación independiente.
- Sin benchmarks públicos: no hay resultados de MMLU, HumanEval, GSM8K ni similares; las únicas métricas son internas y autoinformadas.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser una base Gemma 4 cuantizada a 4-bit con puertas a 8-bit, cabe esperar el comportamiento típico de modelos pequeños, pero no hay datos que lo respalden.
- Sesgos conocidos: no documentados en la información disponible; la especialización en árabe kuwaití y turco mediante LoRA puede introducir sesgos específicos de los datos de ajuste, que no se describen.
- Limitaciones de idioma: la base está orientada a árabe, turco e inglés; el rendimiento fuera de esos idiomas no está documentado y la evaluación interna solo cubre árabe kuwaití y turco.
- Limitaciones de contexto: la medición de memoria se hizo a 4.096 tokens; no se documenta el comportamiento a contextos mayores ni si el modelo upstream soporta más.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la base deriva de `google/gemma-4-E2B-it` y el repositorio incluye un `NOTICE` de atribución upstream; conviene revisar los términos de Gemma 4 antes de un uso comercial, ya que la información disponible no detalla si la licencia upstream impone condiciones adicionales.
- Formato exclusivo MLX: no hay pesos GGUF ni safetensors estándar, lo que limita el despliegue a Apple Silicon y a las versiones concretas de `mlx-lm` y `mlx-swift-lm` indicadas (`mlx-lm >= 0.32.2`, revisión `642f0f9`).
- Sin visión ni audio: las torres correspondientes se eliminaron del modelo upstream, por lo que no se pueden usar capacidades multimodales.
- Madurez del ecosistema: 0 descargas y 0 likes en el momento de la consulta; los adaptadores `lOlO-Q8` y `lOlO-TR` son dependencias externas del mismo autor y no se ha verificado su disponibilidad ni su licencia en la información proporcionada.
- Ausencia de soporte documentado de tool calling o agentes: no se debe asumir su disponibilidad en producción sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qalduaij/Iliad_AI_ios
- Adaptador árabe kuwaití: https://huggingface.co/qalduaij/lOlO-Q8
- Adaptador turco: https://huggingface.co/qalduaij/lOlO-TR
- Modelo base declarado: `google/gemma-4-E2B-it` (no se proporciona URL en la información disponible)
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
