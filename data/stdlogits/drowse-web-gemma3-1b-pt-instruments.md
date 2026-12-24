# stdlogits/drowse-web-gemma3-1b-pt-instruments

## Resumen

`stdlogits/drowse-web-gemma3-1b-pt-instruments` es un paquete auxiliar (pack) para la aplicación de interpretabilidad mecánica drowse, que permite inspeccionar las activaciones internas de un modelo Gemma 3 1B directamente en el navegador. No es un checkpoint de Transformers ni un modelo utilizable de forma independiente: contiene matrices ajustadas ("lenses" R y S) y estadísticas por neurona y cabeza de atención que se cargan junto al pack base `stdlogits/drowse-web-gemma3-1b-pt`.

El desarrollo proviene del autor stdlogits, con la aplicación drowse escrita por a9lim y su versión web en drowse.ai. El problema que resuelve es el de proporcionar artefactos ligeros que permitan leer qué palabras o determinados tokens de entrada "ve" el modelo en cada componente, sin necesidad de ejecutar el modelo completo en servidor. Su relevancia es acotada a la investigación de interpretabilidad en local y en WebGPU.

El repo ocupa 1.3 GB y alberga los datos de los "R lens", "S lens" y "Units" ajustados sobre activaciones del modelo base Gemma 3 1B preentrenado (`google/gemma-3-1b-pt`). Se distribuye bajo licencias mixtas por componente, con verificación SHA-256 de cada fichero por parte del catálogo de drowse.ai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefactos de interpretabilidad (matrices de lentes R y S, estadisticas por unidad y cabeza de atencion) para un modelo transformer base |
| Parametros totales | Del modelo subyacente Gemma 3 1B (no disponibles en el repo); el pack contiene matrices y estadisticas, no pesos del modelo |
| Longitud de contexto | No disponible (heredable del modelo base Gemma 3 1B) |
| Tipos de cuantizacion | No disponible (los articulos son matrices cercanas a FP32/BF16 segun el manifiesto del pack; no se explicita) |
| Idiomas soportados | No disponible |
| Licencia | Licencias mixtas por componente (`mixed-artifact-licenses`, `license: other`) |
| Formato de pesos | Safetensors (artefactos, no checkpoint de Transformers) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado para generar texto, sino artefactos ajustados sobre las activaciones internas de `google/gemma-3-1b-pt`. Concretamente, incluye dos lentes: el "R lens", que estima qué disposición a decir tiene un vector interno, y el "S lens", que estima qué tokens de entrada aparentan haber sido leídos. Además, el pack "Units" contiene lecturas y contrastes por capa para neuronas y cabezas de atención, vinculados a las lentes y a las estadísticas neutras del pack base.

El ajuste de las lentes se realizó sobre el dataset FineWeb-Edu (`sample-10BT`, revisión `87f09149`), y cada pack incluye un `ATTRIBUTION.md` que acredita el corpus y un manifiesto con el corpus exacto y su hash. No son texto del corpus: son matrices y estadísticas derivadas. No se informa de entrenamiento con RLHF, DPO ni de una arquitectura propia del modelo, ya que el modelo subyacente es el transformer Gemma 3 1B del que estos artefactos dependen.

## Capacidades

- Inspección y lectura de activaciones del modelo Gemma 3 1B en el navegador mediante drowse.ai y WebGPU.
- "R lens": lectura de la disposición del modelo a emitir ciertos tokens a partir de un vector interno.
- "S lens": reconstrucción de los tokens de entrada aparentemente procesados por el modelo.
- "Units": lecturas y contrastes por capa para neuronas y cabezas de atención, ligados a lentes y a estadísticas neutras del pack base.
- Integración con el pack base `stdlogits/drowse-web-gemma3-1b-pt`, que es quien carga realmente el modelo en el navegador.
- Descarga verificada: el catálogo de drowse.ai fija la revisión del repo y comprueba el SHA-256 de cada fichero.
- No es un modelo generativo independiente: no expone tool calling, agentes, vision ni multilingualidad por sí mismo.

## Casos de uso

