# XformAI-india/Gemma3-270M-xrt

## Resumen

Gemma3-270M-xrt es un conjunto de paquetes cuantizados del modelo google/gemma-3-270m-it, publicados por XformAI-india para su uso con el runtime propietario XformAI (formato `.xrt`). No se trata de un modelo nuevo ni de un fine-tuning: los pesos son los del checkpoint original de Google, reempaquetados en distintas anchuras de cuantizacion (de 16 a 3 bits) para ejecucion en el runtime de XformAI.

El interes practico del repositorio esta en la tabla de fidelidad que incluye el autor: para cada anchura se indica el porcentaje de coincidencia en la prediccion del siguiente token respecto al modelo publicado, ademas de resultados en dos preguntas simples ("Capital of France?" y "12 plus 30?") y la velocidad de generacion medida en un dispositivo movil con SoC MediaTek Dimensity 1200.

El modelo base, Gemma 3 270M en su variante instruction-tuned, es un transformer decoder-only de Google con 270 millones de parametros, disenado para tareas ligeras y despliegue en dispositivos con recursos limitados. Este repositorio anade una capa de empaquetado para un runtime concreto, por lo que su utilidad esta condicionada a la disponibilidad de dicho runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-270m-it) |
| Parametros totales | 270 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q16 (546 MB), q8 (279 MB), q6 (244 MB), q5 (211 MB), q4 (177 MB), q3 (165 MB) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | `.xrt` (runtime XformAI); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es la del checkpoint original google/gemma-3-270m-it, un transformer decoder-only de 270 millones de parametros publicado por Google. Este repositorio no aporta informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO); esa informacion corresponderia a la model card de Google, no a la de este empaquetado.

La innovacion tecnica del repositorio es el proceso de empaquetado: segun el autor, cada anchura se genera directamente desde el checkpoint original y no desde otro paquete de menor precision, lo que evita la degradacion acumulativa por re-cuantizacion en cadena. El autor reporta la fidelidad de cada anchura medida como porcentaje de coincidencia en la prediccion del siguiente token respecto al modelo publicado: 100% en q16, 96,1% en q8, 93,5% en q6, 85,7% en q5, 76,6% en q4 y 72,7% en q3.

## Capacidades

- Generacion de texto y respuestas a preguntas simples, heredadas del modelo base instruction-tuned.
- Respuesta correcta a preguntas factuales basicas ("Capital of France?") en todas las anchuras, incluida q3.
- Aritmetica simple ("12 plus 30?") correcta en q16, q8, q6, q5 y q4; incorrecta en q3 segun la tabla del autor.
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada (la model card no detalla idiomas).
- Ejecucion en runtime XformAI sobre dispositivos moviles (mediciones realizadas en un SoC Dimensity 1200).

## Casos de uso

- Inferencia en dispositivos moviles de gama media: los paquetes q4 y q5 (177 y 211 MB) permiten ejecutar un modelo de 270M parametros en un telefono con SoC Dimensity 1200 a 67-78 tokens por segundo, adecuado para asistentes locales sin conexion.
- Clasificacion y etiquetado de texto en el borde: con q8 (96,1% de fidelidad al modelo original) se puede desplegar un clasificador ligero en el dispositivo sin enviar datos a la nube.
- Autocompletado y sugerencias de texto corto: la fidelidad del 100% en q16 y del 96,1% en q8 hace estos paquetes adecuados para tareas donde la coincidencia con el modelo de referencia importa.
- Respuestas a preguntas factuales simples en asistentes embebidos: el autor verifica respuestas correctas a preguntas como la capital de Francia en todas las anchuras.
- Prototipado de pipelines con runtime XformAI: permite validar la integracion del runtime con un modelo pequeno antes de escalar a modelos mayores.
- Evaluacion de compromiso precision-tamano: la tabla de fidelidad permite elegir la anchura adecuada segun la restriccion de almacenamiento (de 165 MB a 546 MB) y el nivel de degradacion aceptable.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). La unica tabla de rendimiento disponible es la de fidelidad y velocidad del empaquetado:

| Paquete | Tamano | Coincidencia siguiente token | "Capital of France?" | "12 plus 30?" | Tokens/s (Dimensity 1200) |
|---|---|---|---|---|---|
| q16 | 546 MB | 100% | correcto | correcto | 29 |
| q8 | 279 MB | 96,1% | correcto | correcto | 69-70 |
| q6 | 244 MB | 93,5% | correcto | correcto | 67-69 |
| q5 | 211 MB | 85,7% | correcto | correcto | 67-71 |
| q4 | 177 MB | 76,6% | correcto | correcto | 69-78 |
| q3 | 165 MB | 72,7% | correcto | incorrecto | 61 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; los paquetes estan pensados para ejecucion en CPU/SoC movil mediante el runtime XformAI. Los tamanos en disco van de 165 MB (q3) a 546 MB (q16).
- GPU recomendadas: no disponibles; el autor solo reporta mediciones en un SoC MediaTek Dimensity 1200 (CPU/GPU integrada).
- Cabe en cualquier dispositivo movil moderno: el paquete mas grande (q16, 546 MB) es manejable en telefonos de gama media; el mas pequeno (q3, 165 MB) cabe en dispositivos con almacenamiento muy limitado.
- Opciones de despliegue: exclusivamente el runtime XformAI (formato `.xrt`). No se publican pesos en safetensors, GGUF ni otros formatos, por lo que vLLM, llama.cpp, Ollama o TGI no son aplicables directamente a estos ficheros.
- Latencia y throughput: 29 tokens/s en q16, 67-78 tokens/s en q4-q8 y 61 tokens/s en q3, medidos en el Dimensity 1200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma3-270M-xrt (este) | 270M | no disponible | `.xrt` | Gemma | Runtime XformAI |
| google/gemma-3-270m-it | 270M | no disponible | safetensors | Gemma | Hugging Face, ampliamente soportado |
| Qwen2.5-0.5B-Instruct | 500M | 32K (segun documentacion publica del modelo) | safetensors, GGUF | Apache 2.0 | Hugging Face, llama.cpp, Ollama |
| SmolLM2-360M-Instruct | 360M | 8K (segun documentacion publica del modelo) | safetensors, GGUF | Apache 2.0 | Hugging Face, llama.cpp |

La comparativa con alternativas de la misma categoria muestra que este repositorio se diferencia por el formato propietario y la orientacion a dispositivos moviles, no por capacidades del modelo. Para uso general en servidor, el checkpoint original de Gemma 3 270M o alternativas con licencia Apache 2.0 ofrecen mayor compatibilidad de herramientas.

## Limitaciones y advertencias

- El formato `.xrt` es propietario del runtime XformAI: sin dicho runtime, los ficheros no son utilizables. No hay conversion publica a GGUF ni safetensors en este repositorio.
- La cuantizacion q3 degrada la calidad: el autor reconoce que falla en una suma simple que las anchuras mayores resuelven, y la fidelidad cae al 72,7%.
- El modelo base tiene 270M parametros: capacidad limitada para razonamiento complejo, codigo o tareas multi-paso; no es comparable a modelos de varios miles de millones.
- Riesgo de alucinacion inherente a un modelo de este tamano, especialmente en q4 y q3, donde la fidelidad baja al 76,6% y 72,7%.
- No se detallan sesgos conocidos ni composicion del dataset de entrenamiento en la informacion proporcionada.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de Google antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado pipeline ni informacion de idiomas; la validacion externa es practicamente inexistente.
- El modelo se creo el 2026-11-30 y se actualizo el 2026-12-04; es un artefacto muy reciente y sin historial de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/Gemma3-270M-xrt
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
