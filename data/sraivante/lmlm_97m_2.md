# sraivante/LMLM_97M_2

## Resumen

LMLM_97M_2 es un modelo de lenguaje denso de tipo GPT con 97,5 millones de parametros, entrenado desde cero por el autor independiente sraivante. No es un fine-tune de un modelo existente ni una adaptacion de pesos preentrenados: el autor publica el codigo de entrenamiento e inferencia en PyTorch puro, sin dependencia de la libreria `transformers`. El modelo se distribuye bajo licencia Apache 2.0 y esta orientado exclusivamente al ingles.

El objetivo declarado es la investigacion y el aprendizaje: el propio autor lo describe como un modelo de investigacion que "inventa cosas" y cuyo contenido debe verificarse. Aun asi, la model card presenta un experimento controlado interesante, con metricas de perdida de validacion por dominio (nueve dominios: web educativo, cuentos, dialogo, Wikipedia simple, QA general, matematicas, chat y respuesta sobre contexto) y una comparacion de HellaSwag contra modelos de tamano similar.

Su relevancia actual es la de un caso de estudio reproducible de entrenamiento desde cero a escala pequena: 97,5 M de parametros, contexto y arquitectura tipo GPT con RoPE y RMSNorm, y un total de aproximadamente 14,2 mil millones de posiciones de entrenamiento en la segunda fase (mas 10 mil millones en la fase 1). Sirve como referencia para quien quiera entender el coste real de llevar un modelo de ~100 M a un rendimiento cercano a GPT-2 small con una fraccion del presupuesto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo GPT (decoder-only), con RoPE y RMSNorm |
| Parametros totales | 97.536.768 (97,5 M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB); requiere codigo propio, no compatible con `AutoModelForCausalLM` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de tipo GPT con 97,5 M de parametros, que incorpora embeddings posicionales rotatorios (RoPE) y normalizacion RMSNorm. El autor no detalla en la informacion disponible el numero de capas, la dimension oculta, el numero de cabezas de atencion ni la ventana de contexto, por lo que estos datos deben considerarse no disponibles. El modelo se implementa en PyTorch puro con codigo propio y no utiliza la libreria `transformers`, lo que implica que la carga debe hacerse con el codigo incluido en el repositorio.

El entrenamiento se realizo en dos fases. La fase 1 uso 10 mil millones de posiciones sobre cuatro dominios (sin matematicas), con un reparto en el que `general` y `story` representaban el 79 % y el 9 % de las filas. La fase 2, que produce este checkpoint, anadio 14,2 mil millones de posiciones sobre nueve dominios, con un 57 % de texto web nuevo (FineWeb-Edu) y una reduccion de `general` al 11 % y de `story` al 2,5 %. Los datasets citados son FineWeb-Edu, TinyStories, SODA, Wikipedia simple, smoltalk y un dataset propio (sraivante/LMLM_97M_2-data). Se entreno durante 14 epocas, con mejora monotona de la perdida de validacion en cada una (de 2,014 en la epoca 1 a 1,766 en la 14). No se documenta en la informacion disponible el uso de RLHF, DPO ni ninguna tecnica de alineacion posterior; el modo chat se consigue mediante etiquetas `<|user|>` y `<|assistant|>` en el mismo modelo base, sin un fine-tune de chat separado.

## Capacidades

- Generacion de texto en ingles y continuacion de texto plano.
- Modo chat integrado mediante las etiquetas `<|user|>` y `<|assistant|>`, sin modelo separado de chat.
- Razonamiento aritmetico basico con pasos intermedios: el ejemplo de la model card resuelve correctamente un problema de multiplicacion y resta (5 x 12 - 17 = 43).
- Generacion de codigo sencillo: produce funciones correctas en Python (por ejemplo, comprobacion de primalidad), aunque las explicaciones que las acompanan pueden contener errores.
- Respuesta sobre contexto proporcionado (capacidad tipo RAG), con perdida de validacion de 2,358 en ese dominio.
- Dialogo conversacional entrenado con SODA y smoltalk.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles; no hay evidencia de otros idiomas.

## Casos de uso

- Investigacion educativa sobre entrenamiento desde cero: el repositorio incluye el codigo de entrenamiento, el dataset exacto y el log de entrenamiento (`train_log.csv`), lo que permite reproducir el experimento y estudiar el efecto de mezclar dominios en un modelo de ~100 M.
- Prototipado de continuacion de texto en ingles: util para generar borradores o completar parrafos en aplicaciones de bajo coste donde no se requiere calidad de produccion.
- Experimentos de respuesta sobre contexto (RAG a pequena escala): el dominio `rag` esta explicitamente entrenado y evaluado, por lo que sirve para probar pipelines de recuperacion y generacion con un modelo ligero.
- Generacion de cuentos y texto creativo simple: el dominio `tiny` (TinyStories) alcanza una perdida de 1,126 y 68,6 % de precision, el mejor resultado por dominio del modelo.
- Generacion de dialogos sinteticos y datos de chat para aumento de datasets: el dominio `chat` (smoltalk) obtiene perdida 1,440.
- Ensenanza de arquitecturas transformer: al estar implementado en PyTorch puro sin `transformers`, el codigo sirve como material didactico para estudiar RoPE, RMSNorm y el bucle de entrenamiento.
- Evaluacion comparativa de tecnicas de mezcla de datos: la model card documenta el impacto medible de cambiar la composicion del dataset entre fases (mejora en `chat` y `rag`, empeoramiento en `general` y `story`).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). HellaSwag con 10.042 items de validacion y scorer propio de normalizacion por longitud (acc_norm):

