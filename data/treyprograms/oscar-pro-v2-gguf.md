# TreyPrograms/Oscar-Pro-v2-GGUF

## Resumen

Oscar Pro v2 es un fine-tune de tipo LoRA sobre el modelo openbmb/MiniCPM5-2B de OpenBMB, publicado por el desarrollador independiente TreyPrograms. Se trata de la variante orientada a razonamiento y codigo de la familia Oscar v2, que tambien incluye Oscar Flash v2 (respuestas rapidas y directas) y Oscar Thinking v2 (razonamiento y codigo). El modelo se ofrece unicamente en formato GGUF, con un catalogo numeroso de cuantizaciones (desde F32 hasta Q1_0) pensado para ejecucion local con llama.cpp.

El punto llamativo del modelo no es tanto su arquitectura (la heredada de MiniCPM5-2B, de unos 2000 millones de parametros) como la metodologia de entrenamiento: un LoRA con rango 16 sobre solo 533 filas de datos, cinco epocas, y un entrenador en PyTorch puro escrito a mano (sin transformers ni PEFT) ejecutado en Google Colab. Ademas, el fine-tune se realizo directamente sobre la version anterior del propio modelo (Oscar Pro v1), convirtiendo su GGUF F32 de vuelta a safetensors.

Es relevante porque ilustra el extremo low-cost del ajuste fino de modelos: pocos datos, hardware de consumo y herramientas minimalistas. Sin embargo, el repositorio no publica benchmarks, no declara idiomas soportados y registra cero descargas y cero likes en el momento de la consulta, lo que aconseja tratarlo como una demo experimental mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-2B); detalles internos no disponibles |
| Parametros totales | 2B |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (el ejemplo de ejecucion usa `-c 2048`) |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones; el autor deriva los safetensors del GGUF F32 de v1) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MiniCPM5-2B de OpenBMB, un modelo de 2B parametros con licencia Apache 2.0. La model card de este repositorio no desglosa detalles de capas, atencion, activacion ni funcion de perdida, por lo que no es posible confirmar innovaciones arquitectonicas especificas en la base. Lo que si se documenta es el metodo de ajuste: un LoRA de rango 16 entrenado sobre 533 filas de datos (200 de razonamiento, 92 de codigo, 87 de identidad, 84 de multimodal, 50 de hechos y 20 de general), durante 5 epocas, con un entrenador PyTorch puro implementado a mano en lugar de transformers/PEFT. El entrenamiento se ejecuto en Colab.

El detalle mas peculiar del proceso es que Oscar Pro v2 no se entrena desde los pesos originales de MiniCPM5-2B, sino que parte del GGUF F32 de Oscar Pro v1, convertido de nuevo a safetensors antes del LoRA. Esto significa una cadena de dos fine-tunes anidados (MiniCPM5-2B -> Oscar Pro v1 -> Oscar Pro v2), con el riesgo acumulado de cuantizacion y de datos de identidad que suele conllevar este tipo de practicas. El formato de chat es ChatML, con bloques de razonamiento usando etiquetas think que vienen prellenados en la plantilla. No constan datos de RLHF ni DPO, ni cifras de tokens de entrenamiento (las 533 filas no especifican longitud media).

## Capacidades

- Generacion de texto conversacional en formato ChatML.
- Razonamiento con modo explicito via bloques de etiquetas think prellenados.
- Generacion de codigo, entrenada con 92 filas especificas de codigo.
- Procesamiento multimodal textual: razona sobre imagenes, tablas, diagramas y capturas descritas en texto (observar, inferir, responder). No ve imagenes directamente; es un modelo de texto.
- Que en el propio fine-tune se le hayan incluido 84 filas para este flujo multimodal textual, lo que le da una capacidad de "razonamiento sobre descripciones visuales" aunque sin vision real.
- Identidad del modelo y del tier: sabe que es Oscar Pro v2, de TreyPrograms, y que pertenece a la familia Oscar v2.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de multi-step reasoning mas alla de los bloques think.
- No se documenta un listado de idiomas soportados (no disponible); el modelo card esta en ingles.

## Casos de uso

