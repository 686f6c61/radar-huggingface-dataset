# partum/hw4-mamaylm-4b-ukr-math-sft

## Resumen

El modelo `partum/hw4-mamaylm-4b-ukr-math-sft` es un ajuste fino por LoRA SFT (fusionado en pesos bf16) del modelo `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, orientado a resolver problemas de matematicas escolares de quinto curso en ucraniano cuya respuesta es un unico numero (entero, decimal con punto o fraccion irreducible `a/b`). Lo desarrolla el usuario `partum` en el contexto del curso UCU AI 2026 (tarea HW4) y forma parte de un ensemble de dos modelos junto con `partum/hw4-gemma3-4b-ukr-math-sft5`.

El modelo hereda la arquitectura Gemma 3 de 4B parametros (4.300.079.472 parametros totales segun los pesos safetensors) y anade una capa de comportamiento especifica: para 14 habilidades aritmeticas (incluido redondeo) genera un pequeno programa Python que el llamador ejecuta y normaliza (program-of-thought), mientras que para el resto de habilidades produce razonamiento paso a paso que termina con la marca `Відповідь: <число>`.

Su relevancia es acotada pero clara: demuestra que un ajuste fino ligero sobre un modelo abierto de 4B puede llevar una tarea estrecha de matematicas en ucraniano de un 0,888 de exactitud a 0,994 en validacion, con un coste de entrenamiento reducido (18.298 ejemplos, una epoca). No es un modelo de matematicas general, sino un componente especializado de un pipeline de competicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajuste LoRA fusionado en bf16 |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `MamayLM-Gemma-3-4B-IT-v1.0`, un Gemma 3 de 4B parametros adaptado al ucraniano por INSAIT-Institute. Sobre esa base se aplico una unica etapa de LoRA SFT con rango r=32, alpha 64 y dropout 0,05, calculando la perdida solo sobre las completaciones, durante 1 epoca con learning rate 2e-4. Tras el entrenamiento, el adaptador se fusiono en pesos bf16, por lo que el artefacto publicado es un modelo denso estandar, no un adaptador separado.

El dataset de entrenamiento consta de 18.298 ejemplos: 12.018 soluciones verificadas muestreadas de `gemma-3-4b-it` para problemas sinteticos y problemas reales de entrenamiento, mas 6.280 ejemplos para cuatro habilidades debiles (`N-ROUND`, `F-REDUCE`, `F-MIXED`, `D-MUL10`) con racionalizaciones y programas verificados generados con el modelo Gemma ajustado. Segun el autor, no se usaron LLM cerrados, etiquetas de test ni pseudoetiquetas, y los 508 problemas de validacion nunca se emplearon en entrenamiento. La innovacion tecnica principal es el enrutado por habilidad: program-of-thought para aritmetica (con ejecucion externa del codigo) y razonamiento paso a paso para el resto, con extraccion y normalizacion de la respuesta en `src/hw4/common.py`.

## Capacidades

- Generacion de texto conversacional en ucraniano, heredada del modelo base.
- Razonamiento matematico paso a paso para problemas escolares cortos con respuesta numerica unica.
- Program-of-thought: genera programas Python cortos para 14 habilidades aritmeticas, incluido redondeo (`N-ROUND`), que el llamador ejecuta en un interprete externo.
- Extraccion de respuesta en formato fijo mediante la marca `Відповідь: <число>`, con normalizacion de enteros, decimales y fracciones irreducibles.
- Entrada multimodal imagen-texto segun los tags del repositorio (image-text-to-text), heredada de Gemma 3; no se documenta uso especifico de vision en la model card.
- Compatible con text-generation-inference y endpoints segun los tags del repositorio.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking explicito.

## Casos de uso

- Evaluacion automatica de problemas de matematicas escolares en ucraniano: el modelo recibe el enunciado y devuelve un numero normalizado, lo que permite corregir lotes de ejercicios de quinto curso sin intervencion humana.
- Pipeline de competicion tipo Kaggle: combinado con self-consistency (k=8) y con el segundo modelo del ensemble, alcanza 0,99906 de exactitud publica en la competicion del curso, por lo que sirve como componente de un sistema de respuesta automatica.
- Generacion de soluciones paso a paso para tutoria: para habilidades no aritmeticas produce una cadena de razonamiento que termina en la respuesta, util para mostrar la resolucion al alumno.
- Verificacion de calculos aritmeticos mediante ejecucion de codigo: al generar programas Python que el llamador ejecuta en sandbox, se obtiene una respuesta verificable y auditable, adecuada para entornos donde la trazabilidad importa.
- Banco de pruebas de tecnicas de SFT y LoRA: el repositorio incluye prompts, extraccion y normalizacion en `src/hw4/common.py`, lo que lo convierte en un ejemplo reproducible para estudiar enrutado por habilidad y program-of-thought.
- Filtrado de problemas mal formados: al exigir una respuesta numerica unica y normalizable, el modelo puede usarse para detectar enunciados ambiguos o con formato incorrecto en un corpus de ejercicios.
- Investigacion sobre adaptacion linguistica de bajo coste: con 18.298 ejemplos y una epoca, se obtiene una mejora de 10,6 puntos porcentuales en validacion, lo que sirve de referencia para ajustes de dominio en ucraniano.

## Benchmarks y rendimiento

| Configuracion | val (508) | dev_synth (3750) |
|---|---|---|
| MamayLM base, mejor prompt unico (few-shot) | 0,888 | no disponible |
| Este modelo, greedy, enrutado | 0,994 | 0,990 |
| Este modelo + self-consistency (k=8) | 0,996 | 0,994 |
| Kaggle publico / privado (este modelo + self-consistency) | 0,99906 / 0,99679 | no disponible |
| Kaggle publico / privado (ensemble con el modelo Gemma) | 1,00000 / 0,99959 | no disponible |

El autor advierte que `dev_synth` procede del mismo generador que los datos de entrenamiento, por lo que sus puntuaciones son optimistas. La habilidad de redondeo (`N-ROUND`) obtiene 0,32 en dev_synth cuando se resuelve por razonamiento paso a paso, de ahi la recomendacion de enrutarla siempre por la via de programa.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda entre 10 y 12 GB para secuencias cortas.
- Cuantizacion a 8 bits: alrededor de 4,3 GB de pesos; a 4 bits: alrededor de 2,2 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue por lotes; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bf16 sin problemas.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso RTX 4070 (12 GB) en bf16 con contexto corto.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles; no se documentan recetas para vLLM, llama.cpp u Ollama, y al no haber GGUF ni cuantizaciones publicadas, llama.cpp y Ollama requeririan conversion manual.
- Latencia y throughput: no disponibles en la informacion proporcionada; al usar self-consistency con k=8 se multiplica por ocho el coste de decodificacion por problema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| partum/hw4-mamaylm-4b-ukr-math-sft | 4,3B | no disponible | 0,994 en val (508), greedy enrutado | Gemma Terms of Use | Hugging Face, 2 descargas |
| partum/hw4-gemma3-4b-ukr-math-sft5 | 4B (Gemma 3) | no disponible | forma parte del ensemble con 1,00000 publico / 0,99959 privado | Gemma Terms of Use | Hugging Face |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B (Gemma 3) | no disponible | 0,888 en val con mejor prompt few-shot | Gemma Terms of Use | Hugging Face |

No se dispone de datos de benchmarks generales (MMLU, HumanEval, GSM8K) ni de comparaciones con modelos de matematicas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Familia de problemas muy estrecha: enunciados cortos con respuesta de un solo numero; no es un modelo de matematicas general ni sirve para demostraciones, problemas abiertos o respuestas textuales.
- El codigo generado debe ejecutarse en un sandbox con timeout; ejecutarlo directamente en el entorno de produccion es un riesgo de seguridad.
- La habilidad de redondeo (`N-ROUND`) falla con frecuencia por la via de razonamiento paso a paso (0,32 en dev_synth); debe enrutarse obligatoriamente por la via de programa.
- Las puntuaciones de `dev_synth` son optimistas porque el conjunto procede del mismo generador que los datos de entrenamiento.
- Sesgos conocidos: no documentados en la model card; al derivar de Gemma 3 y de un ajuste sobre datos sinteticos, puede heredar sesgos del modelo base y del generador.
- Riesgo de alucinacion en enunciados fuera de distribucion: el formato de respuesta fijo puede forzar un numero aunque el problema no tenga solucion valida.
- Limitacion idiomatica: solo se declara ucraniano; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea degradado tras el ajuste.
- Restricciones de licencia: se aplican los Gemma Terms of Use, que imponen obligaciones de uso aceptable y condiciones para redistribucion y uso comercial; conviene revisarlas antes de integrar el modelo en un producto.
- Madurez baja: 2 descargas, 0 likes y creado en diciembre de 2026; no hay evidencia de uso en produccion ni mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/partum/hw4-mamaylm-4b-ukr-math-sft
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Primer modelo del ensemble: https://huggingface.co/partum/hw4-gemma3-4b-ukr-math-sft5
- Codigo del proyecto: https://github.com/partum55/ai-hw4
