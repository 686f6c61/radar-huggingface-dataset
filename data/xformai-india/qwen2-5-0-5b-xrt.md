# XformAI-india/Qwen2.5-0.5B-xrt

## Resumen

Qwen2.5-0.5B-xrt es un paquete de pesos cuantizados del modelo Qwen/Qwen2.5-0.5B-Instruct, publicado por XformAI-india para su propio runtime de inferencia en dispositivo (denominado XformAI runtime, con formato de fichero `.xrt`). No se trata de un modelo nuevo ni de un fine-tuning: los pesos subyacentes son los del checkpoint original de Qwen2.5-0.5B-Instruct, empaquetados en seis anchos de cuantizacion distintos (q16, q8, q6, q5, q4 y q3) generados todos directamente desde el checkpoint original, no por recompresion sucesiva entre paquetes.

El interés del artefacto es la orientacion a despliegue en movil: el autor reporta velocidades de generacion medidas en un telefono con SoC MediaTek Dimensity 1200 (CPU, 4 hilos), tanto desde linea de comandos como dentro de la aplicacion. El modelo base es un transformer decoder-only de 0,5 mil millones de parametros de la familia Qwen2.5, con licencia Apache 2.0 heredada.

Es relevante para quien necesite ejecutar un modelo conversacional pequeno en hardware sin GPU, priorizando el tamano del binario (desde 268 MB en q3 hasta 992 MB en q16) sobre la fidelidad absoluta al modelo original. La contrapartida es que el formato `.xrt` es propietario del runtime de XformAI, por lo que no es directamente consumible por vLLM, llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct); empaquetado en formato `.xrt` |
| Parametros totales | 0,5 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | q16, q8, q6, q5, q4, q3 (seis anchos) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (runtime propietario de XformAI); no safetensors ni GGUF |

Tabla de paquetes publicados, segun la model card:

| Fichero | Tamano | Coincidencia con el siguiente token del modelo publicado | Linea de comandos (tok/s) | En la app (tok/s) |
|---|---|---|---|---|
| `Qwen2.5-0.5B-q16.xrt` | 992 MB | 100% | 20 | 15 |
| `Qwen2.5-0.5B-q8.xrt` | 500 MB | 98,7% | 51 | 43 |
| `Qwen2.5-0.5B-q6.xrt` | 436 MB | 100% | 51 | 44 |
| `Qwen2.5-0.5B-q5.xrt` | 374 MB | 88,5% | 52 | 43 |
| `Qwen2.5-0.5B-q4.xrt` | 312 MB | 85,9% | 56 | 46 |
| `Qwen2.5-0.5B-q3.xrt` | 268 MB | 78,2% | 56 | 45 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de aproximadamente 0,5 mil millones de parametros desarrollado por Alibaba Qwen. Este repositorio no aporta entrenamiento adicional: el autor indica explicitamente que los pesos son los del modelo base y quedan bajo su licencia. El trabajo tecnico consiste en el empaquetado y la cuantizacion a distintos anchos para el runtime XformAI, generando cada paquete directamente desde el checkpoint original.

