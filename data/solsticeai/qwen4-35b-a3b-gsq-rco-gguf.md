# SolsticeAI/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) disperso desarrollado por Alibaba Qwen, con 35.000 millones de parametros totales de los que solo 3.000 millones se activan por token, ademas de una tabla de embeddings n-gram de 20.000 millones de parametros. Este repositorio concreto, publicado por SolsticeAI, es un espejo byte a byte de las cuantizaciones GGUF producidas por el laboratorio ISTA-DASLab (Institute of Science and Technology Austria) mediante sus metodos GSQ y RCO.

El interes de esta publicacion no reside en el modelo base sino en la tecnica de cuantizacion: frente a la cuantizacion uniforme, cada tensor recibe un tipo de cuantizacion distinto asignado por una busqueda basada en gradientes que reparte precision segun la sensibilidad de cada tensor bajo una restriccion de tamano total. El resultado son ficheros GGUF estandar de cuatro tamanos (IQ2_S a 2,75 bits por peso, Q2_K_XL a 3,00, IQ3_XXS a 3,25 e IQ3_S a 3,50) que permiten ejecutar un MoE de 35B en hardware de consumo.

La relevancia es doble: por un lado demuestra que la cuantizacion no uniforme a 2-3 bits puede acercarse a la cuantizacion vectorial manteniendo el formato escalar desplegable en llama.cpp; por otro, hace accesible un modelo con ventana de contexto de 1M tokens y atencion hibrida (lineal y dispersa) en equipos que no podrian alojar los pesos en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atencion hibrida: 30 capas de Gated DeltaNet (atencion lineal) y 10 capas de Qwen Sparse Attention, en patron repetido de 3 lineales + 1 dispersa; 40 capas en total |
| Parametros totales | 35B (34,5B medidos sobre los que se calcula el bit-width, mas 20B de embedding n-gram); el dato de safetensors del repo indica 20.480.458.752 |
| Parametros activos | 3B por token (8 de 256 expertos enrutados por capa, mas 1 experto compartido) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | IQ2_S (2,75 bits/peso), Q2_K_XL (3,00), IQ3_XXS (3,25), IQ3_S (3,50); asignacion por tensor (no uniforme); embedding de tokens en BF16; tabla n-gram en BF16 o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multi-parte); fichero separado para el embedding n-gram |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso de 40 capas que combina dos mecanismos de atencion en un patron fijo de tres capas de Gated DeltaNet (atencion lineal, coste lineal con la longitud) seguidas de una capa de Qwen Sparse Attention. Cada capa contiene 256 expertos enrutados de los que se activan 8 por token, mas un experto compartido siempre activo. Los expertos enrutados concentran 32,2B de los 34,5B de pesos sobre los que se mide el bit-width, de modo que dominan el presupuesto de tamano y son donde la busqueda de cuantizacion invierte la mayor parte de su libertad de asignacion.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, fases de RLHF o DPO): no disponible. La innovacion tecnica documentada corresponde a la cuantizacion. GSQ (Gumbel-Softmax Quantization) es un metodo de cuantizacion escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion de Gumbel-Softmax, cerrando buena parte de la brecha entre cuantizacion escalar y vectorial a 2-3 bits. RCO (Riemannian Constrained Optimization) asigna uno de K tipos de cuantizacion a cada uno de N tensores bajo una restriccion de tamano total, reformulando la restriccion como una variedad riemanniana suave. La asignacion se hace por capa (no por experto, algo que GGUF no puede expresar), por separado para las proyecciones gate y up y para la proyeccion down.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con modo de pensamiento (etiquetas think) heredado del modelo base.
- Razonamiento matematico y cientifico: los benchmarks publicados por DASLab incluyen AIME25 y GPQA-Diamond.
- Generacion de codigo, evaluada en LiveCodeBench v6.
- Capacidades de agente y razonamiento multi-paso, segun el comportamiento del modelo base Qwen4.
- Procesamiento de contexto muy largo: hasta 1M tokens, adecuado para documentos completos, repositorios o historiales extensos.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no confirmado en la documentacion disponible.
- Vision y audio: no disponible.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un arbol de codigo extenso y responder preguntas transversales sobre arquitectura, dependencias o deuda tecnica sin trocear el contenido.
- Despliegue local en estaciones de trabajo: las builds IQ2_S e IQ3_XXS permiten ejecutar un MoE de 35B en una sola GPU de consumo con llama.cpp, algo inviable con los pesos en BF16.
- Razonamiento matematico asistido: el modelo esta evaluado en AIME25 y GPQA-Diamond, por lo que encaja en pipelines de resolucion de problemas cientificos y verificacion de derivaciones.
- Generacion de codigo en produccion: la variante IQ3_S ofrece mayor fidelidad para tareas de LiveCodeBench, integrable en flujos de revision o autocompletado mediante llama.cpp.
- Investigacion en cuantizacion: los ficheros sirven como referencia reproducible para comparar cuantizacion uniforme frente a la asignacion por tensor de GSQ-RCO en un MoE real.
- Procesamiento de documentacion legal o tecnica extensa: la ventana de 1M tokens permite resumir y extraer clausulas de contratos o manuales completos en una sola pasada.
- Servicio de atencion al cliente multi-turno: el contexto largo mantiene historiales extensos y el coste por token se reduce al activar solo 3B de parametros.

