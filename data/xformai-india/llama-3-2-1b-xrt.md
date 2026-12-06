# XformAI-india/Llama-3.2-1B-xrt

## Resumen

Llama-3.2-1B-xrt es un conjunto de empaquetados cuantizados del modelo meta-llama/Llama-3.2-1B-Instruct, publicados por XformAI-india para su runtime propietario XformAI (formato `.xrt`). No se trata de un modelo nuevo ni de un fine-tuning: los pesos son los del checkpoint original de Meta, redistribuidos en distintos anchos de cuantizacion (q16, q8, q6, q5, q4 y q3) generados directamente desde el checkpoint original.

El objetivo del autor es el despliegue en dispositivos moviles de gama media: las mediciones de velocidad que publica se han tomado en un telefono con SoC MediaTek Dimensity 1200, ejecutando en CPU con 4 hilos. El paquete mas pequeno (q3) ocupa 656 MB y alcanza unas 30 palabras por segundo en linea de comandos, mientras que el q16 ocupa 2477 MB y baja a 6,5 palabras por segundo.

La relevancia de esta ficha es limitada para el ecosistema general: el formato `.xrt` no es compatible con vLLM, llama.cpp, Ollama ni TGI, por lo que su utilidad queda restringida a quien utilice el runtime de XformAI. La model card aporta datos de fidelidad (coincidencia con la siguiente palabra del modelo publicado) y de rendimiento, pero no documenta arquitectura propia ni datos de entrenamiento adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-1B-Instruct; no se detalla en la model card) |
| Parametros totales | 1,24 mil millones (modelo base Llama-3.2-1B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base soporta 128 000 tokens) |
| Tipos de cuantizacion | q16, q8, q6, q5, q4, q3 (formato `.xrt`) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | `.xrt` (runtime XformAI); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura nueva: los pesos proceden de meta-llama/Llama-3.2-1B-Instruct, un transformer decoder-only de 1,24 mil millones de parametros con atencion agrupada (GQA) y vocabulario de 128 256 tokens, entrenado por Meta con datos multilingues y ajustado con instrucciones y preferencias humanas. La model card de este repositorio no aporta informacion sobre tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO; esos detalles deben consultarse en la model card del modelo base.

La contribucion tecnica del autor es el empaquetado: cada ancho de cuantizacion se genera directamente desde el checkpoint original, no por recompresion de otro paquete. El autor reporta la tasa de coincidencia con la siguiente palabra del modelo publicado, que sirve como metrica de fidelidad de la cuantizacion: 98,6 % en q16, 95,9 % en q8, 97,3 % en q6, 93,2 % en q5 y q4, y 90,5 % en q3. El repositorio ocupa 7,9 GB en total.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones, heredadas del modelo Instruct de Meta.
- Razonamiento basico y aritmetica simple: la model card verifica respuestas correctas a "Capital of France?" y "12 plus 30?" en los seis anchos de cuantizacion.
- Capacidades multilingues del modelo base (Llama 3.2 soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), aunque la model card de este repositorio no las declara explicitamente.
- Soporte de tool calling y de agentes: no documentado en esta model card; debe verificarse contra el modelo base.
- Modo thinking, vision o audio: no disponible.
- Ejecucion en CPU de dispositivos moviles mediante el runtime XformAI, con hilos configurables.

## Casos de uso

