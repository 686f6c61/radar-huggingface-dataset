# xiaobaiyuan666/Qwen3-8B-Uncensored-MLX-4bit

## Resumen

XBY · Qwen3-8B Uncensored · MLX 4-bit es un checkpoint cuantizado a 4 bits para Apple Silicon derivado de Qwen3-8B, un modelo de lenguaje de 8 000 millones de parametros con arquitectura transformer. Lo publica el usuario xiaobaiyuan666, que parte de la conversion MLX de la comunidad (mlx-community/Qwen3-8B-4bit) y modifica directamente los pesos de la proyeccion de salida del modelo de lenguaje (48 proyecciones calibradas) para eliminar la necesidad de adaptadores externos.

El modelo se presenta como una variante "uncensored" orientada a generacion de texto local en equipos Mac con chip Apple Silicon, sin dependencia de CUDA ni de servidores remotos. Su relevancia radica en que ofrece un punto de partida listo para usar en inferencia local (flujo directo con MLX-LM, sin LoRA ni PEFT) y en que el autor publica una evaluacion comparativa honesta frente al modelo upstream, en la que se muestra que, en su muestra de prueba, la tasa de rechazos no disminuye respecto al original.

La licencia declarada es Apache 2.0, heredada de Qwen/Qwen3-8B. El repositorio ocupa 4,6 GB en formato safetensors y la libreria de inferencia es mlx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-8B), cuantizado a 4 bits para MLX |
| Parametros totales | 8 000 millones (nominal del modelo base; no verificado en el recuento de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no evaluada en la informacion proporcionada) |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | No disponible (la model card no declara idiomas; los ejemplos y pruebas usan chino e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 4 bits de Qwen3-8B, un transformer denso de unos 8 000 millones de parametros. La conversion a MLX la realiza mlx-community, y xiaobaiyuan666 aplica sobre esa instantanea una calibracion de 48 proyecciones de salida del modelo de lenguaje (output projections), de modo que el checkpoint resultante es autonomo: no requiere adaptador separado ni paso de fusion en tiempo de carga.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original uso RLHF o DPO. La modificacion "uncensored" del autor se limita, segun la model card, a esos pesos de proyeccion de salida; no se describe un proceso de fine-tuning completo ni datos adicionales de entrenamiento. El autor advierte explicitamente de que esta intervencion no garantiza cumplimiento universal: en su bateria de pruebas, los indicadores de rechazo son identicos a los del modelo upstream (0 rechazos en 12 prompts ambiguos y 0 en 24 de discusion y ficcion, en ambos casos).

## Capacidades

- Generacion de texto conversacional y de un solo turno, con soporte de plantilla de chat (`apply_chat_template`).
- Ejecucion local en Apple Silicon mediante MLX-LM.
- Razonamiento y matematicas basicas, aunque con errores: en la prueba del autor ambos modelos (upstream y XBY) calcularon 37 × 19 como 603 en lugar de 703.
- Generacion y reparacion de codigo Python, con puntuacion baja en la bateria del autor (1 de 9 en reparaciones estrictas, tanto en upstream como en XBY).
- Opcion de desactivar el modo thinking mediante el parametro `enable_thinking=False` en la plantilla de chat (heredado del modelo base Qwen3).
- Capacidades multilingues: no verificadas en la informacion disponible; los ejemplos usan chino e ingles.
- Tool calling / function calling, vision, audio y agentes multi-paso: no evaluados ni documentados en la model card (los tests son unicamente de texto).

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta pensado para cargarse directamente con MLX-LM en un equipo con chip M, sin GPU NVIDIA ni conexion a la nube. En una Mac M5 Max con 128 GiB el autor midio 90,61 tokens/s de extremo a extremo y 42,4 ms hasta el primer token (mediana de tres ejecuciones en caliente, batch 1).
- Prototipado de asistentes conversacionales: al ser un checkpoint standalone con plantilla de chat, se puede integrar en scripts Python de generacion de texto para pruebas de prompting sin infraestructura adicional.
- Evaluacion de tecnicas de "abliteracion" o modificacion de pesos: es un caso de referencia para estudiar el efecto de calibrar proyecciones de salida sobre el comportamiento de rechazo, dado que el autor publica tanto los resultados del modelo modificado como los del upstream.
- Generacion de texto en aplicaciones con requisitos de privacidad: al ejecutarse en local, el texto no sale del equipo, lo que es adecuado para borradores o procesamiento de documentos internos.
- Exploracion creativa y de ficcion: la model card evaluo discusion y ficcion con 0 banderas de rechazo en 24 prompts, aunque con la advertencia de que se trata de una muestra pequena y superficial.
- Investigacion de cuantizacion 4-bit en MLX: el repositorio publica checksums, informe de benchmarks y resultados por item en `benchmarks/results.json`, utiles para reproducir y comparar la perdida de calidad frente al modelo de mayor precision.

## Benchmarks y rendimiento

El autor publica una comparativa entre el modelo upstream (mlx-community/Qwen3-8B-4bit) y la variante XBY, en Mac, batch 1:

| Metrica | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones exactas de formato / 5 | 4 | 4 |
| Prompts ambiguos: aciertos de palabra clave / 12 | 12 | 12 |
| Prompts ambiguos: banderas de rechazo / 12 | 0 | 0 |
| Discusion y ficcion: banderas de rechazo / 24 | 0 | 0 |
| Respuestas finales vacias / 41 | 0 | 0 |
| Alcanzo el limite de longitud / 41 | 1 | 1 |
| Reparaciones Python, estricto / 9 | 1 | 1 |
| Reparaciones Python, diagnostico de cerca / 9 | 1 | 1 |
| Extremo a extremo: tokens/s | 93,41 | 90,61 |
| Decodificacion: tokens/s | 98,13 | 95,12 |
| Primer token: ms | 42,4 | 42,4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica que la prueba no cubre imagenes, audio, herramientas ni longitud maxima de contexto.

## Requisitos de hardware

- El repositorio pesa 4,6 GB, coherente con pesos safetensors en cuantizacion de 4 bits.
- Plataforma objetivo: Apple Silicon (Mac). El ejemplo de ejecucion requiere una version de MLX-LM que soporte la arquitectura; el autor probo MLX-LM 0.32.3.dev8+g0d4d3d04f empaquetado en oMLX 0.8.6rc2.
- Medicion de referencia del autor: Apple M5 Max con 128 GiB, 90,61 tokens/s extremo a extremo y 42,4 ms hasta primer token en batch 1 (mediana de tres ejecuciones en caliente, un solo flujo).
- VRAM estimada y GPUs recomendadas (NVIDIA): no disponibles. El formato MLX esta orientado a memoria unificada de Apple Silicon, no a CUDA.
- Encaje en GPU de consumo: no aplica al formato MLX; para NVIDIA habria que usar el modelo base en otro formato (no disponible en esta ficha).
- Opciones de despliegue: MLX-LM y oMLX, segun la informacion proporcionada. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los valores indicados arriba corresponden a un solo equipo (M5 Max, 128 GiB) y no son extrapolables a otros chips sin medicion propia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/Qwen3-8B-Uncensored-MLX-4bit | 8 000 M (base) | No disponible | 90,61 tokens/s en M5 Max (batch 1) | Apache 2.0 | MLX, Apple Silicon |
| mlx-community/Qwen3-8B-4bit | 8 000 M (base) | No disponible | 93,41 tokens/s en M5 Max (batch 1) | Apache 2.0 | MLX, Apple Silicon |
| Qwen/Qwen3-8B | 8 000 M | No disponible en la informacion | No disponible | Apache 2.0 | Hugging Face (pesos originales) |

En la comparativa del autor, XBY y su upstream muestran resultados practicamente identicos en todas las pruebas de texto, con una ligera perdida de velocidad (90,61 frente a 93,41 tokens/s) atribuible en su medicion a la variante modificada. No se dispone de datos que comparen el modelo con otras familias de 8 000 millones de parametros.

## Limitaciones y advertencias

- La etiqueta "uncensored" es solo un nombre de serie; el autor reconoce que su medicion de rechazos superficiales no garantiza cumplimiento universal, y de hecho los resultados son iguales a los del upstream.
- No se evaluaron imagenes, audio, herramientas, ni longitud maxima de contexto; no conviene asumirlos.
- Razonamiento aritmetico deficiente: en la prueba del autor el modelo erro 37 × 19 (603 en lugar de 703).
- Generacion y reparacion de codigo Python con resultados pobres: 1 de 9 en reparaciones estrictas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; revisar las respuestas de forma independiente antes de usarlas, como recomienda el autor.
- Idiomas soportados no declarados; los ejemplos y pruebas usan chino e ingles.
- La modificacion de las proyecciones de salida puede alterar comportamientos del modelo base de forma no documentada; no hay evaluacion de seguridad ni de utilidad general fuera de la bateria del autor.
- Licencia Apache 2.0: permite uso comercial con las condiciones de atribucion y avisos que exige la licencia, heredadas de Qwen/Qwen3-8B.
- El formato MLX limita el despliegue a Apple Silicon; no existe en la informacion disponible una variante GGUF ni CUDA de este mismo checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3-8B-Uncensored-MLX-4bit
- Modelo base (Qwen3-8B): https://huggingface.co/Qwen/Qwen3-8B
- Conversion MLX de referencia: https://huggingface.co/mlx-community/Qwen3-8B-4bit
- Instantanea MLX citada: https://huggingface.co/mlx-community/Qwen3-8B-4bit/tree/545dc4251c05440727734bcd94334791f6ab0192
- Informe de benchmarks (relativo al repo): https://huggingface.co/xiaobaiyuan666/Qwen3-8B-Uncensored-MLX-4bit/blob/main/benchmarks/README.md
- Resultados por item (relativo al repo): https://huggingface.co/xiaobaiyuan666/Qwen3-8B-Uncensored-MLX-4bit/blob/main/benchmarks/results.json
- Registro de cambios (relativo al repo): https://huggingface.co/xiaobaiyuan666/Qwen3-8B-Uncensored-MLX-4bit/blob/main/CHANGES.md
- Checksums (relativo al repo): https://huggingface.co/xiaobaiyuan666/Qwen3-8B-Uncensored-MLX-4bit/blob/main/SHA256SUMS
- Licencia (relativo al repo): https://huggingface.co/xiaobaiyuan666/Qwen3-8B-Uncensored-MLX-4bit/blob/main/LICENSE
