# SLT-AI/SLT-0.8B-0.2B-MOE-GGUF

## Resumen

SLT-0.8B-A0.2B-MOE-GGUF es la distribucion en formato GGUF del modelo SLT-0.8B-A0.2B-MOE, desarrollado por SLT-AI. Se trata de un modelo de generacion de texto con arquitectura de mezcla de expertos (MoE) esparsa, basada en la clase `PhimoeForCausalLM` de la libreria transformers. Cuenta con 802.543.616 parametros totales segun los metadatos del Hub, de los cuales se activan aproximadamente 0,2B por token (2 de 8 expertos), lo que reduce el coste computacional en inferencia respecto a un modelo denso del mismo tamano.

El modelo esta orientado a un uso bilingue ruso-ingles, con licencia Apache 2.0, lo que facilita su integracion en productos comerciales. Su proposito principal es ofrecer generacion de texto con baja demanda de recursos: con solo 4 capas y un hidden size de 2048, esta disenado para ejecutarse en hardware modesto y para ser ajustado con facilidad (fine-tuning), segun indica el autor.

El repositorio GGUF, con 9244 descargas en el momento de la consulta, es la variante cuantizada del modelo base SLT-AI/SLT-0.8B-0.2B-MOE-safetensors. El tamano del repositorio GGUF (111,3 GB) sugiere la inclusion de multiples archivos de cuantizacion, aunque la model card no detalla la lista de variantes disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE esparsa (`PhimoeForCausalLM`, tipo phimoe), 4 capas, hidden size 2048, intermediate size 3200, 16 cabezas de atencion y 4 KV heads (GQA) |
| Parametros totales | 802.543.616 (~0,8B); 8 expertos locales |
| Parametros activos | ~0,2B por token (top-k = 2 de 8 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado; la model card no detalla las variantes concretas |
| Idiomas soportados | rusoe ingles (ru, en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio GGUF); el modelo base se distribuye en safetensors en bfloat16 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura PhiMoE: un transformer de mezcla de expertos con 4 capas (`num_hidden_layers`), hidden size de 2048, tamano intermedio de 3200, 16 cabezas de atencion y 4 cabezas KV (atencion con query grouping, GQA). El vocabulario tiene 32064 tokens. Incluye 8 expertos por capa, de los cuales se activan 2 por token (top-k = 2), lo que da lugar a aproximadamente 0,2B parametros activos sobre un total de ~0,8B.

Los pesos del modelo base estan en bfloat16. La model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal. El autor destaca que la arquitectura MoE proporciona inferencia rapida y requisitos bajos para fine-tuning.

## Capacidades

- Generacion de texto autorregresiva en ruso e ingles, con plantilla de chat basada en etiquetas especiales `<|user|>`, `<|end|>` y `<|assistant|>`.
- Arquitectura MoE que reduce el coste de inferencia al activar solo 2 de 8 expertos por token.
- Base ligera para fine-tuning y experimentacion en entornos con recursos limitados.
- Compatible con el ecosistema transformers (clase `PhimoeForCausalLM`) y con el formato GGUF para inferencia local.
- Etiqueta `endpoints_compatible` en el Hub, que indica compatibilidad con los endpoints de inferencia alojados.
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de texto bilingue rusoe: el modelo puede redactar respuestas, resumenes y articulos breves en ruso e ingles, con una ventana de contexto no especificada por el autor.
- Prototipado rapido de asistentes conversacionales: la plantilla de chat integrada permite levantar un chatbot en local con `AutoModelForCausalLM` y un model_id de GGUF en cuestión de minutos.
- Experimentacion academica con MoE: su tamano (~0,8B totales, 0,2B activos) y su licencia Apache 2.0 lo hacen adecuado para estudiar tecnicas de enrutamiento de expertos y fine-tuning de bajo coste.
- Fine-tuning en hardware modesto: segun el autor, la arquitectura esparsa reduce los requisitos de ajuste; sirve para tareas especificas de dominio (clasificacion, extraccion, generacion controlada) con datasets pequenos.
- Inferencia local en entornos sin GPU dedicada: las cuantizaciones GGUF permiten ejecutar el modelo en CPU o GPU de gama media mediante llama.cpp u Ollama, aunque no se publican requisitos concretos.
- Educacion y demostraciones: el repositorio GGUF permite a desarrolladores probar inferencia de un MoE sin descargar el modelo completo en bfloat16.
- Relleno y generacion de texto en aplicaciones embebidas: por su tamano activo de 0,2B, encaja en escenarios con latencia y presupuesto de memoria reducidos, siempre que el contexto no sea muy largo.
- Traduccion asistida ruso-ingles de frases cortas: su soporte bilingue lo hace util como interfaz ligera, aunque sin benchmarks publicados no hay garantias de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas con MMLU, HumanEval, GSM8K ni ninguna otra metrica estandar, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, un modelo de 0,8B en cuantizacion de 4 bits ocuparia del orden de 0,5-1 GB de memoria, pero el autor no publica cifras.
- GPU recomendadas: no indicadas; por tamano, una GPU consumer de gama media seria suficiente para el modelo cuantizado, pero no hay especificacion oficial.
- Compatibilidad con GPU consumer: no confirmada en la model card.
- Opciones de despliegue: formato GGUF, compatible con llama.cpp, Ollama y otros motores GGUF; clase `PhimoeForCausalLM` para transformers; etiqueta `endpoints_compatible` en el Hub.
- Latencia y throughput estimados: no disponibles; el autor afirma una inferencia rapida sin aportar numeros.
- Tamano del repositorio: 111,3 GB (incluye multiples archivos, previsiblemente varias cuantizaciones, sin detalle en la model card).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Idiomas | Licencia | Formato | Datos de benchmarks |
|---|---|---|---|---|---|---|
| SLT-0.8B-A0.2B-MOE (este) | ~0,8B / ~0,2B (2 de 8 expertos) | no disponible | ru, en | Apache 2.0 | GGUF y safetensors | no publicados |
| Modelos densos de ~0,8B (categoria general) | ~0,8B / ~0,8B | no disponible | variable | variable | safetensors, GGUF | no disponible para esta comparacion |
| PhiMoE de referencia | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de fichas tecnicas detalladas de alternativas concretas, por lo que la comparativa numerica queda como no disponible.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que la calidad real del modelo no esta verificada de forma objetiva.
- La model card del repositorio GGUF es un extracto de la del modelo safetensors; no detalla las cuantizaciones incluidas ni el contexto maximo soportado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; cualquier modelo entrenado con datos web en ruso e ingles puede heredar sesgos, pero no hay documentacion al respecto.
- Riesgo de alucinacion: no evaluado; al comportamiento de un modelo de ~0,8B sin datos de evaluacion publicados, debe tratarse con cautela en produccion.
- Limitaciones de idioma: solo ruso e ingles; no hay datos sobre el comportamiento en castellano ni en otros idiomas.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales documentadas.
- Caveats de produccion: no hay informacion sobre plantilla de chat completa, tokens especiales adicionales, ni recomendaciones de sampling mas alla de `temperature=0.7, top_p=0.9` del ejemplo del autorepresentan.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/SLT-AI/SLT-0.8B-0.2B-MOE-GGUF
- Modelo base (safetensors): https://huggingface.co/SLT-AI/SLT-0.8B-0.2B-MOE-safetensors
- Perfil del autor: https://huggingface.co/SLT-AI
- Documentacion de transformers sobre PhiMoE: no disponible en la informacion proporcionada.
