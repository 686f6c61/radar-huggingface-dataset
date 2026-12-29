# shiwano/git-gguf

## Resumen

GIT-base-gguf es un paquete de dos checkpoints cuantizados en formato GGUF del modelo Generative Image-to-text Transformer (GIT) de Microsoft, preparados por shiwano para su uso con el runtime imaging.cpp. Uno de los checkpoints (`git-base-coco-f16.gguf`) genera descripciones cortas en ingles a partir de una imagen, mientras que el otro (`git-base-vatex-f16.gguf`) hace lo propio con videos de entrada. Ambos derivan de los modelos base `microsoft/git-base-coco` y `microsoft/git-base-vatex`, que combinan un codificador visual basado en ViT con un decodificador de texto auto-regresivo.

El modelo resuelve la tarea de image captioning y video captioning en entornos locales sin necesidad de PyTorch ni de infraestructura GPU dedicada, ya que los pesos se distribuyen en GGUF con matrices en F16 (338 MiB por archivo, unos 176,6 millones de parametros) y el runtime imaging.cpp esta pensado para ejecucion ligera. Es relevante ahora porque demuestra un flujo completo de conversion de modelos multimodales de Hugging Face a GGUF para runtimes C/C++ de bajo nivel, replicando el patron que llama.cpp popularizo para modelos de texto.

La relevancia practica es limitada: cero descargas y cero likes en el Hub, publicacion el 28 de diciembre de 2026, y capacidades restringidas a captioning breve en ingles con 224x224 de resolucion y generacion greedy de hasta 32 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: encoder de vision (ViT) + decoder de texto auto-regresivo |
| Parametros totales | 176.619.066 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la CLI limita a 32 tokens nuevos de generacion) |
| Tipos de cuantizacion | F16 para matrices de pesos; tensores restantes en F32 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (ggml), dos archivos de 338,0 MiB cada uno |

## Arquitectura y entrenamiento

Los checkpoints son conversiones directas de `microsoft/git-base-coco` (revision `a13141da42abd4a8cbf283601a8104265f537cee`) y `microsoft/git-base-vatex` (revision `623363cef8744c57438ce8d62b30bef1fbbec111`). GIT, presentado en el paper arXiv:2205.14100, empareja un encoder visual con un decoder Transformer que genera texto condicionado por las representaciones de la imagen o del video, entrenado de extremo a extremo para prediccion de tokens de caption. La conversion no reentrena nada: renombra tensores, aplana las matrices de proyeccion de parches, omite los indices de posicion fijos y almacena las matrices de pesos en F16, dejando el resto de tensores en F32. Cada archivo GGUF incluye el encoder de vision, el decoder de texto y el vocabulario WordPiece, por lo que no requiere dependencias externas aparte del runtime.

El checkpoint COCO se asocia al entrenamiento con el dataset MS COCO, y el checkpoint VATEX al corpus de videos VATEX; el autor indica que el modelo VATEX muestrea seis fotogramas distribuidos a lo largo del clip. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de captions cortos en ingles para imagenes individuales (checkpoint COCO).
- Generacion de captions cortos en ingles para videos (checkpoint VATEX), con muestreo de seis fotogramas por clip.
- Procesamiento de imagen con recorte central a 224 x 224.
- Generacion greedy limitada a un maximo de 32 tokens nuevos por caption.
- Vocabulario WordPiece embebido en el propio GGUF.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision de alta resolucion, OCR ni deteccion de objetos.
- No incluye modo thinking ni capacidades de audio.
- Monolingue en ingles.

## Casos de uso

