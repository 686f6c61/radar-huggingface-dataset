# radomski-dev/critterboard-european-insects

## Resumen

Critterboard European Insects es un clasificador de imágenes basado en Vision Transformer (ViT-S/16, 22 millones de parámetros) desarrollado por Krzysztof Radomski para la aplicación Critterboard, un juego de colección de insectos de código abierto que identifica insectos en el teléfono sin conexión. El modelo distingue 1.004 especies (930 insectos y 74 arañas y otros arácnidos), en su mayoría las más observadas en Europa, etiquetadas con su nombre en latín.

El modelo parte de la arquitectura ViT-S/16 de Google (AugReg, preentrenada en ImageNet-21k y ajustada en ImageNet-1k) y se ha afinado con 248.378 fotografías de iNaturalist, todas con licencia CC0 o CC BY 4.0. Incluye una versión exportada a ExecuTorch con XNNPACK para inferencia en dispositivo (móvil) y una versión estándar en safetensors para `timm`. Su relevancia radica en ser un modelo pequeño, de licencia permisiva (Apache 2.0) y optimizado para ejecución local en móvil, orientado a aplicaciones de biodiversidad y entomología ciudadana.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/16), parche 16×16, imagen de entrada 256×256 |
| Parametros totales | 22.075.244 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantizacion | fp32 (versión ExecuTorch/XNNPACK); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (etiquetas de clase en latín) |
| Licencia | Apache 2.0 (con atribución obligatoria mediante NOTICE) |
| Formato de pesos | safetensors (timm) y .pte (ExecuTorch) |

## Arquitectura y entrenamiento

El modelo es un ViT-S/16 (Vision Transformer Small, parche de 16×16) de Google, inicializado desde `timm/vit_small_patch16_224.augreg_in21k_ft_in1k`. Se afinó en varias etapas sobre 248.378 fotografías de iNaturalist de 1.004 clases, todas con licencia CC0 o CC BY 4.0. En las dos últimas épocas, a 256 píxeles, la mitad de las imágenes se pegaron en pequeño sobre fondos de plantas CC0 y se degradaron con desenfoque, ruido y compresión JPEG para simular recortes de fotos de teléfono.

La innovación principal es ese aumento de datos orientado a la captura real en móvil: la versión anterior, sin este paso, obtenía un 82,8 % en fotos limpias pero solo un 22,6 % en insectos pequeños recortados. La versión actual sube esa última cifra al 46,0 % (top-1) en insectos pequeños recortados. El modelo se exportó también a ExecuTorch con XNNPACK en fp32 (entrada 1×3×256×256 normalizada con media y desviación de ImageNet).

## Capacidades

- Clasificación de imágenes en 1.004 clases de insectos y arácnidos europeos (930 insectos, 74 arañas y otros arácnidos), con nombres en latín.
- Inferencia en dispositivo mediante ExecuTorch (XNNPACK), pensada para funcionar sin conexión en iOS y Android.
- Integración directa con `timm` mediante `timm.create_model` y transformaciones estándar de ImageNet.
- Devuelve logits por clase; el usuario aplica softmax y top-k para obtener las especies más probables.
- No dispone de clase "desconocido": siempre asigna una especie.
- No soporta tool calling, agentes, visión generativa ni razonamiento multimodal; es exclusivamente un clasificador de imágenes.

## Casos de uso

- Aplicaciones de identificación de insectos en móvil sin conexión: el modelo se ejecuta localmente con ExecuTorch y clasifica una foto recortada del insecto en 1.004 especies europeas, lo que permite funcionar en campo sin red.
- Juegos y apps de ciencia ciudadana: Critterboard lo usa para reconocer insectos y gamificar la observación, aprovechando su tamaño reducido (22 M de parámetros) y su licencia Apache 2.0.
- Preclasificación en pipelines de biodiversidad: filtrar y etiquetar automáticamente fotos de iNaturalist u otros repositorios antes de la revisión humana, usando las etiquetas en latín y los CSV de taxones incluidos.
- Educación y entomología divulgativa: identificar especies comunes europeas en materiales didácticos o apps escolares, con la advertencia de que las identificaciones deben verificarse.
- Prototipado rápido de clasificadores de fauna: al estar disponible en `timm`, sirve como base para fine-tuning en subconjuntos regionales o taxones concretos.
- Monitorización de biodiversidad en campo: combinado con un recorte cuadrado alrededor del insecto, permite registrar avistamientos en zonas sin cobertura, aunque con menor fiabilidad en insectos pequeños.

