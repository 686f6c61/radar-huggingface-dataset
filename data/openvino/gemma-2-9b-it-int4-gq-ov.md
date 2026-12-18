# OpenVINO/gemma-2-9b-it-int4-gq-ov

## Resumen

OpenVINO/gemma-2-9b-it-int4-gq-ov es una version cuantizada a int4 con la tecnica Group Quantization (GQ) del modelo Gemma 2 9B Instruct de Google, empaquetada en formato OpenVINO IR para su despliegue en las NPU integradas de los procesadores Intel Core Ultra 200V y Core Ultra Series 3. El modelo original es un transformer decoder-only de 9.000 millones de parametros con una ventana de contexto de 8192 tokens, orientado a generacion de texto conversacional y tareas de razonamiento en ingles.

La relevancia de esta variante radica en que permite ejecutar un modelo de 9B en hardware de consumo con aceleracion NPU, reduciendo el peso del repositorio a 5,3 GB gracias a la cuantizacion int4. Esta pensada para desarrolladores que quieren integrar un LLM de calidad en portatiles y equipos con Intel Core Ultra sin depender de GPU dedicada. El acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones de la licencia Gemma en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) |
| Parametros totales | 9.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (modelo base) |
| Tipos de cuantizacion | int4 con Group Quantization (GQ) |
| Idiomas soportados | no disponible en la ficha (el modelo base esta entrenado principalmente en ingles) |
| Licencia | Gemma (licencia propietaria de Google) |
| Formato de pesos | OpenVINO IR (.xml / .bin) |
| Tamano del repositorio | 5,3 GB |
| Libreria | openvino |
| Hardware objetivo | NPU Intel Core Ultra 200V y Core Ultra Series 3 |
| Modelo base | google/gemma-2-9b-it |

## Arquitectura y entrenamiento

Esta ficha describe una conversion y cuantizacion del modelo google/gemma-2-9b-it, no un entrenamiento propio. Gemma 2 9B es un transformer decoder-only con atencion por ventanas alternada y atencion global, normalizacion RMSNorm, activaciones GeGLU y una ventana de contexto de 8192 tokens. El modelo base fue entrenado por Google con datos mayoritariamente en ingles y posteriormente ajustado con instrucciones (instruction tuning) para uso conversacional, incorporando tecnicas de RLHF y preferencia humana segun la documentacion publica de Gemma 2.

La innovacion de esta variante es la cuantizacion a int4 mediante Group Quantization (GQ), una tecnica que agrupa pesos y aplica escalas por grupo para preservar precision con un factor de compresion de aproximadamente 4x respecto a los pesos originales en bf16. El resultado se exporta a OpenVINO IR para aprovechar los kernels optimizados de Intel en CPU, GPU integrada y NPU. No se dispone de informacion sobre el proceso exacto de calibracion, el numero de tokens de calibracion ni los parametros concretos de la cuantizacion en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de formato multi-turno.
- Razonamiento y resolucion de problemas de complejidad media, heredados del modelo base Gemma 2 9B Instruct.
- Generacion de codigo y explicaciones tecnicas basicas.
- Aritmetica y matematicas de nivel escolar y preuniversitario.
- Capacidad de seguir instrucciones y mantener el contexto hasta 8192 tokens.
- Compatibilidad con el ecosistema OpenVINO para despliegue en NPU Intel.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o modo thinking en esta variante cuantizada.
- Capacidades multilingues limitadas al comportamiento del modelo base (principalmente ingles); no se detallan idiomas soportados en la ficha.

## Casos de uso

