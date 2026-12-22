# simota1987/Kandinsky-ImageSR-2.0-Flash-GGUF

## Resumen

Kandinsky-ImageSR-2.0-Flash-GGUF es una cuantización en formato GGUF (Q4_0) del transformer del modelo de superresolución y restauración de imagen Kandinsky-ImageSR-2.0-Flash, desarrollado originalmente por el equipo Kandinsky (kandinskylab). El repositorio, mantenido por el usuario simota1987, reempaqueta los pesos originales en un único fichero de 1,16 GB pensado para su uso en un port de stable-diffusion.cpp orientado a restauración y superresolución en un solo paso sobre NPUs móviles.

El modelo resuelve tareas de image-to-image: restauración de imágenes degradadas y ampliación de resolución (2x y 4x) en un único paso de difusión. Su relevancia radica en que permite ejecutar un modelo de difusión de 2.030 millones de parámetros en hardware de consumo o móvil gracias a la cuantización Q4_0, manteniendo una calidad declarada de 43,7 dB PSNR a 2x y 38,9 dB PSNR a 4x frente al pipeline BF16 original en Python.

La arquitectura subyacente es un transformer de difusión (no se especifica si es DiT puro o híbrido) que utiliza el VAE de FLUX.1, no incluido en este repositorio. La licencia es MIT, lo que facilita su uso comercial, aunque el modelo base y este reempaquetado comparten la misma licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (image-to-image, restauración en un paso) |
| Parametros totales | 2.030.654.528 (~2,03 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | Q4_0 (GGUF); tablas de timestep, normas y bridge_bias en F32; proyección de salida en F16 |
| Idiomas soportados | No disponible (modelo de imagen, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero `ksr_flash_q4_0.gguf`, 1,16 GB); VAE externo en safetensors (FLUX.1 VAE) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión para tareas de restauración y superresolución de imagen en un solo paso. El repositorio solo incluye el transformer cuantizado; el VAE debe obtenerse del repositorio upstream (`vae/diffusion_pytorch_model.safetensors`, correspondiente al VAE de FLUX.1). La cuantización se realizó con stable-diffusion.cpp mediante la regla de tipos `_table$=f32,bridge_bias$=f32,_norm\.weight$=f32,out_layer\.out_layer\.=f16`, lo que preserva en precisión completa las tablas de timestep, las normas y el sesgo de puente, y deja la proyección de salida en F16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos de difusión). Tampoco se detalla si el transformer emplea atención lineal, decodificación especulativa u otras innovaciones técnicas. La única innovación destacable documentada es la conversión a GGUF Q4_0 para ejecución en NPUs móviles mediante stable-diffusion.cpp, con métricas de fidelidad frente al pipeline BF16 original.

## Capacidades

- Superresolución de imagen 2x (512 a 1024) y 4x (512 a 2048) en un solo paso.
- Restauración de imágenes degradadas (image restoration) en un solo paso de difusión.
- Pipeline image-to-image: requiere una imagen de entrada y produce una versión restaurada o ampliada.
- Ejecución en dispositivos con recursos limitados gracias a la cuantización Q4_0 (1,16 GB para el transformer).
- Integración con stable-diffusion.cpp para despliegue en local y en NPUs móviles.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües (es un modelo exclusivamente de imagen).
- No se documenta modo de razonamiento (thinking mode), visión, audio ni otras capacidades especiales.

## Casos de uso

- Restauración de fotografías antiguas o dañadas: el modelo puede tomar una imagen con ruido, compresión o baja resolución y devolver una versión limpia en un solo paso, lo que reduce la latencia frente a pipelines multi-paso y es adecuado para aplicaciones de archivo y digitalización.
- Ampliación de miniaturas y assets web: para generar versiones 2x o 4x de imágenes de 512 px en entornos con presupuesto de cómputo reducido, usando el fichero Q4_0 de 1,16 GB en una NPU móvil o GPU de consumo.
- Mejora de imágenes en aplicaciones móviles offline: al ejecutarse con stable-diffusion.cpp sobre NPUs, permite integrar superresolución en apps de edición fotográfica sin depender de la nube.
- Preprocesado para pipelines de visión por computador: restaurar imágenes de baja calidad antes de pasarlas a un detector o clasificador, mejorando la precisión aguas abajo con un coste de inferencia bajo.
- Restauración de capturas de pantalla y documentos escaneados: el modelo puede aumentar la resolución de texto e imágenes comprimidas en un solo paso, útil en flujos de digitalización documental.
- Prototipado e investigación en difusión de un paso: al ser un GGUF ligero y con licencia MIT, sirve para experimentar con restauración en un solo paso en hardware modesto sin necesidad de GPUs de datacenter.
- Generación de assets para videojuegos o diseño: ampliación de texturas y sprites de 512 px a 1024 o 2048 px en estaciones de trabajo con GPU de consumo.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles provienen de la model card y comparan el port GGUF Q4_0 frente al pipeline BF16 original en Python (creatividad 4):

| Metrica | Valor |
|---|---|
| PSNR a 2x (512 -> 1024) | 43,7 dB |
| PSNR a 4x (512 -> 2048) | 38,9 dB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es de imagen y no de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: el transformer Q4_0 ocupa 1,16 GB en disco; sumando el VAE de FLUX.1 y buffers de activación, se estima un consumo de VRAM en torno a 2-4 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no se especifican; por el tamaño del fichero, cabe en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, así como en NPUs móviles (objetivo declarado del port).
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM, aunque no hay datos oficiales.
- Opciones de despliegue: stable-diffusion.cpp (herramienta con la que se convirtió el modelo); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de difusión de imagen.
- Latencia y throughput estimados: no disponibles. La model card solo indica que el objetivo es ejecución en NPUs móviles en un solo paso, sin cifras de latencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo base kandinskylab/Kandinsky-ImageSR-2.0-Flash (BF16, licencia MIT) sería la alternativa directa, pero no se han incluido datos comparativos de parámetros, contexto ni rendimiento de otros modelos de superresolución en la información disponible.

## Limitaciones y advertencias

- El repositorio solo contiene el transformer cuantizado; es imprescindible descargar el VAE de FLUX.1 del repositorio upstream para poder ejecutar el modelo.
- La cuantización Q4_0 introduce pérdida de precisión frente al BF16 original; la model card reporta 43,7 dB y 38,9 dB PSNR, pero no se detallan degradaciones en casos concretos (texto, rostros, texturas finas).
- No hay información sobre sesgos, riesgo de alucinación visual (artefactos generados) ni limitaciones de idioma, ya que el modelo no procesa texto.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y del VAE de FLUX.1, que puede tener su propia licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria ni informes de uso en producción.
- No se documentan requisitos de versión de stable-diffusion.cpp ni compatibilidad con otras herramientas de inferencia GGUF.
- Al ser un modelo de un solo paso, la calidad puede ser inferior a pipelines multi-paso en escenarios de degradación severa, aunque no se aportan datos al respecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/simota1987/Kandinsky-ImageSR-2.0-Flash-GGUF
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