- Investigación de interpretabilidad mecánica en local o en el navegador: analizar qué dirección semántica empuja al modelo hacia ciertas palabras usando la R lens, sin infraestructura de servidor, aprovechando que los packs son ligeros (1.3 GB) y que drowse.ai carga los artefactos directamente en el cliente mediante WebGPU.
- Depuración de comportamiento del modelo en educación y auditoría: usar la S lens para rastrear si un prompt determinado fue efectivamente "leído" por el modelo en las capas intermedias, útil para volumen de pruebas de robustez a jailbreaks.
- Análisis de neuronas y cabezas de atención: emplear el pack "Units" para contrastar por capa qué neuronas se activan ante determinados conceptos, un flujo típico en estudios de atribución y causalidad con Gemma 3 1B.
- Docencia y divulgación: ilustrar cómo un LLM representa información interna con un artefacto que funciona 100 % en el navegador, lo que facilita demostraciones reproducibles en clase sin clústeres GPU.
- Reproducción de resultados: el manifiesto incluye el corpus exacto y su hash, lo que permite reproducir los ajustes de las lentes con el mismo `sample-10BT` de FineWeb-Edu.
- Integración en pipelines de evaluación automatizada: usar las lentes R y S como señales adicionales en pruebas de regresión de modelos base, por ejemplo comparando afinidades por token antes y después de un ajuste.
- Conexión con otros pack de interpretabilidad para el mismo modelo base: al estar vinculado a `stdlogits/drowse-web-gemma3-1b-pt`, se puede cargar en drowse con un único paso y combinarlo con otros pack compatibles del catálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible directamente para este pack; el modelo base Gemma 3 1B en fp16/bfloat16 requiere aproximadamente 2-2,5 GB, y en cuantizaciones 4-8 bits baja a 1-1,5 GB, pero estos artefactos son matrices de lentes y estadísticas que se cargan junto al modelo base.
- GPU recomendadas: cualquier GPU con soporte WebGPU razonable (idealmente RTX 3060, RTX 4060 o superiores); el objetivo declarado del proyecto es ejecución en el navegador, lo que orienta al uso en GPUs de consumo con navegador compatible con WebGPU, o bien mediante drowse de escritorio.
- Cabe en GPU de consumo: sí, siempre en combinación con el modelo base; no hay una cifra de VRAM específica publicada para el pack.
- Opciones de despliegue: drowse.ai (aplicación web) y el repositorio drowse en escritorio; no está pensado para vLLM, TGI, Ollama ni llama.cpp, al no ser un checkpoint de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado alternativas de interpretabilidad empaquetadas como artefactos para Gemma 3 1B en la información proporcionada, y comparar este pack con modelos generativos (Gemma 3 1B, Qwen 2.5 1.5B, Llama 3.2 1B) no aportaría una comparación homogénea, ya que el objeto no es un modelo de lenguaje sino artefactos de interpretabilidad.

## Limitaciones y advertencias

- No es un modelo usable en producción: es un auxiliar de interpretabilidad y requiere el modelo Gemma 3 1B y la aplicación drowse para tener sentido.
- Dependencia de nomenclatura y versión del pack base: los artefactos están vinculados a `stdlogits/drowse-web-gemma3-1b-pt`, y un cambio de revisión del modelo base o del pack core puede invalidarlos.
- Licencia mixta por componente: `LICENSES.md` aplica de forma diferenciada a cada parte, lo que puede complicar el uso comercial; conviene revisar los términos de Gemma 3 (Gemma Terms of Use) antes de cualquier derivado.
- Sesgos: hereda los sesgos del modelo base Gemma 3 1B y del dataset FineWeb-Edu usado para ajustar las lentes.
- Riesgo de interpretación errónea: las lentes R y S son aproximaciones ajustadas, no garantías exactas de lo que "piensa" el modelo, y las estadísticas por unidad deben leerse con la cautela metodológica habitual en interpretabilidad mecánica.
- No se documentan idiomas soportados por el pack, aunque el modelo base sí incluye capacidades multilingües.
- La licencia en el campo de Hugging Face es `other` y requiere lectura del `LICENSES.md` para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/drowse-web-gemma3-1b-pt-instruments
- Pack base: https://huggingface.co/stdlogits/drowse-web-gemma3-1b-pt
- Aplicación web: https://drowse.ai
- Repositorio drowse: https://github.com/stdlogits/drowse
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Licencias: https://huggingface.co/stdlogits/drowse-web-gemma3-1b-pt-instruments/blob/main/LICENSES.md