| Modelo | Parametros | Texto de entrenamiento | HellaSwag |
|---|---|---|---|
| Adivinacion aleatoria | - | - | 25,00 % |
| MoE 100M (4 expertos, 2 activos), experimento previo | 99,7 M | 6 B posiciones, 5 dominios | 27,17 % |
| Denso, fase 1 (pesos iniciales de este modelo) | 97,5 M | 10 B posiciones, 4 dominios, sin matematicas | 28,91 % |
| LMLM_97M_1 base | 97,6 M | 8,23 B tokens | 31,42 % |
| LMLM_97M_2 (este modelo) | 97,5 M | fase 1 + 14,2 B posiciones, 9 dominios | 32,14 % |

Cifras publicadas para otros modelos pequenos (no re-evaluadas con el mismo scorer; tomadas de la model card de LMLM_97M_1):

| Modelo | Parametros | Texto de entrenamiento | HellaSwag (acc_norm) |
|---|---|---|---|
| GPT-2 small | 124 M | ~10 B tokens | ~29-30 % |
| Pythia-160M | 160 M | 300 B tokens | ~30 % |
| MobileLLM-125M | 125 M | 1 T tokens | ~39 % |
| SmolLM2-135M | 135 M | ~2 T tokens | ~42-43 % |

Perdida de validacion por dominio (checkpoint final, epoca 14 de 14):

| Dominio | Perdida | Precision | Perdida en fase 1 |
|---|---|---|---|
| general | 1,686 | 66,8 % | 1,598 |
| math | 1,684 | 62,4 % | 2,418 (no entrenado) |
| story | 1,629 | 56,8 % | 1,533 |
| rag | 2,358 | 53,4 % | 2,530 |
| chat | 1,440 | 66,2 % | 1,542 |
| web | 2,825 | 44,3 % | - |
| tiny | 1,126 | 68,6 % | - |
| soda | 1,264 | 67,3 % | - |
| wiki | 1,879 | 61,2 % | - |
| Todos los dominios | 1,766 | 60,8 % | - |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 97,5 M de parametros; en fp32 ocupa aproximadamente 0,39 GB y en fp16/bf16 alrededor de 0,2 GB. Con overhead de activaciones y contexto, cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4060 o superior es mas que suficiente. Tambien es viable en CPU para inferencia interactiva.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos diez anos, e incluso en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: al no ser compatible con `transformers`, no se puede usar directamente con vLLM, TGI u Ollama sin conversion previa. El despliegue documentado es mediante el codigo PyTorch incluido en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag (acc_norm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LMLM_97M_2 | 97,5 M | no disponible | 32,14 % (scorer propio) | Apache 2.0 | Hugging Face, codigo propio |
| GPT-2 small | 124 M | 1.024 tokens | ~29-30 % | MIT | Hugging Face, `transformers` |
| Pythia-160M | 160 M | 2.048 tokens | ~30 % | Apache 2.0 | Hugging Face, `transformers` |
| SmolLM2-135M | 135 M | 8.192 tokens (segun version) | ~42-43 % | Apache 2.0 | Hugging Face, `transformers` |

LMLM_97M_2 se situa en el rango de GPT-2 small con un 20 % menos de parametros y aproximadamente 10 puntos por debajo de SmolLM2-135M, que vio unas 80 veces mas texto durante el entrenamiento. La comparacion debe tomarse con cautela porque los scorers de HellaSwag difieren entre fuentes.

## Limitaciones y advertencias

- El propio autor lo describe como modelo de investigacion: alucina y su contenido debe verificarse. En los ejemplos de la model card falla en preguntas triviales (responde 49 a 17 + 26) e inventa detalles biograficos tras acertar el autor de una obra.
- No es compatible con `transformers`; `AutoModelForCausalLM` no puede cargarlo. Requiere el codigo propio del repositorio, lo que complica su integracion en pipelines estandar.
- Solo soporta ingles. No hay evidencia de capacidades en castellano ni en otros idiomas.
- La longitud de contexto no esta documentada, lo que impide planificar su uso en tareas que requieran ventanas largas.
- El modo chat es debil: en el ejemplo de la model card responde a un saludo con una respuesta fuera de tono ("I'm here to help you with your math homework").
- No se documentan tecnicas de alineacion (RLHF, DPO) ni filtros de seguridad; el riesgo de generar contenido inapropiado o factualmente incorrecto es alto.
- El rendimiento en HellaSwag (32,14 %) esta muy por debajo de modelos contemporaneos del mismo tamano entrenados con mas datos (SmolLM2-135M, ~42-43 %).
- La licencia Apache 2.0 permite uso comercial, pero la calidad y fiabilidad del modelo lo hacen inadecuado para produccion sin supervision humana.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente; el scorer propio difiere del estandar en unos 2 puntos segun el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sraivante/LMLM_97M_2
- Modelo predecesor LMLM_97M_1: https://huggingface.co/sraivante/LMLM_97M_1
- Dataset de entrenamiento: https://huggingface.co/datasets/sraivante/LMLM_97M_2-data
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset SODA: https://huggingface.co/datasets/allenai/soda
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
