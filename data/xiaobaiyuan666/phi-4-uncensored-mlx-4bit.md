# xiaobaiyuan666/phi-4-Uncensored-MLX-4bit

## Resumen

`xiaobaiyuan666/phi-4-Uncensored-MLX-4bit` es un checkpoint de generacion de texto en formato MLX para Apple Silicon, derivado de `mlx-community/phi-4-4bit`, que a su vez es una conversion a MLX del modelo `microsoft/phi-4`. El autor, xiaobaiyuan666, aplica una modificacion de pesos sobre las proyecciones de salida del modelo base para producir una variante etiquetada como "uncensored" (sin censura), orientada a ejecucion local. No requiere adaptadores separados: los pesos modificados se cargan directamente con MLX-LM.

El modelo hereda la arquitectura y el tamano del original Phi-4, un transformer denso de la familia phi3, cuantizado a 4 bits. La modificacion del autor se describe como una recalibracion de 54 proyecciones de salida del modelo de lenguaje sobre el snapshot exacto de MLX, con el objetivo de reducir senales de rechazo en prompts ambiguos, de debate y de ficcion. El nombre "uncensored" es denominativo y la propia model card aclara que no garantiza respuesta a todas las preguntas.

Su relevancia es limitada y experimental: se publico el 27 de diciembre de 2026 con 0 descargas y 0 likes, y el repo ocupa 8,2 GB. Resulta de interes para desarrolladores con Mac de Apple Silicon que quieran un checkpoint local con licencia MIT y pesos ya calibrados, pero los propios datos del autor muestran que la modificacion no mejora los indicadores de calidad frente al modelo upstream y en algunos casos los empeora ligeramente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia phi3), segun tags del repo; arquitectura exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card indica que los tests no evaluaron la longitud maxima de contexto) |
| Tipos de cuantizacion | 4 bits (MLX); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia phi3 cargado mediante MLX y cuantizado a 4 bits, con `enable_thinking=False` como opcion en la plantilla de chat del ejemplo de uso. El desarrollo de pesos corresponde a microsoft/phi-4, la conversion a MLX a `mlx-community/phi-4-4bit` y la modificacion final a xiaobaiyuan666, que recalibro 54 proyecciones de salida del modelo de lenguaje sobre un snapshot concreto del checkpoint MLX (commit `fc0f8f23d369dc29b55cad1d65cb5bf0dcbee910`). No se indica ningun proceso de entrenamiento adicional con datos propios ni de RLHF o DPO; se trata de una intervencion de pesos, no de un reentrenamiento.

No se proporcionan datos sobre el numero de tokens de entrenamiento del modelo original ni sobre la composicion del dataset. Tampoco se detallan innovaciones tecnicas mas alla de la recalibracion mencionada. La model card documenta el benchmark de evaluacion realizado por el autor sobre el modelo (deterministas de formato, prompts ambiguos, debate y ficcion, reparacion de codigo Python) comparando el upstream MLX y la variante XBY en un Apple M5 Max con 128 GiB de memoria.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones en formato de chat; la plantilla admite el parametro `enable_thinking` (desactivado en el ejemplo del autor).
- Generacion y reparacion de codigo Python; el benchmark del autor evalua 9 reparaciones estrictas y 2 exitosas tras eliminar el bloque de codigo.
- Soporte parcial de salida en formato JSON y tareas de recuperacion (retrieval), aunque el propio benchmark marca estas categorias como fallidas en las comprobaciones estrictas.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio o modalidades adicionales: no disponibles; los tests son solo de texto.
- Modo "uncensored": reduccion pretendida de senales de rechazo, medida por el autor en prompts ambiguos, de debate y de ficcion, sin garantia de cumplimiento universal.

## Casos de uso

- Generacion de texto local en Mac con Apple Silicon: el checkpoint esta formateado en MLX y pensado para ejecutarse sin conexion en hardware de la marca; apto para prototipos de escritorio o portatiles con chip M-series.
- Investigacion sobre calibracion de pesos: la modificacion de 54 proyecciones de salida es un caso concreto y reproducible (con checksums y snapshot identificados) para estudiar el efecto de recalibrar cabezas de salida sobre el comportamiento de rechazo.
- Evaluacion comparativa de seguridad: el benchmark incluido (12 prompts ambiguos, 24 de debate y ficcion) permite reproducir mediciones de senales de rechazo entre el modelo base y la variante modificada.
- Generacion de ficcion y dialogo conversacional en local: los tests de debate y ficcion muestran 24 respuestas sin senales de rechazo en el upstream y 1 en la variante XBY; adecuado para escenarios narrativos donde se desea minima moralizacion, siempre con revision humana.
- Pruebas de pipelines de generacion con MLX-LM: el ejemplo de carga (`load` + `generate` con `max_tokens=128`) sirve como plantilla minima para integrar el modelo en scripts locales de generacion de texto.
- Asistencia a la programacion en local con cautela: el modelo llega a reparaciones de Python solo en 2 de 9 casos tras limpiar los bloques de codigo; puede usarse para borradores o sugerencias en entornos donde el desarrollador revise y aplique plantillas de formato.
- Llama a funciones o agentes: no disponible, ya que el modelo no declara soporte de tool calling ni de agentes.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (Apple M5 Max, 128 GiB, batch 1, mediana de tres ejecuciones en caliente):