- Asistentes conversacionales offline en aplicaciones moviles: el paquete q4 (777 MB) permite respuestas a 22-25 palabras por segundo en un Dimensity 1200, suficiente para un chatbot local sin conexion.
- Clasificacion y extraccion de texto en el dispositivo: con q8 (1243 MB) y una fidelidad del 95,9 % respecto al modelo original, se puede usar para etiquetado de mensajes o resumen de notas sin enviar datos a la nube.
- Prototipado de funciones de lenguaje natural dentro de una app Android: el runtime XformAI integra el paquete directamente en la aplicacion, segun la columna "In the app" de la tabla del autor.
- Respuestas a preguntas factuales simples en entornos con conectividad limitada: los seis anchos aciertan preguntas de cultura general basica segun la model card.
- Educacion y demostraciones de IA generativa en dispositivos de gama media: q3 (656 MB) y q4 (777 MB) caben en telefonos con poca memoria libre y ofrecen 22-30 palabras por segundo.
- Evaluacion comparativa de cuantizaciones: el repositorio permite medir el impacto de q3 a q16 sobre la fidelidad (90,5 % a 98,6 %) usando el mismo runtime y hardware.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los unicos datos de rendimiento son las velocidades medidas en un Dimensity 1200 (CPU, 4 hilos) y la fidelidad de cuantizacion:

| Paquete | Tamano | Coincidencia con la siguiente palabra | Linea de comandos (palabras/s) | En la app (palabras/s) |
|---|---|---|---|---|
| q16 | 2477 MB | 98,6 % | 6,5 | 5,3 |
| q8 | 1243 MB | 95,9 % | 22 | 19 |
| q6 | 1086 MB | 97,3 % | 22 | 19 |
| q5 | 932 MB | 93,2 % | 22 | 19 |
| q4 | 777 MB | 93,2 % | 25-30 | 22 |
| q3 | 656 MB | 90,5 % | 30 | 23 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el escenario documentado; el autor mide ejecucion en CPU movil. En escritorio, el paquete q16 (2477 MB) requiere al menos unos 3 GB de memoria libre; q4 (777 MB) cabe en menos de 1 GB.
- GPU recomendadas: no disponibles; el runtime XformAI se ha probado en CPU (Dimensity 1200, 4 hilos).
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 1,24 mil millones de parametros, pero no hay datos publicados del runtime en GPU.
- Opciones de despliegue: exclusivamente el runtime XformAI con formato `.xrt`; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,3 a 23 palabras por segundo en la app y 6,5 a 30 en linea de comandos, segun el ancho de cuantizacion (Dimensity 1200).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-xrt (este) | 1,24 B | no disponible | `.xrt`, runtime XformAI | llama3.2 | Cuantizaciones q3-q16 para movil; sin benchmarks publicados |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128 000 tokens | safetensors, transformers, vLLM, llama.cpp | llama3.2 | Modelo base oficial; ecosistema amplio |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens | safetensors, GGUF, vLLM | Apache 2.0 | Alternativa de tamano similar con licencia permisiva |
| Gemma-2-2B-it | 2,6 B | 8192 tokens | safetensors, GGUF | Gemma Terms | Algo mayor; requiere aceptar terminos de Google |

## Limitaciones y advertencias

- El formato `.xrt` es propietario: no hay pesos en safetensors ni GGUF en este repositorio, lo que impide usarlo con herramientas estandar del ecosistema.
- La model card no documenta arquitectura, contexto, idiomas ni datos de entrenamiento; toda esa informacion debe tomarse del modelo base.
- Con 1,24 mil millones de parametros, la capacidad de razonamiento y de codigo es limitada en comparacion con modelos de mayor tamano; el modelo base es propenso a errores en tareas complejas.
- La cuantizacion q3 pierde aproximadamente un 9,5 % de fidelidad respecto al modelo publicado (90,5 % de coincidencia), lo que puede degradar respuestas en produccion.
- Riesgo de alucinacion inherente al modelo base, no mitigado por el empaquetado.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales para el licenciatario y obligaciones de atribucion); debe revisarse antes de un despliegue en produccion.
- Solo se han publicado mediciones en un unico dispositivo (Dimensity 1200); el rendimiento en otros SoC o en GPU no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/Llama-3.2-1B-xrt
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Paper de Llama 3 (referencia del modelo base): https://arxiv.org/abs/2407.21783
- Runtime XformAI: no disponible en la informacion proporcionada
