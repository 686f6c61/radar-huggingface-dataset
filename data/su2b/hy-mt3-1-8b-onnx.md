# Su2b/Hy-MT3-1.8B-ONNX

## Resumen

Hy-MT3-1.8B-ONNX es una exportación a ONNX del modelo Tencent Hy-MT3-1.8B (arquitectura `hunyuan_v1_dense`), preparada para su ejecución en navegadores mediante transformers.js. El repositorio lo mantiene el usuario Su2b y es una copia literal del build publicado por konstbet en el commit `295f56a850f91236a2766560022852fc33eb7009`, sin modificaciones propias. El propósito declarado es conservar la versión exacta de los ficheros con la que Su2b fue probado.

El modelo pesa 1.800 millones de parámetros en formato denso, deriva de tencent/Hy-MT3-1.8B y se distribuye bajo licencia Apache 2.0. Su relevancia reside en que permite inferencia de un modelo de 1.8B completamente en el cliente (navegador web) sin servidor, con la etiqueta `conversational` y pipeline de generación de texto.

El repositorio ocupa 1,1 GB, apenas tiene actividad (0 descargas, 0 likes) y no incluye información adicional sobre idiomas, cuantizaciones o entrenamiento más allá de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (Transformer denso) |
| Parametros totales | 1.8B (según el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato ONNX; cuantización concreta no declarada) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (librería transformers.js) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `hunyuan_v1_dense`, es decir, un transformer denso de la familia Hunyuan v1 de Tencent, con 1.800 millones de parámetros. Los parámetros activos no proceden aquí, al no tratarse de un modelo Mezcla de Expertos. El repositorio no documenta la longitud de contexto ni detalles sobre el proceso de entrenamiento.

Respecto al entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no hay información en el repositorio. El único dato técnico añadido por el autor es que el modelo se ha convertido a ONNX para transformers.js, lo que permite ejecutarlo en entornos JavaScript (navegador o Node.js) con la librería de Hugging Face; no se documenta cuantización aplicada ni la versión de ONNX Runtime utilizada.

## Capacidades

- Generación de texto de tipo conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Inferencia en el lado del cliente a través de transformers.js/ONNX.
- No se documentan capacidades de razonamiento, visión, audio, tool calling ni agentes en la información disponible.
- Capacidad multilingüe: no disponibles los idiomas soportados según los metadatos.

## Casos de uso

- Asistentes conversacionales 100 % en navegador: al ejecutarse con transformers.js sin backend, el modelo permite chatbots embebidos en una página web que no requieren servidor ni envío de datos del usuario a terceros.
- Prototipado y evaluación offline: un desarrollador puede cargar el modelo ONNX en un entorno Node.js o navegador para comprobar calidad de generación antes de desplegarlo con un backend de mayor capacidad.
- Aplicaciones de privacidad reforzada: al no salir los datos del dispositivo, es adecuado para entornos donde no se puede enviar texto del usuario a la nube (juguetes de texto, diarios, formularios locales).
- Extensión de navegador con generación de texto local: al ocupar 1,1 GB el repo, es viable empaquetar los pesos ONNX en una extensión o cargarlos bajo demanda desde un CDN.
- Demos educativas de inferencia en el cliente: útil para enseñar el flujo completo de tokenización, decodificación y ejecución ONNX en el navegador sin infraestructura.
- Aplicaciones de escritura o chat en intranet: instalable en dispositivos con GPU integrada o WASM, sin necesidad de una GPU de servidor dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 1,1 GB en disco para los ficheros ONNX del repositorio.
- VRAM/RAM: no disponible de forma explícita; para un modelo denso de 1.8B en ONNX, la memoria de trabajo estimada ronda entre 2 y 4 GB según cuantización, aunque el repositorio no declara el tipo de cuantización.
- GPU recomendadas: no disponible; el objetivo declarado es ejecución en navegador, es decir, CPU (WASM) o aceleración WebGPU/WebGL según el runtime.
- Compatibilidad con GPU de consumo: sí, en principio cualquier GPU de consumo con WebGPU puede alojar el modelo, al ser de 1.8B; no se especifican modelos concretos.
- Despliegue: transformers.js (navegador y Node.js) con runtime ONNX; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se proporcionan datos de rendimiento de modelos comparables en la información disponible. A nivel estructural, este modelo (1.8B denso, ONNX para navegador, Apache 2.0) puede contrastarse con otros modelos pequeños exportados a ONNX para transformers.js, como Qwen2-1.5B-Instruct o Llama-3.2-1B-Instruct, pero no hay cifras de benchmarks que permitan una comparación cuantitativa aquí.

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Hy-MT3-1.8B-ONNX | 1.8B | No disponible | ONNX | Apache 2.0 |
| Qwen2-1.5B-Instruct | 1.5B | No disponible en esta ficha | ONNX/transformers | Apache 2.0 |
| Llama-3.2-1B-Instruct | 1.2B | No disponible en esta ficha | ONNX/transformers | Licencia Llama 3.2 |

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: no hay evidencia externa de uso ni validación comunitaria.
- Es una copia de terceros (Su2b) de un build ajeno (konstbet): los problemas de conversión o calidad deben rastrearse en el repositorio original, no aquí.
- No se declaran los idiomas soportados ni la ventana de contexto, lo que impide asumir capacidades multilingües o de contexto largo.
- No hay información sobre sesgos, riesgo de alucinación ni evaluación de calidad.
- Licencia Apache 2.0: uso comercial permitido siempre que se cumplan las condiciones de atribución y aviso.
- Para producción se desaconseja usarlo como único modelo sin pruebas: la ausencia de benchmarks y de documentación de cuantización impide estimar fiabilidad y rendimiento.
- Ejecución en navegador: el tamaño de 1,1 GB y la carga de ONNX Runtime implican tiempos de arranque y consumo de memoria elevados en dispositivos móviles; no se documentan optimizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Su2b/Hy-MT3-1.8B-ONNX
- Modelo base original: https://huggingface.co/tencent/Hy-MT3-1.8B
- Build original de referencia (konstbet): https://huggingface.co/konstbet/Hy-MT3-1.8B-ONNX/tree/295f56a850f91236a2766560022852fc33eb7009
- Sitio del autor: https://su2b.com
