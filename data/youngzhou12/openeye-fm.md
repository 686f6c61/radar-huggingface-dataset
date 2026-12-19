# youngzhou12/OPENEye-FM

## Resumen

OPENEye-FM es un modelo fundacional de visión-lenguaje para clasificación de enfermedades y signos en fotografías de fondo de ojo (retinografía en color). Lo desarrolla un equipo académico liderado por Yang Zhou (repositorio `youngzhou12/OPENEye-FM`), y se distribuye bajo licencia MIT con el checkpoint en formato PyTorch. El modelo combina un codificador visual ViT-B/14 con registros, inicializado desde DINOv2, con un codificador de texto congelado Sentence-BERT (`all-MiniLM-L6-v2`), lo que permite clasificación zero-shot mediante descripciones textuales de etiquetas.

Se entrenó sobre OPENEye-Data, un corpus de 233.651 retinografías procedentes de 37 conjuntos de datos abiertos, con 182 anotaciones originales armonizadas en 36 etiquetas de enfermedad y signo. La entrada es una imagen RGB de 224×224 píxeles y la salida son 36 logits independientes (sigmoide por etiqueta), orientados a clasificación multi-etiqueta. El artículo asociado está en revisión.

Su relevancia radica en que unifica 37 fuentes heterogéneas en un único espacio de 36 etiquetas y ofrece tanto clasificación zero-shot como ajuste fino, linear probing y few-shot, con un coste de preentrenamiento bajo (unas 2 horas en una A100). No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo no está aprobado para diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language dual-encoder: ViT-B/14 con 4 registros (DINOv2) como codificador de imagen + Sentence-BERT `all-MiniLM-L6-v2` congelado como codificador de texto |
| Parametros totales | No disponible (checkpoint de 462 MB en PyTorch; el ViT-B/14 base ronda los 86 M, pero el dato exacto no se indica) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada fija de 224×224 píxeles) |
| Tipos de cuantizacion | No disponible (solo se distribuye checkpoint PyTorch `OpenEye.pth`) |
| Idiomas soportados | Inglés (`en`) para las descripciones de etiquetas |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`OpenEye.pth`, 462 MB) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de doble codificador (dual-encoder) al estilo CLIP, pero adaptado a clasificación multi-etiqueta médica. El codificador visual es un ViT-B/14 con 4 tokens de registro, inicializado desde `timm/vit_base_patch14_reg4_dinov2.lvd142m`; el codificador de texto es `all-MiniLM-L6-v2` de Sentence-BERT, que permanece congelado durante el entrenamiento. Las imágenes se procesan a 224×224 y se alinean con descripciones textuales de cada etiqueta, de modo que la inferencia zero-shot compara la representación de la imagen con las representaciones de los prompts de texto.

El objetivo de entrenamiento es una entropía cruzada binaria multi-etiqueta enmascarada (masked multi-label BCE), en la que las etiquetas desconocidas se ignoran. Esto permite aprovechar anotaciones parciales de los 37 conjuntos de datos originales sin necesidad de que todas las imágenes tengan las 36 etiquetas. El preentrenamiento se realizó en aproximadamente 2 horas sobre una única GPU NVIDIA A100. La salida son 36 logits en el orden de la lista de etiquetas del repositorio, y las puntuaciones son sigmoides independientes (no suman 1), por lo que deben compararse entre sí en lugar de interpretarse como probabilidades normalizadas.

## Capacidades

- Clasificación multi-etiqueta de 36 enfermedades y signos oftalmológicos en retinografías en color.
- Clasificación zero-shot mediante prompts de texto arbitrarios: el modelo codifica descripciones de etiquetas y compara con la imagen.
- Ajuste fino supervisado, linear probing y aprendizaje few-shot (documentado en el README de GitHub).
- Evaluación zero-shot a nivel de conjunto de datos.
- Codificación de imágenes y de texto en un espacio compartido (dual-encoder).
- Soporte de etiquetas desconocidas durante el entrenamiento (enmascarado de pérdida).
- No dispone de tool calling, razonamiento multi-paso, modo thinking, visión general fuera de retinografía, audio ni capacidades de agente.

## Casos de uso

