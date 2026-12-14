# veripazari/CW_Clue_Gen_tr

## Resumen

CW_Clue_Gen_tr es un adaptador de ajuste fino (fine-tuning) mediante PEFT/LoRA concebido para generar pistas de crucigrama (karebulmaca) en turco con fines educativos. Lo desarrolla originalmente Kamyar Zeinalipour en el marco del articulo "A Turkish Crossword Clue Generator" (arXiv:2405.07035, AIED 2024) y la version aqui documentada es un archivo redistribuido por VeriPazari con la documentacion traducida al turco para la comunidad. El repositorio de Hugging Face no contiene pesos completos: es un adaptador que debe aplicarse sobre un modelo base Llama-2-chat.

El modelo resuelve un problema muy concreto: dada una respuesta (palabra o termino educativo) y opcionalmente una categoria o un texto de contexto, producir una pista contextualmente coherente que sirva para un crucigrama de aula. Para ello se entrena sobre dos corpus propios, TAC (mas de 180.000 pares respuesta-pista) y T4TAC (mas de 35.000 ejemplos de texto, respuesta, categoria y pista). El articulo evalua tres LLM (GPT-3.5-Turbo, Llama-2-7b-chat y Llama-2-13b-chat) y concluye que el ajuste fino sobre T4TAC mejora de forma notable la calidad linguistica en turco respecto a los modelos base.

