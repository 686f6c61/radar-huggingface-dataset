# omkar334/sys1-extraction-qwen3.5

## Resumen

System 1 Extraction Qwen3.5 es un conjunto de checkpoints de ajuste fino (SFT) sobre Qwen3.5 en sus variantes de 4B y 9B, publicados por el usuario omkar334 como participacion en la Interfaze System 1 Extraction Challenge (Bengaluru, diciembre de 2026). El objetivo del modelo es la extraccion estructurada de informacion: convertir texto libre en JSON valido y conforme a un esquema, una tarea critica para pipelines de datos, agentes y automatizacion documental.

El repositorio agrupa todos los checkpoints entrenados como ramas (`--revision`) de un unico repo de Hugging Face. La rama `main` aloja `sys1-4b-v9-fp8`, un modelo de 4,21B parametros en precision FP8 dinamica que obtuvo un 77,07% en el conjunto de evaluacion privado de 540 muestras con una latencia media de 5,7 s de extremo a extremo. La rama `sys1-9b-v8-fp8` (8,95B, tambien FP8) obtuvo un 76,90% con 8,2 s, por lo que el 4B es el checkpoint recomendado por equilibrio entre precision y latencia.

Los modelos derivan de Qwen/Qwen3.5-4B y Qwen/Qwen3.5-9B con la parte de vision eliminada (`Qwen3_5ForCausalLM`, solo texto), se distribuyen bajo licencia Apache 2.0 y estan pensados para servirse con vLLM 0.34 o superior usando `--reasoning-parser qwen3`. El interes practico reside en que demuestra que un modelo de 4B cuantizado a FP8 puede igualar o superar a uno de 9B en extraccion JSON de esquema abierto con casi la mitad de latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, variante `Qwen3_5ForCausalLM` sin vision) |
| Parametros totales | 4.205.751.296 (4,21B) en la rama `main`; 8,95B en las ramas 9B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de vLLM con `--max-model-len 65536`) |
| Tipos de cuantizacion | FP8 dinamico (`FP8_DYNAMIC`, formato `compressed-tensors`); tambien hay checkpoints en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la familia Qwen3.5 en configuracion solo texto, eliminando el modulo de vision para quedarse con un `Qwen3_5ForCausalLM` estandar de transformer decoder-only. Los checkpoints FP8 emplean cuantizacion dinamica en formato `compressed-tensors`, compatible con vLLM 0.34+. Hay ademas checkpoints en BF16 completos (`sft-v6w-4b`, `sys1-9b-v6w`) para quien necesite precision maxima o reentrenar.

El entrenamiento es supervisado (SFT) sobre datos sinteticos propios publicados como `omkar334/sys1-extraction-training-data`, con mezclas de datos de distinto tamano segun la version: `v6` (67k muestras, 0,5 epocas), `v8` (88k, 1,0 epocas) y `v9` (95k, 1,0 epocas), mas variantes con una fase posterior de ajuste (`post`) de 8,6k a 15,8k muestras. No se documenta en la informacion disponible el uso de RLHF o DPO. El detalle tecnico relevante es la comparacion sistematica entre tamanos y mezclas: el 4B con `v9` supera en el conjunto privado al 9B con `v8` (77,07% frente a 76,90%) reduciendo la latencia de 8,2 s a 5,7 s.

## Capacidades

- Extraccion estructurada: genera JSON conforme a un esquema a partir de texto libre, que es la tarea principal para la que fue ajustado.
- Razonamiento intermedio: soporta el parser `qwen3` de vLLM, es decir, emite etiquetas think durante la generacion antes de la respuesta final.
- Generacion de texto en ingles con ventana de hasta 65.536 tokens, adecuada para documentos largos y concatenacion de varias fuentes.
- Salida en formato JSON valido, apta para consumo directo por APIs y pipelines de datos.
- Modo de ingesta de contexto largo: permite procesar documentos completos sin trocear en exceso.
- Capacidades de codigo, matematicas, tool calling generico y vision: no documentadas especificamente en la informacion disponible (la rama de vision del modelo base fue eliminada).
- Multilingue: solo ingles declarado; no se garantiza calidad en castellano.

## Casos de uso

- Extraccion de entidades de contratos y facturas: el modelo convierte PDFs o texto OCR en JSON con campos como partes, importes, fechas y clausulas, usando la ventana de 65.536 tokens para procesar documentos largos de una sola pasada.
- Alimentacion de bases de datos desde correos y tickets: un pipeline de ingesta envia el cuerpo del mensaje y un esquema JSON y obtiene un registro validado, con latencia de 5,7 s en el 4B, lo que permite procesar cientos de mensajes por hora en una sola GPU.
- Agentes de automatizacion con llamadas a herramientas: la salida JSON estricta encaja con function calling, de modo que un orquestador puede parsear la respuesta sin capas de reparacion adicionales.
- Normalizacion de registros medicos o legales: dado un esquema fijo, el modelo mapea texto no estructurado a campos normalizados, reduciendo trabajo manual de revision.
- Generacion de datasets etiquetados: se usa el modelo como anotador automatico de gran volumen, con la ventaja de que el propio autor publico los datos de entrenamiento bajo Apache 2.0 para reproducir o ampliar el proceso.
- Evaluacion de esquemas en CI: al soportar el parser `qwen3` de vLLM y devolver JSON, se puede integrar en tests de regresion que verifican que la extraccion cumple el esquema ante cambios en los documentos fuente.
- Enrutamiento de soporte tecnico: clasificar y estructurar la peticion del usuario (categoria, producto, severidad) en un solo paso antes de derivarla al equipo adecuado.

