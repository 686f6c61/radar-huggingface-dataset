# OptimaMT/hi-en

## Resumen

OptimaMT/hi-en es un modelo de traducción automática neuronal hindi-inglés derivado de Xenova/opus-mt-hi-en, que a su vez es una exportación a ONNX del modelo OPUS-MT de la Universidad de Helsinki. Lo desarrolla OptimaMT, un proyecto que publica versiones optimizadas de los modelos OPUS-MT en formato ONNX para su uso ligero en el navegador y en aplicaciones de escritorio. El modelo resuelve el problema de la traducción hindi-inglés con un consumo de memoria reducido, manteniendo exactamente las mismas traducciones que el modelo original.

La arquitectura es Marian, un transformer encoder-decoder clásico para traducción automática. El modelo base tiene un vocabulario de 61.127 tokens y está entrenado específicamente para el par hindi-inglés. La innovación de esta versión no está en los pesos, sino en el grafo ONNX: el decodificador fusionado se reconstruye con el modo rápido de ONNX Runtime (`disable_quant_qdq = 1`), lo que reduce el uso de memoria entre un 46 % y un 48 % en Linux y Windows respectivamente, y acelera la inferencia entre 2,3 y 2,5 veces.

Es relevante ahora porque demuestra que es posible desplegar traducción neuronal de calidad en entornos con recursos muy limitados, como navegadores o aplicaciones de escritorio, sin sacrificar fidelidad en la salida. El modelo forma parte de una colección de 51 pares de idiomas con el mismo enfoque de optimización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (int8) en el decodificador fusionado; pesos ONNX cuantizados |
| Idiomas soportados | hindi (hi), ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`decoder_model_merged_quantized.onnx`, encoder y demás ficheros en ONNX) |
| Vocabulario | 61.127 tokens |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un Marian transformer encoder-decoder, la arquitectura estándar de la familia OPUS-MT de Helsinki-NLP. El encoder procesa la secuencia en hindi y el decoder genera la traducción en inglés de forma autorregresiva. Los pesos originales provienen de Helsinki-NLP/opus-mt-hi-en, entrenados por la Universidad de Helsinki sobre corpus paralelos multilingües (OPUS). No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre la composición del dataset en la información proporcionada.

La modificación introducida por OptimaMT es puramente a nivel de grafo ONNX: se reconstruye únicamente `onnx/decoder_model_merged_quantized.onnx`, moviendo la proyección de salida del decodificador fuera de sus dos ramas. El resto de ficheros son idénticos byte a byte al modelo original de Xenova. Esta modificación permite activar el modo rápido de ONNX Runtime (`disable_quant_qdq = 1`), que reduce el uso de memoria y acelera la inferencia sin alterar los tokens generados. No se ha aplicado RLHF ni DPO; es un modelo de traducción supervisado.

## Capacidades

- Traducción automática directa hindi a inglés, con salida token a token idéntica al modelo original Xenova/opus-mt-hi-en.
- Generación de texto de traducción mediante pipeline de `transformers.js` o mediante ONNX Runtime en Python.
- Ejecución en navegador gracias al formato ONNX y a la librería `@huggingface/transformers`.
- Ejecución en CPU con bajo consumo de memoria: 278 MiB en Linux y 256 MiB en Windows tras la carga con `disable_quant_qdq = 1`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada exclusivamente al par hindi-inglés.
- Integración en aplicaciones de escritorio (usado en producción por OpenCircle desde la versión 0.1.4).

## Casos de uso

- Traductor de pantalla en escritorio: OpenCircle, una aplicación de traducción de pantalla para Windows y Linux, utiliza estos modelos desde la versión 0.1.4 para traducir texto en hindi visible en pantalla al inglés en tiempo real, aprovechando el bajo consumo de memoria y la velocidad del modo rápido de ONNX Runtime.
- Traducción en el navegador sin backend: con `transformers.js` y el dtype `q8`, se puede integrar un traductor hindi-inglés directamente en una página web o extensión, sin enviar texto a un servidor, lo que preserva la privacidad del usuario.
- Procesamiento de documentación en hindi: para pipelines que necesitan convertir documentos, artículos o informes escritos en hindi a inglés antes de un análisis posterior (búsqueda, clasificación, resumen), el modelo ofrece traducción de calidad con BLEU 18,11 en FLORES-200 devtest.
- Localización de contenido para soporte al cliente: traducción de tickets y mensajes de usuarios en hindi a inglés para que un equipo angloparlante pueda gestionarlos, con despliegue en CPU de bajo coste.
- Herramientas de accesibilidad: traducción en tiempo real de subtítulos o texto en hindi para usuarios que necesitan leerlo en inglés, ejecutándose localmente en equipos sin GPU.
- Investigación en traducción automática de bajo recurso: como baseline ligero y reproducible para experimentos con modelos OPUS-MT optimizados, dado que el método y los resultados están documentados en el repositorio del proyecto.
- Traducción por lotes en servidores sin GPU: al ejecutarse en CPU con ONNX Runtime y 4 hilos, puede procesar lotes de frases en entornos donde no hay aceleradores disponibles.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| FLORES-200 devtest (1.012 frases), BLEU | 18,11 |
| FLORES-200 devtest (1.012 frases), chrF | 44,76 |
| Tokens idénticos al modelo original | sí |

