# sky2274/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-GGUF es una familia de cuantizaciones GGUF no uniformes del modelo Qwen4-35B-A3B, un MoE disperso de 35B parametros (3B activos por token) desarrollado por Alibaba Qwen. La publica el usuario sky2274 aplicando dos metodos del Deep Algorithms and Systems Lab (DASLab) del Institute of Science and Technology Austria: GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization). El objetivo es comprimir un modelo de 35B a entre 2.75 y 3.50 bits por peso manteniendo la calidad lo mas cerca posible del checkpoint original.

El modelo base combina 40 capas con dos tipos de atencion: 30 capas de atencion lineal Gated DeltaNet y 10 capas de Qwen Sparse Attention, en un patron repetido de tres capas lineales por cada capa dispersa. Cada capa tiene 256 expertos enrutados (8 activos por token) mas un experto compartido, y una ventana de contexto de 1M tokens. Ademas incorpora un embedding n-gram de 20B parametros que se distribuye como fichero separado y que llama.cpp mantiene fuera de la VRAM.

La relevancia practica es que estos GGUF permiten ejecutar un MoE de 35B con contexto de un millon de tokens en GPUs de consumo, con un peso en VRAM de entre 11.88 GB y 15.11 GB para los tensores del modelo, gracias a la asignacion por tensor de tipos de cuantizacion segun su sensibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso con atencion hibrida: 30 capas de Gated DeltaNet (atencion lineal) y 10 de Qwen Sparse Attention, patron 3:1 |
| Parametros totales | 35B (34.5B sobre los que se mide el bit-width; 20.480.458.752 segun safetensors del repo) |
| Parametros activos | 3B por token (8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | IQ2_S (2.75 bpw), Q2_K_XL (3.00 bpw), IQ3_XXS (3.25 bpw), IQ3_S (3.50 bpw); asignacion no uniforme por tensor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas tabla n-gram en fichero separado BF16 o Q8_0 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atencion hibrida. De las 40 capas, 30 usan Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente que reduce el coste de contexto largo, y 10 usan Qwen Sparse Attention. El patron se repite en bloques de tres capas lineales seguidas de una dispersa. Cada capa contiene 256 expertos enrutados con 8 activos por token y un experto compartido, lo que da los 3B parametros activos sobre 35B totales. Los expertos enrutados concentran 32.2B de los 34.5B pesos sobre los que se mide el bit-width, por lo que dominan el presupuesto de tamano.

Sobre el entrenamiento del modelo base no se aporta informacion en la documentacion disponible (numero de tokens, composicion del dataset, RLHF/DPO). La innovacion tecnica de esta publicacion es el proceso de cuantizacion: GSQ realiza cuantizacion escalar post-entrenamiento aprendiendo conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion Gumbel-Softmax, cerrando buena parte de la brecha entre cuantizacion escalar y vectorial a 2-3 bits. RCO asigna uno de K tipos de cuantizacion a cada uno de N tensores bajo un presupuesto de tamano total, reformulando la restriccion como una variedad riemanniana suave en espacio logit que permite optimizar directamente sobre la perdida de tarea con la restriccion exacta. La asignacion se hace por capa (no por experto, que GGUF no puede expresar), separando proyecciones gate y up de la proyeccion down. El embedding de tokens se mantiene en BF16 en todas las builds.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento segun el modelo base (etiquetas think).
- Procesamiento de imagen y texto (pipeline image-text-to-text), por lo que admite entradas multimodales.
- Generacion de codigo y resolucion de problemas matematicos, evaluado en los benchmarks del autor sobre AIME25, GPQA-Diamond y LiveCodeBench v6.
- Contexto largo de hasta 1M tokens, apoyado en las capas de atencion lineal Gated DeltaNet.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Uso en agentes y razonamiento multi-paso: previsible por el modo de pensamiento del modelo base, aunque no se detalla en la model card.
- Decodificacion asistida por tabla n-gram de 20B parametros, que actua como mecanismo de prediccion de siguiente token complementario.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir varios ficheros de codigo y documentacion en una sola pasada para tareas de revision, refactorizacion o explicacion de arquitectura, aprovechando las capas de atencion lineal para mantener coste manejable.
- Asistente de codigo en local: la build IQ3_XXS ocupa 14.03 GB en GPU y cabe en una RTX 4090 de 24 GB, lo que permite integrar el modelo en flujos de autocompletado o generacion de tests sin depender de APIs externas.
- Razonamiento matematico y cientifico asistido: los benchmarks del autor sobre AIME25 y GPQA-Diamond indican que el modelo conserva capacidad de razonamiento tras la cuantizacion, adecuado para tutoria o verificacion de derivaciones.
- Procesamiento de documentos largos con imagen: al ser image-text-to-text, puede extraer informacion de PDFs escaneados, graficos o capturas combinados con texto extenso en una misma ventana de contexto.
- Despliegue en estaciones de trabajo con una sola GPU: la build IQ2_S deja 11.88 GB en VRAM, por lo que puede ejecutarse en GPUs consumer de 16 GB o superiores con llama.cpp, manteniendo la tabla n-gram en SSD.
- Prototipado de agentes con contexto masivo: la ventana de 1M tokens permite mantener historiales largos de interaccion y resultados de herramientas sin truncar, util para agentes que acumulan trazas de ejecucion.
- Evaluacion comparativa de tecnicas de cuantizacion: las cuatro builds con distintos bpw permiten medir el impacto de la precision en tareas concretas antes de fijar una build para produccion.

## Benchmarks y rendimiento

La model card referencia graficas comparativas entre el modelo base y las cuantizaciones GSQ-RCO sobre AIME25, GPQA-Diamond y LiveCodeBench v6, pero no incluye los valores numericos en el texto disponible. No se han publicado resultados de benchmarks cifrados en la informacion disponible.

## Requisitos de hardware

- VRAM para los tensores del modelo con `-ngl 99`: 11.88 GB (IQ2_S), 12.96 GB (Q2_K_XL), 14.03 GB (IQ3_XXS) y 15.11 GB (IQ3_S).
- Embedding de tokens: 1.02 GB adicionales, que llama.cpp mantiene en memoria de sistema, no en VRAM.
- Tabla n-gram: 40.96 GB en BF16 (recomendada) o 21.76 GB en Q8_0; llama.cpp la lee desde el SSD, por lo que no consume VRAM pero requiere espacio en disco y almacenamiento rapido.
- GPU consumer: IQ3_XXS (14.03 GB) e IQ3_S (15.11 GB) caben en RTX 4090 (24 GB), RTX 4080 (16 GB) con margen justo para IQ3_XXS; IQ2_S y Q2_K_XL caben en GPUs de 16 GB. En GPUs de 12 GB no cabe ninguna build completa en VRAM.
- GPU profesional: A100 (40/80 GB), H100 y L40S alojan cualquier build con holgura, dejando espacio para cache KV en contextos largos.
- Despliegue: llama.cpp es el runtime de referencia (soporte Qwen4 y layout de dos ficheros); no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B | 3B | 1M | BF16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B GSQ-RCO (esta ficha) | 35B | 3B | 1M | GGUF 2.75-3.50 bpw | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2.75-3.50 bits introduce perdida de calidad respecto al modelo base; el autor solo afirma que IQ3_XXS iguala a IQ3_S dentro del ruido, sin cifras publicadas.
- La asignacion de precision es por capa y no por experto, una restriccion impuesta por el formato GGUF que puede dejar expertos individuales con precision suboptima.
- El repo tiene 124.1 GB por incluir las cuatro builds y las dos tablas n-gram; conviene descargar solo la build y la tabla necesarias.
- Requiere almacenamiento rapido para la tabla n-gram (40.96 GB en BF16); en discos lentos la decodificacion puede degradarse.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos; no se aportan evaluaciones especificas.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Soporte de tool calling y function calling no confirmado en la documentacion.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sky2274/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion DASLab: https://github.com/IST-DASLab