## Benchmarks y rendimiento

Resultados comparativos publicados por el autor en la model card:

| Rama | Base y precision | Mezcla | SOB | Practice v2 (63) | p2dev / p2xdev | Eval privado (E2E) |
|---|---|---|---:|---:|---|---:|
| `main` / `sys1-4b-v9-fp8` | Qwen3.5-4B FP8 (4,21B) | v9 (95k, 1,0 ep) | 75,7% | 81,0% | 93,6% / 83,6% | **77,07% (5,7 s)** |
| `sys1-9b-v8-fp8` | Qwen3.5-9B FP8 (8,95B) | v8 (88k, 1,0 ep) | 78,2% | **82,3%** | 93,8% / **86,1%** | 76,90% (8,2 s) |
| `sys1-9b-v8-post-fp8` | Qwen3.5-9B FP8 (8,95B) | v8 + 15,8k post | 76,6% | 81,2% | **94,3%** / 84,9% | 76,78% (8,2 s) |
| `sys1-9b-v6w` | Qwen3.5-9B BF16 (8,95B) | v6 (67k, 0,5 ep) | 75,4% | 77,2% | 89,5% / 81,7% | 75,83% (12,1 s) |
| `sys1-4b-v9-post-fp8` | Qwen3.5-4B FP8 (4,21B) | v9 + 8,6k post | 75,4% | 81,3% | 93,6% / 82,9% | no presentado |
| `sft-v6w-4b` | Qwen3.5-4B BF16 (4,21B) | v6 (67k, 0,5 ep) | 74,3% | 77,7% | 90,4% / 78,2% | checkpoint de desarrollo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; todos los datos corresponden a las metricas internas de la competicion de extraccion estructurada.

## Requisitos de hardware

- VRAM para inferencia del 4B FP8: aproximadamente 5-6 GB para pesos y KV cache moderado con 65.536 tokens de contexto; un BF16 equivalente ronda los 10-12 GB.
- VRAM para el 9B FP8: aproximadamente 10-12 GB de pesos, mas KV cache; en BF16 el requisito sube a unos 18-20 GB.
- GPU recomendadas: A100 40/80 GB o H100 para produccion con concurrencia alta y contexto completo; L4 o A10G con 24 GB sobran para el 4B FP8; el 9B FP8 tambien cabe en 24 GB.
- Consumer GPU: el 4B FP8 cabe en tarjetas con 8-12 GB de VRAM (RTX 4070, RTX 3070); el 9B FP8 requiere al menos 16 GB (RTX 4080, RTX 4090).
- Despliegue: vLLM 0.34 o superior es el motor documentado (`vllm serve ... --max-model-len 65536 --reasoning-parser qwen3`). Para hardware consumer con FP8 limitado habria que recurrir a conversiones GGUF, aunque no se han publicado dichas variantes en el repo.
- Latencia y throughput: 5,7 s de extremo a extremo medio en el conjunto de evaluacion privado para el 4B FP8 (condiciones de la competicion, no se especifica el hardware); 8,2 s para el 9B FP8; 12,1 s para el 9B BF16. No se ha publicado la tasa de peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Eval privado (Extraccion) | Licencia | Notas |
|---|---|---|---:|---|---|
| `sys1-4b-v9-fp8` (este modelo) | 4,21B | 65.536 | 77,07% | Apache 2.0 | FP8, 5,7 s E2E, recomendado |
| `sys1-9b-v8-fp8` (este modelo) | 8,95B | 65.536 | 76,90% | Apache 2.0 | FP8, 8,2 s E2E |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible | Apache 2.0 | Modelo base sin ajuste para extraccion JSON |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | no disponible | Apache 2.0 | Modelo base; el ajuste no mejora a este tamano en el conjunto privado |

No se han publicado comparaciones con otros modelos especializados en extraccion estructurada en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles: no hay evaluacion en castellano ni en otros idiomas, por lo que el uso en produccion multilingue requiere validacion propia.
- Riesgo de alucinacion en campos del JSON: el modelo puede inventar valores cuando el texto fuente no contiene el campo solicitado; conviene usar validacion por esquema y reintento.
- El rendimiento se evaluo sobre un conjunto de 540 muestras de una competicion concreta; el 77,07% indica que algo mas de una de cada cinco extracciones no cumple el criterio del evaluador.
- La rama `main` en FP8 requiere hardware con soporte de FP8 o un motor que haga la conversion; en GPUs sin FP8 nativo el rendimiento puede degradarse o requerir descarga de las ramas BF16.
- El repositorio pesa 59,9 GB porque aloja todas las ramas; descargar solo una revision (`--revision`) es importante para no saturar disco.
- No se documentan evaluaciones de sesgo, robustez frente a texto adversario ni comportamiento con entradas muy largas cerca del limite de 65.536 tokens.
- Aunque la licencia Apache 2.0 permite uso comercial, no se ofrece garantia alguna y el modelo se publica con 0 descargas y sin revisores independientes, por lo que debe considerarse no validado en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omkar334/sys1-extraction-qwen3.5
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/omkar334/sys1-extraction-training-data
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Otros enlaces (papers, blog, repos, demos): no disponible
