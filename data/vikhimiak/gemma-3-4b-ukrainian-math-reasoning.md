# vikhimiak/gemma-3-4b-ukrainian-math-reasoning

## Resumen

Gemma 3 4B — Ukrainian Math Reasoning es un adaptador LoRA (QLoRA) entrenado sobre el modelo base google/gemma-3-4b-it para resolver problemas de razonamiento matemático en ucraniano de nivel de quinto de primaria. Lo desarrolla el usuario vikhimiak en el contexto de la asignatura UCU AI HW4 (experimento E09_gemma_qlora_mixed) y se publica como adaptador PEFT separado del checkpoint base, con un repositorio de 0,2 GB que contiene únicamente los pesos del adaptador en safetensors.

El modelo aborda un nicho muy concreto: la generación de cadenas de razonamiento (chain-of-thought) concisas y respuestas verificables en ucraniano para problemas aritméticos textuales. Para ello combina ajuste fino supervisado con QLoRA y destilación de conocimiento a partir de trazas de razonamiento generadas y verificadas por Qwen, sobre un conjunto de entrenamiento pequeño (1.220 problemas) con una partición fija de validación de 306 problemas.

Su relevancia es limitada y experimental: no es un modelo generalista ni un checkpoint completo, sino un adaptador de bajo rango que debe cargarse junto con Gemma 3 4B IT. Los resultados declarados por el autor (92,81 % de exact-match en validación, 95,10 % con recuperación de ejemplos de entrenamiento) son indicativos de un ajuste muy ceñido a la distribución de entrenamiento, no de una capacidad matemática general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only Gemma 3 4B IT |
| Parametros totales | No disponible para el adaptador; el modelo base Gemma 3 4B IT tiene aproximadamente 4.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Entrenamiento en NF4 con computo FP32; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma Terms of Use (con restricciones de la seccion 3.2 y PROHIBITED_USE_POLICY.txt) |
| Formato de pesos | Safetensors (adaptador PEFT); requiere el checkpoint base google/gemma-3-4b-it |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre google/gemma-3-4b-it (revision del checkpoint base 093f9f388b31de276ce2de164bdc2081324b9767), cuantizando el modelo base en NF4 con computo en FP32. Los hiperparametros declarados son rango 32, alpha 64, 3 epocas y 231 actualizaciones del optimizador. El conjunto de entrenamiento consta de 1.220 problemas de matematicas de quinto de primaria en ucraniano: 1.173 ejemplos con trazas de razonamiento verificadas generadas por Qwen (destilacion de conocimiento) y 47 ejemplos solo con respuesta. La particion train/validacion es fija con semilla 42 y 306 problemas reservados para validacion.

La innovacion tecnica principal es la combinacion de destilacion de trazas de razonamiento con QLoRA para ensenar formato de chain-of-thought conciso en un idioma de bajos recursos como el ucraniano. El autor reporta ademas un modo de recuperacion (retrieval) limitado a ejemplos de entrenamiento que eleva el exact-match de 284/306 (92,81 %) a 291/306 (95,10 %), lo que sugiere que parte del rendimiento procede de memorizacion de patrones del conjunto de entrenamiento. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de pensamiento extendido mas alla de la CoT concisa.

## Capacidades

- Razonamiento matematico textual en ucraniano para problemas de nivel de quinto de primaria.
- Generacion de cadenas de razonamiento (CoT) concisas antes de la respuesta final.
- Respuesta en formato corto y verificable, adecuada para evaluacion por exact-match.
- Recuperacion de ejemplos de entrenamiento como apoyo opcional a la inferencia (train-only retrieval).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera de la CoT aritmetica.
- Capacidad multilingue limitada al ucraniano; el resto de idiomas del modelo base no se ha evaluado en este adaptador.
- No se documentan capacidades de vision, audio ni modo thinking extendido.

## Casos de uso

