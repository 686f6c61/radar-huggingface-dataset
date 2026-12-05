# VietNguyenHoang/Llama-GRAPE-Qwen2.5-1.5B-Q8_0-GGUF

## Resumen

Llama-GRAPE-Qwen2.5-1.5B-Q8_0-GGUF es un artefacto de investigacion derivado de Qwen2.5-1.5B y publicado por VietNguyenHoang. Se trata del estudiante "GRAPE" descrito en el articulo *Selecting Reasoning Traces by Familiarity and Quality for Small Language Model Distillation* (Vu, Nguyen, Nguyen-Le, Le; Universidad Ton Duc Thang), fine-tuneado con LoRA sobre 5.685 soluciones matematicas paso a paso seleccionadas por el metodo GRAPE a partir de trazas generadas por tres profesores: DeepSeek-V3, Qwen2.5-VL-72B-Instruct y Llama-3.3-70B-Instruct.

El modelo resuelve problemas de matematicas escolares y de competicion razonando paso a paso y colocando la respuesta final dentro de `\boxed{}`. No es un asistente general: no fue entrenado para chat, seguridad ni tareas fuera del dominio matematico, y en MATH-500 falla aproximadamente la mitad de los intentos. Su interes es doble: por un lado demuestra que la destilacion de trazas de razonamiento de profesores grandes a un estudiante de 1.500 millones de parametros puede ejecutarse en un portatil convencional; por otro, sirve como referencia contra la que se compara el metodo FQ-Select del mismo trabajo.