La model card no documenta la composicion del dataset de entrenamiento, el numero de tokens ni si hubo etapas de RLHF o DPO; esos detalles corresponden al modelo base y no se reproducen aqui. La innovacion destacable del artefacto es la metrica de fidelidad reportada: la coincidencia porcentual con el siguiente token que produciria el modelo publicado, que sirve como medida de degradacion por cuantizacion. Llama la atencion que q6 marque un 100% de coincidencia mientras q8 marca un 98,7%, lo que sugiere que la metrica se calculo sobre una muestra limitada y no debe interpretarse como una garantia de equivalencia funcional.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas simples, heredadas del modelo base Instruct.
- Razonamiento aritmetico basico: la model card verifica respuestas correctas a "12 plus 30?" en todos los anchos, con la salvedad de que en q4 una ejecucion en portatil no completo la suma.
- Conocimiento factual elemental: se verifica la respuesta a "Capital of France?" en todos los paquetes.
- Capacidades de codigo, matematicas avanzadas, tool calling, function calling y razonamiento multi-paso: no documentadas en la informacion proporcionada para este empaquetado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional offline en aplicaciones moviles: los paquetes q3 a q8 (268-500 MB) permiten integrar un modelo Instruct en una app Android sin depender de red, con velocidades de 43-46 tok/s en un Dimensity 1200, suficientes para respuestas cortas en tiempo real.
- Respuestas a preguntas frecuentes en kioscos o dispositivos embebidos: el paquete q4 (312 MB) equilibra tamano y fidelidad (85,9% de coincidencia de token) para consultas factuales acotadas.
- Clasificacion y extraccion de texto simple en el borde: con contexto corto y tareas de etiquetado, el modelo de 0,5B es adecuado para procesar lotes pequenos en CPU sin GPU.
- Prototipado rapido de interfaces conversacionales: el paquete q16 (992 MB) reproduce al 100% el siguiente token del modelo publicado y sirve como referencia de comportamiento antes de decidir un ancho menor.
- Educacion y demos de IA en dispositivo: util para mostrar inferencia local en telefonos de gama media sin infraestructura cloud.
- Filtrado o preprocesado de texto en pipelines locales: tareas de normalizacion, resumen muy corto o reformulacion donde la latencia importa mas que la precision absoluta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son las velocidades de generacion y la coincidencia de siguiente token recogidas en la tabla de especificaciones, medidas en un Dimensity 1200 (CPU, 4 hilos).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario reportado; el runtime esta orientado a CPU. En GPU, el peso en memoria rondaria el tamano del fichero (268 MB a 992 MB) mas overhead de activaciones y KV cache.
- GPU recomendadas: no documentadas. El modelo base de 0,5B cabe holgadamente en cualquier GPU consumer, pero el formato `.xrt` requiere el runtime de XformAI.
- Cabe en GPU consumer: si, por tamano; la compatibilidad real depende del soporte del runtime.
- Despliegue: runtime XformAI (formato `.xrt`). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI; para esos motores habria que usar el checkpoint original Qwen2.5-0.5B-Instruct en safetensors o GGUF.
- Latencia y throughput: 20-56 tok/s en linea de comandos y 15-46 tok/s en la app sobre Dimensity 1200, segun el ancho de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-xrt (este) | 0,5B | no disponible | `.xrt` | Apache 2.0 | HF, runtime XformAI |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible en esta ficha | safetensors | Apache 2.0 | HF, amplio soporte de motores |
| SmolLM2-360M-Instruct | 0,36B | no disponible en esta ficha | safetensors, GGUF | Apache 2.0 | HF, llama.cpp, Ollama |
| Llama 3.2 1B Instruct | 1,2B | no disponible en esta ficha | safetensors, GGUF | Llama 3.2 Community License | HF, amplio soporte |

La diferencia clave frente a las alternativas no es de calidad del modelo, sino de empaquetado: este repositorio ofrece variantes de muy bajo peso para un runtime concreto, mientras que los modelos comparables se distribuyen en formatos con soporte universal.

## Limitaciones y advertencias

- La cuantizacion degrada la fidelidad: q3 baja al 78,2% de coincidencia de siguiente token y q5 al 88,5%, con riesgo de respuestas incorrectas en tareas sensibles.
- La metrica de coincidencia de siguiente token se calcula presumiblemente sobre una muestra limitada; no equivale a una evaluacion completa de calidad.
- El formato `.xrt` es propietario y ata el uso al runtime de XformAI; no hay garantia de soporte a largo plazo ni de portabilidad.
- Con 0,5B de parametros, la tasa de alucinacion en conocimiento factual y el razonamiento multi-paso son limitados; no recomendado para tareas que exijan precision alta.
- Idiomas soportados y longitud de contexto no documentados en la informacion disponible; verificar antes de desplegar en produccion multilingue.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del runtime XformAI, que es un componente separado del modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/Qwen2.5-0.5B-xrt
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