- Evaluacion academica de tecnicas QLoRA: el adaptador sirve como referencia reproducible (semilla 42, particion fija, 231 updates) para comparar estrategias de ajuste fino en tareas de razonamiento matematico de dominio estrecho.
- Tutoria de matematicas de primaria en ucraniano: el modelo genera una CoT breve y una respuesta final para problemas aritmeticos textuales, adecuado para entornos educativos controlados con revision humana.
- Generacion de datos sinteticos de razonamiento: las trazas producidas pueden filtrarse y usarse para ampliar corpus de entrenamiento en ucraniano, dado el formato CoT consistente que aprende.
- Investigacion sobre destilacion de conocimiento: permite estudiar como se transfieren trazas de un modelo mayor (Qwen) a un modelo de 4B mediante LoRA, con metricas exact-match documentadas.
- Prototipado de asistentes educativos de bajo coste: al ser un adaptador de 0,2 GB sobre un base de 4B, puede desplegarse en hardware modesto para demos de resolucion de problemas en ucraniano.
- Banco de pruebas de robustez y alucinacion: util para medir la brecha entre exact-match en validacion y generalizacion fuera de distribucion en problemas matematicos nuevos.
- Clasificacion y correccion de formato de respuesta: el adaptador puede emplearse para normalizar la salida de otros modelos hacia un formato de respuesta corto en ucraniano.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Exact-match en validacion (284/306) | 92,81 % |
| Exact-match en validacion con train-only retrieval (291/306) | 95,10 % |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible. Las cifras anteriores corresponden a la particion de validacion propia del autor y no son comparables con evaluaciones publicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre Gemma 3 4B IT, la huella depende de la cuantizacion del modelo base (orientativamente entre 3 y 9 GB para el base en 4-8 bits, mas el adaptador de 0,2 GB).
- GPU recomendadas: no documentadas por el autor; por tamano del base, cabria en RTX 3090, RTX 4090, A100 o H100, y potencialmente en GPUs consumer de 8-12 GB con cuantizacion.
- Cabe en GPU consumer: probable con cuantizacion del base, aunque no verificado en la informacion proporcionada.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base), vLLM o TGI con soporte de adaptadores, llama.cpp/Ollama si se fusiona y convierte el adaptador (no documentado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vikhimiak/gemma-3-4b-ukrainian-math-reasoning | Adaptador sobre 4B | No disponible | 92,81 % exact-match en validacion propia | Gemma Terms of Use | Hugging Face (0 descargas) |
| google/gemma-3-4b-it (base) | ~4B | No disponible en esta ficha | No evaluado en esta tarea | Gemma Terms of Use | Hugging Face |
| Adaptadores QLoRA de matematicas en otros idiomas | Variable | Variable | No disponible | Variable | Variable |

No se dispone de comparaciones directas con alternativas equivalentes en ucraniano para esta tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Errores aritmeticos y de formato de respuesta reconocidos por el autor.
- Conjunto de entrenamiento muy pequeno (1.220 problemas), lo que limita la generalizacion fuera de la distribucion de quinto de primaria.
- Riesgo elevado de sobreajuste: la mejora con retrieval de ejemplos de entrenamiento (95,10 % frente a 92,81 %) sugiere memorizacion parcial.
- Riesgo de alucinacion en problemas con estructura, vocabulario o nivel distintos a los del entrenamiento.
- Cobertura linguistica limitada al ucraniano; no se ha evaluado el comportamiento en otros idiomas.
- No es un modelo completo: requiere cargar google/gemma-3-4b-it y la libreria PEFT.
- Uso comercial sujeto a los Gemma Terms of Use y a las restricciones de la seccion 3.2 y PROHIBITED_USE_POLICY.txt.
- Sin descargas ni validacion externa (0 descargas, 0 likes en el momento de la consulta); madurez y soporte comunitario practicamente nulos.
- No apto para produccion sin evaluacion independiente y sin verificacion humana de las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/vikhimiak/gemma-3-4b-ukrainian-math-reasoning
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Codigo del proyecto: https://github.com/khimiakk/ucu-ai-hw4
- Licencia Gemma: incluida en el repositorio (LICENSE, Notice, PROHIBITED_USE_POLICY.txt)