## Benchmarks y rendimiento

| Prueba | Top-1 | Top-3 |
|---|---|---|
| Fotos limpias de iNaturalist (24.595) | 82,4 % | 92,7 % |
| Foto simulada de móvil, insecto grande, recortado | 81,2 % | 90,0 % |
| Foto simulada de móvil, insecto grande, posición desconocida | 78,4 % | 89,0 % |
| Foto simulada de móvil, insecto pequeño, recortado | 46,0 % | 59,6 % |
| Foto simulada de móvil, insecto pequeño, posición desconocida | 33,8 % | 44,0 % |

Todas las cifras se midieron sobre el archivo `.pte`. Las fotos simuladas son 500 imágenes de prueba (una por especie) pegadas sobre fondos de plantas; "posición desconocida" corresponde a la búsqueda propia de la app, que prueba varios recortes y los combina. El mismo generador se usó en entrenamiento, por lo que estos números favorecen al modelo, y no se ha evaluado sobre un conjunto etiquetado de fotos reales de móvil.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 22 M de parámetros en fp32, el modelo ocupa del orden de decenas de MB de pesos, apto para cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060/4090; también funciona en CPU y en móvil vía ExecuTorch.
- Cabe en GPU consumer y en dispositivos móviles (versión `.pte` con XNNPACK).
- Opciones de despliegue: `timm` con PyTorch, ExecuTorch (XNNPACK) para móvil; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Critterboard European Insects (ViT-S/16) | 22 M | Imagen 256×256 | Top-1 82,4 % en fotos limpias; 46,0 % en insectos pequeños recortados | Apache 2.0 | Hugging Face + ExecuTorch |
| timm/vit_small_patch16_224.augreg_in21k_ft_in1k (base) | 22 M | Imagen 224×224 | Clasificación ImageNet-1k (1.000 clases genéricas) | Apache 2.0 | Hugging Face / timm |
| Otros clasificadores de insectos basados en iNaturalist | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables específicos de insectos europeos en la información proporcionada.

## Limitaciones y advertencias

- Siempre devuelve una especie: no existe clase "desconocido", por lo que una puntuación baja debe interpretarse como "no sé".
- Confunde especies parecidas, especialmente pulgones pequeños, hormigas *Lasius*, arañas domésticas, mariposas blancas y avispas *Vespula*.
- Clases raras con pocos datos (mosca de la fruta, chinche de la cama, pulgón verde del melocotonero, hormiga faraón) tienen peor rendimiento.
- Es un modelo europeo: no se esperan resultados útiles fuera de Europa.
- No debe usarse para decisiones de seguridad (peligrosidad de una picadura o necesidad de tratamiento).
- Una identificación no es un registro verificado; conviene revisarla antes de añadirla a bases de biodiversidad.
- El rendimiento en fotos limpias puede estar sobreestimado: 6.971 de las 24.599 fotos de la lista de prueba se usaron en la primera etapa de entrenamiento, y no se ha medido el impacto.
- Licencia Apache 2.0 con atribución obligatoria (mantener NOTICE); dos advertencias comerciales: los pesos base de Google se entrenaron en ImageNet, cuyos términos limitan el uso a investigación no comercial, y las licencias de las fotos de iNaturalist las declara el usuario, por lo que puede haber etiquetas erróneas.

## Enlaces

- Hugging Face: https://huggingface.co/radomski-dev/critterboard-european-insects
- Repositorio de código y entrenamiento: https://github.com/krzysztofradomski/critterboard/tree/main/training/vision
- Aplicación Critterboard: https://critterboard.app
- Modelo base: https://huggingface.co/timm/vit_small_patch16_224.augreg_in21k_ft_in1k
