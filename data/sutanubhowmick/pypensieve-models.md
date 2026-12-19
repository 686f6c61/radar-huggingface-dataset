# sutanubhowmick/pypensieve-models

## Resumen

`sutanubhowmick/pypensieve-models` es un repositorio de pesos en formato ONNX que empaqueta dos modelos de vision ya existentes, convertidos desde PyTorch sin reentrenamiento, para ser usados por [pypensieve](https://github.com/sutanubhowmick/pypensieve), una aplicacion de gestion de fotos local. El autor no entrena ningun modelo: su aportacion es la conversion a ONNX (32 bits) y el empaquetado para inferencia en el propio ordenador del usuario.

El primero es RAM++ (`ram_plus_swin_large_14m`), un modelo de etiquetado de imagenes open-set con backbone Swin-Large que produce 4.585 etiquetas por imagen. El segundo es CLIP ViT-B/16 de OpenAI, dividido en dos grafos (`clip_image.onnx` y `clip_text.onnx`) que generan embeddings de 512 dimensiones para imagen y texto, usados para ordenar y buscar fotos.

Es relevante porque demuestra un patron habitual en aplicaciones de IA on-device: reutilizar modelos de investigacion bajo licencias permisivas (Apache-2.0 y MIT) y distribuirlos en ONNX para evitar dependencias de PyTorch y ejecutar sin GPU dedicada. No es un modelo de lenguaje ni un modelo generativo: no hay parametros activos, contexto ni capacidades conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RAM++ (Swin-Large, clasificacion multi-etiqueta open-set) y CLIP ViT-B/16 (encoder de imagen y encoder de texto) |
| Parametros totales | No disponible de forma explicita; el repo pesa 1,9 GB en ONNX de 32 bits, consistente con Swin-Large (~197 M) mas CLIP ViT-B/16 (~150 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; CLIP text acepta tokens de 1 x 77, RAM++ procesa una imagen de 384 x 384 |
| Tipos de cuantizacion | Solo FP32 (los pesos se convirtieron a ONNX de 32 bits); no se distribuyen variantes int8 ni FP16 |
| Idiomas soportados | No disponibles; CLIP ViT-B/16 es multilingue de forma limitada en texto, RAM++ esta orientado a etiquetas en ingles |
| Licencia | Apache-2.0 (RAM++) y MIT (CLIP); el repo declara `apache-2.0-and-mit` |
| Formato de pesos | ONNX (`.onnx` y `.onnx.data`) |

## Arquitectura y entrenamiento

RAM++ es un modelo de etiquetado de imagenes open-set descrito en Huang et al. (arXiv:2310.15200) y construido sobre la familia Recognize Anything (Zhang et al., arXiv:2306.03514). Usa un backbone Swin-Large y una cabeza de clasificacion multi-etiqueta que emite una puntuacion por cada una de las 4.585 etiquetas; el entrenamiento original emplea supervision textual multi-granular para reconocer categorias no vistas durante el entrenamiento. En este repositorio solo se distribuye el grafo ONNX con entrada `image` de 1 x 3 x 384 x 384 y salida `scores` de 4.585 valores.

CLIP ViT-B/16 procede de Radford et al. (arXiv:2103.00020) y se entreno con supervision contrastiva sobre pares imagen-texto a gran escala. Aqui se separa en dos grafos: `clip_image.onnx` (entrada `image` de 1 x 3 x 224 x 224, salida `vector` de 512 numeros) y `clip_text.onnx` (entrada `tokens` de 1 x 77, salida `vector` de 512 numeros). No hubo reentrenamiento, ajuste fino, RLHF ni DPO; la unica modificacion es la conversion de formato. La model card incluye hashes SHA-256 de los cuatro ficheros para verificar integridad.

## Capacidades

- Etiquetado de imagenes open-set: RAM++ devuelve 4.585 puntuaciones por imagen, cubriendo categorias generales y atributos.
- Representacion de imagenes y texto en un espacio comun de 512 dimensiones mediante CLIP ViT-B/16, lo que permite busqueda semantica y ranking por similitud.
- Clasificacion zero-shot de conceptos arbitrarios combinando el embedding de imagen con el de una consulta textual.
- Inferencia local en CPU mediante ONNX Runtime, sin necesidad de PyTorch ni de GPU.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, modo thinking, audio ni dialogo multi-turno.
- No hay ventana de contexto conversacional; la unica "longitud" relevante es el maximo de 77 tokens del encoder de texto de CLIP.

## Casos de uso

- Organizacion automatica de una fototeca personal: RAM++ etiqueta cada foto con las 4.585 categorias y la aplicacion agrupa o filtra por etiquetas, todo en el ordenador del usuario y sin subir imagenes a la nube.
- Busqueda semantica en lenguaje natural: se codifica la consulta con `clip_text.onnx` y se compara por similitud coseno con los vectores de 512 dimensiones de `clip_image.onnx`, lo que permite consultas como "perro en la playa" sin etiquetas predefinidas.
- Deduplicacion y agrupacion de fotos similares: los embeddings de CLIP permiten clusterizar imagenes casi identicas o de la misma escena para limpiar duplicados.
- Deteccion de contenido para curacion: las puntuaciones de RAM++ sobre categorias concretas sirven para marcar o descartar fotos de baja calidad o irrelevantes antes de una revision manual.
- Clasificacion zero-shot en un pipeline de ingestion: para una carpeta nueva, se generan etiquetas y embeddings y se asigna cada imagen a una coleccion sin entrenar un clasificador especifico.
- Prototipado de funciones de vision en aplicaciones de escritorio: al estar en ONNX, se integra en apps Electron, Tauri o Python con ONNX Runtime y funciona sin GPU en portatiles modestos.
- Filtrado previo en flujos de anotacion: RAM++ propone etiquetas candidatas que un anotador humano corrige, reduciendo el coste de etiquetado manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de RAM++ ni de CLIP ViT-B/16, y el autor no reporta evaluaciones propias de la conversion a ONNX.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos suman 1,9 GB en FP32; en inferencia en CPU se recomienda al menos 2-3 GB de RAM libre, y en GPU unos 2-3 GB de VRAM.
- GPU recomendadas: cualquier GPU con 4 GB o mas (RTX 3050, RTX 4060, RTX 4090, A100, H100); CLIP ViT-B/16 y Swin-Large son modelos pequenos y no aprovechan aceleradores de gran escala.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), DirectML, TensorRT; no se distribuyen GGUF, por lo que llama.cpp u Ollama no aplican.
- Latencia y throughput: no disponibles; no se publican mediciones. Por el tamano de los modelos y la resolucion de entrada (224 x 224 y 384 x 384), se espera inferencia del orden de decenas a centenares de milisegundos por imagen en CPU moderna, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAM++ (ONNX, este repo) | ~197 M (Swin-Large) | 384 x 384 | 4.585 etiquetas | Apache-2.0 | Hugging Face, ONNX |
| CLIP ViT-B/16 (ONNX, este repo) | ~150 M | 224 x 224 / 77 tokens | vector de 512 | MIT | Hugging Face, ONNX |
| RAM++ original (PyTorch) | ~197 M | 384 x 384 | 4.585 etiquetas | Apache-2.0 | GitHub xinyu1205/recognize-anything |
| CLIP ViT-B/16 original (PyTorch) | ~150 M | 224 x 224 / 77 tokens | vector de 512 | MIT | GitHub openai/CLIP |

La diferencia frente a los originales es unicamente el formato: los grafos ONNX permiten ejecucion sin PyTorch y con ONNX Runtime, a cambio de fijar las resoluciones de entrada (384 x 384 y 224 x 224) y el maximo de 77 tokens. No se dispone de datos comparativos de rendimiento entre las versiones ONNX y PyTorch.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no mantiene conversaciones; cualquier uso esperando esas capacidades es incorrecto.
- Sesgos: ambos modelos reflejan sesgos de sus datos de entrenamiento; la model card advierte explicitamente de que cometen errores y pueden producir etiquetas estereotipadas.
- Alucinacion: RAM++ puede asignar etiquetas con confianza alta a categorias ausentes; CLIP puede ordenar mal resultados en consultas ambiguas.
- CLIP se describe en su model card original como modelo de investigacion y se considera fuera de alcance su despliegue sin pruebas cuidadosas; Pensieve lo usa solo para ordenar fotos propias en local.
- Restriccion de uso: la model card prohibe usar estos ficheros para vigilancia o identificacion de personas.
- Resoluciones fijas: las entradas estan fijadas a 384 x 384 (RAM++) y 224 x 224 (CLIP imagen), y el texto a 77 tokens; no hay soporte documentado para otras resoluciones ni para secuencias mas largas.
- Idiomas: no hay informacion sobre el rendimiento multilingue del encoder de texto; se espera que el ingles funcione mejor.
- Licencias: el repo combina Apache-2.0 y MIT; es necesario conservar los ficheros `LICENSE-RAM.txt`, `NOTICE-RAM.txt` y `LICENSE-CLIP.txt` al redistribuir.
- El proyecto no esta afiliado ni respaldado por los autores originales de RAM++ (OPPO) ni de CLIP (OpenAI).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sutanubhowmick/pypensieve-models
- Proyecto pypensieve: https://github.com/sutanubhowmick/pypensieve
- RAM++ (Recognize Anything): https://github.com/xinyu1205/recognize-anything
- CLIP (OpenAI): https://github.com/openai/CLIP
- Model card de CLIP: https://github.com/openai/CLIP/blob/main/model-card.md
- Paper RAM++: https://arxiv.org/abs/2310.15200
- Paper Recognize Anything: https://arxiv.org/abs/2306.03514
- Paper CLIP: https://arxiv.org/abs/2103.00020
