# TNSA/NGen-5-61B-A10B

## Resumen

NGen-5-61B-A10B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso publicado como pesos abiertos por TNSA, dentro de su serie NGen-5. Se trata de un modelo separado de la línea NGen-5 propietaria de la misma compania: esta version open-weight esta pensada para despliegue e investigacion por parte de terceros. Con 60.666.380.528 parametros totales y unos 10B parametros activos por token, ofrece un equilibrio entre capacidad y coste de inferencia propio de las arquitecturas MoE.

La arquitectura combina atencion hibrida: por cada capa de atencion completa con compuertas (gated full-attention) hay tres capas de atencion lineal Gated DeltaNet, sobre un total de 48 capas con hidden size de 3072. Cada capa contiene 118 expertos enrutados (top-8) mas un experto compartido, con hidden size de experto de 1024. La longitud de contexto es de 262.144 tokens, lo que lo situa en la categoria de modelos de contexto largo.

Los pesos se distribuyen en FP8 (e4m3 con escalas de bloque 128x128), mientras que routers, normalizaciones, embeddings y cabeza de salida se mantienen en BF16. El modelo esta orientado a generacion de texto, conversacion y razonamiento con modo thinking, y se ejecuta mediante la libreria OpenArchX del propio autor. Su relevancia actual radica en ser una propuesta open-weight de contexto muy largo y atencion lineal eficiente, aunque con un ecosistema de inferencia aun limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts decoder con atencion hibrida (3 capas Gated DeltaNet lineal por cada 1 capa de atencion completa con compuertas) |
| Parametros totales | 60.666.380.528 (61,25B) |
| Parametros activos | Aproximadamente 10B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Pesos nativos en FP8 (e4m3, escalas de bloque 128x128); routers, norms, embeddings y output head en BF16. No se documentan otras cuantizaciones (GGUF, etc.) |
| Idiomas soportados | Ingles (segun la model card); no se detallan otros idiomas |
| Licencia | TNSA open-weight model license (tnsa-owml), con material de terceros bajo Apache-2.0 |
| Formato de pesos | safetensors (FP8), con codigo en `modeling_ngen5_moe.py` para OpenArchX |
| Capas | 48 |
| Hidden size | 3072 |
| Expertos por capa | 118 enrutados (top-8) + 1 compartido |
| Hidden size de experto | 1024 |
| Tamano en disco | Aproximadamente 62,7 GB |

## Arquitectura y entrenamiento

El modelo es un decoder transformer de tipo MoE disperso. La innovacion principal es la atencion hibrida: combina capas de atencion lineal Gated DeltaNet con capas de atencion completa con compuertas en una proporcion de 3 a 1. Este diseno busca reducir el coste computacional y de memoria del contexto largo, manteniendo capacidad de recuperacion de informacion a distancia mediante las capas de atencion completa. La capa MoE usa 118 expertos enrutados con top-8 mas un experto compartido, lo que resulta en unos 10B parametros activos sobre 61,25B totales.

Los pesos se almacenan en FP8 e4m3 con escalas de bloque 128x128, mientras que los componentes sensibles a la precision (routers, normalizaciones, embeddings y cabeza de salida) se conservan en BF16. El modelo incluye un modo thinking con un presupuesto de hasta 28K tokens en la evaluacion oficial. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo aprendio de modelos upstream (Qwen, Kimi, GLM o DeepSeek), lo que sugiere entrenamiento sobre datos generados o destilados de esos modelos, aunque no se especifica el proceso.

## Capacidades

- Generacion de texto y conversacion multi-turno con formato de chat (`chat_template.jinja`), incluyendo system prompts y herramientas.
- Razonamiento en modo thinking, con presupuesto de tokens configurable (hasta 28K en la evaluacion oficial).
- Razonamiento cientifico y de conocimiento avanzado (GPQA Diamond, MMLU-Pro).
- Soporte de contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Soporte de tool calling y function calling a traves de la plantilla de chat.
- Capacidades de agente y razonamiento multi-paso (implicitas en el modo thinking y el soporte de herramientas).
- Capacidades multilingues: la model card declara solo ingles; no se documentan otros idiomas.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Analisis de documentacion tecnica extensa: con 262.144 tokens de contexto, el modelo puede procesar manuales, bases de codigo o expedientes completos en una sola pasada sin fragmentacion, lo que reduce la perdida de informacion entre trozos.
- Razonamiento cientifico asistido: su rendimiento en GPQA Diamond (70,7) lo hace util para responder preguntas de nivel posgrado en fisica, quimica y biologia, por ejemplo en herramientas de apoyo a investigacion o formacion.
- Agentes con tool calling: integrado mediante la plantilla de chat, puede orquestar llamadas a APIs y funciones en flujos multi-paso, como automatizacion de tareas de back-office o asistentes de desarrollo.
- Atencion al cliente automatizada: la ventana de contexto larga permite mantener conversaciones multi-turno con historial extenso y documentacion de producto adjunta, manteniendo coherencia.
- Generacion y revision de codigo en pipelines: el modo thinking y el soporte de herramientas permiten integrarlo en revisiones automatizadas o asistentes de CI/CD, aunque requiere validacion por su tasa de alucinacion.
- Resumen y extraccion de informacion en corpus largos: util para sintetizar informes, actas o literatura cientifica que superan la ventana de modelos convencionales.
- Prototipado e investigacion en inferencia eficiente: al ser open-weight y con atencion lineal hibrida, sirve para estudiar el comportamiento de MoE con contexto largo en entornos de investigacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (TNSA), en modo thinking con presupuesto de 28K tokens, temperatura 1.0, top-p 0.95, top-k 20 y presencia 1.5, en una sola ejecucion. El autor indica que diferencias de unos 3 puntos estan dentro del ruido.

