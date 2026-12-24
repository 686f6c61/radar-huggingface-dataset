# servantofares/SCAIL-2

## Resumen

SCAIL-2 es un modelo de generación de vídeo de código abierto orientado a la animación de personajes controlada de extremo a extremo. Lo publica el usuario `servantofares` en Hugging Face, con código y proyecto asociados a la organización `zai-org`, y se distribuye bajo licencia MIT con un repositorio de 82,5 GB. El pipeline declarado es `image-to-video` y la librería específica es `scail-2`.

El modelo anima un personaje de referencia a partir de un vídeo conductor y, a diferencia de enfoques previos, elimina la dependencia de representaciones intermedias como mapas de esqueleto o máscaras de inpainting. Para ello utiliza una interfaz unificada de transferencia de movimiento (Unified Motion Transfer Interface) con canales de máscara dedicados y un diseño de RoPE específico, entrenada sobre 60.000 pares de movimiento sintetizados con modelos como SCAIL-Preview, Wan-Animate y MoCha.

Su relevancia radica en que habilita capacidades emergentes no presentes en los modelos maestros: reemplazo de personaje entre identidades distintas, escenarios de conducción por animales y soporte zero-shot de intermediarios de control avanzados como el renderizado de mallas SAM3D-Body. Incluye los módulos Wan VAE y T5 empaquetados en el checkpoint y soporta resoluciones de 512p y 704p.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para generacion de video con acondicionamiento in-context de extremo a extremo (Unified Motion Transfer Interface con canales de mascara y RoPE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de video; sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch: `fsdp2_rank_0000_checkpoint.pt`, `Wan2.1_VAE.pth` y pesos T5 (`umt5-xxl`) |
| Resoluciones | 512p y 704p (end-to-end driving admite ambas; pose-driven y reemplazo rinden mejor a 704p) |
| Restricciones de resolucion | Alto y ancho deben ser divisibles por 32 (ej.: 704×1280) |
| Modulos incluidos | Wan VAE y T5 integrados en el checkpoint |
| Dataset de entrenamiento | `wenhaoyan77/SCAIL2-MotionPair-60K-OSS` (60K pares de movimiento) |
| Tamano del repositorio | 82,5 GB |

## Arquitectura y entrenamiento

SCAIL-2 es un modelo de difusión para vídeo que sustituye las representaciones intermedias clásicas (esqueletos, máscaras de inpainting) por un acondicionamiento in-context de extremo a extremo. La clave técnica es la Unified Motion Transfer Interface, que incorpora canales de máscara dedicados y un diseño de RoPE adaptado para inyectar la información del vídeo conductor directamente en el proceso de difusión. Esta interfaz unifica las tareas de animación por pose, reemplazo de personaje y escenarios multi-personaje dentro de un mismo marco.

El entrenamiento se apoyó en 60.000 pares de movimiento sintetizados a partir de varios modelos preexistentes (SCAIL-Preview, Wan-Animate y MoCha). La receta de "reverse driving training" combinada con la unificación de la interfaz permitió al modelo aprender capacidades que exceden a sus propios profesores, dando lugar a habilidades emergentes como el reemplazo entre identidades, la conducción por animales y el soporte zero-shot de intermediarios de control avanzados (mallas SAM3D-Body). El entrenamiento empleó resoluciones y fps mixtos. No se detallan en la información disponible el número exacto de parámetros, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Animación de personajes controlada de extremo a extremo: anima un personaje de referencia con un vídeo conductor.
- Reemplazo de personaje entre identidades distintas (cross-identity replacement).
- Escenarios multi-personaje.
- Conducción por vídeos de animales (animal-driving).
- Soporte zero-shot de intermediarios de control avanzados, como el renderizado de mallas SAM3D-Body.
- Generación de vídeo image-to-video en resoluciones de 512p y 704p.
- Entrada basada en imagen de referencia más vídeo conductor, sin requerir mapas de esqueleto ni máscaras de inpainting.
- Entrenamiento con resoluciones y fps mixtos, lo que permite trabajar con distintos formatos de entrada.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes: es un modelo exclusivamente de generación de vídeo.

## Casos de uso

- **Producción de vídeo para animación de personajes**: se toma una imagen de referencia de un personaje y un vídeo conductor para generar animaciones a 512p o 704p, eliminando la necesidad de construir mapas de esqueleto o máscaras de inpainting.
- **Reemplazo de personaje en metraje existente**: sustituir la identidad de un personaje por otro manteniendo el movimiento original, gracias a la capacidad emergente de reemplazo entre identidades.
- **Doblaje visual y creación de contenido multiplataforma**: adaptar un personaje a distintos materiales conductores para generar variantes de una misma escena en redes sociales o publicidad.
- **Animación de personajes no humanos**: usar vídeos de animales como conductores para animar personajes de referencia, un caso habilitado por la capacidad de animal-driving.
- **Previsualización rápida en flujos de preproducción**: generar borradores animados a 512p antes de comprometer a un pipeline de renderizado más costoso, y refinar a 704p cuando el resultado es válido.
- **Investigación en animación controlada**: emplear el modelo como base para experimentar con intermediarios de control avanzados (mallas SAM3D-Body) mediante su soporte zero-shot.
- **Escenas con varios personajes**: generar animaciones con múltiples personajes controlados simultáneamente a partir de una configuración unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 82,5 GB e incluye los pesos del modelo junto con Wan VAE y T5 (`umt5-xxl`), lo que implica requisitos de almacenamiento y memoria considerables; no se especifica la VRAM exacta necesaria para inferencia.
- El checkpoint se distribuye en formato FSDP2 (`fsdp2_rank_0000_checkpoint.pt`), lo que sugiere que el entrenamiento se realizó con sharding y que la inferencia puede requerir estrategias de paralelismo o carga por capas.
- No se dispone de datos sobre GPU recomendadas (A100, H100, RTX 4090) ni sobre si el modelo cabe en GPU de consumo; dado el tamaño del repositorio, es probable que no quepa en tarjetas de gama media sin cuantización o descarga selectiva de módulos.
- Opciones de despliegue: la model card remite al repositorio de proyecto y al código para instrucciones de entorno e inferencia; no se enumeran integraciones con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a texto y no se declaran compatibles).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Intermediarios requeridos | Capacidades destacadas | Licencia |
|---|---|---|---|---|
| SCAIL-2 | Difusion end-to-end con acondicionamiento in-context | No (elimina esqueletos y mascaras) | Reemplazo cross-identity, animal-driving, SAM3D-Body zero-shot, multi-personaje | MIT |
| SCAIL-Preview | Animacion de personajes (profesor) | Si | Usado como fuente de datos de entrenamiento | no disponible |
| Wan-Animate | Animacion de personajes (profesor) | Si | Usado como fuente de datos de entrenamiento | no disponible |
| MoCha | Animacion de personajes (profesor) | Si | Usado como fuente de datos de entrenamiento | no disponible |

