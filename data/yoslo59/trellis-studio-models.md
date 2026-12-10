# Yoslo59/TRELLIS-Studio-models

## Resumen

TRELLIS-Studio-models es un repositorio de pesos publicado por el usuario Yoslo59 que empaqueta el codificador de imagen DINOv3 ViT-H+/16 de Meta, utilizado por la herramienta TRELLIS Studio como componente de condicionamiento visual para su modulo Direct3D V3. No se trata de un modelo de lenguaje ni de un modelo generativo completo, sino de un encoder de vision congelado que transforma imagenes de entrada en representaciones de caracteristicas que alimentan un pipeline externo de generacion 3D. Los ficheros son identicos a los del paquete oficial de Meta en Transformers, en la revision `c807c9eeea853df70aec4069e6f56b28ddc82acc`.

El interes practico del repositorio es acotado: sirve para quien necesite reproducir el entorno exacto de TRELLIS Studio o quiera descargar el encoder DINOv3 ViT-H+/16 empaquetado con su configuracion y preprocesador en un unico snapshot. El peso del checkpoint es de aproximadamente 3,36 GB en safetensors, lo que corresponde a un ViT-H de unos 840 millones de parametros en precision de 32 bits. No se publican datos de rendimiento, idiomas ni pipeline en la informacion disponible.

Conviene subrayar que este repositorio no documenta el modelo TRELLIS en si, ni su decodificador 3D, ni el pipeline de generacion. Solo contiene el encoder visual y su licencia. Cualquier evaluacion del sistema completo debe hacerse contra el proyecto TRELLIS Studio original, no contra este snapshot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-H+/16) DINOv3 |
| Parametros totales | aproximadamente 840 millones (inferido del tamano del checkpoint de 3,36 GB en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (encoder de imagenes, sin contexto textual) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repositorio) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | DINOv3 License (license: other, license_name: dinov3) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,4 GB |
| Modelo base | facebook/dinov3-vith16plus-pretrain-lvd1689m |
| Libreria | transformers |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

El componente incluido es el encoder de vision DINOv3 ViT-H+/16 de Meta, un transformer de vision con parches de 16x16 y variante H+ (aproximadamente 840 millones de parametros). DINOv3 se entrena con auto-supervision sobre un corpus de imagenes a gran escala (LVD-1689M segun el identificador del checkpoint base) y produce representaciones densas de alta calidad para tareas de vision por computador como clasificacion, segmentacion y correspondencia. El checkpoint aqui distribuido es el preentrenamiento base, sin cabezas de tarea especificas.

TRELLIS Studio utiliza este encoder para condicionar su modulo Direct3D V3 sobre imagenes de entrada: el encoder extrae caracteristicas visuales que se inyectan en el pipeline de generacion 3D. No hay informacion sobre fine-tuning adicional, RLHF, DPO ni tecnicas de decodificacion especulativa en la model card. Los ficheros se declaran sin cambios respecto al paquete oficial de Meta, por lo que el entrenamiento y las innovaciones tecnicas son los del DINOv3 original, no los de este repositorio.

## Capacidades

- Extraccion de caracteristicas visuales densas a partir de imagenes de entrada mediante un ViT-H+/16.
- Soporte de clasificacion, segmentacion y tareas de vision por computador derivadas, segun las capacidades del DINOv3 base.
- Condicionamiento visual para el pipeline Direct3D V3 de TRELLIS Studio.
- Compatibilidad con la libreria transformers y con endpoints compatibles (tag `endpoints_compatible`).
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso ni agentes.
- No soporta procesamiento de lenguaje ni capacidades multilingues.
- No incluye modo thinking, vision generativa, audio ni modulos de decodificacion.

## Casos de uso

