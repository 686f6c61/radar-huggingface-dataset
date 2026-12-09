# sculptors-community/IDOL

## Resumen

IDOL es un modelo de conversión de imagen a 3D que transforma una única fotografía de un objeto en una representación de Gaussian splatting tridimensional. Lo desarrolla el equipo de speridlabs, y esta ficha concreta corresponde a una conversión de layout publicada por la comunidad sculptors-community para el ecosistema de la librería sculptors. No se trata de un modelo nuevo, sino de los mismos pesos del original reorganizados en una carpeta de pipeline con un índice que nombra cada componente.

La arquitectura combina un transformer de flujo que desruidiza 8.192 tokens latentes más un token de cámara, condicionado por características de imagen extraídas con DINOv3 ViT-H+/16 y por el VAE de FLUX.2. Después, un decodificador de octree coloca puntos de anclaje y un decodificador gaussiano convierte cada ancla en 32 gaussianas. El resultado es un activo 3D exportable a formato PLY, útil para prototipado rápido, generación de contenido y pipelines de modelado asistido.

Su relevancia actual radica en que reproduce el comportamiento del modelo original bit a bit en CUDA sobre cinco entradas de prueba, incluidos los sorteos aleatorios, y empaqueta todo en una estructura lista para consumir desde la librería sculptors. El repositorio ocupa 2,7 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flujo (flow matching) + decodificador de octree + decodificador gaussiano; VAE de FLUX.2 como codificador de imagen |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa 8.192 tokens latentes mas un token de camara |
| Tipos de cuantizacion | no disponible; el pipeline se ejecuta en bfloat16 |
| Idiomas soportados | no disponible (modelo de imagen a 3D, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de generación por flow matching. Un transformer desruidiza 8.192 tokens latentes junto con un token de cámara, condicionado por los tokens de imagen que producen DINOv3 ViT-H+/16 y el encoder del VAE de FLUX.2. A continuación, un decodificador de octree determina la posición de los puntos de anclaje y un decodificador gaussiano expande cada ancla en 32 gaussianas 3D. La segmentación del objeto se apoya en BiRefNet, que se carga desde su propio repositorio.

Esta conversión no aporta entrenamiento nuevo: reutiliza los pesos originales de speridlabs/idol sin modificarlos y solo cambia su organización en subcarpetas (transformer, octree_decoder, gaussian_decoder, vae, image_processor, scheduler) más un archivo sculptors_index.json. El VAE incluido procede de FLUX.2-klein-4B y equivale tensor a tensor al VAE de FLUX.2-dev que menciona el original en bfloat16. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de activos 3D con representación de Gaussian splatting a partir de una sola imagen de un objeto.
- Estimación implícita de la cámara mediante un token de cámara dedicado en el proceso de desruidizado.
- Segmentación automática del objeto de interés mediante BiRefNet antes de la reconstrucción.
- Exportación del resultado a formato PLY para su uso en visores y herramientas de renderizado gaussianos.
- Reproducibilidad determinista: una semilla en el generador de CUDA produce el mismo resultado que el modelo original con la misma semilla.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades lingüísticas; es un modelo puramente visual-3D.
- No dispone de modo de pensamiento, visión general, audio ni otras modalidades más allá de la entrada de imagen.

## Casos de uso

- Prototipado rápido de activos 3D: un diseñador fotografía un objeto y obtiene en una sola pasada un archivo PLY con gaussianas para evaluar volumen, silueta y color antes de modelar en detalle.
- Generación de contenido para videojuegos y realidad aumentada: el pipeline produce representaciones gaussianas ligeras que pueden integrarse en escenas 3D existentes sin pasar por un modelado manual completo.
- Catalogación y digitalización de producto: a partir de fotos de catálogo se generan reconstrucciones 3D para fichas de e-commerce o visores web, aprovechando la segmentación automática con BiRefNet.
- Investigación en visión 3D: sirve como referencia reproducible para comparar métodos de image-to-3D, ya que el repositorio garantiza equivalencia bit a bit con el modelo original en CUDA.
- Docencia y divulgación: el ejemplo de uso incluido en la model card permite montar demostraciones mínimas con pocas líneas de código sobre GPU consumer.
- Integración en herramientas de escultura digital: la estructura de carpetas y el índice de sculptors facilitan conectar el modelo a pipelines propios de la librería y automatizar la exportación de mallas gaussianas.
- Pruebas de regresión en producción: al ser determinista con semilla, puede usarse para validar que actualizaciones de infraestructura no alteran las salidas del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio pesa 2,7 GB en bfloat16 y hay que sumar DINOv3 ViT-H+/16, BiRefNet y las activaciones del transformer sobre 8.192 tokens latentes, por lo que se recomienda al menos 16-24 GB de VRAM.
- GPU recomendadas: A100 o H100 para ejecución cómoda; RTX 4090 como opción consumer de gama alta.
- Cabe en GPU consumer: probablemente en RTX 4090 y modelos con 24 GB o más; en tarjetas de 8-12 GB no hay datos que confirmen que quepa.
- Opciones de despliegue: la librería sculptors (Pipeline.from_pretrained) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el original compila el transformer en CUDA, lo que desplaza los latentes finales un 1,6% respecto a su ejecución eager.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sculptors-community/IDOL | Image-to-3D con Gaussian splatting | no disponible | 8.192 tokens latentes | Apache-2.0 | Hugging Face |
| speridlabs/idol | Image-to-3D con Gaussian splatting | no disponible | 8.192 tokens latentes | Apache-2.0 | Hugging Face |
| Otros modelos image-to-3D | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es una conversión de layout, no un modelo nuevo: cualquier mérito del modelo corresponde a los autores originales de speridlabs/idol.
- Depende de DINOv3 ViT-H+/16, que está sujeto a su propia licencia y es un repositorio con acceso restringido; hay que aceptar su licencia en su página antes de usarlo.
- Requiere descargar por separado DINOv3 y BiRefNet desde sus repositorios, lo que añade pasos de configuración y posibles fallos en producción.
- No hay información sobre sesgos del modelo; al trabajar con imágenes, puede heredar sesgos de los datos de entrenamiento originales en cuanto a objetos, materiales o iluminación.
- Riesgo de alucinación geométrica: al generar 3D a partir de una sola vista, las partes ocultas del objeto se infieren y pueden no corresponder con la realidad.
- No hay datos publicados de benchmarks ni de rendimiento en producción, lo que dificulta evaluar su calidad frente a alternativas.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar también las licencias de DINOv3 y del VAE de FLUX.2-klein-4B antes de desplegar.
- El modelo no procesa texto ni lenguaje, por lo que no sirve para tareas de NLP ni de razonamiento simbólico.

## Enlaces

- Hugging Face: https://huggingface.co/sculptors-community/IDOL
- Modelo original: https://huggingface.co/speridlabs/idol
- DINOv3 ViT-H+/16: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- BiRefNet: https://huggingface.co/ZhengPeng7/BiRefNet
- VAE de FLUX.2-klein-4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