- Indexado de bibliotecas de imagenes locales: ejecutar `imaging-cli -m git-base-coco-f16.gguf -i input.jpg -o output/photo` sobre cada archivo para generar `caption.txt` y construir un indice de busqueda textual sin salir de la maquina.
- Triaje de archivos de video en un NAS: procesar clips en lote con el checkpoint VATEX y almacenar descripciones para busqueda o clasificacion preliminar, aceptando la perdida de eventos breves por el muestreo de seis fotogramas.
- Generacion de alt-text rapido para catalogos pequenos: obtener una primera descripcion en ingles de cada imagen que un editor pueda revisar y traducir despues.
- Prototipado de pipelines multimodales en C++: integrar imaging.cpp en un binario embebido o servicio ligero sin depender de PyTorch ni de CUDA.
- Pruebas de conversion de modelos a GGUF: usar los scripts `scripts/convert/git.py` y las revisiones fijadas como referencia reproducible para adaptar otras arquitecturas de captioning.
- Etiquetado preliminar en entornos con GPU integrada: con pesos F16 y 338 MiB por archivo, el modelo cabe en cualquier iGPU o CPU moderna con poca RAM, adecuado para marcar lotes de imagenes antes de revision humana.
- Investigacion comparativa de captioning base frente a modelos mas grandes: sirve como linea base ligera para medir sobre conjuntos propios con generacion greedy y 32 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 338,0 MiB en F16; la inferencia sera viable con aproximadamente 1 GB de memoria disponible contando buffers de activacion y microbatching.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU en la model card.
- Ejecucion en consumer: al tratarse de un runtime C/C++ con pesos F16 y menos de 200 millones de parametros, el modelo cabe en CPU y en cualquier GPU de consumo moderna, aunque no se documentan cifras oficiales.
- Opciones de despliegue: runtime imaging.cpp con la herramienta CLI `imaging-cli`; requiere FFmpeg y ffprobe para entrada de video. No se anuncia soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato GGUF esta adaptado a esta arquitectura multimodal.
- Latencia y throughput estimados: no disponible.
- Memoria de disco: 0,7 GB de tamano total del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shiwano/git-gguf (COCO) | 176,6 M | no disponible (32 tokens nuevos) | Image captioning | MIT | GGUF para imaging.cpp |
| shiwano/git-gguf (VATEX) | 176,6 M | no disponible (32 tokens nuevos) | Video captioning | MIT | GGUF para imaging.cpp |
| microsoft/git-base-coco | 176,6 M | no disponible | Image captioning | MIT | Transformers (PyTorch) |
| microsoft/git-base-vatex | 176,6 M | no disponible | Video captioning | MIT | Transformers (PyTorch) |

Las alternativas directas son los propios modelos originales de Microsoft en formato PyTorch; este paquete solo aporta la conversion a GGUF y el runtime ligero. No se dispone de datos comparativos de rendimiento ni de otros modelos GGUF multimodales en la informacion proporcionada.

## Limitaciones y advertencias

- Los captions pueden contener descripciones incorrectas, segun advierte la propia model card.
- En video, el muestreo de seis fotogramas provoca que eventos breves pasen desapercibidos.
- Monolingue en ingles: no genera captions en castellano ni en otros idiomas.
- Generacion greedy y maximo de 32 tokens: captions muy cortos, sin decodificacion especulativa ni beam search.
- Entrada visual a 224 x 224 con recorte central: se pierden detalles finos, texto en imagen y elementos en los margenes.
- La entrada de video exige FFmpeg y ffprobe instalados.
- Sesgos conocidos: no se documentan en la informacion disponible; al entrenar sobre MS COCO y VATEX hereda los sesgos de esos corpus.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero el autor advierte explicitamente de descripciones incorrectas.
- Uso comercial: la licencia MIT del paquete y de los checkpoints de Microsoft permite uso comercial con atribucion de copyright y aviso de licencia.
- Adopcion: cero descargas y cero likes en el Hub, creado el 28 de diciembre de 2026; no hay evidencia de uso en produccion.
- El runtime imaging.cpp es un proyecto propio del autor del paquete; no se documenta soporte comunitario ni mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiwano/git-gguf
- Runtime imaging.cpp: https://github.com/shiwano/imaging.cpp
- Paper GIT: https://arxiv.org/abs/2205.14100
- Repositorio oficial Microsoft GIT: https://github.com/microsoft/GenerativeImage2Text/tree/faae4fb9f34bfc2fce443513ae222e02b9f7e2e9
- Referencia Transformers 4.57.3 del modelo GIT: https://github.com/huggingface/transformers/blob/v4.57.3/src/transformers/models/git/modeling_git.py
- Checkpoint base COCO: https://huggingface.co/microsoft/git-base-coco
- Checkpoint base VATEX: https://huggingface.co/microsoft/git-base-vatex
