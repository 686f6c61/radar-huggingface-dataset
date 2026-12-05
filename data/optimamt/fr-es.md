# OptimaMT/fr-es

## Resumen

OptimaMT/fr-es es una reempaquetado optimizado del modelo de traducción automática Xenova/opus-mt-fr-es, que a su vez deriva del OPUS-MT de la Universidad de Helsinki para el par francés-español. Lo desarrolla OptimaMT, un proyecto que publica versiones ligeras en ONNX de los modelos OPUS-MT para su uso en navegador y en aplicaciones de escritorio. El modelo resuelve la traducción de texto francés a español con un consumo de memoria notablemente reducido respecto al original.

La innovación principal no está en los pesos, sino en el grafo ONNX: se ha reconstruido el decoder fusionado aplicando el modo rápido de ONNX Runtime (`disable_quant_qdq = 1`), lo que reduce el uso de memoria entre un 48 % y un 50 % en Linux y Windows respectivamente, con una velocidad entre 2,3 y 2,5 veces superior y tokens de salida idénticos a los del modelo original. El resto de archivos del repositorio son copia byte a byte del modelo base.

Es relevante ahora porque permite desplegar traducción neuronal de calidad en entornos con recursos muy limitados, incluidos navegadores mediante transformers.js y aplicaciones de escritorio, sin renunciar a las traducciones del OPUS-MT original. Forma parte de una colección de 51 pares de idiomas con el mismo enfoque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian / OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX quantized (q8); decoder fusionado con `disable_quant_qdq = 1` |
| Idiomas soportados | francés (fr), español (es) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (transformers.js); repositorio de 0,1 GB |
| Vocabulario | 74.822 tokens |
| Modelo base | Xenova/opus-mt-fr-es (revision `962338be5103`) |

## Arquitectura y entrenamiento

Se trata de un transformer encoder-decoder de tipo Marian, la arquitectura estándar de los modelos OPUS-MT de la Universidad de Helsinki entrenados sobre corpus paralelos de OPUS. El modelo no ha sido reentrenado por OptimaMT: los pesos son los del OPUS-MT original, exportados a ONNX por Xenova y redistribuidos aquí.

La modificación técnica consiste en reconstruir únicamente el archivo `onnx/decoder_model_merged_quantized.onnx`, moviendo la proyección de salida del decoder fuera de sus dos ramas (cambio solo de grafo, sin alterar pesos) y aplicando el modo rápido de ONNX Runtime mediante `disable_quant_qdq = 1`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO.

## Capacidades

- Traducción de texto de francés a español, tarea única del modelo.
- Generación determinista con decodificación greedy (los resultados publicados usan greedy).
- Inferencia en navegador mediante transformers.js con `dtype: "q8"`.
- Inferencia en Python con onnxruntime, sentencepiece y numpy.
- Ejecución en CPU sin GPU, con 4 hilos en las pruebas publicadas.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento.
- Capacidad multilingüe limitada exclusivamente al par fr-es.

## Casos de uso

- Traducción de pantalla en escritorio: el modelo se integra en OpenCircle, un traductor de pantalla para Windows y Linux, donde su bajo consumo de memoria (293-316 MiB tras carga) permite mantenerlo residente junto a la aplicación principal.
- Traducción en el navegador: con transformers.js y cuantización q8, se puede ofrecer traducción fr-es del lado del cliente sin enviar texto a un servidor, útil para privacidad y para funcionar sin conexión.
- Localización de documentación técnica: traducción por lotes de documentación francesa a español en pipelines de CI/CD usando el script de Python incluido, con coste de memoria muy bajo por instancia.
- Preprocesado en sistemas de atención al cliente: traducción de mensajes entrantes en francés a español antes de pasarlos a un clasificador o a un modelo generativo mayor, reduciendo el coste del modelo principal.
- Subtitulado y transcripción: traducción de subtítulos franceses a español en herramientas de escritorio o extensiones de navegador donde el presupuesto de memoria es ajustado.
- Aplicaciones embebidas y de bajo consumo: al ejecutarse en CPU con ONNX Runtime y un footprint de cientos de MiB, es adecuado para dispositivos sin GPU dedicada o entornos con restricciones de memoria.
- Traducción de correo y mensajería en aplicaciones de escritorio: integración como servicio local que traduce mensajes fr-es en tiempo real con latencia baja gracias a la mejora de velocidad de 2,3-2,5 veces.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| FLORES-200 devtest (1.012 frases) - BLEU | 21,37 |
| FLORES-200 devtest - chrF | 49,9 |
| Decodificacion | greedy |
| Memoria tras carga (Linux, `disable_quant_qdq = 1`) | 316 MiB (desde 610 MiB, -48 %) |
| Memoria tras carga (Windows, `disable_quant_qdq = 1`) | 293 MiB (desde 587 MiB, -50 %) |
| Memoria tras carga (Linux, defaults ONNX Runtime) | 208 MiB (desde 243 MiB, -14 %) |
| Memoria tras carga (Windows, defaults ONNX Runtime) | 184 MiB (desde 221 MiB, -17 %) |
| Velocidad | 2,3-2,5 veces mas rapido que el original |
| Entorno de medida | ONNX Runtime 1.31.1, CPU, 4 hilos |