| Métrica de memoria tras carga | Linux | Windows |
|---|---:|---:|
| `disable_quant_qdq = 1` | 518 → 278 MiB (-46 %) | 491 → 256 MiB (-48 %) |
| Valores por defecto de ONNX Runtime | 277 → 217 MiB (-22 %) | 194 → 164 MiB (-15 %) |

Las mediciones se realizaron con ONNX Runtime 1.31.1, en CPU y con 4 hilos (Linux nativo; Windows en una máquina virtual). La decodificación es greedy. El modo rápido de ONNX Runtime es entre 2,3 y 2,5 veces más rápido que el modo por defecto, según la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado; el modelo está pensado para CPU. En GPU, el consumo sería mínimo dado el tamaño del repositorio (0,1 GB).
- GPU recomendadas: no se especifican; el modelo se ha validado en CPU con ONNX Runtime 1.31.1 y 4 hilos.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el uso de memoria tras la carga es de 278 MiB en Linux y 256 MiB en Windows con `disable_quant_qdq = 1`.
- Opciones de despliegue: `transformers.js` (navegador y Node.js), ONNX Runtime en Python (script `translate.py` con onnxruntime, sentencepiece y numpy). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras absolutas de latencia o throughput; solo la mejora relativa de 2,3 a 2,5 veces del modo rápido frente a los valores por defecto de ONNX Runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| OptimaMT/hi-en | no disponible | no disponible | hi, en | CC BY 4.0 | ONNX | Decodificador fusionado optimizado, 278 MiB en Linux |
| Xenova/opus-mt-hi-en | no disponible | no disponible | hi, en | CC BY 4.0 | ONNX | Modelo base; mismas traducciones, mayor consumo de memoria |
| Helsinki-NLP/opus-mt-hi-en | no disponible | no disponible | hi, en | CC BY 4.0 | PyTorch (safetensors/bin) | Pesos originales de OPUS-MT; requiere framework PyTorch |

Los tres modelos comparten pesos y producen las mismas traducciones; las diferencias están en el formato de despliegue y en el consumo de recursos. No se dispone de datos de benchmarks comparativos con otros modelos de traducción hindi-inglés en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al derivar de OPUS-MT hereda los posibles sesgos de los corpus paralelos de OPUS.
- Riesgo de alucinación: inherente a los modelos de traducción neuronal; puede generar traducciones plausibles pero incorrectas en frases ambiguas o dominios especializados.
- Limitaciones de idioma: solo traduce hindi a inglés; no soporta otros pares ni direccionalidad inversa en este repositorio.
- Limitaciones de contexto: no se especifica la longitud máxima de contexto; conviene validar con frases largas antes de usarlo en producción.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es necesario citar a OPUS-MT (Universidad de Helsinki) y respetar los términos de la licencia.
- Caveat de producción: el modo rápido requiere configurar `disable_quant_qdq = 1` en las opciones de sesión de ONNX Runtime; sin esa configuración se pierden las ventajas de memoria y velocidad.
- Solo se ha reconstruido el decodificador fusionado cuantizado; otros ficheros del repositorio son idénticos al original de Xenova, por lo que las limitaciones del export original se mantienen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OptimaMT/hi-en
- Modelo base en Hugging Face: https://huggingface.co/Xenova/opus-mt-hi-en
- Pesos originales OPUS-MT: https://huggingface.co/Helsinki-NLP/opus-mt-hi-en
- Repositorio del proyecto OptimaMT: https://github.com/AmerAlreyahi/OptimaMT
- Informe del método: https://github.com/AmerAlreyahi/OptimaMT/blob/main/REPORT.md
- Script de traducción en Python: https://github.com/AmerAlreyahi/OptimaMT/blob/main/scripts/translate.py
- Colección de los 51 pares de idiomas: https://huggingface.co/collections/OptimaMT/optimamt-lighter-opus-mt-onnx-models-6af228dc9cd91f015e56e869
- Resultados interactivos: https://huggingface.co/spaces/OptimaMT/results
- Aplicación OpenCircle: https://github.com/AmerAlreyahi/OpenCircle
