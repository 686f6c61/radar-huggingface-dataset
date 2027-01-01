# wluna2j/voxcpm2-int4-onnx

## Resumen

VoxCPM2 int4 ONNX es una conversión a ONNX Runtime del modelo de síntesis de voz VoxCPM2 de OpenBMB, cuantizada en 4 bits y empaquetada por el usuario wluna2j. Se trata de un modelo de texto a voz (TTS) multilingüe de aproximadamente 2.000 millones de parámetros que genera audio mono a 48 kHz, con la peculiaridad de ser un modelo autorregresivo con difusión que produce latentes de audio continuos (cuatro tramas de 7.680 muestras a 48 kHz por paso), sin depender de códigos de audio discretos.

La relevancia de esta réplica radica en que permite ejecutar la inferencia en CPU con ONNX Runtime, sin PyTorch, usando NumPy y la librería `tokenizers`. Además, la cuantización int4 reduce el peso del repositorio a 1,7 GB, lo que facilita el despliegue en entornos sin GPU o con recursos limitados. El modelo base, openbmb/VoxCPM2, está publicado bajo licencia Apache-2.0 y soporta 30 idiomas, incluyendo clonación de voz desde una grabación de referencia.

El autor indica que los archivos son copias sin modificar de la carpeta int4 del repositorio moonbox-dev/VoxCPM2-ONNX (revisión 05be78c), con el diseño de directorios aplanado. Es importante señalar que el repositorio no registra descargas ni «likes» en el momento de la consulta y que no dispone de información sobre evaluaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con difusión (dos modelos de lenguaje: base de 28 capas y residual de 8 capas, más un estimador de difusión local) |
| Parametros totales | Aproximadamente 2.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (memoria clave/valor dinámica de forma `[28, 1, 2, P, 128]`, sin límite documentado) |
| Tipos de cuantizacion | Pesos en int4 (con activaciones en float16 en los modelos de lenguaje); otros tensores en float32 |
| Idiomas soportados | 30 idiomas (según la model card del autor) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos ONNX Runtime), con tokenizador JSON |

## Arquitectura y entrenamiento

El modelo es una arquitectura de difusión autorregresiva para TTS. La generación se organiza en torno a dos modelos de lenguaje: un «base_lm» de 28 capas y un «residual_lm» de 8 capas, ambos con pesos int4, activaciones float16 y caché de clave/valor. El flujo combina un codificador de características (`feat_encoder`) que transforma parches latentes en entradas del modelo de lenguaje, un módulo de cuantización escalar (`fsq`) y una fusión (`fusion`) que alimenta al modelo residual. La síntesis de cada parche (cuatro tramas de 7.680 muestras a 48 kHz) la realiza un estimador de difusión local (`estimator`) con 10 pasos de integración, seguido de un `vae_decoder` que convierte los latentes en una forma de onda de audio a 48 kHz. Para la clonación de voz existe además un `vae_encoder` que procesa audio de referencia a 16 kHz.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si se aplicó RLHF o DPO. El modelo sobresale por su diseño sin códigos de audio discretos, basado en latentes continuos, y por su capacidad de generar audio en CPU mediante grafos ONNX estáticos con interfaz bien documentada (entradas y salidas definidas por forma y tipo). La cuantización int4 afecta solo a los pesos de los dos modelos de lenguaje; el pipeline de inferencia incluye el esquema de muestreo del estimador, con escalado de velocidad basado en la proyección de las salidas condicional y no condicional.

## Capacidades

- Síntesis de voz multilingüe en 30 idiomas, con salida mono a 48 kHz.
- Generación de audio sin códigos de audio discretos, mediante latentes continuos y decodificación VAE.
- Clonación de voz a partir de una grabación de referencia de 16 kHz, usando el grafos `vae_encoder`.
- Ejecución en CPU con ONNX Runtime, sin necesidad de PyTorch, empleando NumPy y `tokenizers`.
- Control de generación por parches con detección de parada (`stop_logits`).
- Capacidad de fijar la semilla, aunque sin grabación de referencia la voz varía con la semilla y el texto.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada fuera de la clonación ni modo «thinking».
- La model card menciona el tratamiento de tokens chinos multi-carácter, que se dividen en caracteres individuales.

