# sutanubhowmick/pypensieve-models

## Resumen
`pypensieve-models` es un repositorio ONNX publicado por el usuario `sutanubhowmick` que empaqueta dos modelos de vision preentrenados de terceros, no entrenados por el autor: RAM++ (etiquetado abierto de imagenes) y CLIP ViT-B/16 (codificacion conjunta imagen-texto). El uso previsto es servir de backend al proyecto pypensieve, una biblioteca de fotos local que funciona en el equipo del usuario y genera etiquetas automaticas para organizar y buscar imagenes sin salir del dispositivo. El autor solo ha convertido los pesos de PyTorch a ONNX; los datos de arquitectura descritos corresponden a los modelos originales.

El repositorio es relevante para desarrolladores de aplicaciones de gestion de imagenes en local porque combina, en un formato unico y ligero de ejecutar, un etiquetador de vocabulario abierto con 4.585 etiquetas y un codificador CLIP con embeddings de 512 dimensiones, con una interfaz de entradas y salidas muy simple. RAM++ se sirve en 8 bits mediante `MatMulNBits` (bloques de 32 numeros) y requiere ONNX Runtime 1.23.2 o superior; CLIP se mantiene en 32 bits. El repo ocupa 2,7 GB y esta bajo una licencia compuesta (`apache-2.0-and-mit`, segun el origen de cada modelo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RAM++ (Swin-Large como backbone, segun el identificador `ram_plus_swin_large_14m`); CLIP ViT-B/16 (transformer tipo ViT para imagenes y transformer de texto) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica en RAM++; CLIP texto: 77 tokens de entrada |
| Tipos de cuantizacion | RAM++ en 8 bits via `MatMulNBits` (bloques de 32); CLIP ViT-B/16 en 32 bits |
| Idiomas soportados | No disponibles (etiquetas en ingles por origen CLIP) |
| Licencia | Apache-2.0 (RAM++) y MIT (CLIP) — tag `apache-2.0-and-mit` |
| Formato de pesos | ONNX (`ram_plus.onnx`, `ram_plus.onnx.data`, `clip_image.onnx`, `clip_text.onnx`) |

## Arquitectura y entrenamiento
El repositorio incluye dos redes de vision distintas. RAM++ es un modelo de reconocimiento abierto con supervision textual multi-granular (Huang et al., arXiv:2310.15200) y prefijo de backbone Swin-Large; produce una puntuacion por cada una de las 4.585 etiquetas disponibles. Su fichero principal es `ram_plus.onnx`, que depende de `ram_plus.onnx.data` para los pesos. CLIP ViT-B/16 es el modelo de OpenAI (Radford et al., arXiv:2103.00020) dividido en dos grafos, `clip_image.onnx` y `clip_text.onnx`, que devuelven vectores de 512 dimensiones en el mismo espacio semantico, lo que permite buscar imagenes a partir de texto.

El autor declara explicitamente que no ha entrenado ningun modelo: solo ha convertido pesos PyTorch a ONNX. No hay informacion sobre datasets de entrenamiento, numero de tokens, uso de RLHF/DPO ni innovaciones tecnicas añadidas por el autor. La unica modificacion relevante es la cuantizacion de RAM++ a 8 bits con `MatMulNBits`, que segun la model card produce etiquetas identicas en el 98,4% de las etiquetas sobre 1.006 fotos de prueba, frente a la version de 32 bits.

## Capacidades
- Etiquetado automatico de imagenes con vocabulario abierto de 4.585 etiquetas (RAM++).
- Codificacion de imagenes a vectores de 512 dimensiones (`clip_image.onnx`).
- Codificacion de texto a vectores de 512 dimensiones en el mismo espacio que las imagenes (`clip_text.onnx`).
- Busqueda semantica imagen-texto y ranking de similitud dentro de una biblioteca local.
- Ejecucion en ONNX Runtime (no requiere Python sobre PyTorch en tiempo de inferencia).
- Resolucion de entrada: RAM++ 384x384, CLIP 224x224.
- No es un modelo generativo: no produce texto, codigo ni razonamiento libre.
- Restriccion explicita de la model card: no usar para vigilancia ni para identificar personas.

## Casos de uso
- Organizador local de fotos: integrar `ram_plus.onnx` en una aplicacion de escritorio para generar etiquetas por imagen y agrupar fotos por contenido sin salir del ordenador; las etiquetas abiertas de 4.585 clases cubren una gran variedad de objetos y escenas.
- Motor de busqueda semantica de biblioteca personal: codificar las fotos con `clip_image.onnx` una vez y almacenar los vectores; a continuacion, codificar las consultas en lenguaje natural con `clip_text.onnx` y recuperar por similitud coseno. Es el flujo tipico de pypensieve.
- Deduplicacion y clustering de imagenes: usar los embeddings CLIP de 512 dimensiones para agrupar fotos visualmente parecidas o detectar duplicados casi identicos, reduciendo el almacenamiento de una coleccion creciente.
- Etiquetado de activos digitales para archivos, museos o estudios: aplicar RAM++ a catalogos con miles de imagenes para generar metadatos de forma semi-automatica y luego revisarlos manualmente.
- Deteccion de categorias de escena en pipelines de datos: usar las puntuaciones de RAM++ como filtro previo (por ejemplo, separar paisajes, retratos o gastronomia) antes de pasarlos a otros modelos especializados.
- Aplicaciones offline con requisitos de privacidad: ejecutar todo el pipeline en el equipo del usuario sin enviar fotos a servidores externos, algo valido para entornos personales, clinicos internos o archivisticos.
- Prototipado de interfaces de recuperacion visual: montar un prototipo de buscador de imagenes en minutos con ONNX Runtime y la API de tres grafos descrita en la model card.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la tasa de acuerdo de etiquetas entre la version de RAM++ cuantizada a 8 bits y la version de 32 bits: 98,4% sobre 1.006 fotos, sin detalles de los datos de evaluacion.

## Requisitos de hardware
- VRAM estimada: `ram_plus.onnx` + `ram_plus.onnx.data` ocupan aproximadamente 1,6 GB en disco (8 bits); `clip_image.onnx` y `clip_text.onnx` en 32 bits completan el repo de 2,7 GB. La inferencia cabe en tarjetas de 4 GB o mas, incluso en CPU con ONNX Runtime.
- GPU recomendadas: cualquier GPU con 4 GB o superior; RTX 3060, RTX 4060, RTX 4090, A10G, L4 o A100 funcionan, aunque el modelo es pequeno y no requiere GPUs de datacenter.
- Consumer GPU: si, practicamente cualquier GPU consumer reciente; incluso es viable en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime >= 1.23.2 (obligatorio para RAM++ en 8 bits); tambien se puede usar `onnxruntime-genai` o el proveedor ONNX de llama.cpp no aplica, ya que son modelos de vision. vLLM, TGI, Ollama y llama.cpp no son compatibles por diseño (no son LLM).
- Latencia y throughput: no disponibles. El modelo procesa una imagen a la vez (`1 x 3 x 384 x 384` en RAM++, `1 x 3 x 224 x 224` en CLIP) y el coste dominante sera RAM++ por su backbone Swin-Large.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario / Salida | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pypensieve-models` (RAM++ 8 bits + CLIP ViT-B/16) | Etiquetado abierto + embedding imagen-texto | 4.585 etiquetas; vectores de 512 dim | ONNX, 8/32 bits | Apache-2.0 + MIT | HF repo propio |
| RAM++ original (`xinyu1205/recognize-anything`) | Etiquetado abierto | 4.585 etiquetas | PyTorch, fp16/fp32 | Apache-2.0 | GitHub oficial |
| CLIP ViT-B/16 original (OpenAI) | Embedding imagen-texto | Vectores de 512 dim | PyTorch, fp16/fp32 | MIT | GitHub oficial |
| CLIP ViT-L/14 o SigLIP (alternativas) | Embedding imagen-texto | 768/1152 dim tipicamente | PyTorch / ONNX | MIT / Apache-2.0 | Repos de terceros |

El repositorio no aporta mejoras sobre las alternativas originales; la ventaja practica es el empaquetado ONNX listo para usar junto con la cuantizacion a 8 bits de RAM++, que reduce el peso a cambio de un 1,6% de diferencias de etiquetas.

## Limitaciones y advertencias
- Licencia compuesta: RAM++ bajo Apache-2.0 y CLIP bajo MIT, con ficheros de aviso adicionales (`LICENSE-RAM.txt`, `NOTICE-RAM.txt`, `LICENSE-CLIP.txt`) que deben revisarse antes de redistribuir o integrar en productos comerciales.
- La model card cita la model card de CLIP de OpenAI, que califica a CLIP como modelo de investigacion y considera fuera de alcance su uso desplegado sin pruebas cuidadas.
- Prohibicion explicita del autor: no usar para vigilancia ni para identificar personas.
- Sesgos conocidos: los modelos reflejan sesgos de sus datos de entrenamiento; no hay analisis de sesgos publicado en el repo.
- Riesgo de alucinacion en etiquetas: RAM++ puede asignar etiquetas incorrectas; la model card advierte de que ambos modelos cometen errores.
- CLIP ViT-B/16 recomienda solo 77 tokens de texto de entrada, lo que limita consultas largas o prompts complejos.
- El autor no ha entrenado los modelos ni garantiza soporte; no esta afiliado a los autores originales.
- Requiere ONNX Runtime 1.23.2 o posterior para cargar `ram_plus.onnx` (operacion `MatMulNBits`); versiones anteriores no funcionaran.
- Recurso principal: 2,7 GB de pesos en el repo; en despliegues con muchos usuarios habra que cachear y compartir los grafos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/sutanubhowmick/pypensieve-models
- Proyecto pypensieve: https://github.com/sutanubhowmick/pypensieve
- RAM++ original (recognize-anything): https://github.com/xinyu1205/recognize-anything
- CLIP original (OpenAI): https://github.com/openai/CLIP
- Model card de CLIP: https://github.com/openai/CLIP/blob/main/model-card.md
- Paper RAM++ (arXiv): https://arxiv.org/abs/2310.15200
- Paper Recognize Anything (arXiv): https://arxiv.org/abs/2306.03514
- Paper CLIP (arXiv): https://arxiv.org/abs/2103.00020