- Reproduccion del entorno de TRELLIS Studio: descargar el snapshot exacto del encoder para garantizar que el pipeline Direct3D V3 recibe las mismas caracteristicas visuales que en la configuracion de referencia del autor.
- Extraccion de embeddings de imagen para busqueda visual: usar el encoder para indexar un catalogo de imagenes y recuperar similares por distancia en el espacio de caracteristicas, aprovechando la calidad de las representaciones DINOv3.
- Segmentacion semantica asistida: alimentar el encoder con imagenes y reutilizar los mapas de caracteristicas como entrada a cabezas de segmentacion ligeras entrenadas por el equipo.
- Condicionamiento de generacion 3D a partir de una sola imagen: integrar el encoder en un pipeline propio que genere mallas o nubes de puntos a partir de una fotografia, replicando el uso que hace TRELLIS Studio.
- Preprocesado en pipelines de vision industrial: extraer caracteristicas de imagenes de inspeccion para alimentar clasificadores de defectos sin reentrenar el backbone.
- Base para fine-tuning en dominios especificos: partir del ViT-H+/16 preentrenado y ajustar cabezas o capas superiores para tareas de vision medicas, satelitales o de documentos.
- Evaluacion comparativa de encoders: usar el checkpoint como referencia DINOv3 en experimentos de representacion visual frente a otros backbones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,4 GB solo para los pesos, mas activaciones; en la practica se recomienda al menos 6-8 GB para lotes pequenos.
- VRAM estimada en fp16/bf16: en torno a 1,7-2 GB para los pesos, mas activaciones; alrededor de 4 GB en total para inferencia por imagen.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para throughput alto; RTX 3090, RTX 4080 o RTX 4070 Ti para uso en estacion de trabajo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en fp16; en fp32 conviene disponer de 12 GB o mas.
- Opciones de despliegue: transformers con PyTorch; exportacion a ONNX o TensorRT para produccion; integracion en pipelines propios de TRELLIS Studio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TRELLIS-Studio-models (DINOv3 ViT-H+/16) | aprox. 840 M | no aplica (vision) | DINOv3 License | Hugging Face, snapshot de 3,4 GB |
| facebook/dinov3-vith16plus-pretrain-lvd1689m | aprox. 840 M | no aplica (vision) | DINOv3 License | Hugging Face, repo oficial de Meta |
| DINOv2 ViT-H/14 | aprox. 630 M | no aplica (vision) | Apache 2.0 | Hugging Face, repo oficial de Meta |
| CLIP ViT-L/14 | aprox. 430 M | 77 tokens de texto | MIT | Hugging Face, repo oficial de OpenAI |

La comparativa se limita a encoders de vision porque el repositorio no contiene un modelo de lenguaje. Frente a DINOv2, DINOv3 mejora las representaciones densas y el rendimiento en segmentacion, pero su licencia es mas restrictiva que la Apache 2.0 de DINOv2. Frente a CLIP, DINOv3 no ofrece alineamiento texto-imagen, por lo que no sirve para tareas de recuperacion multimodal sin un adaptador adicional.

## Limitaciones y advertencias

- El repositorio no contiene un modelo generativo completo: solo el encoder visual; no debe evaluarse como si fuera TRELLIS ni Direct3D V3.
- No se publican datos de sesgos, alucinacion ni evaluaciones de robustez para este snapshot.
- La licencia DINOv3 es distinta de las licencias permisivas habituales; conviene revisar `LICENSE.md` antes de cualquier uso comercial o redistribucion.
- El uso comercial puede estar sujeto a condiciones especificas de la DINOv3 License; no se detallan en la model card.
- El checkpoint esta en fp32 y no se ofrecen variantes cuantizadas en el repositorio.
- No hay informacion sobre idiomas porque el modelo no procesa texto.
- El autor del repositorio no es el desarrollador original del modelo; la trazabilidad apunta a Meta y al proyecto DINOv3.
- El tag `endpoints_compatible` sugiere despliegue en infraestructura de Hugging Face, pero no se documentan requisitos ni latencias.
- No se garantiza soporte a largo plazo del snapshot por parte del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yoslo59/TRELLIS-Studio-models
- Modelo base en Hugging Face: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Model card original del checkpoint base: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m/blob/c807c9eeea853df70aec4069e6f56b28ddc82acc/README.md
- Proyecto DINOv3 en GitHub: https://github.com/facebookresearch/dinov3
- Licencia DINOv3 (referenciada en el repositorio): LICENSE.md dentro del snapshot