## Casos de uso

- Síntesis de voz en servidores sin GPU: el modelo puede ejecutarse íntegramente en CPU con ONNX Runtime y NumPy, lo que lo hace adecuado para entornos de virtualización o contenedores con presupuesto de memoria limitado (repositorio de 1,7 GB).
- Lectura de contenidos multilingües: con 30 idiomas soportados, puede integrarse en sistemas de accesibilidad para leer artículos, correos o notificaciones en el idioma del usuario.
- Clonación de voz para doblaje de demostraciones: a partir de una grabación de referencia de 16 kHz, el `vae_encoder` permite reproducir una voz concreta en un flujo de post-producción.
- Asistentes de voz embebidos: al funcionar sobre ONNX Runtime sin dependencias de PyTorch, es desplegable en dispositivos con recursos modestos dentro de un pipeline de atención por voz.
- Generación de avisos y locuciones en aplicaciones móviles o de escritorio: la salida a 48 kHz y el esquema de parches permiten generar clips cortos con latencia controlable.
- Prototipado de investigación en TTS: la interfaz de grafos ONNX documentada (formas de entrada y salida de cada grafo) permite integrar el modelo en experimentos de síntesis con difusión y medir el efecto de la cuantización int4.
- Sistemas de lectura de documentos en lote: al permitir ejecución en CPU, se puede procesar grandes volúmenes de texto sin depender de aceleradores gráficos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,7 GB en disco y los modelos de lenguaje usan pesos int4 con activaciones float16, por lo que la memoria en ejecución es previsiblemente inferior a 4 GB, aunque no se documenta.
- GPU recomendadas: no disponibles; el diseño está orientado explícitamente a ejecución en CPU con ONNX Runtime.
- Cabe en GPU de consumo: no se documenta, pero por tamaño del repositorio (1,7 GB) es razonable esperar que quepa en GPUs con 4-8 GB de memoria; no hay confirmación oficial.
- Opciones de despliegue: ONNX Runtime (CPU), con pipeline de referencia en `pipeline.py` que requiere `soundfile` y `soxr`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| wluna2j/voxcpm2-int4-onnx | Aprox. 2.000 millones | Salida 48 kHz, 30 idiomas | Apache-2.0 | ONNX (este repositorio) | Copia int4 de moonbox-dev/VoxCPM2-ONNX |
| openbmb/VoxCPM2 | Aprox. 2.000 millones | Salida 48 kHz, 30 idiomas | Apache-2.0 | Modelo base original | Fuente del modelo; no dispone de cuantización int4 documentada en esta ficha |
| moonbox-dev/VoxCPM2-ONNX | Aprox. 2.000 millones | Salida 48 kHz, 30 idiomas | Apache-2.0 | ONNX (carpeta int4) | Origen de los archivos copiados en este repositorio |

No se dispone de información sobre otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Sin grabación de referencia, la voz generada cambia con la semilla aleatoria y el texto, lo que impide voz consistente entre ejecuciones.
- La cuantización int4 de los modelos de lenguaje puede degradar la calidad de la síntesis respecto al modelo base; no hay evaluaciones publicadas que lo cuantifiquen.
- El repositorio no registra descargas ni «likes» y fue creado en 2027-01-01, sin historial de validación por la comunidad.
- La model card cita la prohibición de uso para suplantación, fraude o desinformación del modelo original, y solicita etiquetar el contenido generado.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse los términos de la licencia y el aviso de uso responsable del modelo base.
- El pipeline de referencia (`pipeline.py`) requiere `soundfile`, `soxr` y una grabación de referencia, por lo que el flujo sin referencia debe implementarse a partir de la descripción de grafos.
- No hay datos de benchmarks, latencia ni consumo de memoria documentados.
- La lista de idiomas no está detallada en la información disponible, solo el número total (30).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wluna2j/voxcpm2-int4-onnx
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Repositorio ONNX upstream: https://huggingface.co/moonbox-dev/VoxCPM2-ONNX (revisión `05be78c9066ebc81c7fbf411666e7966b020168c`)
- Etiquetas del repositorio: onnx, text-to-speech, onnxruntime, int4, multilingual, base_model:openbmb/VoxCPM2, license:apache-2.0
