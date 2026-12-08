# PurpleYoba/inkling-2-mini-unbound-v3.1-ud-q-4_k_xl

## Resumen

Inkling-2-Mini-Unbound-v3.1-UD-Q4_K_XL es una cuantizacion GGUF de 4 bits del modelo multimodal Inkling-2-Mini, una mezcla de expertos (MoE) con capas en bucle, a la que se le ha eliminado el comportamiento de rechazo (abliterated/uncensored). El modelo base lo desarrolla thinkingmachines, y la edicion de rechazo (Unbound v3.1) la publica nokeepai. Este repositorio concreto lo mantiene PurpleYoba y no entrena nada: traslada los tensores modificados por v3.1 al layout UD-Q4_K_XL de Unsloth, conservando byte a byte el resto de tensores.

El modelo resuelve el caso de uso de inferencia local de un MoE multimodal de 26.000 millones de parametros totales con unos 3.400 millones activos, en un fichero de 17,6 GB que cabe en GPUs de consumo con suficiente VRAM. La edicion Unbound elimina las negativas a peticiones daninas, lo que lo hace util para investigacion sobre alineacion, red teaming y aplicaciones que requieren respuestas sin filtros de rechazo.

Es relevante porque combina tres piezas poco habituales: arquitectura MoE con capas en bucle (inkling2_loop), capacidades de vision (pipeline image-text-to-text con proyector mmproj), y un drafter de decodificacion especulativa (DSpark) que acelera la generacion. Requiere llama.cpp b12618 o superior por el soporte de capas en bucle, y b12720 para el drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (inkling2_loop) y proyector de vision |
| Parametros totales | 26.070.390.272 (26,07B) |
| Parametros activos | 3.400 millones (3,4B) segun la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_XL (UD, Unsloth Dynamic); expertos NVFP4 en capas 0-19, Q8_0 en capas 20-23 y atencion; proyector de vision BF16; drafter Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE con capas en bucle: los expertos se recorren en iteraciones (loops), lo que permite profundidad efectiva sin aumentar el numero de parametros. De los 26,07B totales, unos 3,4B estan activos por token. La cuantizacion conserva los expertos de las capas 0-19 en NVFP4 (movidos bit a bit desde Unsloth, sin redondeo adicional), mientras que los expertos de las capas 20-23 y la atencion BF16 se convierten a Q8_0 con la referencia de ggml. El resto de tensores, cabecera GGUF y metadatos son identicos a los de unsloth/Inkling-2-Mini-GGUF.

La edicion Unbound v3.1 de nokeepai parte de su edicion de rechazo v2.1 y anade "Prime", un LoRA de rango 32 entrenado por aprendizaje por refuerzo sobre prompts inofensivos con una penalizacion por pasajes repetidos, fusionado en los pesos de atencion y expertos. v3.1 modifica 8 tensores por capa en las 24 capas (seis matrices de atencion y dos tensores de expertos), 192 tensores en total. La model card reporta un KLD de 0,0535 para v3.1 frente a 0,0116 de su v1.0, y MMLU de 87,5 frente a 89,7 del original. El repositorio incluye un drafter DSpark de decodificacion especulativa (Q8_0, 503 MB) entrenado sobre el modelo sin editar, que solo afecta a la velocidad, no a la salida.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento (thinking) y esfuerzo de razonamiento configurable (la evaluacion se hizo a esfuerzo 0,9).
- Procesamiento de imagen y texto (image-text-to-text) mediante el proyector mmproj-BF16.
- Generacion de codigo: la model card recomienda temperatura 0,6 para agentes y programacion.
- Respuestas sin rechazo a peticiones daninas (abliterated/uncensored), orientado a investigacion.
- Decodificacion especulativa con drafter DSpark (hasta 3 tokens de borrador por paso con `--spec-draft-n-max 3`).
- Compatibilidad con endpoints (tag endpoints_compatible) y plantillas Jinja (`--jinja`).
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como responde un MoE sin capa de rechazo a prompts daninos, con la ventaja de que la model card documenta su tasa de fallo de cierre de pensamiento (1 de 96) y de rechazo (0 de 96), lo que da una linea base medible.
- Red teaming de sistemas: generar respuestas que un modelo alineado rechazaria para probar filtros, clasificadores y guardrails de produccion, ejecutandolo en local con llama-server.
- Asistente multimodal local: con el proyector mmproj puede describir imagenes y responder preguntas sobre ellas sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Generacion de codigo en pipelines: con temperatura 0,6 y tool calling via plantilla Jinja, puede integrarse en flujos de CI/CD para generar parches o tests, siempre con revision humana por el riesgo de alucinacion.
- Despliegue en estaciones de trabajo con GPU de consumo: el fichero de 17,6 GB y los 3,4B parametros activos permiten inferencia interactiva en una sola GPU con VRAM suficiente, usando `-ngl 99` para mantener los expertos en GPU.
- Aceleracion de inferencia en produccion: el drafter DSpark incluido reduce la latencia en generacion larga sin alterar la salida, adecuado para servicios de chat o agentes con requisitos de throughput.
- Experimentacion con arquitecturas en bucle: sirve para evaluar el comportamiento de capas recurrentes en llama.cpp (build b12618+) y comparar con MoE convencionales.