- Asistentes conversacionales en portatiles con Intel Core Ultra: el modelo puede ejecutarse en la NPU integrada sin GPU dedicada, gestionando conversaciones multi-turno de hasta 8192 tokens con consumo energetico reducido.
- Procesamiento de texto en el borde (edge): clasificacion, resumen y extraccion de informacion en equipos de sobremesa o portatiles con Core Ultra 200V, aprovechando la aceleracion NPU para reducir latencia y consumo.
- Generacion de codigo asistida en IDE local: autocompletado y explicacion de fragmentos de codigo en entornos de desarrollo sin conexion a la nube, con la cuantizacion int4 manteniendo un equilibrio entre calidad y huella de memoria.
- Prototipado rapido de aplicaciones LLM: desarrolladores que quieren validar prompts y flujos conversacionales en local antes de desplegar en infraestructura mayor, usando OpenVINO como runtime unificado.
- Educacion y demostraciones tecnicas: ejecucion de un modelo de 9B en hardware de consumo para talleres, cursos o pruebas de concepto sobre inferencia en NPU.
- Automatizacion de tareas de oficina: redaccion de correos, resumenes de documentos y generacion de respuestas plantilla en aplicaciones de escritorio con requisitos de privacidad (procesamiento 100% local).
- Evaluacion de cuantizacion: comparar la calidad de Gemma 2 9B en int4-GQ frente al modelo original en bf16 para decidir el compromiso precision/rendimiento en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha de Hugging Face no incluye metricas de MMLU, HumanEval, GSM8K ni comparativas con el modelo base sin cuantizar. Tampoco se detallan latencias ni throughput medidos en NPU.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 5,3 GB en disco; en inferencia se requiere aproximadamente esa cantidad de memoria mas overhead del runtime OpenVINO (estimacion orientativa de 6-8 GB de RAM/NPU compartida).
- GPU recomendadas: no aplica como requisito principal; el modelo esta optimizado para NPU integrada en Intel Core Ultra 200V y Core Ultra Series 3.
- Compatibilidad con GPU consumer: no es el objetivo de esta variante; el formato OpenVINO IR puede ejecutarse en GPU integrada Intel y CPU, pero no en GPU NVIDIA sin conversion adicional.
- Opciones de despliegue: runtime OpenVINO (Python API, OpenVINO GenAI), con soporte de inferencia en NPU, iGPU y CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| OpenVINO/gemma-2-9b-it-int4-gq-ov | 9B | 8192 | int4 GQ | Gemma | NPU Intel Core Ultra |
| google/gemma-2-9b-it | 9B | 8192 | bf16 | Gemma | GPU/CPU generico |
| google/gemma-2-2b-it | 2B | 8192 | bf16 | Gemma | GPU/CPU generico |
| Meta Llama 3.1 8B Instruct | 8B | 128K | bf16/int8 | Llama 3.1 | GPU/CPU generico |

La variante OpenVINO se diferencia del modelo original por la cuantizacion int4 y el formato IR para NPU Intel, con una huella de 5,3 GB frente a los aproximadamente 18 GB en bf16 del modelo base. Frente a Llama 3.1 8B, Gemma 2 9B ofrece menor contexto (8192 frente a 128K) pero esta optimizado para el ecosistema Intel. No se dispone de datos de rendimiento comparativo en benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion int4 puede degradar la calidad de generacion respecto al modelo en bf16, especialmente en tareas de razonamiento complejo y matematicas; no se han publicado evaluaciones que cuantifiquen esta perdida.
- El acceso al repositorio esta restringido (gated): es necesario aceptar la licencia Gemma en Hugging Face antes de descargar los pesos.
- La licencia Gemma es propietaria y establece restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos completos antes de desplegar en produccion.
- El modelo base esta entrenado principalmente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado en esta ficha.
- Riesgo de alucinacion inherente a los LLM de 9B, especialmente en tareas de conocimiento factual y fechas.
- La ventana de contexto de 8192 tokens limita el procesamiento de documentos largos y conversaciones extensas.
- El modelo esta disenado para NPU Intel Core Ultra; su ejecucion en otros aceleradores requiere conversion adicional y puede no aprovechar las optimizaciones.
- No se dispone de informacion sobre sesgos especificos, filtros de seguridad ni comportamiento en dominios sensibles para esta variante cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/gemma-2-9b-it-int4-gq-ov
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Documentacion de OpenVINO: https://docs.openvino.ai
- Licencia Gemma: https://ai.google.dev/gemma/terms
