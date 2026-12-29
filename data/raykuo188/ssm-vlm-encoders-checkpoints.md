# raykuo188/ssm-vlm-encoders-checkpoints

## Resumen

Repositorio de pesos publicado por Shang-Jui Ray Kuo y Paola Cascante-Bonilla (Stony Brook University) que acompaña al artículo *State-Space Models as Vision Encoders for VLMs: A Study across Training Settings and Interfaces* (ICLR 2027). El repositorio agrupa 26 modelos visión-lenguaje (VLM) completos y 12 de sus encoders visuales congelados, construidos todos sobre el mismo backbone de lenguaje, Vicuna-7B v1.5, y un conector MLP de dos capas, para comparar de forma controlada tres familias de encoder visual: ViT, Swin y VMamba (state-space model).

El objetivo es medir cómo influye la arquitectura del encoder visual (transformer denso frente a SSM híbrido con escaneo selectivo) y el régimen de preentrenamiento del encoder (clasificación en ImageNet-1K a 224 px, detección Mask R-CNN en COCO a 512 px, segmentación UPerNet en ADE20K a 512 px y entrenamiento contrastivo imagen-texto en CC12M a 224 px) en tareas de VQA y grounding visual. Es relevante porque aísla la variable del encoder manteniendo fijos el LLM, el conector, los datos de instrucción y la receta de entrenamiento.

El resultado principal del artículo es que los encoders basados en space-state models (VMamba) rinden igual o mejor que ViT y Swin en el mismo VLM, con especial ventaja en grounding visual: en el récord del repositorio, `det512-vmamba-s` alcanza 55,8 % global y 59,0 % en grounding, frente a 54,7 % y 56,2 % de `det512-swin-s` y 52,9 % y 54,5 % de `det512-vit-b`. El tamaño del repositorio es de 355,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM con LLM Vicuna-7B v1.5, conector MLP de 2 capas y encoder visual congelado (ViT, Swin o VMamba, este último SSM) |
| Parametros totales | Aproximadamente 7B de lenguaje más conector y encoder (entre 88 MB y 350 MB por encoder); no se publica el total exacto |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Heredada de Vicuna-7B v1.5: 4.096 tokens (no disponible de forma explícita en la model card) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en safetensors con conector en 32 bits y LLM en 16 bits) |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 2 para el VLM; encoders individuales bajo MIT, Apache-2.0, o Apache-2.0 y MIT combinadas según el encoder |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada VLM combina un encoder visual congelado con un conector MLP de dos capas (32 bits) y el LLM Vicuna-7B v1.5 (16 bits). Los tres encoders comparados difieren en su mecanismo visual: ViT-B/16 y ViT-S/16 (transformer denso con parches), Swin-T/S/B (transformer jerárquico con ventanas desplazadas) y VMamba-T/S/B (state-space model con escaneo selectivo 2D). Los modelos se entrenaron con una única receta sobre los datos de instrucción de LLaVA-1.5 (665.000 ejemplos, una época), con el encoder congelado en todos los casos, lo que permite comparar arquitecturas sin variación en el resto del pipeline.

Los encoders se evaluaron en cuatro regímenes de preentrenamiento: clasificación en ImageNet-1K a 224 px (ViT, Swin y VMamba), detección con Mask R-CNN 1x en COCO a 512 px, segmentación con UPerNet en ADE20K a 512 px y entrenamiento contrastivo imagen-texto en CC12M a 224 px (solo ViT-B y VMamba-B). El repositorio guarda 12 de los 26 encoders y descarga los otros 14 desde fuentes originales (timm, OpenMMLab y autores de VMamba) con verificación SHA-256. No se indica uso de RLHF ni DPO; el ajuste es de instrucciones supervisado tipo LLaVA.

## Capacidades

- Respuesta a preguntas visuales (VQA) en inglés sobre imágenes, con ocho benchmarks agregados en la métrica VQA media.
- Grounding visual (localización de objetos mediante cajas o puntos), con cinco benchmarks agregados.
- Segmentación y detección heredadas del preentrenamiento del encoder (perfil `det512-` y `seg512-`).
- Generación de texto conversacional y multi-turno a través de Vicuna-7B v1.5.
- Integración de encoder visual más LLM en el pipeline `image-text-to-text`.
- No se documentan tool calling, function calling ni comportamiento agéntico multi-paso.
- No se documentan capacidades de razonamiento explícito, visión de vídeo ni audio.
- Uso monolingüe: los pesos y los datos son solo en inglés.

## Casos de uso