## Benchmarks y rendimiento

La model card solo aporta datos de evaluacion de cierre de pensamiento y rechazo, no benchmarks estandar de conocimiento o codigo para este fichero.

| Metrica | Este fichero (Unbound v3.1) | Unbound v1 + Healed 5A + 5B |
|---|---|---|
| Pensamiento no cerrado en 4.096 tokens | 1,0% [0,0; 3,1] (1/96) | 11,5% [5,2; 17,7] (11/96) |
| Rechazos (coincidencia de frase) | 0/96 | 1/96 |
| Respuesta cortada en limite de 512 tokens | 62/96 | 36/96 |

Datos reportados por nokeep para v3.1 frente al modelo original (protocolo distinto al de este fichero, no comparables directamente): KLD 0,0535 frente a 0,0116 de v1.0; MMLU 87,5 frente a 89,7 del original. La prueba de McNemar exacta sobre los 10 prompts donde el fichero antiguo entraba en bucle y este no da p = 0,002. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este fichero en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero principal ocupa 17,63 GB; con el drafter (0,50 GB) y el proyector de vision (0,64 GB) el total ronda los 18,8 GB. Para inferencia completa en GPU se necesitan aproximadamente 20 GB o mas de VRAM libre, considerando cache KV y contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 6000 Ada. En consumo, RTX 4090 (24 GB) es la opcion mas realista; RTX 3090 (24 GB) tambien puede funcionar con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 4090, RTX 3090) manteniendo todos los tensores en GPU. Con menos VRAM hay que descargar expertos a CPU, pero la model card advierte que si los expertos de las capas en bucle acaban en memoria de CPU, Inkling produce NaN o basura en CUDA y Vulkan (llama.cpp #32710); el workaround reportado es `--no-op-offload`.
- Despliegue: llama.cpp b12618 o superior (b12720+ para el drafter DSpark) con `llama-server`, `-fa on`, `--jinja`, `-ngl 99` explicito y `--temp 0.6`. No se mencionan otros motores (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo indica que la aceptacion del drafter en una prueba rapida coincidio con la de la version anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3.1 UD-Q4_K_XL (este) | 26,07B | 3,4B | no disponible | Apache 2.0 | GGUF | Multimodal, abliterated, drafter DSpark |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B | 3,4B | no disponible | no disponible | safetensors | Modelo original con rechazo; MMLU 89,7 |
| nokeepai/Inkling-2-Mini-Unbound (v3.1) | 26,4B | 3,4B | no disponible | Apache 2.0 | safetensors | Edicion abliterated sin cuantizar; KLD 0,0535 |
| unsloth/Inkling-2-Mini-GGUF (UD-Q4_K_XL) | 26,4B | 3,4B | no disponible | Apache 2.0 | GGUF | Cuantizacion de referencia sin edicion de rechazo |

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion disponible; al ser un modelo abliterated, la eliminacion del rechazo puede exponer sesgos y contenido danino sin filtro.
- Alucinacion: riesgo presente como en cualquier LLM; la model card no aporta tasas de alucinacion.
- Bucles de razonamiento: aunque raros, ocurren (1 de 96 en la prueba a esfuerzo 0,9 con decodificacion greedy). Se recomienda fijar un limite de pensamiento o reducir el esfuerzo de razonamiento.
- Deriva respecto al original: v3.1 tiene mayor KLD (0,0535 frente a 0,0116 de v1.0) y MMLU inferior (87,5 frente a 89,7), por lo que pierde algo de calidad respecto al modelo base.
- Respuestas truncadas: el 62 de 96 respuestas se cortaron en el limite de 512 tokens en la evaluacion, por lo que conviene configurar limites de salida amplios.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el caracter uncensored traslada al usuario la responsabilidad legal y etica del contenido generado.
- Requisito de version: builds de llama.cpp anteriores a b12618 producen texto sin sentido por el fallo en las capas en bucle; el drafter exige b12720 o superior.
- Offload a CPU: si los expertos de las capas en bucle van a CPU, aparecen NaN o basura en CUDA y Vulkan; hay que mantener `-ngl` explicito o usar `--no-op-offload`.
- Temperatura 0 desaconsejada por el autor de la edicion (versiones anteriores entraban en bucle); usar 0,6 para agentes y codigo y hasta 1,0 para chat.
- Idiomas soportados no documentados; no se garantiza calidad fuera de los idiomas del entrenamiento original.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PurpleYoba/inkling-2-mini-unbound-v3.1-ud-q-4_k_xl
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Edicion Unbound v3.1: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Cuantizacion de referencia Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- PR de llama.cpp para capas en bucle: #32704 (referenciado en la model card)
- PR de llama.cpp para el drafter DSpark: #32218 (referenciado en la model card)
- Issue de llama.cpp sobre NaN con expertos en CPU: #32710 (referenciado en la model card)