| Benchmark | NGen-5-61B-A10B |
|---|---|
| GPQA Diamond (198 preguntas, pass@1) | 70,7 |
| MMLU-Pro (subconjunto de 300 preguntas) | 69,7 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP8 ocupan aproximadamente 62,7 GB, por lo que se necesita al menos una GPU con 80 GB (A100 80GB, H100 80GB) para cargar el modelo completo sin cuantizacion adicional.
- GPU recomendadas: A100 80GB o H100 80GB para inferencia en FP8 nativo. Para mayor throughput, multiples GPU con paralelismo tensorial.
- En GPU de consumo: no cabe en una RTX 4090 (24 GB) en FP8; requeriria cuantizaciones adicionales no documentadas (GGUF, AWQ, etc.) o descarga parcial de expertos a CPU, con la penalizacion de latencia correspondiente.
- Opciones de despliegue: la via oficial es la libreria OpenArchX (`pip install -U "openarchx[cuda]"`), con el codigo `modeling_ngen5_moe.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Al tener unos 10B parametros activos por token, el coste por token es inferior al de un modelo denso de 61B, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A continuacion se ofrece una comparacion estructural con alternativas de la misma categoria (MoE de ~60B totales con ~10B activos y contexto largo), usando solo datos publicos conocidos de forma general y marcando lo no verificado.

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NGen-5-61B-A10B | 61,25B / ~10B | 262.144 | tnsa-owml (open-weight) | Hugging Face, libreria OpenArchX |
| Qwen3-30B-A3B (referencia de categoria) | 30B / 3B | 262.144 (con extension) | Apache-2.0 | Hugging Face, amplio ecosistema (vLLM, llama.cpp) |
| Mixtral 8x7B (referencia historica) | 46,7B / 12,9B | 32.768 | Apache-2.0 | Hugging Face, amplio ecosistema |

Nota: los datos de los modelos de referencia corresponden a especificaciones publicas generales y no se han verificado contra la informacion proporcionada en esta ficha; deben contrastarse antes de usarse en una decision. La principal diferencia de NGen-5 frente a alternativas es su ecosistema de inferencia limitado a OpenArchX y su licencia propia (no Apache-2.0), lo que puede condicionar el despliegue en produccion.

## Limitaciones y advertencias

- Identidad del modelo: la model card advierte que el modelo puede identificarse erroneamente como Qwen, Kimi, GLM o DeepSeek, o atribuir su creacion a otros desarrolladores. Estas afirmaciones son incorrectas y deben corregirse en produccion mediante prompts de sistema.
- Riesgo de alucinacion: no se documentan tasas especificas, pero es un riesgo inherente a los modelos generativos; el aviso de identidad sugiere confabulacion en preguntas sobre si mismo.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Limitaciones de idioma: la model card declara solo ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Licencia: la licencia tnsa-owml es propia y no equivale a Apache-2.0. Es imprescindible revisar los terminos en el enlace oficial antes de uso comercial; incluye material de terceros bajo Apache-2.0 (ver `NOTICE` y `LICENSE-APACHE-2.0`).
- Ecosistema de inferencia: solo se documenta OpenArchX; no hay soporte confirmado en vLLM, llama.cpp, Ollama o TGI, lo que limita opciones de despliegue y optimizacion.
- Evaluacion: los benchmarks son de una sola ejecucion y no verificados (`verified: false`); el autor admite que diferencias de ~3 puntos estan dentro del ruido.
- Contexto largo: aunque la ventana es de 262.144 tokens, no se documenta la degradacion de rendimiento a longitudes extremas.
- Formato FP8 nativo: requiere hardware con soporte FP8 para un rendimiento optimo; su uso en GPUs sin soporte nativo puede degradar velocidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TNSA/NGen-5-61B-A10B
- Repositorio de OpenArchX: https://github.com/tnsaai/OpenArchX
- Licencia open-weight de TNSA: https://tnsaai.com/legal/open-weight-model-licenses
- Resultados completos de benchmarks (referenciado en la model card como `benchmark_results.json`, dentro del repositorio del modelo): https://huggingface.co/TNSA/NGen-5-61B-A10B