Es relevante ahora porque ejemplifica el patron de adaptadores ligeros especializados en una tarea y un idioma, distribuibles con licencia MIT y desplegables sobre hardware modesto, y porque la documentacion y los datasets estan publicados de forma abierta. El tamano del repositorio (0,0 GB) confirma que se trata solo del adaptador, no de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT/LoRA sobre transformer decoder-only Llama-2-chat (7B o 13B segun el adaptador) |
| Parametros totales | No disponible para el adaptador; el modelo base es Llama-2-7b-chat o Llama-2-13b-chat |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; heredada del modelo base Llama-2 (4.096 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser adaptador PEFT, aplicable la cuantizacion del modelo base (4-bit/8-bit via bitsandbytes) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | No disponible en la informacion proporcionada (adaptador PEFT; el modelo base en safetensors) |

## Arquitectura y entrenamiento

El sistema se compone de un adaptador LoRA entrenado con la libreria PEFT sobre un modelo base Llama-2-chat (variantes de 7B y 13B). No se trata de un modelo entrenado desde cero, sino de un ajuste fino supervisado orientado a una unica tarea generativa: dada una respuesta objetivo y, en la segunda variante, un texto y una categoria, emitir una pista de crucigrama adecuada. Los requisitos declarados (Python 3.7+, PyTorch 1.9+, Transformers, PEFT y Pandas) confirman el uso de PEFT como mecanismo de adaptacion.

El entrenamiento se apoya en dos datasets propios: TAC, con mas de 180.000 pares respuesta-pista elaborados por expertos, y T4TAC, con mas de 35.000 ejemplos de texto, respuesta, categoria y pista generada. El articulo describe dos metodos de generacion de pistas (con respuestas fijas y con categorizacion de pistas basadas en texto) y una evaluacion con hablantes nativos de turco para validar la correccion linguistica y cultural, ademas de puntuaciones automaticas con GPT-4 y GPT-3.5-Turbo. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO; el articulo original es la fuente para esos detalles.

## Capacidades

- Generacion de pistas de crucigrama en turco a partir de una respuesta dada.
- Generacion de pistas condicionadas por texto y categoria (variante T4TAC).
- Generacion de texto en turco dentro del dominio educativo y de juegos de palabras.
- Razonamiento linguistico basico orientado a definiciones y asociaciones semanticas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al turco segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de crucigramas educativos en el aula: el modelo produce pistas para una lista de respuestas de una unidad didactica, permitiendo al docente montar un karebulmaca tematico sin escribir cada definicion a mano.
- Creacion de material de repaso de vocabulario: dado un termino y su categoria (por ejemplo, "biologia" o "historia"), el adaptador genera una pista contextual que refuerza la memoria y amplia el lexico del estudiante.
- Generacion de pistas a partir de un texto de lectura: usando la variante T4TAC, el sistema toma un fragmento y extrae respuestas y pistas coherentes con el contenido, util para comprension lectora.
- Localizacion de juegos de palabras al turco: estudios de caso y editores pueden adaptar mecanicas de crucigrama a turco con pistas culturalmente adecuadas, apoyandose en la validacion con hablantes nativos descrita en el articulo.
- Investigacion en generacion de texto controlada: el adaptador y los datasets TAC/T4TAC sirven como referencia para experimentos de fine-tuning de Llama-2 en lenguas de recursos medios.
- Prototipado rapido de aplicaciones de ocio linguistico: al ser un adaptador ligero sobre Llama-2-chat, se puede desplegar en una GPU de consumo para demos de generacion de pistas en tiempo real.
- Evaluacion comparativa de LLM en turco: util como punto de partida para medir la calidad de pistas generadas por distintos modelos base (GPT-3.5-Turbo frente a Llama-2 ajustado).

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona evaluaciones con GPT-4 y GPT-3.5-Turbo y valoraciones de hablantes nativos, presentadas en las figuras 2 y 3 del repositorio, pero no se incluyen las cifras en el texto proporcionado. Se remite al articulo arXiv:2405.07035 para los resultados detallados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre Llama-2-7b-chat o 13b-chat, la VRAM depende del modelo base y de la cuantizacion elegida (orientativamente, el 7B en 4-bit requiere del orden de 6-8 GB y en fp16 unos 14-16 GB; el 13B en 4-bit ronda los 10-12 GB).
- GPU recomendadas: A100 o H100 para despliegue en fp16 a mayor throughput; RTX 4090, RTX 3090 o similares para inferencia local.
- Cabe en GPU de consumo: si, con el modelo base de 7B cuantizado en 4-bit en tarjetas de 8-12 GB; el de 13B requiere al menos 12-16 GB.
- Opciones de despliegue: Transformers + PEFT (segun los requisitos del repositorio), llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, y vLLM/TGI con soporte de adaptadores LoRA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CW_Clue_Gen_tr (adaptador) | Base 7B/13B | No disponible (heredado de Llama-2, 4.096) | Generacion de pistas de crucigrama en turco | MIT | Hugging Face (adaptador) |
| GPT-3.5-Turbo | No publico | No disponible | Generacion general, evaluado en el articulo | Propietaria | API |
| Llama-2-7b-chat-hf | 7B | 4.096 | Chat general, base del adaptador | Llama 2 Community License | Hugging Face |
| Llama-2-13b-chat-hf | 13B | 4.096 | Chat general, base del adaptador | Llama 2 Community License | Hugging Face |

No se dispone de otros adaptadores publicos comparables especificamente para generacion de pistas de crucigrama en turco en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado para generar pistas de crucigrama en turco; su rendimiento fuera de ese dominio no esta documentado y probablemente sea deficiente.
- Dependencia del modelo base: requiere descargar y cargar Llama-2-7b-chat o 13b-chat, sujeto a la licencia de Llama 2, que es distinta de la licencia MIT del adaptador.
- Riesgo de alucinacion: como todo LLM generativo, puede producir pistas incorrectas, ambiguas o culturalmente inadecuadas; el articulo recurre a validacion con hablantes nativos, lo que sugiere que la supervision humana sigue siendo necesaria.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; los sesgos del modelo base Llama-2 pueden propagarse.
- Limitaciones de idioma: solo turco; no se garantiza calidad en otras lenguas.
- Restricciones de licencia: el adaptador es MIT, pero los datasets TAC y T4TAC se distribuyen bajo la "A Turkish Crossword Clue Generator Research License", que debe revisarse antes de su uso comercial.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes y no declara pipeline; conviene validar la calidad y la integracion antes de usarlo en un sistema real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/CW_Clue_Gen_tr
- Repositorio original en GitHub: https://github.com/KamyarZeinalipour/CW_Clue_Gen_tr
- Articulo: https://arxiv.org/abs/2405.07035
- Coleccion de Hugging Face: https://huggingface.co/collections/Kamyar-zeinalipour/turkish-educational-crosswords-aied-2024-6af4852ff9a91556f58237ca
- Dataset TAC: https://huggingface.co/datasets/Kamyar-zeinalipour/TAC
- Dataset T4TAC: https://huggingface.co/datasets/Kamyar-zeinalipour/T4TAC
- Adaptador Llama-2-7b-chat: https://huggingface.co/Kamyar-zeinalipour/llama7B_turkish_crossword_clue_gen
- Adaptador Llama-2-13b-chat: https://huggingface.co/Kamyar-zeinalipour/llama13B_turkish_crossword_clue_gen
- Plataforma de redistribucion: https://veripazari.com.tr