- Cribado automatizado de retinopatía diabética: el modelo puede clasificar retinografías en categorías como "diabetic retinopathy", "glaucoma" o "amd" mediante zero-shot, usando descripciones textuales de las etiquetas, lo que facilita desplegar cribado sin reentrenar para cada nueva etiqueta.
- Investigación en oftalmología computacional: sirve como backbone preentrenado para ajuste fino en tareas específicas (segmentación de lesiones, graduación de severidad) con conjuntos pequeños, gracias a las representaciones DINOv2 y al preentrenamiento sobre 233.651 imágenes.
- Armonización de etiquetas entre conjuntos de datos: al unificar 182 anotaciones originales en 36 etiquetas, el modelo puede usarse para mapear y normalizar anotaciones heterogéneas de distintos repositorios en un espacio común.
- Evaluación few-shot en dominios con pocos datos: en entornos con pocas imágenes etiquetadas (por ejemplo, una nueva población o un nuevo equipo de captura), el modelo puede adaptarse con linear probing o few-shot en lugar de entrenar desde cero.
- Detección zero-shot de signos raros: para etiquetas con pocos ejemplos en el conjunto de entrenamiento, el modelo puede evaluarse en modo zero-shot usando descripciones textuales, sin necesidad de ejemplos etiquetados.
- Prototipado rápido de pipelines de triaje: con un checkpoint de 462 MB y una entrada de 224×224, el modelo puede ejecutarse en una GPU consumer para experimentos de triaje preliminar en investigación, antes de validar con modelos clínicos aprobados.
- Generación de embeddings para búsqueda y agrupamiento de retinografías: el codificador visual permite indexar imágenes y recuperar casos similares en un espacio latente, útil para curación de datasets.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes del artículo en revisión):

| Evaluación | AUC | F1 |
|---|---|---|
| 11 tareas de clasificación de enfermedades, media | 93,2 % | 65,3 % |
| Detección zero-shot de enfermedades, media | 89,8 % | 55,0 % |

No se han publicado resultados desglosados por tarea ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un checkpoint de 462 MB en FP32 y un ViT-B/14, la inferencia cabe holgadamente en GPUs consumer (estimación orientativa inferior a 2 GB en FP32, no confirmada por el autor).
- GPU recomendadas: el preentrenamiento se realizó en una NVIDIA A100; para inferencia no se especifican GPU recomendadas.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM (no confirmado por el autor).
- Opciones de despliegue: PyTorch con el código del repositorio de GitHub (`models.openeye`, `inference.load_openeye_checkpoint`); no se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Como referencia estructural, el modelo se apoya en `timm/vit_base_patch14_reg4_dinov2.lvd142m` (ViT-B/14 con registros, DINOv2) y en `sentence-transformers/all-MiniLM-L6-v2` (Sentence-BERT), pero no se ofrecen métricas comparativas frente a otros modelos fundacionales oftalmológicos.

## Limitaciones y advertencias

- No aprobado para diagnóstico clínico ni para decisiones de tratamiento; su uso previsto es exclusivamente de investigación en IA oftalmológica.
- Riesgo de alucinación y falsos positivos/negativos en clasificación: las salidas son sigmoides independientes y no probabilidades calibradas conjuntamente; el F1 medio (65,3 % en clasificación supervisada y 55,0 % en zero-shot) es notablemente inferior al AUC, lo que indica umbrales y precisión limitados.
- Sesgos potenciales derivados de la composición de los 37 conjuntos de datos de origen (poblaciones, equipos de captura y protocolos heterogéneos); no se documenta un análisis de sesgo.
- Limitación de idioma: las descripciones de etiquetas están en inglés; el rendimiento con prompts en otros idiomas no está documentado.
- Restricciones de licencia: el modelo es MIT, pero cada conjunto de datos de origen mantiene su propia licencia sobre las imágenes, lo que condiciona el uso comercial de los datos de entrenamiento.
- Entrada fija de 224×224 píxeles: puede perder detalle en lesiones pequeñas de retinografías de alta resolución.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; artículo en revisión, sin revisión por pares confirmada.
- No se documentan cuantizaciones ni formatos alternativos de despliegue, lo que limita su integración en stacks de inferencia optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/youngzhou12/OPENEye-FM
- Repositorio de código: https://github.com/yangzhou12/OPENEye-FM
- Lista de etiquetas: https://github.com/yangzhou12/OPENEye-FM/blob/main/labels/openeye_labels.json
- Modelo base visual: https://huggingface.co/timm/vit_base_patch14_reg4_dinov2.lvd142m
- Codificador de texto: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset de la imagen de ejemplo (IDRiD): https://idrid.grand-challenge.org/
- Artículo: en revisión (sin enlace disponible)