El nombre empieza por "Llama" porque la Licencia Comunitaria de Llama 3.3 lo exige para modelos distribuidos entrenados con salidas de Llama 3.3; la arquitectura y los pesos, sin embargo, provienen de Qwen2.5-1.5B. El archivo publicado es la cuantizacion Q8_0 en GGUF (1,65 GB), pensada para Ollama y llama.cpp, con un `Modelfile` que fija el prompt y los parametros de muestreo usados en el articulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B) con adaptadores LoRA fusionados en float32 |
| Parametros totales | 1.543.714.304 (1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens o mas (recomendado en la model card); entrenamiento con hasta 3.072 tokens nuevos de respuesta |
| Tipos de cuantizacion | Q8_0 (unico publicado); existe una version F16 no publicada usada en la evaluacion |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.3-and-qwen-terms (terminos combinados de Llama 3.3 Community License y Qwen License; base Apache 2.0) |
| Formato de pesos | GGUF (Q8_0); LoRA fusionada en float32 antes de la conversion con llama.cpp |
| Tamano del archivo | 1,65 GB (repo de 1,6 GB) |
| Modelo base | Qwen/Qwen2.5-1.5B (base, no instruct) |
| Dataset de entrenamiento | VietNguyenHoang/fq-select-math-distillation |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B en su variante base (no instruct), un transformer decoder-only de 1,54 mil millones de parametros con licencia Apache 2.0. Sobre el se aplico un fine-tune con LoRA de rango 16 y alpha 32 en todas las proyecciones de atencion y feed-forward, con tasa de aprendizaje 1e-4 y decaimiento coseno, 3 epocas, batch de 16, entrenamiento en 16 bits y semilla 42. Los adaptadores se fusionaron despues en float32 y el resultado se convirtio a GGUF y se cuantizo a Q8_0 con llama.cpp.

Los datos de entrenamiento son 1.895 preguntas de los conjuntos de entrenamiento de GSM8K y MATH (excluyendo MATH-500), con tres soluciones correctas por pregunta seleccionadas por GRAPE entre las escritas por DeepSeek-V3, Qwen2.5-VL-72B-Instruct y Llama-3.3-70B-Instruct, lo que da un total de 5.685 trazas. GRAPE elige las tres soluciones que el estudiante encuentra mas familiares, y el articulo compara este criterio con FQ-Select. No se menciona RLHF ni DPO; el entrenamiento es puramente de destilacion supervisada sobre trazas de razonamiento.

La innovacion tecnica destacable no esta en la arquitectura, que es la estandar de Qwen2.5, sino en el procedimiento de seleccion de datos: la hipotesis del articulo es que elegir las trazas mas familiares para el estudiante (frente a las de mayor calidad absoluta) mejora la destilacion en modelos pequenos. El modelo se distribuye con un `Modelfile` que fija el formato de prompt Qwen ChatML, un system prompt concreto y parametros de muestreo especificos (temperatura 0,6; top-p 0,95; top-k desactivado; min-p 0; repeat penalty 1; hasta 3.072 tokens nuevos), porque los valores por defecto de Ollama reducen la precision.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso (chain-of-thought) en problemas escolares y de competicion.
- Resolucion de problemas de GSM8K y MATH con formato de respuesta final en `\boxed{}`.
- Destilacion de trazas de razonamiento de profesores grandes a un modelo pequeno, como caso de estudio reproducible.
- Ejecucion en CPU y en hardware de consumo mediante llama.cpp, Ollama y LM Studio.
- Plantilla de chat Qwen ChatML integrada en el archivo GGUF, con system prompt configurable.
- No dispone de tool calling ni function calling documentado.
- No dispone de soporte de agentes ni de razonamiento multi-paso fuera del propio chain-of-thought matematico.
- Capacidades multilingues limitadas al ingles.
- No dispone de vision, audio ni modo thinking explicito con etiquetas think.

## Casos de uso

- Investigacion sobre destilacion de razonamiento: sirve como estudiante de referencia (GRAPE) para comparar tecnicas de seleccion de datos como FQ-Select; el repositorio y el dataset publicados permiten reproducir la seleccion y las evaluaciones.
- Evaluacion de metodos de cuantizacion en modelos pequenos: el par F16 frente a Q8_0 sobre el mismo estudiante permite medir la perdida de precision por cuantizacion (53,4 frente a 54,3 en Acc@4 sobre MATH-500).
- Despliegue en portatil para demostraciones: con 1,65 GB y unos 111 tokens por segundo en un Apple M4 Pro, cabe en cualquier equipo con 4 GB de RAM libre y arranca con `ollama run`.
- Generacion de soluciones matematicas de referencia para construir datasets: puede producir cadenas de razonamiento paso a paso que luego se filtran o se usan como punto de partida en pipelines de anotacion.
- Docencia y divulgacion: ilustra de forma tangible como un modelo de 1,5 B puede resolver una parte sustancial de problemas de MATH-500, util para explicar limites y capacidades de los modelos pequenos.
- Pruebas de integracion con llama.cpp y LM Studio: el archivo incluye la plantilla de chat y el `Modelfile`, lo que simplifica validar el mismo modelo en distintos motores de inferencia.
- Analisis de robustez ante parametros de muestreo: la model card documenta que los valores por defecto de Ollama (top-k 40, repeat penalty 1,1) bajan la precision, lo que permite estudiar la sensibilidad del modelo a la configuracion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre MATH-500, con 4 muestras por pregunta y los parametros de muestreo indicados (temperatura 0,6; top-p 0,95). Acc@4 es la precision media sobre las cuatro muestras.

| Version | Motor | Acc@4 |
|---|---|---|
| Adaptador LoRA, semilla 42 (articulo) | Transformers en RTX 3060 | 55,1 |
| GGUF sin cuantizar (F16, no publicado) | Ollama en Apple M4 Pro | 53,4 |
| Este archivo (Q8_0) | Ollama en Apple M4 Pro | 54,3 |

La diferencia pareada de este archivo respecto a la evaluacion en GPU sobre las 500 preguntas es de -0,8 puntos, con intervalo del 95 % de -2,5 a +0,9, dentro del ruido. En el Apple M4 Pro genera unos 111 tokens por segundo con 1,7 GB de memoria (tabla 6 del articulo). No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: unos 1,7 GB en Q8_0; cabe en cualquier GPU de consumo con 4 GB o mas y en CPU con 4 GB de RAM libre.
- GPU recomendadas: RTX 3060 (usada en la evaluacion original con Transformers), Apple M4 Pro (evaluacion con Ollama); cualquier GPU moderna con 4 GB o mas es suficiente.
- Cabe en GPU de consumo: si, en practicamente todas las tarjetas actuales (RTX 3060, RTX 4060, RTX 4090, etc.) y en Apple Silicon.
- Opciones de despliegue: Ollama (con el `Modelfile` incluido), llama.cpp (`llama-cli`, `llama-server`), LM Studio (sin conversion), y Transformers si se dispone del adaptador LoRA original.
- Latencia y throughput: unos 111 tokens por segundo en Apple M4 Pro con Ollama segun la model card; no se han publicado datos para otras plataformas.
- Configuracion critica: temperatura 0,6, top-p 0,95, top-k 0, min-p 0, repeat penalty 1, system prompt `Please reason step by step, and put your final answer within \boxed{}` y limite de 3.072 tokens nuevos; los valores por defecto de Ollama reducen la precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (Acc@4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-GRAPE-Qwen2.5-1.5B-Q8_0 | 1,54 B | 4.096+ | 54,3 | llama3.3-and-qwen-terms | GGUF en Hugging Face |
| Qwen2.5-1.5B (base, sin fine-tune) | 1,54 B | 32.768 | no disponible en la informacion | Apache 2.0 | safetensors y GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | no disponible en la informacion | Apache 2.0 | safetensors y GGUF en Hugging Face |
| Llama-GRAPE-Qwen2.5-1.5B (F16, no publicado) | 1,54 B | 4.096+ | 53,4 | llama3.3-and-qwen-terms | No publicado |

La comparacion con las variantes oficiales de Qwen2.5-1.5B es la mas directa por tamano y arquitectura, pero no se han publicado resultados de MATH-500 para ellas en la informacion disponible, por lo que no es posible cuantificar la mejora de la destilacion. El modelo F16 del mismo autor sirve como referencia interna de cuantizacion.

## Limitaciones y advertencias

- No es un asistente general: no fue entrenado para chat, seguridad ni tareas fuera de matematicas; su uso fuera de ese dominio producira respuestas poco fiables.
- Precision limitada: en MATH-500 falla aproximadamente la mitad de los intentos (Acc@4 de 54,3), por lo que no es adecuado para produccion sin verificacion humana.
- Riesgo de alucinacion: al ser un modelo pequeno de razonamiento matematico, puede generar pasos plausibles pero incorrectos y respuestas finales erroneas con formato correcto.
- Solo ingles: el modelo fue entrenado y evaluado unicamente en ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Contexto limitado: la model card recomienda 4.096 tokens o mas, pero el entrenamiento uso hasta 3.072 tokens nuevos de respuesta; problemas muy largos pueden truncarse.
- Sensibilidad a la configuracion: los parametros de muestreo por defecto de Ollama bajan la precision; es necesario usar el `Modelfile` o replicar sus valores.
- Licencia compuesta: el uso comercial debe cumplir simultaneamente la Licencia Comunitaria de Llama 3.3, la Qwen License y la Apache 2.0 del modelo base; la licencia Llama 3.3 impone restricciones adicionales (por ejemplo, la obligacion de incluir "Built with Llama" y el cumplimiento de la politica de uso aceptable).
- Artefacto de investigacion: el articulo esta en revision y la cita aun no esta publicada; el modelo se distribuye como material reproducible, no como producto.
- Sin soporte de tool calling ni de agentes: no debe integrarse en pipelines que requieran function calling.
- Dataset de entrenamiento pequeno (1.895 preguntas): la cobertura de tipos de problema matematico es limitada y puede no generalizar a dominios no vistos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VietNguyenHoang/Llama-GRAPE-Qwen2.5-1.5B-Q8_0-GGUF
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/VietNguyenHoang/fq-select-math-distillation
- Repositorio de codigo del proyecto: https://github.com/JasonNguyen31/QD-RSR-Project
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Licencia Comunitaria de Llama 3.3: https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/LICENSE
- Politica de uso aceptable de Llama 3.3: https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/USE_POLICY.md