No se dispone de datos de parámetros, contexto ni benchmarks que permitan una comparación cuantitativa frente a alternativas de la misma categoría. Los modelos listados se mencionan en la model card como profesores empleados en la síntesis de los 60.000 pares de movimiento; sus fichas técnicas completas no están incluidas en la información disponible.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a otros modelos de animación de personajes no está verificado de forma cuantitativa.
- El modelo está orientado exclusivamente a generación de vídeo; no debe esperarse generación de texto ni razonamiento.
- La resolución debe cumplir la restricción de que alto y ancho sean divisibles por 32; entradas con otras dimensiones fallarán o requerirán preprocesado.
- Aunque la licencia MIT permite uso comercial, se recomienda revisar las licencias de los modelos y datasets empleados en el entrenamiento (SCAIL-Preview, Wan-Animate, MoCha y el dataset MotionPair-60K) por posibles obligaciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de redacción, y la librería `scail-2` es específica del modelo: no se declara compatibilidad con ecosistemas estándar de despliegue, lo que incrementa el riesgo de fricción en integración.
- El tamaño de 82,5 GB y el formato FSDP2 implican requisitos de hardware elevados y posiblemente necesidad de cargar el modelo por capas o con paralelismo.
- No se dispone de información sobre sesgos, idiomas ni riesgos de alucinación específicos, dado que el modelo no genera texto.
- El identificador del paper (`arxiv:2606.10804`) y la fecha de creación del repositorio (2026) corresponden a la información publicada por el autor; conviene verificar la disponibilidad del artículo antes de citarlo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/servantofares/SCAIL-2
- Paper (arXiv): https://arxiv.org/abs/2606.10804
- Página de proyecto: https://teal024.github.io/SCAIL-2
- Repositorio de código: https://github.com/zai-org/SCAIL-2
- Dataset de entrenamiento: https://huggingface.co/datasets/wenhaoyan77/SCAIL2-MotionPair-60K-OSS
- Imagen teaser: https://raw.githubusercontent.com/zai-org/SCAIL-2/refs/heads/wan-scail2/resources/teaser.png
- Diagrama del pipeline: https://raw.githubusercontent.com/zai-org/SCAIL-2/refs/heads/wan-scail2/resources/network.png
