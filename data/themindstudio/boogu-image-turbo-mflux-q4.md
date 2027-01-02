# themindstudio/boogu-image-turbo-mflux-q4

## Resumen

Boogu Image Turbo (4-bit MLX) es una cuantización de 4 bits del modelo de generación de imágenes Boogu-Image-0.1-Turbo, empaquetada en formato MLX para su ejecución local en Apple Silicon (M1–M4/M5). El repositorio lo publica themindstudio como espejo verificado del paquete de mflux-community, manteniendo la licencia Apache 2.0 del modelo original de Boogu. El modelo base es un generador text-to-image de aproximadamente 10.000 millones de parámetros, destilado con DMD para producir imágenes en 8 pasos de muestreo.

La relevancia de esta variante radica en su tamaño: el repositorio ocupa 11,3 GB, lo que permite ejecutar un modelo de 10B en un Mac con memoria unificada, algo inviable con los pesos en precisión completa. Incluye soporte nativo de tipografía en inglés y chino, un punto diferencial frente a generadores centrados solo en inglés. La librería declarada es mlx y el pipeline text-to-image.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión text-to-image, destilado DMD) |
| Parámetros totales | ~10B (según la model card: "10B DMD-distilled 8-step photographic model") |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (q4, formato MLX) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (tipo de backbone, número de capas, mecanismo de atención ni tamaño de latentes). Lo que sí se indica es que se trata de un modelo de difusión para text-to-image de unos 10.000 millones de parámetros, destilado mediante DMD (Distribution Matching Distillation) para reducir el número de pasos de inferencia a 8, lo que lo sitúa en la categoría de modelos "turbo" rápidos. La model card lo describe como un modelo fotográfico ("photographic model") con renderizado nativo de tipografía en inglés y chino.

No hay datos disponibles sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO u otra fase de alineamiento. Esta variante concreta es una cuantización a 4 bits del modelo original Boogu/Boogu-Image-0.1-Turbo, realizada en el ecosistema mflux y empaquetada para MLX; no se documenta el método exacto de cuantización (por ejemplo, si es group-wise o con calibración).

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en 8 pasos de muestreo.
- Renderizado de tipografía en inglés y chino, con soporte nativo de texto dentro de la imagen generada.
- Estilo fotográfico, según la descripción del autor.
- Ejecución local en Apple Silicon mediante MLX, sin conexión a servicios en la nube.
- Integración con la aplicación de escritorio MindCraft Studio mediante instalación desde su biblioteca de modelos o importación remota por Repo ID.
- No se documentan capacidades de edición de imagen, inpainting, control de estructura (ControlNet), tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generación de imágenes en local en un Mac: el modelo se ejecuta íntegramente en Apple Silicon con 11,3 GB de pesos en 4 bits, lo que permite crear imágenes sin depender de APIs externas ni de suscripciones, útil en entornos con requisitos de privacidad.
- Creación de carteles y materiales con texto en inglés o chino: el soporte nativo de tipografía en ambos idiomas lo hace adecuado para prototipar piezas gráficas con titulares o etiquetas sin una fase posterior de composición.
- Prototipado rápido de conceptos visuales: con 8 pasos de muestreo, la latencia por imagen es baja en comparación con modelos de difusión de 20–50 pasos, lo que acelera la iteración sobre prompts en diseño de producto o marketing.
- Flujos de trabajo en un lienzo infinito: la integración con MindCraft Studio permite generar y colocar imágenes sobre un canvas, un caso orientado a ilustradores y diseñadores que construyen tableros de ideas.
- Generación de activos para aplicaciones bilingües (inglés/chino): equipos que desarrollan producto para mercados anglófonos y sinófonos pueden producir variantes localizadas de una misma pieza cambiando el prompt.
- Evaluación e investigación de cuantizaciones en Apple Silicon: el repositorio sirve como referencia para medir el impacto de la cuantización a 4 bits en un modelo de 10B sobre hardware de consumo, comparando contra el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos en 4 bits ocupan 11,3 GB; hay que añadir la memoria de activaciones y del codificador de texto, por lo que se recomienda un Mac con al menos 16 GB de memoria unificada y, para mayor margen, 24 GB o más.
- GPU recomendadas: Apple Silicon de la familia M1 a M4/M5, según la model card ("verified for macOS Apple Silicon (M1–M4 / M5)").
- Compatibilidad con GPU de consumo: no está pensado para GPU NVIDIA; el formato MLX es específico de Apple Silicon. No se documenta soporte en RTX 4090 u otras GPUs de consumo.
- Opciones de despliegue: librería MLX en macOS, la aplicación MindCraft Studio (Mac App Store) y, presumiblemente, el ecosistema mflux del que procede el paquete. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo está destilado para 8 pasos, lo que reduce el coste de inferencia frente a modelos de difusión estándar, pero no se publican tiempos concretos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| themindstudio/boogu-image-turbo-mflux-q4 | ~10B (4 bits) | no disponible | MLX / Apple Silicon | apache-2.0 | Hugging Face (espejo) |
| Boogu/Boogu-Image-0.1-Turbo (base) | ~10B | no disponible | no disponible | no disponible | Hugging Face |
| mflux-community/boogu-image-turbo-mflux-q4 | ~10B (4 bits) | no disponible | MLX / Apple Silicon | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas de otros fabricantes en la información proporcionada, por lo que no es posible una comparativa de rendimiento con modelos de la misma categoría.

## Limitaciones y advertencias

- Es una cuantización a 4 bits: cabe esperar pérdida de fidelidad frente al modelo base en precisión completa, aunque no se documenta la magnitud de la degradación.
- Solo se declaran los idiomas inglés y chino; el comportamiento con prompts en castellano u otros idiomas no está garantizado.
- No hay información sobre sesgos del modelo base ni sobre la composición de su dataset de entrenamiento.
- Riesgo de alucinación visual y de errores en la tipografía generada: la model card no publica tasas de acierto en renderizado de texto.
- Restricciones de licencia: se conserva Apache 2.0 del upstream, pero la propia model card advierte de revisar los términos del modelo original antes de un uso comercial.
- El paquete está orientado exclusivamente a macOS con Apple Silicon; no es portable a otros entornos sin reconversión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, publicado el 2 de enero de 2027: es un espejo reciente sin validación comunitaria independiente.
- La model card incluye enlaces promocionales a una aplicación de pago y a documentación del autor; conviene tratarlos como material comercial y no como documentación técnica neutral.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/themindstudio/boogu-image-turbo-mflux-q4
- Modelo base: https://huggingface.co/Boogu/Boogu-Image-0.1-Turbo
- Paquete de origen: https://huggingface.co/mflux-community/boogu-image-turbo-mflux-q4
- Aplicación MindCraft Studio (Mac App Store): https://apps.apple.com/app/id6756837590?ct=hf_boogu_q4&mt=12
- Sitio de MindCraft: https://themindstudio.cc/mindcraft?utm_source=huggingface&utm_medium=model_card&utm_campaign=boogu_image_turbo_q4
- Guía de prompts: https://themindstudio.cc/mindcraft/docs/tutorial/prompt-guide-boogu-image-turbo?utm_source=huggingface&utm_medium=model_card&utm_campaign=boogu_image_turbo_q4