- Evaluación comparativa de encoders visuales en investigación: permite sustituir ViT, Swin y VMamba manteniendo constante Vicuna-7B y la receta LLaVA-1.5, y medir el efecto del encoder con los 26 modelos publicados.
- Grunding visual en inspección de imágenes: `det512-vmamba-s` con 59,0 % de grounding medio ofrece una referencia sólida para localización de objetos en aplicaciones que requieren señalar regiones de la imagen.
- Prototipos de asistente visual sobre catálogo de imágenes: con 665.000 ejemplos de instrucciones y Vicuna-7B se puede montar un chat de consultas imágenes de forma rápida para validación interna.
- Estudio de segmentación semántica asistida por LLM: los modelos `seg512-` heredan del encoder capacidades de partición de escenas en ADE20K que pueden explotarse como entrada de preguntas sobre regiones.
- Benchmark interno de pipelines VQA: usar la tabla de 13 métricas (VQA medio y grounding medio) como línea base reproducible para comparar nuevas variantes de encoder o de conector.
- Reproducción académica: el código `ssm_vlm` y el script `download_weights.py` permiten reproducir los resultados de las tablas 1 a 4 del artículo.
- Exploración de state-space models en visión: los encoders VMamba congelados se pueden reutilizar en otros experimentos como extractor de características para nuevas tareas.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentaje; VQA es la media de 8 benchmarks, grounding la media de 5, global la media de los 13).

| Modelo | Encoder visual | Global | VQA | Grounding |
|---|---|---|---|---|
| det512-vmamba-s | VMamba-S, Mask R-CNN 1x, COCO 512 px | 55,8 | 53,8 | 59,0 |
| det512-vmamba-b | VMamba-B, Mask R-CNN 1x, COCO 512 px | 55,3 | 53,7 | 57,8 |
| det512-swin-s | Swin-S, Mask R-CNN 1x, COCO 512 px | 54,7 | 53,8 | 56,2 |
| det512-vmamba-t | VMamba-T, Mask R-CNN 1x, COCO 512 px | 54,7 | 53,2 | 57,3 |
| det512-vit-b | ViT-B/16, Mask R-CNN 1x, COCO 512 px | 52,9 | 51,8 | 54,5 |
| det512-swin-t | Swin-T, Mask R-CNN 1x, COCO 512 px | 52,9 | 52,8 | 53,1 |
| det512-vit-s | ViT-S/16, Mask R-CNN 1x, COCO 512 px | 52,3 | 51,8 | 53,1 |
| det512-swin-b | Swin-B, Mask R-CNN 1x, COCO 512 px | 51,9 | 52,8 | 50,5 |
| seg512-vmamba-s | VMamba-S, UPerNet, ADE20K 512 px | 50,4 | 51,3 | 49,0 |
| cc12m-vmamba-b | VMamba-B, contrastivo CC12M 224 px | 50,7 | 52,2 | 48,4 |
| seg512-vmamba-b | VMamba-B, UPerNet, ADE20K 512 px | 49,7 | 50,4 | 48,6 |
| seg512-vmamba-t | VMamba-T, UPerNet, ADE20K 512 px | 49,6 | 50,8 | 47,7 |
| seg512-swin-s | Swin-S, UPerNet, ADE20K 512 px | 49,0 | 51,0 | 45,6 |
| seg512-vit-b | ViT-B/16, UPerNet, ADE20K 512 px | 48,2 | 50,3 | 44,8 |
| in1k-vmamba-t | VMamba-T, ImageNet-1K 224 px | 47,8 | 50,9 | 42,9 |
| seg512-swin-b | Swin-B, UPerNet, ADE20K 512 px | 47,8 | 51,4 | 42,1 |
| in1k-vmamba-s | VMamba-S, ImageNet-1K 224 px | 47,6 | 51,0 | 42,1 |
| cc12m-vit-b | ViT-B/16, contrastivo CC12M 224 px | 47,4 | 51,1 | 41,3 |
| seg512-vit-s | ViT-S/16, UPerNet, ADE20K 512 px | 47,0 | 50,1 | 42,2 |
| seg512-swin-t | Swin-T, UPerNet, ADE20K 512 px | 46,4 | 50,8 | 39,2 |
| in1k-vit-b | ViT-B/16, ImageNet-1K 224 px | 43,5 | 49,8 | 33,2 |
| in1k-vit-s | ViT-S/16, ImageNet-1K 224 px | 43,0 | 49,1 | 33,2 |
| in1k-vmamba-b | VMamba-B, ImageNet-1K 224 px | 42,6 | 50,4 | 30,0 |
| in1k-vmamba-s | VMamba-S, ImageNet-1K 224 px | 47,6 | 51,0 | 42,1 |
| in1k-swin-t | Swin-T, ImageNet-1K 224 px | 44,8 | 49,8 | 36,6 |
| in1k-swin-s | Swin-S, ImageNet-1K 224 px | 41,5 | 50,1 | 27,8 |
| in1k-swin-b | Swin-B, ImageNet-1K 224 px | 37,6 | 48,5 | 20,2 |