Las traducciones son idénticas token a token a las del modelo original Xenova/opus-mt-fr-es.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU. Memoria RAM estimada tras carga: 184-316 MiB según configuración y sistema operativo.
- GPU recomendadas: no necesarias; el modelo se ejecuta en CPU. No se han publicado pruebas en GPU.
- Cabe en cualquier equipo consumer: funciona en portátiles y equipos de escritorio sin GPU dedicada, así como en navegadores.
- Opciones de despliegue: transformers.js (navegador y Node.js), onnxruntime en Python, y cualquier runtime compatible con ONNX. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas de latencia; solo la mejora relativa de 2,3-2,5 veces frente al original en CPU con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| OptimaMT/fr-es | no disponible | no disponible | BLEU 21,37 / chrF 49,9 en FLORES-200 | CC BY 4.0 | ONNX |
| Xenova/opus-mt-fr-es | no disponible | no disponible | Mismas traducciones que OptimaMT (token a token) | CC BY 4.0 | ONNX |
| Helsinki-NLP/opus-mt-fr-es | no disponible | no disponible | Base de los anteriores; sin cifras en la informacion disponible | CC BY 4.0 | PyTorch/safetensors |

La ventaja de OptimaMT frente a Xenova es exclusivamente de eficiencia: misma calidad, menos memoria y mayor velocidad. Frente al OPUS-MT original de Helsinki, añade el empaquetado ONNX y la optimización del decoder fusionado.

## Limitaciones y advertencias

- Modelo de tarea única: solo traduce fr-es; no sirve para otras direcciones ni para generación general.
- Calidad limitada por el OPUS-MT base: BLEU 21,37 en FLORES-200 indica un rendimiento moderado, inferior al de modelos neuronales de mayor tamaño.
- Riesgo de alucinación y errores en frases largas, terminología especializada, nombres propios y expresiones idiomáticas, inherente a los modelos de traducción de este tamaño.
- No se dispone de información sobre sesgos concretos ni sobre el corpus de entrenamiento original.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige citar a los autores originales (Universidad de Helsinki, OPUS-MT) y a Xenova por la exportación ONNX.
- El uso del modo rápido requiere pasar la opción `session_options: { extra: { session: { disable_quant_qdq: "1" } } }`; sin ella se obtiene la configuración por defecto con menor ahorro de memoria.
- Solo se ha validado en ONNX Runtime 1.31.1 en CPU; no hay datos de rendimiento en GPU ni en otros runtimes.
- El repositorio declara fecha de creación en 2026, dato que conviene verificar en la página de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OptimaMT/fr-es
- Modelo base: https://huggingface.co/Xenova/opus-mt-fr-es
- OPUS-MT original (Helsinki-NLP): https://huggingface.co/Helsinki-NLP/opus-mt-fr-es
- Repositorio del proyecto OptimaMT: https://github.com/AmerAlreyahi/OptimaMT
- Informe metodológico: https://github.com/AmerAlreyahi/OptimaMT/blob/main/REPORT.md
- Script de traducción en Python: https://github.com/AmerAlreyahi/OptimaMT/blob/main/scripts/translate.py
- Resultados interactivos: https://huggingface.co/spaces/OptimaMT/results
- Colección de los 51 pares: https://huggingface.co/collections/OptimaMT/optimamt-lighter-opus-mt-onnx-models-6af228dc9cd91f015e56e869
- Aplicación OpenCircle: https://github.com/AmerAlreyahi/OpenCircle
