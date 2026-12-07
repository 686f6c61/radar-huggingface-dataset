# Rin247/Wan2.2-A14B-Diffusers

## Resumen

Wan2.2-A14B-Diffusers es un paquete de pesos cuantizados del modelo de generación de vídeo Wan-AI/Wan2.2-A14B, publicado por el usuario Rin247 bajo el marco de trabajo que el autor denomina MECHA Forge. El modelo base es un generador de vídeo de tipo Mixture of Experts (MoE) con dos ramas de ruido (high noise y low noise), capaz de producir vídeo tanto a partir de texto (T2V) como a partir de imagen (I2V). Esta publicación no introduce un modelo nuevo, sino que redistribuye el modelo original en formatos cuantizados para reducir los requisitos de memoria.

La relevancia de este paquete radica en que el repositorio original de Wan 2.2 A14B es muy pesado (el repo ocupa 212,8 GB), de modo que las versiones cuantizadas en FP8, INT8, FP4 e INT4 facilitan su despliegue en hardware más modesto. El paquete incluye el denoiser (transformer con ramas high/low noise para I2V y T2V), el text encoder umt5-xxl compartido, el VAE, además de conectores, scheduler, tokenizer y processor, todo en formato diffusers.

Es importante señalar que se trata de una cuantización de terceros (relación "quantized" respecto al modelo base), no de una publicación oficial de Wan-AI, y que la información disponible sobre licencia, idiomas y benchmarks es escasa o inexistente en la model card proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo con Mixture of Experts (MoE) de dos ramas de ruido (high noise / low noise); transformer + text encoder umt5-xxl + VAE |
| Parámetros totales | 14B (según la denominación A14B del modelo base) |
| Parámetros activos | no disponible (el modelo base se denomina A14B, pero no se detalla el reparto de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8, INT8, FP4 (VAE en FP8), INT4 (VAE en INT8) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo base Wan-AI/Wan2.2-A14B es un generador de vídeo basado en difusión que emplea una arquitectura Mixture of Experts con dos ramas de ruido diferenciadas: una para ruido alto (high noise) y otra para ruido bajo (low noise). Cada variante (I2V y T2V) dispone de su propio transformer con ambas ramas. El pipeline se completa con un text encoder umt5-xxl compartido entre las variantes de imagen a vídeo y de texto a vídeo, y un VAE que también se comparte entre formatos de cuantización (FP4 reutiliza el VAE en FP8 e INT4 reutiliza el VAE en INT8).

Esta publicación concreta no aporta información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas de alineación). La model card únicamente describe el proceso de cuantización weight-only llevado a cabo en el MECHA Forge, que genera cuatro variantes (FP8, INT8, FP4, INT4) del denoiser, text encoder y VAE. Los parámetros de inferencia recomendados por el autor son 40 pasos de muestreo, escala de guía (CFG) de 5,0 y resolución de 480P o 720P.

## Capacidades

- Generación de vídeo a partir de texto (T2V): produce clips de vídeo a partir de descripciones textuales detalladas.
- Generación de vídeo a partir de imagen (I2V): anima una imagen de entrada siguiendo instrucciones de texto.
- Control de estética y composición mediante prompts detallados (estilo fotografía de moda, escenas candid, paisajes, etc.).
- Soporte de resoluciones de 480P y 720P.
- Generación con control de ruido mediante la arquitectura MoE de dos ramas.
- No se dispone de información sobre tool calling, function calling, capacidades de agente ni razonamiento multi-paso (no aplicables a un modelo de generación de vídeo).
- Capacidades multilingües: no disponible (el text encoder umt5-xxl es multilingüe por diseño, pero la model card no lo detalla).
- No se documentan capacidades de visión, audio ni modo de razonamiento (thinking).

## Casos de uso

- Generación de vídeo publicitario a partir de texto: el modelo permite crear clips promocionales de 480P o 720P describiendo la escena, el producto y el estilo visual, lo que resulta adecuado para prototipado rápido de creatividades.
- Animación de imágenes fijas para redes sociales: con la variante I2V se puede dar movimiento a fotografías o ilustraciones, útil para contenido de marketing y presentaciones.
- Previsualización de escenas cinematográficas: guionistas y directores pueden generar storyboards animados a partir de descripciones textuales antes de rodar.
- Creación de fondos y b-roll para edición de vídeo: generación de paisajes y escenas de ambiente (por ejemplo, skyline nocturno) que se integran en montajes.
- Prototipado de moda y diseño de producto: la variante T2V permite generar vídeos de estilo editorial con prompts de fotografía de moda, útil para catálogos y campañas.
- Investigación en generación de vídeo: el paquete cuantizado facilita experimentar con el modelo en entornos con recursos limitados de GPU, comparando el efecto de distintas cuantizaciones (FP8, INT8, FP4, INT4) sobre la calidad final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo completo ocupa 212,8 GB, pero las variantes cuantizadas reducen el peso del denoiser, text encoder y VAE; el tamaño por variante no se detalla en la model card.
- GPU recomendadas: no disponible en la información proporcionada. Dado el tamaño del modelo base (14B) y el uso de un text encoder umt5-xxl, se requiere hardware de gama alta, pero no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? no disponible. Las cuantizaciones INT4 y FP4 están orientadas a reducir memoria, pero no se confirma compatibilidad con GPU de consumo.
- Opciones de despliegue: el paquete está en formato diffusers (librería diffusers), por lo que el despliegue natural es mediante la librería diffusers de Hugging Face. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wan2.2-A14B-Diffusers (esta ficha) | 14B (A14B) | no disponible | no disponible | Hugging Face (Rin247) | Cuantización de terceros en FP8/INT8/FP4/INT4 |
| Wan-AI/Wan2.2-A14B (base) | 14B (A14B) | no disponible | no disponible | Hugging Face (Wan-AI) | Modelo original sin cuantizar, repo de gran tamaño |
| Alternativas de generación de vídeo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar con otras alternativas de generación de vídeo (por ejemplo, otros modelos T2V/I2V) en términos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Se trata de una cuantización de terceros (Rin247), no de una publicación oficial de Wan-AI; la calidad puede diferir de la del modelo base, especialmente en las variantes INT4 y FP4.
- La model card no especifica la licencia, por lo que el uso comercial queda sin garantías claras y debe verificarse en el repositorio del modelo base (Wan-AI/Wan2.2-A14B).
- No se documentan sesgos conocidos ni evaluación de sesgos; al ser un modelo de generación visual, puede reproducir estereotipos presentes en los datos de entrenamiento del modelo base.
- Riesgo de artefactos y alucinaciones visuales: como todo modelo generativo de vídeo, puede producir incoherencias temporales, anatomías incorrectas o elementos no solicitados.
- No se detallan los idiomas soportados por el text encoder ni la calidad por idioma.
- No hay información sobre benchmarks ni métricas de calidad que permitan validar el impacto de la cuantización.
- El tamaño del repo (212,8 GB) implica requisitos de almacenamiento considerables; conviene descargar solo la variante de cuantización necesaria.
- No se especifican requisitos mínimos de hardware ni compatibilidad con GPU de consumo, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rin247/Wan2.2-A14B-Diffusers
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-A14B
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a esta publicación.