## Benchmarks y rendimiento

La model card de DASLab incluye graficas comparativas del modelo base frente a las cuantizaciones GSQ-RCO en AIME25, GPQA-Diamond y LiveCodeBench v6, pero los valores numericos no se recogen en el texto proporcionado. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la build. IQ2_S (2,75 bits/peso) es la mas ligera; IQ3_S (3,50 bits/peso) la mas exigente. El embedding de tokens (BF16) y la tabla n-gram se mantienen en memoria del sistema, no en VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, segun el diseno de las builds de 2-3 bits, aunque el modelo exacto de GPU no se especifica.
- Despliegue: llama.cpp con soporte para Qwen4 (PR ggml-org/llama.cpp#33626), usando `llama-cli` con `-ngl 99` para descargar todas las capas en GPU.
- Descarga: los ficheros se obtienen con `hf download` incluyendo los patrones `*IQ3_XXS*.gguf` y `ngram/*BF16*`, con enlace simbolico entre la segunda parte y el fichero n-gram.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B GSQ-RCO (este repo) | 35B + 20B n-gram | 3B | 1M | Apache 2.0 | GGUF 2,75-3,50 bits |
| Qwen4-35B-A3B (base) | 35B + 20B n-gram | 3B | 1M | Apache 2.0 | safetensors BF16 |
| Cuantizacion uniforme del mismo modelo | 35B + 20B n-gram | 3B | 1M | Apache 2.0 | GGUF con un unico tipo por tensor |

La comparacion con otras familias de modelos (por ejemplo, otros MoE de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio es un espejo: SolsticeAI no realizo las cuantizaciones. Para actualizaciones debe consultarse el repositorio upstream de ISTA-DASLab.
- Requiere una version de llama.cpp con soporte para Qwen4; versiones anteriores no cargaran los ficheros.
- La cuantizacion a 2,75-3,50 bits introduce perdida de calidad respecto al modelo base; la magnitud exacta no se detalla numericamente en la informacion disponible.
- La asignacion de cuantizacion es por capa, no por experto, una limitacion impuesta por el formato GGUF.
- El embedding n-gram se distribuye como fichero separado y debe descargarse y enlazarse correctamente; un enlace mal configurado impide la carga.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Idiomas soportados: no disponible, lo que impide garantizar calidad multilingue en produccion.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribucion a DASLab y citarse sus papers.

## Enlaces

- Repositorio espejo: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Repositorio upstream: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Commit upstream fijado: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/e16ce2d2a5dd6d30fbb0b65b53b98043a484ffce
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Laboratorio DASLab: https://github.com/IST-DASLab
- PR de llama.cpp con soporte Qwen4: https://github.com/ggml-org/llama.cpp/pull/33626
- X de SolsticeAI: https://x.com/TheSolsticeAI
- Discord de SolsticeAI: https://discord.gg/rhE9zdKyE4
- GitHub de SolsticeAI: https://github.com/Solstice-Labs
- Web de SolsticeAI: https://solsticeai.ml
