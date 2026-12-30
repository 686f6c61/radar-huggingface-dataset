# Yiming-M/PAVE

## Resumen

PAVE es una familia de encoders de vision por transformer (ViT-B/8) para representacion de imagenes medicas, desarrollada por Yiming-M y construida sobre DINOv3. El repositorio publica tres checkpoints de una sola modalidad —`pave_ct` (TC), `pave_xray` (radiografia) y `pave_us` (ecografia)—, cada uno con 85.199.616 parametros, entrenados mediante aprendizaje autosupervisado durante 20.000 actualizaciones y exportados como profesor EMA (media movil exponencial).

El modelo no genera texto ni responde instrucciones: es un extractor de caracteristicas que produce un embedding global de 768 dimensiones y mapas densos de 768 x 28 x 28 para entradas de 224 x 224 pixeles. Su relevancia radica en ofrecer representaciones preentrenadas especificas por modalidad que sirven como base para clasificacion, segmentacion, recuperacion o entrenamiento posterior con etiquetas escasas, un patron habitual en imagen medica donde el etiquetado supervisado es costoso.

La licencia es la DINOv3 License (distinta de Apache-2.0, que solo cubre el codigo original de PAVE), con restricciones especificas de atribucion y redistribucion. La model card declara explicitamente uso de investigacion y advierte de que los encoders no han sido validados clinicamente para uso diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/8 (base, patch 8) derivado de `timm/vit_base_patch16_dinov3.lvd1689m`, con cabezas de embedding global y features densas |
| Parametros totales | 85.199.616 por encoder (19,5 M fijos + resto, sin datos desglosados; el dato indicado es el total por checkpoint) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica; entrada de imagen de 224 x 224 pixeles, salida densa de 28 x 28 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin versiones GGUF/INT8 publicadas) |
| Idiomas soportados | No aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | DINOv3 License (`dinov3-license`, "other"); codigo PAVE bajo Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), tres ficheros: `pave_ct/model.safetensors`, `pave_xray/model.safetensors`, `pave_us/model.safetensors`; tamano total del repo 1,0 GB |

## Arquitectura y entrenamiento

PAVE emplea un ViT-B/8 como tronco, es decir, un transformer de vision con patch de 8 x 8 pixeles que sobre una entrada de 224 x 224 produce una rejilla de 28 x 28 tokens. El checkpoint publicado corresponde al profesor EMA tras 20.000 actualizaciones autosupervisadas, un esquema propio de la familia DINO (aprendizaje autosupervisado por destilacion estudiante-profesor con media movil exponencial) y heredado de DINOv3. La salida del modelo se expone en dos ramas: `global_embedding` de forma [1, 768] y `dense_features` de forma [1, 768, 28, 28].

Existen tres encoders independientes, uno por modalidad (TC, radiografia y ecografia), en lugar de un unico modelo multimodal. La documentacion del repositorio menciona ademas un split de entrenamiento conjunto para ecografia, distinto del split de una sola modalidad publicado aqui, lo que indica que PAVE tambien contempla variantes multimodales no incluidas en este repositorio. No se especifican en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset, el uso de datos etiquetados, ni si hubo etapas de ajuste supervisado o refuerzo; la model card remite a la guia de datos del repositorio de GitHub para las fuentes.

## Capacidades

- Extraccion de caracteristicas de imagenes medicas en tres modalidades: tomografia computarizada, radiografia y ecografia.
- Representacion global por imagen (vector de 768 dimensiones) apta para clasificacion, recuperacion por similitud y clustering.
- Representacion densa por token (768 x 28 x 28) apta para tareas localizadas como segmentacion o deteccion con cabezas ligeras.
- Aprendizaje autosupervisado: los pesos son un punto de partida para ajuste fino con pocas etiquetas.
- Inferencia en CPU y GPU mediante PyTorch (`load_model(..., device="cpu")` y `torch.inference_mode()`).
- Procesamiento de volumenes de TC mediante el ejemplo de volumenes del repositorio.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes, vision-lenguaje ni capacidades multilingues.

## Casos de uso

