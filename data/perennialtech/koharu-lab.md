# perennialtech/koharu-lab

## Resumen

koharu-lab es un repositorio consolidado de modelos publicados por el usuario perennialtech en Hugging Face, concebido como monorepo de pesos y artefactos auxiliares del proyecto koharu, una herramienta de edicion y restauracion de manga. No se trata de un modelo de lenguaje generativo al uso, sino de una coleccion de checkpoints, adaptadores y tensores organizados por subrutas: pesos de un generador de inpainting llamado `LaMaHaloGenerator`, un encoder preentrenado ConvNeXt-Small junto con features congeladas de VGG16 y fuentes japonesas de manga, y pesos archivados de un adaptador BF16 denominado `AnimaDualMaskLLLite` junto con shards opacos de latentes de un VAE de Qwen-Image.

El repositorio tiene un tamano de 55,5 GB y se distribuye bajo licencia MIT. La model card no declara pipeline, idiomas soportados ni parametros del modelo, y el contenido esta mayoritariamente orientado a la exportacion ONNX y TensorRT-RTX, que el autor mantiene en un repositorio separado (`8q0sb/koharu-onnx`). Por tanto, la informacion disponible es fundamentalmente estructural y de organizacion de artefactos, no de especificaciones de un transformer entrenado de extremo a extremo.

Su relevancia actual es limitada fuera del ecosistema koharu: resulta util para quienes quieran reproducir o auditar los pesos del pipeline de inpainting de manga, pero no constituye un modelo base comparable a los LLM o modelos multimodales publicados habitualmente. Cualquier evaluacion de capacidades generales debe hacerse con cautela, ya que la model card no proporciona informacion sobre el entrenamiento, los datos ni los benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repo contiene artefactos heterogeneos: `LaMaHaloGenerator`, ConvNeXt-Small, VGG16 congelado, `AnimaDualMaskLLLite` BF16) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE declarado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se mencionan pesos BF16 y exportaciones ONNX / TensorRT-RTX en repo separado |
| Idiomas soportados | no disponible (se incluyen 14 fuentes japonesas de manga en `pretrained-init`) |
| Licencia | MIT |
| Formato de pesos | no disponible de forma explicita; se citan checkpoints, bundles, adaptadores BF16, shards de latentes y exportaciones ONNX / TensorRT-RTX |

## Arquitectura y entrenamiento

La informacion disponible no describe una arquitectura unica, sino un conjunto de componentes. El subpath `manga-inpaint/runs/` contiene checkpoints de `LaMaHaloGenerator`, descritos como champion bundles con scorecards, lo que sugiere un proceso de seleccion de modelos por metricas internas. El subpath `manga-inpaint/pretrained-init/` incluye un encoder ConvNeXt-Small preentrenado en IN22k, features de VGG16 congeladas y 14 fuentes Open Font License de manga japones, lo que apunta a un pipeline de inpainting con inicializacion a partir de un backbone de vision y una perdida perceptual basada en VGG.

El subpath `archive/anima-decensor/` contiene pesos de adaptador BF16 `AnimaDualMaskLLLite` archivados en modo solo lectura, junto con shards opacos de latentes BF16 de un VAE de Qwen-Image. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o tecnicas de alineacion. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. Las exportaciones de produccion a ONNX y TensorRT-RTX se mantienen fuera de este repositorio, en `8q0sb/koharu-onnx`.

## Capacidades

- Inpainting de imagenes de manga: el repositorio incluye checkpoints de `LaMaHaloGenerator` orientados a rellenar regiones enmascaradas en paginas de manga.
- Extraccion de caracteristicas visuales: encoder ConvNeXt-Small preentrenado en IN22k y features VGG16 congeladas para perdidas perceptuales o tareas auxiliares.
- Procesamiento de texto japones en maquetacion: se incluyen 14 fuentes de manga con licencia OFL, utiles para renderizar texto sustituido en globos de dialogo.
- Adaptacion de latentes: el adaptador `AnimaDualMaskLLLite` en BF16 y los shards de latentes de VAE de Qwen-Image sugieren trabajo con espacios latentes para edicion o decensurado de imagenes.
- Exportacion a runtime: el ecosistema asociado contempla exportaciones ONNX y TensorRT-RTX para despliegue en produccion.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; solo se documentan recursos en japones.
- Capacidades especiales (thinking mode, vision, audio): no disponible; el unico dominio documentado es vision e inpainting.

## Casos de uso