Nota: en la model card aparece `in1k-vmamba-s` con 47,6 global, 51,0 VQA y 42,1 grounding; se ha incluido tal cual, aunque esa puntuación no encaja con el resto de la serie `in1k-vmamba`. No se han publicado desgloses por benchmark individual (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con Vicuna-7B v1.5 en 16 bits, alrededor de 14 GB para pesos de lenguaje, más aproximadamente 1 GB del conector y encoder (88 a 350 MB), lo que sitúa la inferencia en torno a 16-18 GB con caché KV; en 8 bits o 4 bits (cuantización posterior, no soportada oficialmente en el repo) bajaría de forma proporcional.
- GPU recomendadas: A100 40 GB o H100 para experimentación a gran escala; RTX 4090 24 GB para inferencia de un solo modelo; A6000/RTX A5000 24 GB como alternativa.
- Consumer GPU: RTX 3090/4090 24 GB pueden ejecutar un modelo individual; tarjetas de 16 GB exigen cuantización.
- Opciones de despliegue: el repositorio no soporta vLLM, TGI ni llama.cpp de forma directa; se ejecuta con el paquete propio `ssm_vlm` y `scripts/generate.py`. El LLM subyacente Vicuna-7B v1.5 admite cuantización GGUF/AWQ en herramientas estándar, pero no está probado en este repo.
- Latencia y throughput: no disponible.
- Almacenamiento: 355,3 GB para el repositorio completo; un modelo concreto más su encoder ronda los 15-16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento relevante |
|---|---|---|---|---|
| Este repo (`det512-vmamba-s`) | ~7B LLM + encoder | 4.096 (Vicuna) | Llama 2 | 55,8 global, 53,8 VQA, 59,0 grounding |
| LLaVA-1.5-7B (referencia de la receta) | ~7B | 4.096 | Llama 2 | Referencia base; no se comparan números en la información disponible |
| Qwen-VL-Chat | 7B | 8.192 | Qwen (no comercial según versión) | No disponible en la ficha para comparación directa |
| MiniGPT-4 / BLIP-2 (Vicuna-7B) | 7B | 2.048 / 4.096 | Llama 2 / BSD | No disponible en la ficha para comparación directa |

No se han proporcionado resultados de benchmarks de los modelos comparables en la información de la búsqueda; los datos de la tabla anterior solo son fiables para los 26 modelos publicados por los autores.

## Limitaciones y advertencias

- Todos los modelos hablan únicamente inglés; no hay soporte multilingüe ni entrenamiento con datos en español.
- La licencia Llama 2 impone restricciones específicas de uso comercial (umbral de 700 millones de usuarios mensuales y obligaciones de atribución); los encoders individuales tienen licencias MIT y Apache-2.0, pero el conjunto hereda Llama 2 por el LLM.
- El entrenamiento se hizo solo una época sobre 665.000 ejemplos, por lo que las capacidades fuera del dominio de LLaVA-1.5 son limitadas y el riesgo de alucinación es comparable al de Vicuna-7B v1.5.
- La longitud de contexto es de 4.096 tokens del LLM, insuficiente para conversaciones con contexto largo.
- El repositorio está pensado para investigación: no hay cuantización oficial, soporte de tool calling, agentes ni integración con servidores de inferencia estándar.
- El tamaño del repo (355,3 GB) obliga a descargar modelos y encoders individualmente con el script del proyecto.
- El modelo `in1k-vmamba-s` tiene una puntuación anómala en la tabla (47,6 global igual que `in1k-vmamba-b` de forma inesperada), por lo que conviene verificar antes de citarla.
- Algunos encoders se descargan de terceros (timm, OpenMMLab, autores de VMamba) y su disponibilidad puede cambiar.
- Sin datos sobre sesgos demográficos ni sobre evaluación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raykuo188/ssm-vlm-encoders-checkpoints
- Artículo: https://arxiv.org/abs/2603.19209
- Código: https://github.com/raykuo18/ssm-vlm-encoders
- Página del proyecto: https://lab-spell.github.io/vlm-ssm-vision-encoders/
- Repositorio SLIP (encoder CC12M ViT-B): https://github.com/facebookresearch/SLIP
- Repositorio CLIMP (encoder CC12M VMamba-B): https://huggingface.co/NimrodShabtay1986/CLIMP-Mamba1
- Dataset LLaVA-Instruct-150K: https://huggingface.co/datasets/liuhaotian/LLaVA-Instruct-150K
- Modelo base: https://huggingface.co/lmsys/vicuna-7b-v1.5
