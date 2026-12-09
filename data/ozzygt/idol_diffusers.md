# OzzyGT/idol_diffusers

## Resumen

Idol Diffusers es una conversión al ecosistema Diffusers del modelo speridlabs/idol, un sistema de generación de 3D Gaussian splats a partir de una única imagen. Lo publica el usuario OzzyGT en Hugging Face y su función es transformar una imagen preparada (1024x1024, objeto recortado con margen y compuesto sobre fondo negro) en un conjunto de gaussianas 3D activadas (posiciones, colores, escalas, rotaciones y opacidades) junto con la cámara de entrada predicha. El repositorio contiene únicamente pesos y configuraciones: el denoiser, el decodificador de octree, el decodificador de gaussianas y sus dos codificadores de imagen (DINOv3 y el VAE de FLUX.2).

El modelo se apoya en tres componentes base: speridlabs/idol como modelo principal, facebook/dinov3-vith16plus-pretrain-lvd1689m como codificador de imagen y black-forest-labs/FLUX.2-klein-4B para el VAE. El total de parámetros en safetensors es de 370.550.677, con un repositorio de 4,5 GB. La relevancia actual radica en que permite generar representaciones 3D Gaussian splatting con un pipeline estándar de Diffusers (`ModularPipeline`), lo que facilita integrarlo en flujos de trabajo existentes sin depender de código propietario.

La licencia es compuesta (`idol-with-third-party-components`): los pesos de Idol son Apache-2.0, el codificador DINOv3 tiene su propia licencia y el VAE de FLUX.2 es Apache-2.0 sin modificar. El modelo solo declara soporte para inglés y está pensado para investigación y experimentación con reconstrucción 3D monocular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline modular de difusion para image-to-3D: denoiser, decodificador de octree, decodificador de gaussianas, codificador DINOv3 y VAE de FLUX.2 |
| Parametros totales | 370.550.677 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | bfloat16 (pesos del codificador DINOv3 almacenados en bfloat16); otras cuantizaciones no disponibles |
| Idiomas soportados | en |
| Licencia | idol-with-third-party-components (Idol: Apache-2.0; DINOv3: licencia DINOv3; FLUX.2 VAE: Apache-2.0) |
| Formato de pesos | safetensors, diffusers |
| Tamano del repo | 4,5 GB |
| Pipeline | image-to-3d |
| Libreria | diffusers (>= 0.42.1), transformers (5.14.1), accelerate (>= 1.14) |
| Salida | Gaussianas 3D activadas (posiciones, colores, escalas, rotaciones, opacidades) y camara de entrada predicha |

## Arquitectura y entrenamiento

El modelo es un pipeline modular de difusión para generación de 3D Gaussian splats a partir de una sola imagen. La arquitectura combina un denoiser de difusión, un decodificador de octree que estructura el espacio 3D de forma jerárquica, un decodificador de gaussianas que produce los parámetros finales de cada splat y dos codificadores de imagen: DINOv3 (ViT-H/16+) para extraer características visuales y el VAE de FLUX.2 para la codificación latente. El pipeline se ejecuta mediante `ModularPipeline` de Diffusers con los bloques personalizados de `OzzyGT/idol_custom_blocks`, que incluyen el código del modelo y cargan los pesos desde este repositorio.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens o imágenes utilizadas, ni sobre si hubo fases de RLHF o DPO (no aplicables en un modelo de generación 3D). La model card remite a la model card original de speridlabs/idol y al repositorio Idol SDK para los detalles de entrenamiento. La innovación técnica destacable es la integración de un pipeline de difusión modular con decodificación jerárquica por octree para producir directamente gaussianas 3D renderizables, y la exposición del resultado como tensores de gaussianas más la cámara predicha en lugar de un archivo cerrado.

## Capacidades

- Generación de 3D Gaussian splats a partir de una única imagen de entrada (image-to-3D).
- Predicción de la cámara de entrada junto con las gaussianas.
- Salida de gaussianas activadas con posiciones, colores, escalas, rotaciones y opacidades.
- Conversión a archivo `.ply` estándar de 3DGS mediante la receta de diffusers-recipes, compatible con visores de Gaussian splatting.
- Uso de DINOv3 como codificador de imagen para extraer características visuales robustas.
- Uso del VAE de FLUX.2 para codificación latente de la imagen de entrada.
- Ejecución en bfloat16 sobre GPU CUDA mediante `ModularPipeline`.
- Soporte de semilla manual para reproducibilidad (por ejemplo, seed 42).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo generativo de imagen a 3D, no un modelo de lenguaje.
- Capacidades multilingües: no aplica; solo declara inglés.

## Casos de uso

