# strangelab/ddcolor-paper-tiny-fp16-storage

## Resumen

DDColor Paper Tiny FP16 Storage es una versión compacta del checkpoint oficial DDColor Paper Tiny, un modelo de colorización automática de imágenes en escala de grises desarrollado originalmente en el marco del proyecto DDColor (piddnad). Esta variante, publicada por el usuario strangelab, no modifica la arquitectura ni el comportamiento de inferencia: únicamente almacena los pesos de las matrices en safetensors FP16, reduciendo el tamaño del repositorio de 220,4 MB a 110,5 MB. El modelo base es un transformer de colorización de 55.051.007 parámetros (aproximadamente 55 millones) que predice mapas de color plausibles para fotografías monocromas.

La relevancia de esta ficha es acotada pero práctica: se trata de un artefacto de empaquetado orientado a reducir el coste de descarga y almacenamiento, no de un modelo nuevo. El pipeline declarado es image-to-image y la licencia es Apache-2.0, heredada del checkpoint original. La inferencia se sigue ejecutando en FP32 sobre CPU con el cargador Python de DDColor, por lo que la ganancia de FP16 se limita al transporte y al disco, no al cómputo.

Es importante subrayar que este checkpoint no es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni dispone de ventana de contexto en el sentido de los LLM. Su única función es la colorización de imágenes. Cualquier evaluación debe hacerse en esos términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDColor (transformer de colorización image-to-image, checkpoint "paper tiny") |
| Parametros totales | 55.051.007 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | pesos de matrices en FP16 safetensors; inferencia en FP32 |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16 para pesos de matrices) |
| Tamano del repositorio | 0,1 GB (110,5 MB de pesos) |
| Pipeline | image-to-image |
| Modelo base | piddnad/ddcolor_paper_tiny |
| Relacion con el base | quantized (almacenamiento FP16) |

## Arquitectura y entrenamiento

El modelo base DDColor es una red de colorización basada en transformer que toma una imagen en escala de grises y produce una versión coloreada, siguiendo el enfoque presentado en el paper del proyecto DDColor. La variante "paper tiny" es la configuración reducida del modelo, con unos 55 millones de parámetros. Esta publicación concreta no aporta información sobre el dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si se aplicaron etapas de refinamiento o ajuste fino; esos detalles corresponden al checkpoint original piddnad/ddcolor_paper_tiny y no se incluyen en la model card de esta variante.

La única modificación técnica documentada es la conversión de los pesos de las matrices a FP16 en safetensors, conservando la configuración original. El autor verifica la fidelidad del resultado comparando 24 composites en color de Prokudin-Gorskii (Library of Congress) convertidos a escala de grises: en todas las imágenes, al menos el 99,96 % de los píxeles de salida quedaron dentro de una unidad CIEDE2000 respecto al modelo Tiny original. Es decir, la cuantización de almacenamiento introduce una desviación de color prácticamente despreciable en ese panel de prueba. No se documentan innovaciones como decodificación especulativa ni atención lineal, porque no aplican a este tipo de modelo.

## Capacidades

- Colorización de imágenes en escala de grises a color (image-to-image).
- Predicción de colores plausibles para fotografías monocromas, no recuperación del color real original.
- Compatible con el cargador Python oficial de DDColor mediante el flag `--model_name` apuntando a una carpeta local.
- Ejecución en CPU con el pipeline estándar en FP32.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión multimodal de entrada/salida textual, audio ni otras capacidades generales.
- No es compatible con el selector de checkpoints fijo de ComfyUI-DDColor, que usa un formato de fichero distinto.

## Casos de uso

- Restauración de archivo fotográfico: digitalizar y colorear colecciones históricas en blanco y negro (por ejemplo, fondos tipo Prokudin-Gorskii) con un checkpoint ligero que reduce el espacio de almacenamiento en servidores de preservación digital.
- Prototipado rápido en local: probar pipelines de colorización en un portátil sin GPU, ya que el modelo corre en CPU con el CLI oficial y ocupa solo 110,5 MB en disco.
- Previsualización en herramientas de edición: integrar el modelo en un flujo de edición de imágenes para ofrecer una propuesta de color automática antes del retoque manual.
- Empaquetado en contenedores o imágenes Docker: al reducir el tamaño del artefacto a la mitad, simplifica el despliegue en entornos con límites estrictos de tamaño de imagen.
- Docencia y demostraciones: explicar técnicas de colorización con un checkpoint pequeño y de descarga rápida en talleres o cursos.
- Investigación comparativa: usar esta variante como referencia de bajo coste para medir el impacto de la cuantización de almacenamiento frente al checkpoint original, dado el criterio de verificación CIEDE2000 documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica aportada es la verificación de fidelidad frente al modelo original: en 24 imágenes de prueba, al menos el 99,96 % de los píxeles quedaron dentro de una unidad CIEDE2000 respecto al checkpoint Tiny estándar. No hay datos de MMLU, HumanEval, GSM8K ni métricas de colorización tipo PSNR, SSIM o FID en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 55 millones de parámetros y ejecución en FP32, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna sirve; no se especifican modelos concretos en la información disponible.
- Cabe en GPU consumer: sí, con margen amplio (el checkpoint pesa 110,5 MB y el cómputo es en FP32).
- Ejecución en CPU: soportada y documentada por el autor mediante el CLI oficial de DDColor.
- Opciones de despliegue: CLI Python oficial de DDColor (`scripts/infer.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). ComfyUI-DDColor no es compatible con este formato de checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|
| strangelab/ddcolor-paper-tiny-fp16-storage | 55.051.007 | safetensors FP16, 110,5 MB | Apache-2.0 | Variante de almacenamiento del Tiny oficial |
| piddnad/ddcolor_paper_tiny | 55.051.007 (misma arquitectura) | checkpoint original, 220,4 MB | Apache-2.0 | Modelo base; inferencia equivalente en FP32 |
| Otros modelos de colorización | no disponible | no disponible | no disponible | No se aportan datos comparativos en la información disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts conversacionales.
- La colorización es plausible, no fiel al color original; el propio autor advierte que DDColor predice colores verosímiles para entradas monocromas.
- La ganancia de FP16 afecta solo al almacenamiento y a la descarga; el cómputo sigue en FP32, por lo que no hay mejora de velocidad ni de memoria en inferencia.
- La verificación se limita a 24 imágenes de un panel concreto; no garantiza equivalencia exacta en todos los dominios de imagen.
- Incompatibilidad con el selector de checkpoints de ComfyUI-DDColor por diferencia de formato.
- Riesgo de sesgos y alucinaciones cromáticas: al inferir color, puede producir tonos cultural o históricamente incorrectos en retratos, uniformes o escenas con contexto específico.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de atribución del proyecto DDColor original.
- Para producción, validar el resultado visual con revisión humana, especialmente en aplicaciones de archivo o patrimoniales.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/ddcolor-paper-tiny-fp16-storage
- Modelo base: https://huggingface.co/piddnad/ddcolor_paper_tiny
- Repositorio DDColor (commit referenciado): https://github.com/piddnad/DDColor/tree/2adb63f2656ac41cbdf7b894cddd94121a3faf13
- Checkpoint original (árbol referenciado): https://huggingface.co/piddnad/ddcolor_paper_tiny/tree/cf9fd99c1d7472689ec7413441c1b799a51866a3