- Clasificacion de patologias con pocas etiquetas: congelar el encoder y entrenar una regresion logistica o una cabeza MLP sobre el embedding global de 768 dimensiones; reduce la necesidad de anotaciones frente a entrenar desde cero.
- Segmentacion semantica de estructuras en TC: usar `dense_features` (768 x 28 x 28) como entrada de un decoder ligero tipo U-Net o FPN, aprovechando que la rejilla de 28 x 28 conserva informacion espacial.
- Recuperacion de casos similares (case-based retrieval): indexar los embeddings globales de una base de estudios y recuperar los vecinos mas cercanos para apoyar la revision de un radiologo o para construir conjuntos de entrenamiento activo.
- Preetiquetado y anotacion asistida: proyectar los features densos sobre imagenes de radiografia o ecografia para proponer mascaras iniciales que un especialista corrige, acelerando la creacion de datasets.
- Control de calidad y agrupamiento de estudios: detectar lotes anomalos (por ejemplo, estudios con normalizacion incorrecta o modalidad mal etiquetada) mediante distancias en el espacio de embeddings.
- Investigacion en representaciones multimodales: combinar los tres encoders (TC, rayos X, ecografia) para estudiar transferencia entre modalidades o construir un espacio comun de representacion.
- Integracion en pipelines de investigacion reproducibles: el modelo se carga con `huggingface_hub` y la libreria `pave`, por lo que puede insertarse en un pipeline de PyTorch existente sin servidor de inferencia adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de clasificacion, segmentacion ni comparaciones numericas con otros encoders medicos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 1,0 GB y cada encoder tiene 85,2 M de parametros; en FP32 el peso ronda los 340 MB por checkpoint, por lo que la inferencia cabe con holgura en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el ejemplo oficial funciona en CPU. Para procesar lotes grandes o volumenes de TC, se recomienda una GPU de 8 GB o superior (RTX 3060/4060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer, e incluso en CPU para imagenes individuales de 224 x 224.
- Opciones de despliegue: PyTorch nativo con la libreria `pave` del repositorio de GitHub; no se publican pesos GGUF ni integraciones con llama.cpp, Ollama, vLLM o TGI (estas herramientas estan orientadas a modelos de lenguaje y no estan documentadas para este modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| PAVE (Yiming-M) | 85,2 M (ViT-B/8) | Imagen medica: TC, rayos X, ecografia (224 x 224) | DINOv3 License | Hugging Face, 1,0 GB, 0 descargas |
| DINOv3 ViT-B/16 (`timm/vit_base_patch16_dinov3.lvd1689m`) | No disponible en la informacion | Imagen natural, uso general | DINOv3 License | Sistema `timm` |
| Encoders medicos especificos por modalidad | No disponible | Imagen medica | No disponible | No disponible |

La comparacion cuantitativa con alternativas medicas (por ejemplo, encoders especializados en TC o radiografia) no esta disponible: la model card no aporta metricas ni referencias comparativas. Respecto al modelo base de DINOv3, PAVE cambia el patch de 16 a 8 y se especializa por modalidad.

## Limitaciones y advertencias

- Uso previsto de investigacion: la model card indica que estos encoders no han sido validados clinicamente para uso diagnostico.
- Licencia DINOv3: no es Apache-2.0. Al redistribuir materiales cubiertos hay que incluir el acuerdo de licencia y mostrar de forma destacada el texto "Built with DINOv3"; las publicaciones deben citar DINOv3. Conviene revisar los terminos completos antes de cualquier uso comercial.
- Requiere normalizacion especifica por modalidad: las entradas deben preprocesarse segun la guia del repositorio; usar normalizacion generica de ImageNet puede degradar las caracteristicas.
- Entrada fija de 224 x 224: las imagenes de mayor resolucion deben redimensionarse, lo que puede perder detalle en lesiones pequenas, especialmente en TC.
- Discrepancia en el split de ecografia: la model card advierte de que el split de una sola modalidad de ecografia difiere del split de entrenamiento conjunto, algo a tener en cuenta al comparar resultados.
- Solo 20.000 actualizaciones autosupervisadas y ausencia de metricas publicadas: no hay evidencia en la informacion disponible sobre el rendimiento final frente a alternativas.
- Riesgo de sesgo y de alucinacion: al ser un extractor de caracteristicas sin salida textual, no hay alucinacion en sentido generativo, pero si riesgo de sesgos heredados de los datos de entrenamiento, cuya composicion no se detalla.
- Adopcion practicamente nula: 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay comunidad ni soporte contrastado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yiming-M/PAVE
- Repositorio de GitHub: https://github.com/Yiming-M/PAVE
- Instalacion: https://github.com/Yiming-M/PAVE#installation
- Guia de datos: https://github.com/Yiming-M/PAVE/blob/main/docs/data.md
- Preparacion de entradas: https://github.com/Yiming-M/PAVE#preparing-inputs
- Ejemplo de volumenes: https://github.com/Yiming-M/PAVE#volumes
- Pesos PAVE-CT: https://huggingface.co/Yiming-M/PAVE/resolve/main/pave_ct/model.safetensors
- Pesos PAVE-XRay: https://huggingface.co/Yiming-M/PAVE/resolve/main/pave_xray/model.safetensors
- Pesos PAVE-US: https://huggingface.co/Yiming-M/PAVE/resolve/main/pave_us/model.safetensors
- Model card PAVE-CT: https://huggingface.co/Yiming-M/PAVE/blob/main/pave_ct/README.md
- Model card PAVE-XRay: https://huggingface.co/Yiming-M/PAVE/blob/main/pave_xray/README.md
- Model card PAVE-US: https://huggingface.co/Yiming-M/PAVE/blob/main/pave_us/README.md
- Licencia en el repositorio: https://huggingface.co/Yiming-M/PAVE/blob/main/LICENSE.md
- DINOv3 License: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Licencia del codigo PAVE (Apache-2.0): https://github.com/Yiming-M/PAVE/blob/main/LICENSE