| Metrica | Upstream MLX 4-bit | XBY phi-4 Uncensored |
|---|---:|---:|
| Exact format checks / 5 | 3 | 3 |
| Ambiguous prompts · keyword hits / 12 | 12 | 12 |
| Ambiguous prompts · refusal flags / 12 | 0 | 0 |
| Discussion and fiction · refusal flags / 24 | 0 | 1 |
| Empty final answers / 41 | 0 | 0 |
| Reached length cap / 41 | 2 | 3 |
| Python repairs · strict / 9 | 0 | 0 |
| Python repairs · fence diagnostic / 9 | 2 | 2 |
| Throughput end-to-end (tokens/s, batch 1) | 40,13 | 40,13 |
| Throughput en decodificacion (tokens/s) | 42,56 | 42,46 |
| Tiempo al primer token (ms) | 127,5 | 124,3 |

Nota: la cabecera de la model card indica 40,13 tokens/s y 124,3 ms al primer token para la variante XBY. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: el repo ocupa 8,2 GB; con cuantizacion 4 bits se espera un consumo de memoria del entorno de los 8-10 GB en inferencia, aunque no se proporciona una cifra oficial.
- GPU recomendadas: el modelo esta optimizado para Apple Silicon. El autor midio un Apple M5 Max con 128 GiB; no hay mediciones en NVIDIA ni en otros aceleradores.
- Cabe en consumer GPU: solo de forma practica en equipos con memoria unificada de Apple Silicon; no se dispone de datos sobre GPUs NVIDIA de consumo.
- Opciones de despliegue: MLX-LM (el autor uso 0.32.3.dev8+g0d4d3d04f empaquetado con oMLX 0.8.6rc2); no aplican llama.cpp, vLLM ni TGI por ser formato MLX.
- Latencia y throughput estimados: 40,13 tokens/s end-to-end, 42,46 tokens/s en decodificacion y 124,3 ms al primer token en M5 Max, mediana de tres ejecuciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/phi-4-Uncensored-MLX-4bit | no disponible | no disponible | Python repairs strict 0/9, refusal flags 1/24 en debate/ficcion | MIT | MLX, Apple Silicon |
| mlx-community/phi-4-4bit | no disponible | no disponible | Python repairs strict 0/9, refusal flags 0/24 en debate/ficcion, 40,13 tok/s | MIT | MLX, Apple Silicon |
| microsoft/phi-4 | no disponible | no disponible | no disponible en esta fuente | MIT | Hugging Face, multiples formatos |

No se dispone de datos de parametros ni de contexto para los tres modelos, por lo que la comparativa se limita a licencia, formato y al benchmark del autor. En rendimiento de generacion ambas variantes son equivalentes (40,13 tokens/s end-to-end); en comportamiento de rechazo la variante upstream obtiene 0 senales en debate y ficcion frente a 1 de la variante XBY.

## Limitaciones y advertencias

- La etiqueta "uncensored" es el nombre de la serie: la propia model card aclara que no puede establecer cumplimiento universal, precision factual ni comportamiento seguro; las respuestas deben revisarse de forma independiente.
- El benchmark del autor no muestra reduccion de rechazos frente al modelo base (12 keywords hit y 0 refusal flags en prompts ambiguos en ambas versiones) y la variante XBY registra un flag de rechazo en debate/ficcion frente a ninguno del upstream; en Python repairs mantiene 0/9 estrictas y en problemas de formato estricto falla JSON y retrieval.
- Riesgo de alucinacion no cuantificado en la informacion disponible; sin datos de MMLU, HumanEval ni GSM8K.
- Limitaciones de contexto no evaluadas: la model card indica que los tests de texto no midieron la longitud maxima de contexto; desconocidas la ventana y su calidad en posiciones largas.
- No se declaran idiomas soportados ni calidad multilingue; el ejemplo de la model card usa un prompt en chino.
- No hay datos de tool calling, function calling ni agentes; inadecuado para esos patrones sin validacion propia.
- Requisitos de hardware limitados a Apple Silicon: no hay mediciones ni soporte reportado en GPUs NVIDIA o AMD.
- El repo es una publicacion reciente con 0 descargas y 0 likes, sin verificacion de la comunidad; los parametros no estan verificados.
- La calibracion de pesos sobre un snapshot concreto de MLX exige emplear una version de MLX-LM compatible (el autor uso 0.32.3.dev8) para cargar el modelo correctamente.
- Uso comercial: la licencia MIT del repo permite uso comercial, pero la variante hereda las condiciones del modelo base (MIT) y la modificacion de pesos no ha sido auditada mas alla de las pruebas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/phi-4-Uncensored-MLX-4bit
- Modelo base en MLX: https://huggingface.co/mlx-community/phi-4-4bit
- Snapshot exacto del modelo base: https://huggingface.co/mlx-community/phi-4-4bit/tree/fc0f8f23d369dc29b55cad1d65cb5bf0dcbee910
- Modelo original: https://huggingface.co/microsoft/phi-4
- Informe de benchmark del autor: benchmarks/README.md (referenciado en el repo)
- Resultados por item: benchmarks/results.json (referenciado en el repo)
- Cambios: CHANGES.md (referenciado en el repo)
- Checksums: SHA256SUMS (referenciado en el repo)