- Prototipos de asistente conversacional local: con 2B parametros y cuantizacion Q6_K, el modelo cabe en portatiles modestos y permite montar un chatbot offline con llama-cli o un servidor llama.cpp en un pequeno script, util para pruebas de concepto de bajo coste.
- Generacion de codigo en entornos sin conexion: el modelo fue ajustado especificamente con 92 filas de codigo y bloques de razonamiento, lo que le permite emitir fragmentos de codigo cortos o explicaciones paso a paso en maquinas sin GPU dedicada.
- Razonamiento sobre capturas de pantalla transcritas: si un sistema externo de OCR o una descripcion textual de la imagen se pasa al modelo, Oscar Pro v2 puede inferir el estado de la interfaz, un error de traza o los datos de una tabla, gracias a las 84 filas de multimodal textual.
- Documentacion de identidad propia para demos de marca: al estar entrenado con 87 filas de identidad, puede responder de forma consistente a preguntas sobre quien es y a que tier pertenece, algo util en demostraciones de la familia Oscar.
- Educacion y experimentacion didactica: el autor publica el metodo (LoRA r=16, 533 filas, trainer propio en Colab) y el catalogo completo de cuantizaciones, lo que convierte el repositorio en una referencia practica para quienes quieren replicar un fine-tune low-cost.
- Evaluacion de cuantizacion: el repositorio incluye 14 variantes de cuantizacion desde F32 a Q1_0, lo que permite hacer estudios empiricos de degradacion de calidad y tamano en un modelo de 2B, incluido el caso extremo Q1_0 que el autor declara como "for science".
- Comparativa de cadena de fine-tunes: al derivar v2 de v1, el repositorio permite experimentos academicos sobre acumulacion de deriva o drift en entrenamientos anidados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia aproximada para un modelo de 2B en GGUF, la cuantizacion Q4_K_M ronda los 1,4-1,5 GB de pesos y Q6_K los 1,8-2 GB; a ello hay que sumar la cache KV, que con `-c 2048` y 4 hilos es pequena (decenas o centenares de MB segun cabezas y capas, no publicadas).
- GPU recomendadas: no se documentan. Dado el tamano, cualquier GPU de consumo con 4-8 GB de VRAM deberia ser suficiente en cuantizaciones Q4 y Q6; el propio autor recomienda Q6_K.
- Ejecucion en consumer GPU: si, cabe en tarjetas de gama media como RTX 3060, 4060 o superiores con margen amplio, y probablemente en iGPU con cuantizaciones Q3 o Q2, aunque este ultimo extremo degrada la calidad segun el autor.
- Opciones de despliegue: llama.cpp (recomendado por el autor con llama-cli y flag `--jinja`), y cualquier frontend o servidor compatible con GGUF (llama-server, Ollama, KoboldCpp y similares); vLLM y TGI no estan documentados para este repo, aunque pueden cargar GGUF si el soporte lo permite.
- Latencia y throughput estimados: no disponibles; el autor no reporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oscar Pro v2 (este repo) | 2B | No disponible | No publicado | Apache 2.0 | GGUF, 0 descargas al consultar |
| openbmb/MiniCPM5-2B | 2B | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face (modelo base original) |
| Oscar Pro v1 | 2B | No disponible | No publicado | Apache 2.0 | GGUF en TreyPrograms/Oscar-Pro-v1-GGUF |

No se dispone de datos de rendimiento ni de contexto de los tres modelos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa mas alla de las caractaristicas documentadas.

## Limitaciones y advertencias

- Sesgos desconocidos: no se documenta analisis de sesgo. Con 533 filas de entrenamiento, algunos de ellas de identidad, el riesgo de comportamientos reflejados de los prompts de entrenamiento es alto.
- Riesgo de alucinacion elevado: los datos de entrenamiento son minimos (533 filas, 20 de conocimiento general y 50 de hechos) y no hay evaluaciones publicadas; para preguntas factuales fuera del dominio entrenado es esperable que invente.
- Contexto no especificado: el autor no declara la longitud de contexto soportada y su comando de ejemplo usa 2048 tokens. No es un modelo adecuado para contextos largos sin validacion previa.
- Idiomas no declarados: no hay lista, por lo que no debe asumirse soporte multilingue; el card esta en ingles y el contenido de entrenamiento no se publique.
- Modo "multimodal" solo textual: el modelo no procesa imagenes reales; solo razona sobre descripciones de estas. No debe desplegarse como sustituto de un modelo de vision real.
- Etiquetas think prellenadas: el modelo espera la plantilla ChatML con bloques de razonamiento prellenados; un cliente que no respete el formato puede degradar mucho la salida. Es necesario usar `--jinja` en llama.cpp segun el autor.
- Cualidades de cuantizaciones extremas: Q2_0 y Q1_0 se descibren por el autor como "tiny, quality suffers, for science"; no aptas para produccion.
- Repositorio sin traccion: cero descargas y cero likes; ausencia de benchmark y de validacion externa. No recomendado para produccion sin una evaluacion propia.
- Uso comercial: la licencia Apache 2.0 permite uso comercial en principio, pero el flujo de datos de identidad y los nombres de la familia Oscar son del autor; revisar terminos y evitar presentar el modelo como producto oficial TreyPrograms.
- Herramientas de despliegue no verificadas: no hay garantias de compatibilidad con vLLM, TGI u Ollama en este repositorio; el soporte documentado es llama-cli.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TreyPrograms/Oscar-Pro-v2-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Version anterior de la familia: https://huggingface.co/TreyPrograms/Oscar-Pro-v1-GGUF
- Separador sin datos: no se han publicado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
