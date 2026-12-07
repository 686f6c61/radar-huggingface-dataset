# xiangjuntang/JoVox-64

## Resumen

JoVox-64 es un generador de estructuras voxelicas de 64³ condicionado por imagen, presentado en el articulo "JoVox: Joint Hierarchical Flow Matching for Lightweight Voxel Generation" (arXiv:2611.10690) por Xiangjun Tang, Jianqi Chen y Peter Wonka. No es un modelo de lenguaje: es un modelo de vision 3D que, a partir de una sola imagen RGB, produce una representacion volumetrica discreta de 64³ y, mediante un pipeline de posprocesado, una malla 3D exportable.

La innovacion central es un esquema de flow matching discreto que aprende la distribucion jerarquica conjunta de voxeles, generando todos los niveles de resolucion (4³, 16³ y 64³) con un unico modelo en lugar de encadenar varios generadores independientes. Esto mantiene el coste computacional bajo: el checkpoint principal pesa alrededor de 1.540 millones de parametros (12,3 GB en safetensors en fp32/bf16) y la condicion de imagen se codifica con un DINOv3 ViT-L/16 descargado por separado.

El modelo es relevante porque ofrece una alternativa ligera a los pipelines de image-to-3D basados en campos de radiancia o difusion latente, con resultados que superan a TRELLIS.2 en las metricas reportadas sobre 1000 objetos de Toys4k. Se distribuye con licencia Apache 2.0 y dos variantes de pesos: la evaluada en el paper y una version "Robust" menos sensible al tamano del objeto en la imagen de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching discreto sobre rejilla voxelica jerarquica (4³ → 16³ → 64³); condicion de imagen via DINOv3 ViT-L/16 |
| Parametros totales | 1.541.135.360 (checkpoint principal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo image-to-3D, no texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (+ config.yaml) |

## Arquitectura y entrenamiento

JoVox es un marco de flow matching discreto que modela la distribucion conjunta de voxeles a varias resoluciones. En lugar de entrenar generadores separados para cada nivel, un unico modelo aprende la transicion jerarquica 4³ → 16³ → 64³, lo que reduce el coste de generacion y mantiene coherencia entre escalas. La imagen de entrada se codifica con DINOv3 ViT-L/16 (facebook/dinov3-vitl16-pretrain-lvd1689m), que se descarga de forma independiente al checkpoint.

El entrenamiento utiliza los subconjuntos sketchfab, 3D-FUTURE, HSSD y ABO de TRELLIS-500K, con Toys4k reservado como conjunto de test. Las imagenes de entrenamiento se renderizaron desde puntos de vista aleatorios, pero con un rango limitado de tamano del objeto y sin aumento por recorte (crop augmentation). Esta decision explica la sensibilidad de la variante base al encuadre y motivo la publicacion de JoVox-64-Robust, entrenada para tolerar objetos de distinto tamano en la imagen. El checkpoint principal corresponde a los pesos del generador con media movil exponencial (EMA) evaluados en el paper.

## Capacidades

- Generacion de estructura voxelica 64³ a partir de una sola imagen RGB.
- Generacion jerarquica conjunta en un unico modelo: 4³, 16³ y 64³.
- Conversion a malla 3D mediante el pipeline `scripts/img2mesh.py` (etapas prep, voxel y mesh).
- Generacion controlada por semilla (`--seed`) para reproducibilidad.
- Variante Robust con mayor tolerancia al tamano del objeto en la imagen de entrada.
- No soporta tool calling, agentes, texto ni razonamiento multi-paso: su unica modalidad de entrada es imagen y su salida es geometria 3D.
- No dispone de capacidades multilingues ni de modo "thinking".

## Casos de uso

- Prototipado rapido de assets 3D: a partir de un render o una foto de un objeto, generar una malla voxelica en segundos para iterar sobre conceptos antes de modelar en alta calidad.
- Poblar escenas sinteticas para entrenamiento de perceptores 3D: el modelo produce geometria volumetrica a 64³ util como etiqueta o dato aumentado en pipelines de vision.
- Reconstruccion aproximada de objetos para realidad aumentada: la malla generada sirve como proxy de baja resolucion para colision y oclusion en visores moviles.
- Generacion de variantes de un objeto: con distintas semillas sobre la misma imagen se obtienen estructuras alternativas, util para exploracion de diseno.
- Previsualizacion en herramientas de e-commerce o catalogos: dada una foto de producto, generar una representacion 3D navegable sin escaneo dedicado.
- Benchmarking y ablaciones de metodos image-to-3D: al ser ligero (1,54 mil millones de parametros) y Apache 2.0, sirve como baseline reproducible frente a pipelines mas pesados.
- Integracion en pipelines de impresion 3D: la salida de malla puede remallarse y repararse para fabricacion aditiva de baja fidelidad.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 1000 objetos de Toys4k (condicionados por imagen):

| Metodo | CD_V ↓ | IoU ↑ | CD_shell ↓ | FID_N ↓ | Uni3D ↑ |
|---|---|---|---|---|---|
| TRELLIS.2 | 0,01250 | 0,4017 | 0,524e-3 | 33,3 | 0,3865 |
| JoVox | 0,01107 | 0,4158 | 0,407e-3 | 31,6 | 0,3868 |

JoVox mejora a TRELLIS.2 en todas las metricas reportadas: menor distancia Chamfer volumetrica (CD_V) y de cascara (CD_shell), mayor IoU, menor FID_N y Uni3D ligeramente superior. No se han publicado en la informacion disponible resultados de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint principal ocupa 12,3 GB en safetensors, por lo que en bf16/fp32 requiere al menos ese orden de memoria mas el codificador DINOv3 ViT-L/16.
- GPU recomendadas: no documentadas por el autor; por tamano del checkpoint, una GPU con 24 GB o mas (RTX 4090, A100 40/80 GB, H100) es un punto de partida razonable, aunque no confirmado.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y modelos con 24 GB o mas; no confirmado para tarjetas de 16 GB o menos.
- Opciones de despliegue: el autor proporciona `scripts/img2mesh.py` y el repositorio github.com/yuyujunjun/JoVox; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Contexto/condicion | Licencia | Resultado en Toys4k (CD_V ↓) |
|---|---|---|---|---|---|
| JoVox-64 | 1.541.135.360 | Voxeles 64³ + malla | Imagen (DINOv3) | Apache 2.0 | 0,01107 |
| TRELLIS.2 | no disponible | Malla/3D | Imagen | no disponible | 0,01250 |

No se dispone en la informacion proporcionada de datos de parametros, contexto ni licencia de TRELLIS.2 mas alla de los resultados comparativos. No se han encontrado otras alternativas comparables documentadas en la informacion disponible.

## Limitaciones y advertencias

- Sensibilidad al encuadre: la variante base se entreno con objetos dentro de un rango limitado de tamano y sin crop augmentation; si el objeto ocupa una fraccion muy distinta de la imagen, la calidad puede degradarse. El autor recomienda JoVox-64-Robust para imagenes propias.
- Resolucion limitada: la salida voxelica es de 64³, insuficiente para detalles finos; requiere remallado o refinado posterior para produccion de alta fidelidad.
- Dependencia externa: necesita descargar DINOv3 ViT-L/16 por separado, lo que anade pasos de configuracion y consumo de memoria.
- Sin modalidad de texto: no admite prompts en lenguaje natural ni tool calling; no es adecuado para tareas de NLP.
- Riesgo de alucinacion geometrica: como generador probabilistico, puede producir estructuras plausibles pero incorrectas respecto al objeto real, especialmente con oclusiones o vistas ambiguas.
- Sesgos de dominio: entrenado sobre TRELLIS-500K (sketchfab, 3D-FUTURE, HSSD, ABO); el rendimiento en categorias ausentes de ese corpus no esta caracterizado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento y de DINOv3 antes de desplegar en produccion.
- Adopcion limitada: 55 descargas y 13 likes en el momento de la consulta; ecosistema y soporte comunitario reducidos.

## Enlaces

- Hugging Face: https://huggingface.co/xiangjuntang/JoVox-64
- Demo (Hugging Face Space): https://huggingface.co/spaces/xiangjuntang/jovox-64
- Paper: https://arxiv.org/abs/2611.10690
- Codigo: https://github.com/yuyujunjun/JoVox
- Pagina del proyecto: https://yuyujunjun.github.io/Jovox-page/
- Codificador de condicion (DINOv3): https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
