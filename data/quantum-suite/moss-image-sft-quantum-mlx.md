# quantum-suite/MOSS-Image-SFT-Quantum-MLX

## Resumen

MOSS-Image-SFT-Quantum-MLX es una conversión cuantizada del checkpoint SFT del modelo de generación de imágenes texto-a-imagen MOSS-Image, desarrollado por el equipo OpenMOSS (MOSI.AI). El repositorio, publicado por el usuario independiente quantum-suite, ofrece los pesos adaptados al framework MLX de Apple para su ejecución en silicio de Apple, en tres precisiones distintas (8, 6 y 4 bits). No se trata de un lanzamiento oficial de OpenMOSS, sino de una conversión de los pesos originales con el conversor Quantum Image Studio.

El modelo resuelve la generación de imágenes a partir de descripciones textuales mediante una arquitectura de difusión con un transformer (DiT) como componente generativo y un codificador de texto como componente de condicionamiento. La conversión a MLX busca hacer viable la inferencia local en equipos con Apple Silicon, reduciendo el peso del DiT y del codificador de texto mediante cuantización afín por grupos de 64, manteniendo el VAE en fp32 sin modificar.

La relevancia actual de esta ficha radica en que permite ejecutar un modelo de difusión de gran tamano en memoria unificada de 24 GB, algo imposible con los pesos originales en bfloat16. El repositorio completo ocupa 35,6 GB, pero cada variante descarga entre 9 y 15 GB según precisión, lo que facilita el despliegue en portátiles y equipos de sobremesa con chip M-series.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión con transformer (DiT) y codificador de texto; VAE compartido |
| Parametros totales | No disponible (pesos DiT: 5,40 GB en q8; codificador de texto: 9,39 GB en q8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits, 6 bits y 4 bits (cuantización afín MLX, group size 64); VAE en fp32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, empaquetado uint32 con escalas y sesgos bfloat16) |

## Arquitectura y entrenamiento

El modelo subyacente, MOSS-Image, emplea una arquitectura de difusión en la que un transformer (DiT) actúa como red generativa y un codificador de texto proporciona el condicionamiento semántico. El VAE, compartido entre todas las variantes y conservado en fp32 sin cambios respecto al original, se encarga de la codificación y decodificación entre el espacio de píxeles y el espacio latente. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card no los detalla.

La conversión realizada por quantum-suite aplica cuantización afín MLX a cada peso 2-D cuya dimensión de entrada sea divisible por 64, con group size 64, empaquetando los pesos en uint32 y anadiendo escalas y sesgos en bfloat16. Se eliminaron del codificador de texto la torre de visión y la cabeza lm_head, innecesarias para generación de imágenes, y del DiT se descartó el buffer rope.bands, que el motor recalcula. Los pesos se re-fragmentaron en shards distintos a los originales. No hubo entrenamiento, fine-tuning ni mezcla de pesos; el VAE, el tokenizer y los archivos config.json son idénticos byte a byte a los originales, verificado por SHA-256.

## Capacidades

- Generación de imágenes texto-a-imagen: produce imágenes de 512×512 píxeles a partir de descripciones textuales, según la validación de humo realizada por el autor.
- Condicionamiento textual mediante codificador de texto dedicado, sin torre de visión ni cabeza de lenguaje.
- Ejecución en Apple Silicon mediante MLX, con tres niveles de cuantización para ajustar el uso de memoria.
- No soporta tool calling ni function calling: es un modelo de difusión, no un modelo de lenguaje.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible (la model card no especifica idiomas).
- No dispone de modo thinking, visión de entrada ni audio.

## Casos de uso

- Generación de ilustraciones para prototipado rápido en equipos Mac: un desarrollador puede ejecutar la variante q4 (9,06 GB de descarga) en un portátil con 24 GB de memoria unificada para generar bocetos visuales a partir de descripciones textuales durante el diseno de interfaces.
- Creación de assets para videojuegos indie en flujos locales: el modelo permite generar imágenes de referencia de personajes, entornos o iconos sin depender de servicios en la nube, aprovechando la licencia Apache 2.0 para uso comercial.
- Pruebas de concepto de pipelines texto-a-imagen en investigación: el investigador puede comparar el comportamiento de las variantes q8, q6 y q4 sobre el mismo prompt para estudiar el impacto de la cuantización en la calidad visual, aunque el autor no publica evaluación de calidad.
- Generación de contenido para maquetas y presentaciones: la variante q8 (15,06 GB) ofrece la mayor fidelidad de pesos y puede integrarse en herramientas internas de generación de imágenes para documentos y demos.
- Despliegue en entornos educativos con hardware Apple: al requerir 24 GB de memoria unificada y no necesitar GPU dedicada, el modelo es adecuado para talleres y cursos sobre difusión y cuantización en aulas con Macs.
- Integración en la aplicación Quantum Image Studio: los archivos están pensados para cargarse a través del almacén de modelos compartido de esta aplicación, lo que permite a los usuarios de Quantum Suite generar imágenes sin gestionar manualmente los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una prueba de humo (smoke test) en la que cada variante generó una imagen de 512×512, sin evaluación de calidad publicada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 24 GB recomendados para las tres variantes según el autor.
- Descarga por variante: q8 15,06 GB, q6 12,06 GB, q4 9,06 GB (incluye VAE y tokenizer compartidos).
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o superior (chips M-series); no está pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple con 24 GB de memoria unificada; no se indica compatibilidad con GPUs dedicadas.
- Opciones de despliegue: exclusivamente mediante Quantum Image Studio (parte de Quantum Suite) a través de su almacén de modelos compartido; no es compatible directamente con PyTorch, diffusers, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MOSS-Image-SFT-Quantum-MLX | No disponible (DiT 5,40 GB q8) | No disponible | Apache 2.0 | Hugging Face (quantum-suite) | Cuantizado para MLX, solo Apple Silicon |
| OpenMOSS-Team/MOSS-Image-SFT | No disponible | No disponible | Apache 2.0 | Hugging Face (OpenMOSS) | Pesos originales en bfloat16, para PyTorch/diffusers |
| Otros modelos texto-a-imagen | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- No es un lanzamiento oficial de OpenMOSS ni de MOSI.AI: los pesos han sido convertidos por un tercero (quantum-suite) y cualquier problema de calidad o comportamiento debe atribuirse a la conversión, no al modelo original.
- Solo funciona con Quantum Image Studio y MLX; no es compatible con PyTorch, diffusers ni otras herramientas estándar de generación de imágenes.
- La cuantización a 6 y 4 bits puede degradar la calidad visual respecto a los pesos originales en bfloat16; el autor no publica ninguna evaluación de calidad que lo cuantifique.
- Riesgo de sesgos y alucinaciones visuales: no se documentan en la model card, pero son inherentes a los modelos de difusión entrenados con datos web a gran escala.
- Idiomas soportados no especificados: se desconoce si el codificador de texto maneja idiomas distintos del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de atribución y la declaración de cambios incluidos en el archivo NOTICE.
- El repositorio no incluye model_index.json, scheduler, archivos de pipeline Python ni assets de demostración, por lo que no puede usarse como un pipeline completo de diffusers.
- La validación se limita a una imagen de 512×512 por variante; no hay garantías sobre comportamiento en otras resoluciones o prompts complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quantum-suite/MOSS-Image-SFT-Quantum-MLX
- Modelo base original: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Repositorio GitHub de MOSS-Image: https://github.com/OpenMOSS/MOSS-Image
- Paper técnico (arXiv 2610.23374): https://arxiv.org/abs/2610.23374
- Conversor Quantum Image Studio: https://github.com/exalandru/Quantum-Image-Studio