- Restauracion de paginas de manga escaneadas: usar los checkpoints de `LaMaHaloGenerator` para rellenar zonas danadas o con ruido en escaneos, aprovechando que el modelo esta entrenado especificamente sobre este dominio.
- Traduccion y relettering de manga: combinar el inpainting de globos de dialogo con las 14 fuentes japonesas OFL incluidas para sustituir texto original por texto traducido manteniendo la estetica de la pagina.
- Limpieza de marcas de agua o anotaciones: el inpainting permite eliminar elementos superpuestos en ilustraciones monocromas o en color, un caso habitual en digitalizacion de archivos.
- Investigacion en inpainting con inicializacion preentrenada: el encoder ConvNeXt-Small IN22k y las features VGG16 congeladas sirven como punto de partida reproducible para experimentos academicos de restauracion de imagenes.
- Auditoria y reproduccion de pipelines: al estar consolidado en un monorepo con subrutas claras y licencia MIT, permite a equipos de ingenieria reconstruir el flujo completo de entrenamiento e inferencia del proyecto koharu.
- Despliegue en produccion con ONNX / TensorRT-RTX: aunque los artefactos de exportacion viven en `8q0sb/koharu-onnx`, este repositorio actua como fuente de verdad de los pesos que alimentan dichas exportaciones, util para integraciones en servicios de edicion de imagen.
- Edicion de latentes con VAE de Qwen-Image: los shards archivados permiten experimentar con manipulacion de representaciones latentes en pipelines multimodales, siempre que se respeten las condiciones de solo lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de scorecards y champion bundles en `manga-inpaint/runs/`, pero no se incluyen valores numericos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo (55,5 GB) incluye multiples artefactos y no refleja el peso de un unico modelo en memoria.
- GPU recomendadas: no disponible. El uso de TensorRT-RTX sugiere GPUs NVIDIA con soporte RTX, pero no se especifica modelo concreto.
- Compatibilidad con GPU de consumo: no disponible; depende del componente concreto que se cargue (el encoder ConvNeXt-Small es ligero, mientras que los shards de latentes y los bundles de inpainting pueden requerir mas memoria).
- Opciones de despliegue: exportaciones ONNX y TensorRT-RTX en `8q0sb/koharu-onnx`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefactos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| perennialtech/koharu-lab | no disponible | no disponible | Inpainting de manga y artefactos auxiliares | MIT | Hugging Face |
| 8q0sb/koharu-onnx | no disponible | no disponible | Exportaciones ONNX / TensorRT-RTX del mismo proyecto | no disponible | Hugging Face |
| LaMa (referencia de inpainting) | no disponible en esta ficha | no disponible | Inpainting general de imagenes | no disponible | Publico |
| Stable Diffusion Inpainting | no disponible en esta ficha | no disponible | Inpainting generativo | no disponible | Publico |

La comparacion con modelos de inpainting genericos es solo orientativa: koharu-lab esta especializado en manga y no se han publicado metricas que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card no declara pipeline, idiomas ni parametros, por lo que no es posible verificar el comportamiento del modelo sin inspeccionar los artefactos.
- El repositorio contiene multiples componentes heterogeneos; cargar el repo completo no equivale a cargar un modelo unico.
- Los shards de latentes y los pesos de `AnimaDualMaskLLLite` estan marcados como archivados y de solo lectura, sin garantia de mantenimiento futuro.
- No se documentan sesgos conocidos, pero al estar entrenado sobre manga japones, puede heredar sesgos estilisticos y culturales de ese corpus.
- Riesgo de alucinacion visual: como todo modelo de inpainting, puede generar contenido plausible pero incorrecto en regiones ambiguas.
- No se especifican restricciones adicionales a la licencia MIT, pero el uso de fuentes OFL y de pesos derivados de Qwen-Image puede estar sujeto a las licencias de esos componentes originales.
- No se documentan garantias de calidad en produccion ni procesos de evaluacion independientes.
- El proyecto parece de nicho y con nula traccion publica (0 descargas, 0 likes en el momento de la consulta), lo que reduce la probabilidad de soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/perennialtech/koharu-lab
- Repositorio GitHub del proyecto: https://github.com/perennialtech/koharu-lab
- Repositorio GitHub del runtime: https://github.com/perennialtech/koharu
- Exportaciones ONNX / TensorRT-RTX: https://huggingface.co/8q0sb/koharu-onnx
- Repo previo de runs de inpainting: https://huggingface.co/8q0sb/manga-inpaint-runs
- Repo previo de inicializacion preentrenada: https://huggingface.co/8q0sb/manga-inpaint-pretrained-init
- Repo previo de adaptador latente: https://huggingface.co/8q0sb/latent-inpaint-dit
- Repo previo de shards de latentes: https://huggingface.co/8q0sb/latent-inpaint-shards
