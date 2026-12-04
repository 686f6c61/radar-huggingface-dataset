# WeReCooking/LookAnything-ONNX-WebGPU

## Resumen

LookAnything-ONNX-WebGPU es una conversion al formato ONNX del modelo LookAnything (LA-2B), un modelo fundacional para *gaze following* (seguimiento de la mirada) desarrollado por el equipo de LookAnything y publicado originalmente en el repositorio JYT4chenxiyuxi/LookAnything. Esta version concreta la mantiene el usuario WeReCooking y su proposito es permitir la inferencia directamente en el navegador mediante ONNX Runtime Web sobre WebGPU, sin necesidad de servidor ni GPU dedicada en el cliente.

El modelo base LA-2B se construye sobre Qwen3-VL-2B al que se le anaden adaptadores LoRA en la torre de vision y un conjunto de 27 consultas de mirada aprendidas. La salida no es texto, sino un punto de mirada, una caja de mirada, un mapa de calor y una mascara de cabeza, todo en coordenadas normalizadas de la imagen. Esta conversion cubre unicamente la ruta de una pasada (un solo forward sobre prompt, tokens de imagen y consultas de mirada); las tareas de descripcion o razonamiento textual del modelo original no estan incluidas.

La relevancia de esta ficha radica en que demuestra un pipeline de cuantizacion agresiva (8 bits en vision y lenguaje, fp32 en las cabezas) que reduce el modelo de 8 GB a 2,26 GB manteniendo el error por debajo del 1 % del ancho de imagen en el punto de mirada. Es un ejemplo practico de despliegue de un modelo multimodal de 2B parametros en el navegador con perdida de precision controlada y verificada contra la referencia en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-2B) con LoRA en torre de vision y consultas de mirada aprendidas |
| Parametros totales | aproximadamente 2B (modelo base LA-2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por el presupuesto de pixeles: 12.544 a 451.584 pixeles de imagen) |
| Tipos de cuantizacion | 8 bits en pesos de vision y lenguaje (MatMulNBits, bloque 32); cabezas en fp32; se descarto 4 bits por perdida de precision |
| Idiomas soportados | no disponible (el modelo no genera texto en esta conversion) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (multiples grafos: vis_a, vis_b, lm_1 a lm_4, heads) mas ficheros auxiliares bf16/f32/json |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3-VL-2B, un transformer multimodal con torre de vision y pila de lenguaje de 28 capas. Sobre el modelo base se aplican adaptadores LoRA en la torre de vision y se anaden 27 embeddings de consulta de mirada aprendidos. La inferencia se organiza en una unica pasada: los pixeles se parchean a 16 px con fusion 2x2 y se procesan por la torre de vision en dos mitades (vis_a y vis_b), que emiten los tokens de imagen y tres caracteristicas DeepStack. La secuencia resultante (prompt, tokens de imagen y 27 consultas) atraviesa las 28 capas de lenguaje divididas en cuatro ficheros ONNX, con M-RoPE y una mascara aditiva que impide que los grupos de consultas de profundidad, cabeza y mirada se vean entre si. Finalmente, las cabezas decodifican punto, caja, mapa de calor y mascara de cabeza.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el modelo base; la model card de esta conversion no los detalla. La innovacion tecnica destacable de esta version es el proceso de conversion y cuantizacion: exportacion fp32 con LoRA fusionado en fp64, cuantizacion MatMulNBits con bloque 32, division de la pila en varios grafos para reducir memoria, eliminacion de la tabla de embeddings completa (solo se conservan las 55 filas del prompt) y verificacion contra la implementacion de referencia en PyTorch. La model card reporta que la version 8 bits mantiene el punto de mirada con un cambio maximo de 0,008 (menos del 1 % del ancho de imagen) y la caja con 0,025, mientras que las variantes 4 bits se descartaron por desviaciones de hasta 0,182 y 0,386 respectivamente.

## Capacidades

- Prediccion de punto de mirada en coordenadas normalizadas de la imagen (salida `point [1,2]`).
- Prediccion de caja de mirada (salida `box [1,4]`).
- Generacion de mapa de calor de mirada de 64x64 (logits).
- Generacion de mascara de cabeza de 64x64 (logits).
- Procesamiento de imagenes estaticas, ficheros de video y flujo de webcam.
- Soporte de dos plantillas de prompt: `GTL_POINT` ("the person") y `GTL_B2P` con caja de cabeza en 0..999.
- Ejecucion en navegador mediante ONNX Runtime Web sobre WebGPU.
- No incluye generacion de texto, razonamiento ni tareas de descripcion del modelo original.
- No se documenta soporte de tool calling, agentes ni capacidades multilingues en esta conversion.

## Casos de uso

