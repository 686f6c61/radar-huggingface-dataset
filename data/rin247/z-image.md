# Rin247/Z-Image

## Resumen

Z-Image es un modelo de generación de imágenes texto-a-imagen de tipo *foundation* (no destilado) desarrollado originalmente por Tongyi-MAI (equipo de Alibaba). Esta ficha concreta, publicada por el usuario Rin247 bajo el nombre `Rin247/Z-Image`, es un paquete de cuantizaciones del modelo base, empaquetado con la herramienta MECHA Forge, que agrupa en un mismo repositorio el denoiser, el text encoder y el VAE para facilitar el despliegue. El modelo base es un difusor no destilado, lo que implica que admite CFG, prompts negativos y ajuste fino con LoRA o ControlNet, a diferencia de los modelos turbo o destilados que sacrifican control por velocidad.

La relevancia de este paquete reside en las cuantizaciones weight-only (FP4, FP8, INT4 e INT8) que reducen el peso del repositorio de 33,3 GB y permiten ejecutar el pipeline completo en hardware más modesto, manteniendo el VAE en FP8 o INT8 según la variante. El rango de resolución declarado va de 512 a 2048 píxeles totales y el muestreo recomendado es de 28 a 50 pasos con escala de guiado entre 3,0 y 5,0.

No se dispone de información sobre el número de parámetros, la longitud de contexto textual ni la licencia del modelo base en la información proporcionada. La model card se limita a describir el empaquetado y los ajustes de inferencia, sin detallar la arquitectura interna ni el dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | difusor texto-a-imagen (denoiser + text encoder + VAE); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP4, FP8, INT4, INT8 (weight-only) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria diffusers, pipeline `ZImagePipeline`) |

## Arquitectura y entrenamiento

El modelo base Tongyi-MAI/Z-Image es un difusor texto-a-imagen no destilado, según declara la model card del paquete cuantizado. El pipeline se compone de tres módulos empaquetados conjuntamente: un denoiser, un text encoder y un VAE. La variante de cuantización aplica compresión weight-only de forma independiente a cada módulo: en FP4 el denoiser y el text encoder van en FP4 con VAE en FP8; en FP8 los tres módulos van en FP8; en INT4 el denoiser y el text encoder van en INT4 con VAE en INT8; y en INT8 los tres módulos van en INT8. Esta separación permite elegir el equilibrio entre calidad y huella de memoria.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas del modelo base en la documentación proporcionada. La model card del paquete cuantizado no incluye detalles de entrenamiento; únicamente indica que el modelo base es "undistilled" y que admite CFG, prompts negativos, LoRA y ControlNet, con un rango de 28 a 50 pasos de muestreo.

## Capacidades

- Generación de imágenes texto-a-imagen con control fino mediante CFG (escala recomendada 3,0-5,0) y prompts negativos.
- Soporte de resolución variable entre 512 y 2048 píxeles totales, según la model card.
- Compatibilidad con LoRA y ControlNet para ajuste y control estructural de la generación.
- Muestreo configurable entre 28 y 50 pasos, orientado a calidad frente a velocidad.
- Empaquetado de los tres componentes (denoiser, text encoder, VAE) en un único repositorio para simplificar el despliegue con `diffusers`.
- Cuatro variantes de cuantización para adaptar el consumo de memoria al hardware disponible.
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento; es un modelo exclusivamente de generación de imágenes.

## Casos de uso

- Generación de imágenes fotorrealistas para ilustración editorial: con CFG en torno a 4,0 y 28-50 pasos, el modelo permite controlar composición y estilo mediante prompts negativos, adecuado para producir escenas tipo "candid moment" o paisajes con calidad fotográfica.
- Prototipado de conceptos visuales en estudios de diseño: la variante INT8 o FP8 permite iterar rápidamente en una sola GPU, generando variaciones de un concepto antes de fijar la dirección creativa.
- Fotografía de moda sintética: la model card incluye ejemplos de estilo "magazine cover" con control de vestuario, iluminación y tipografía, útil para maquetas de campañas sin sesión fotográfica.
- Control estructural con ControlNet: al ser un modelo no destilado, admite pipelines de ControlNet para imponer poses, profundidad o bordes, lo que sirve para integrar imágenes generadas en flujos de previsualización de producto.
- Ajuste con LoRA para estilo de marca: el modelo base admite LoRA, de modo que un equipo puede entrenar un adaptador con su paleta y estética y aplicarlo sobre las variantes cuantizadas para generar material coherente con la identidad visual.
- Despliegue en hardware de consumo: las variantes FP4 e INT4 reducen la huella de memoria del repositorio de 33,3 GB, permitiendo ejecutar el pipeline en GPUs de gama alta para consumidores, útil en entornos de investigación con presupuesto limitado.
- Generación de fondos y escenarios para composición: el ejemplo de paisaje (campo de lavanda en Provenza) muestra su uso para producir fondos fotorrealistas a 8K que luego se componen en flujos de posproducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio completo pesa 33,3 GB; las variantes FP4 e INT4 reducen sustancialmente ese peso, pero la model card no publica cifras de VRAM por variante.
- GPU recomendadas: no disponible. No se especifican modelos de GPU en la documentación.
- Cabe en GPU de consumo: no confirmado. Las cuantizaciones FP4 e INT4 están diseñadas para reducir memoria, pero no se aportan requisitos mínimos verificables.
- Opciones de despliegue: `diffusers` con el pipeline `ZImagePipeline` (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión de imágenes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones del modelo base (parámetros, contexto, benchmarks) que permitan una comparación rigurosa con alternativas. La model card solo identifica el modelo base Tongyi-MAI/Z-Image y no cita comparaciones.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rin247/Z-Image (esta ficha) | no disponible | no disponible | no disponible | Hugging Face (58 descargas) |
| Tongyi-MAI/Z-Image (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; no puede confirmarse el uso comercial sin consultar el repositorio del modelo base.
- Al ser una cuantización weight-only, las variantes FP4 e INT4 pueden degradar la calidad de imagen respecto al modelo en precisión completa; la model card no cuantifica esa pérdida.
- El modelo es un difusor no destilado: requiere 28-50 pasos, por lo que es más lento que alternativas destiladas o turbo.
- No se documentan sesgos conocidos, pero todo modelo de generación de imágenes entrenado con datos web puede reproducir estereotipos de género, etnia o apariencia; no hay información sobre mitigaciones.
- Riesgo de alucinación visual: el modelo puede generar anatomía incorrecta, texto ilegible o detalles incoherentes, especialmente en resoluciones altas y prompts complejos.
- Idiomas soportados no disponibles: se desconoce si el text encoder maneja prompts en castellano con la misma calidad que en inglés; los ejemplos de la model card están en inglés.
- El repositorio tiene muy poca tracción (58 descargas, 0 likes) y fue publicado por un usuario individual, no por el equipo original; conviene verificar la integridad de los pesos antes de usarlo en producción.
- No se especifican requisitos de VRAM ni GPUs compatibles, lo que dificulta planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rin247/Z-Image
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image