- Reconstrucción 3D monocular para prototipado: a partir de una foto de un objeto recortado sobre fondo negro se obtiene un conjunto de gaussianas renderizable en un visor 3DGS, útil para validar ideas de producto antes de modelar en CAD.
- Generación de assets para videojuegos y realidad aumentada: el pipeline produce gaussianas que pueden exportarse a `.ply` y cargarse en motores o visores compatibles con Gaussian splatting, acelerando la creación de props 3D.
- Captura de objetos para catálogos de e-commerce: con una sola imagen preparada (1024x1024, objeto recortado con margen) se genera una representación 3D navegable que puede mostrarse en fichas de producto.
- Investigación en visión 3D: el modelo expone gaussianas y cámara predicha como tensores, lo que permite analizar la calidad de la reconstrucción, comparar decodificadores de octree y estudiar la calibración de cámara en pipelines de difusión.
- Integración en flujos de Diffusers existentes: al usar `ModularPipeline`, se puede encadenar con otros bloques de Diffusers para experimentar con preprocesado, postprocesado o renderizado dentro del mismo ecosistema.
- Docencia y demostraciones de Gaussian splatting: el ejemplo reproducible con seed 42 y 50 pasos (262.144 gaussianas) sirve para ilustrar el funcionamiento de la difusión aplicada a 3D en cursos y talleres.
- Generación de contenido para animación turntable: el resultado se puede renderizar en una vuelta de 360 grados, como muestra el vídeo de la model card, para presentaciones o material promocional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 4,5 GB y el pipeline se ejecuta en bfloat16, por lo que se requiere una GPU con memoria suficiente para cargar todos los componentes (denoiser, decodificadores, DINOv3 y VAE de FLUX.2). Como referencia orientativa, se recomienda un mínimo de 16 GB de VRAM, aunque el dato exacto no está publicado.
- GPU recomendadas: no disponible. Por el tamaño y el uso de bfloat16, se espera que funcione en GPUs de gama alta tipo A100, H100 o RTX 4090, pero el autor no especifica modelos concretos.
- ¿Cabe en GPU de consumo? No confirmado. El tamaño del repo (4,5 GB) sugiere que podría caber en GPUs de consumo con 16 GB o más, pero no hay confirmación oficial.
- Opciones de despliegue: Diffusers con `ModularPipeline` y los bloques `OzzyGT/idol_custom_blocks` (con `trust_remote_code=True`); exportación a `.ply` mediante la receta de diffusers-recipes. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. La model card indica 50 pasos y 262.144 gaussianas para el ejemplo, pero no publica tiempos de ejecución.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni comparativas con otros modelos de image-to-3D o de generación de Gaussian splats, por lo que no es posible establecer una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Requiere una imagen preparada específicamente: 1024x1024, objeto recortado con margen y compuesto sobre fondo negro. Imágenes sin este preprocesado pueden degradar la calidad del resultado.
- El pipeline devuelve tensores de gaussianas y cámara, no un archivo listo para usar; para obtener un `.ply` hay que aplicar la receta externa de diffusers-recipes.
- Uso de `trust_remote_code=True`: ejecuta código Python descargado del Hub (los bloques de `OzzyGT/idol_custom_blocks`). Solo debe usarse con repositorios de confianza y revisando el código antes.
- Licencia compuesta: los pesos de Idol son Apache-2.0, pero el codificador DINOv3 tiene su propia licencia y el VAE de FLUX.2 es Apache-2.0. Es necesario revisar el archivo NOTICE antes de un uso comercial.
- Solo declara soporte para inglés en los metadatos; no hay información sobre sesgos lingüísticos o culturales.
- Riesgo de alucinación geométrica: como modelo generativo, puede producir geometrías plausibles pero incorrectas en objetos con oclusiones, superficies reflectantes o estructuras finas.
- Sin datos publicados de benchmarks, latencia ni VRAM mínima, lo que dificulta evaluar su idoneidad en producción.
- El modelo está pensado para investigación y experimentación; no se documentan garantías de robustez en entornos de producción.
- Dependencia de versiones concretas de librerías (diffusers 0.42.1, transformers 5.14.1, accelerate >= 1.14), lo que puede complicar la integración en stacks existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OzzyGT/idol_diffusers
- Modelo original: https://huggingface.co/speridlabs/idol
- Repositorio Idol SDK: https://github.com/speridlabs/idol-sdk
- Bloques personalizados de Diffusers: https://huggingface.co/OzzyGT/idol_custom_blocks
- Receta para exportar a `.ply`: https://github.com/asomoza/diffusers-recipes/blob/main/models/idol/scripts/base_example.py
- Codificador DINOv3: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- VAE de FLUX.2: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Licencia: https://huggingface.co/OzzyGT/idol_diffusers/blob/main/LICENSE
- Aviso de licencias de terceros: https://huggingface.co/OzzyGT/idol_diffusers/blob/main/NOTICE
- Licencia DINOv3: https://huggingface.co/OzzyGT/idol_diffusers/blob/main/LICENSE_DINOv3