- Demos interactivas de seguimiento de mirada en el navegador: la demo asociada procesa fotos, video y webcam directamente en el cliente, sin enviar imagenes a un servidor, lo que resulta adecuado por privacidad y por latencia.
- Analisis de atencion en estudios de usabilidad: procesar capturas de interfaces o videos de sesiones para estimar hacia donde mira el usuario y generar mapas de calor agregados, aprovechando la salida `heatmap` de 64x64.
- Edicion fotografica asistida por mirada: usar el punto y la caja de mirada para recortar o enfocar automaticamente el sujeto relevante en una fotografia, integrable en herramientas web.
- Investigacion en percepcion social: el modelo estima la direccion de la mirada de personas de frente y de espaldas, util para estudiar atencion conjunta en grabaciones, con la salvedad de no usar la salida como unica evidencia.
- Prototipado rapido sin infraestructura: al caber en 2,26 GB y ejecutarse en WebGPU, permite validar ideas de producto en un portatil sin GPU dedicada ni backend.
- Sistemas de señalizacion en videollamadas o entornos educativos: detectar si el interlocutor mira a camara o fuera de pantalla y generar avisos, procesando video en local a unos 200.000 pixeles por fotograma.
- Filtrado previo en pipelines de vision: usar el mapa de calor como region de interes para alimentar etapas posteriores (reconocimiento, seguimiento) con menor coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible; el modelo no realiza tareas de texto. La model card si incluye una comparacion de fidelidad frente a la referencia en PyTorch fp32 sobre 6 fotos de Unsplash:

| Configuracion | Tamano | Cambio maximo en punto | Cambio maximo en caja | Pico del mapa de calor desplazado |
|---|---|---|---|---|
| Exportacion fp32 | 8 GB | < 0,001 | < 0,001 | no |
| Vision + lenguaje 8 bits (este repo) | 2,26 GB | 0,008 | 0,025 | no (uno por 1 celda) |
| MLP de lenguaje 4 bits, resto 8 bits | 1,6 GB | 0,102 | 0,312 | si |
| Todo 4 bits | 1,4 GB | 0,182 | 0,386 | si |

Ademas, el JavaScript propio de la pagina (redimensionado, tablas, ensamblado del prompt) ejecutado de extremo a extremo con ONNX Runtime CPU coincide con la referencia de PyTorch con un error inferior a 0,005 en 5 ejecuciones, incluida una con prompt de caja de cabeza. El tiempo reportado es de unos 10 s por imagen en 4 nucleos de CPU.

## Requisitos de hardware

- VRAM estimada: no aplica en el navegador; en servidor, el conjunto de 2,26 GB en 8 bits cabe en GPUs con 4 GB o mas, aunque la model card no reporta cifras de VRAM.
- GPU recomendadas: cualquier GPU compatible con WebGPU en el cliente; en servidor, A100, H100 o RTX 4090 son sobredimensionadas para 2B parametros.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de memoria; la ejecucion objetivo es WebGPU en el navegador.
- Opciones de despliegue: ONNX Runtime Web sobre WebGPU (objetivo principal); ONNX Runtime en CPU o GPU para servidor; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato y tarea).
- Latencia y throughput: aproximadamente 10 s por imagen en 4 nucleos de CPU segun la model card; no se reportan cifras para WebGPU ni para GPU de servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LookAnything-ONNX-WebGPU (este) | aproximadamente 2B | 12.544 a 451.584 pixeles | Gaze following en navegador | Apache-2.0 | ONNX, Hugging Face |
| LookAnything (LA-2B original) | aproximadamente 2B | no disponible | Gaze following, mas tareas de texto | Apache-2.0 | PyTorch, Hugging Face |
| Qwen3-VL-2B (base) | aproximadamente 2B | no disponible | Vision-lenguaje general | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de gaze following en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- No incluye generacion de texto ni las tareas de descripcion o razonamiento del modelo original; solo la ruta de una pasada.
- La cuantizacion a 8 bits introduce un error de hasta 0,008 en el punto y 0,025 en la caja (fracciones del ancho de imagen); las variantes 4 bits se descartaron por perdida de precision.
- El presupuesto de pixeles afecta a la precision: en PyTorch, bajar de 451.584 a 200.000 pixeles desplaza el punto entre 0,02 y 0,06; a 100.000 pixeles, hasta 0,10.
- La model card advierte de que no se deben usar las estimaciones de mirada como unica evidencia para tomar decisiones sobre personas.
- No se documentan sesgos conocidos del modelo base en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido textual, pero el modelo puede producir estimaciones de mirada erroneas en imagenes con oclusiones, multiples personas o resoluciones bajas.
- Limitaciones de idioma: no aplica, ya que no procesa texto libre; los prompts son plantillas fijas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base y de Qwen3-VL-2B, que deben verificarse por separado.
- Nota tecnica: con transformers 5.4.0 el `load_processor` del repositorio de codigo omite silenciosamente `min_pixels` y `max_pixels`, por lo que la inferencia estandar usa mas tokens de imagen de los previstos; estos ficheros siguen `inference_config.json`.

## Enlaces

- Hugging Face: https://huggingface.co/WeReCooking/LookAnything-ONNX-WebGPU
- Modelo base: https://huggingface.co/JYT4chenxiyuxi/LookAnything
- Demo en Spaces: https://huggingface.co/spaces/WeReCooking/LookAnything-WebGPU
- Repositorio de codigo: https://github.com/Look-Anything/LookAnything (commit 689501f)
- Paper: Tang, Zhou et al., *LookAnything: A Foundation Model for Holistic Gaze Following*, arXiv:2611.32351
