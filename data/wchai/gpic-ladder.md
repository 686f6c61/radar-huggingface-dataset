# wchai/gpic-ladder

## Resumen

GPIC ladder es una familia de doce modelos de difusion texto-a-imagen en espacio de pixeles, entrenados por wchai sobre el conjunto de datos GPIC Full a resolucion de 256 x 256 pixeles, con tamanos que van de 171M a 4.51B de parametros. El objetivo no es competir con generadores de imagenes de gran escala, sino servir como estudio empirico de leyes de escala (scaling laws) en difusion texto-a-imagen: siete de los modelos forman la "escalera" final, con una configuracion por presupuesto de computo entre 3.6e18 y 2.3e20 FLOPs, y cinco modelos adicionales se entrenan mas alla del rango ajustado para validar la ley.

La arquitectura es un diffusion transformer en espacio de pixeles (JiT) con parches de 16 x 16 (256 tokens por imagen) que atiende a caracteristicas de texto extraidas de Qwen/Qwen3-1.7B (2048 dimensiones, hasta 320 tokens). Cada carpeta del repositorio contiene los pesos en fp32 (sin EMA) y un config.yaml con los hiperparametros y las metricas de la ejecucion. El repositorio pesa 80.7 GB y esta publicado bajo licencia MIT.

Su relevancia actual es metodologica: proporciona pesos, receta de entrenamiento y codigo de evaluacion reproducibles para estudiar como escala la perdida de flow-matching y la calidad generativa (FD-DINOv2) con el tamano del modelo y los FLOPs de entrenamiento, algo poco habitual en modelos de difusion abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer en espacio de pixeles (JiT texto-a-imagen), parches 16 x 16, 256 tokens por imagen |
| Parametros totales | De 171M (d10) a 4.51B (d24-1.9e21); siete modelos de la escalera entre 171M y 1.68B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto de texto; hasta 320 tokens de caption (2048-d, Qwen3-1.7B) y 256 tokens de imagen |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | No disponible (las caracteristicas de texto provienen de Qwen3-1.7B) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32) + config.yaml por modelo |

## Arquitectura y entrenamiento

Cada modelo es un diffusion transformer en espacio de pixeles del tipo JiT (Just-in-time text-to-image): la imagen se divide en parches de 16 x 16 (256 tokens), las caracteristicas del caption se obtienen con Qwen/Qwen3-1.7B (2048 dimensiones, hasta 320 tokens) y pasan por capas de texto que las capas de imagen atienden. La red predice la imagen limpia sobre el camino lineal x_t = t x + (1 - t) e (flow matching). El tamano se parametriza por anchura y numero de capas de imagen y texto: desde 768 de anchura y 10 + 2 capas (171M) hasta 2560 de anchura y 24 + 5 capas (4.51B). El tamano que cuenta la ley de escala es N = 18 x capas de imagen x anchura^2, y el computo C = 6ND, con D los tokens de imagen vistos (256 por imagen).

El entrenamiento usa Muon para las matrices y AdamW para el resto, batch de 1024, un cooldown lineal durante el ultimo 50% de los pasos y 8 GPU H100 por ejecucion. Los modelos se entrenan sin caption dropout y sin EMA. La escalera final cubre presupuestos de 3.6e18 a 2.3e20 FLOPs con siete configuraciones; los cinco modelos extra (tres tamanos a 4.7e20, d22 a 9.5e20 y d24 a 1.9e21) quedan dentro del 0.2% de la perdida predicha por la ley, lo que valida la extrapolacion.

## Capacidades

- Generacion de imagenes texto-a-imagen a 256 x 256 pixeles en espacio de pixeles, sin VAE ni decoder latente.
- Modelado de captions largos: hasta 320 tokens de caracteristicas de texto de Qwen3-1.7B.
- Prediccion de la imagen limpia con flow matching lineal, muestreable con sampler Euler (50 llamadas en la evaluacion publicada).
- Evaluacion reproducible de perdida held-out y FD-DINOv2 sobre las 50.000 captions oficiales de test de GPIC.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagenes, no un modelo de lenguaje.
- No dispone de modo thinking, vision de entrada, audio ni otras modalidades.
- Capacidades multilingues: no disponibles; dependen del codificador de texto Qwen3-1.7B y de los captions de GPIC.

## Casos de uso

- Estudio de leyes de escala en difusion: usar los doce puntos (tamano, FLOPs, perdida held-out, FD-DINOv2) para ajustar y validar leyes de escala en proyectos propios de generacion de imagenes.
- Investigacion academica reproducible: el repositorio incluye pesos, config.yaml y codigo de evaluacion (jobs/eval_final_ladder.sh), lo que permite replicar las metricas publicadas sin reentrenar.
- Prototipado de pipelines texto-a-imagen en espacio de pixeles: modelos de 171M a 1.68B son lo bastante pequenos para experimentar con arquitecturas JiT y flow matching en una sola GPU.
- Generacion de imagenes sinteticas a baja resolucion (256 x 256) para aumento de datos o pruebas de concepto en vision por computador.
- Benchmarking interno de infraestructura: medir throughput y latencia de inferencia de diffusion transformers con el sampler Euler a 50 pasos y sin classifier-free guidance.
- Docencia y formacion: la escalera cubre dos ordenes de magnitud de computo con la misma receta, lo que sirve para explicar empiricamente el compromiso entre tamano del modelo y pasos de entrenamiento.
- Base para fine-tuning experimental: al estar bajo MIT y en fp32 con configuracion explicita, se puede adaptar a dominios concretos con conjuntos de captions propios.

## Benchmarks y rendimiento

Resultados publicados en la model card (perdida held-out de flow matching y FD-DINOv2 sobre 50.000 captions oficiales de test, sampler Euler a 50 llamadas, sin classifier-free guidance):

| Modelo | Anchura | Capas imagen + texto | Parametros | FLOPs de entrenamiento | Pasos | Held-out loss | FD-DINOv2 |
|---|---|---|---|---|---|---|---|
| d10 | 768 | 10 + 2 | 171M | 3.6e18 | 21.248 | 0.06788 | 949.8 |
| d11 | 896 | 11 + 2 | 252M | 7.1e18 | 28.800 | 0.06707 | 828.5 |
| d12 | 1024 | 12 + 3 | 377M | 1.4e19 | 40.192 | 0.06628 | 673.3 |
| d13 | 1152 | 13 + 3 | 508M | 2.9e19 | 59.136 | 0.06558 | 534.8 |
| d14 | 1280 | 14 + 3 | 666M | 5.7e19 | 89.600 | 0.06487 | 443.5 |
| d16 | 1536 | 16 + 4 | 1.12B | 1.1e20 | 108.800 | 0.06416 | 373.5 |
| d18 | 1792 | 18 + 4 | 1.68B | 2.3e20 | 143.872 | 0.06351 | 325.3 |
| d18-4.7e20 | 1792 | 18 + 4 | 1.68B | 4.7e20 | 287.744 | 0.06285 | 255.7 |
| d20-4.7e20 | 2048 | 20 + 4 | 2.40B | 4.7e20 | 199.680 | 0.06286 | 287.0 |
| d22-4.7e20 | 2304 | 22 + 5 | 3.40B | 4.7e20 | 143.040 | 0.06299 | 298.9 |
| d22-9.5e20 | 2304 | 22 + 5 | 3.40B | 9.5e20 | 286.144 | 0.06223 | 234.8 |
| d24-1.9e21 | 2560 | 24 + 5 | 4.51B | 1.9e21 | 427.200 | 0.06154 | 193.8 |

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se publican en fp32, por lo que en ese formato ocupan aproximadamente 0.68 GB (d10, 171M), 4.5 GB (d16, 1.12B), 6.7 GB (d18, 1.68B) y 18 GB (d24-1.9e21, 4.51B), mas el codificador de texto Qwen3-1.7B y las activaciones. No se han publicado cifras de VRAM medidas ni variantes cuantizadas.
- GPU recomendadas: el entrenamiento se hizo con 8 x H100 por ejecucion; para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: los modelos de la escalera hasta 1.68B en fp32 caben en GPU de consumo de 16-24 GB (por ejemplo, RTX 4090) junto con Qwen3-1.7B; el modelo de 4.51B en fp32 requiere alrededor de 18 GB solo para pesos, por lo que necesita GPU de 24 GB o superior o conversion a menor precision.
- Opciones de despliegue: la model card solo documenta carga directa con PyTorch y safetensors (load_file y la clase JiT_T2I de wenhaochai/nano-gpic); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles; la evaluacion usa sampler Euler con 50 llamadas y sin classifier-free guidance, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPIC ladder (d18) | 1.68B | 256 x 256, caption hasta 320 tokens | Held-out loss 0.06351, FD-DINOv2 325.3 | MIT | Pesos fp32 en Hugging Face |
| GPIC ladder (d24-1.9e21) | 4.51B | 256 x 256, caption hasta 320 tokens | Held-out loss 0.06154, FD-DINOv2 193.8 | MIT | Pesos fp32 en Hugging Face |
| Alternativas de difusion texto-a-imagen de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada; las alternativas habituales de difusion texto-a-imagen no publican metricas directamente comparables (misma resolucion, mismo dataset de evaluacion y mismo sampler).

## Limitaciones y advertencias

- Resolucion fija de 256 x 256 pixeles y parches de 16 x 16: no es un generador de imagenes de alta resolucion ni esta pensado para produccion.
- Entrenado sobre GPIC Full: hereda los sesgos y la distribucion del dataset; no se documentan analisis de sesgo.
- Riesgo de alucinacion visual y de fidelidad limitada al caption, especialmente en modelos pequenos de la escalera (d10-d12), con FD-DINOv2 por encima de 670.
- No se entreno con caption dropout, por lo que no se uso classifier-free guidance en la evaluacion; el muestreo con guidance no esta validado.
- Pesos en fp32 sin EMA: el almacenamiento es mas pesado que en fp16/bf16 y no se ofrecen versiones cuantizadas.
- Idiomas soportados no documentados: el rendimiento multilingue depende de Qwen3-1.7B y de los captions de GPIC.
- Licencia MIT para los pesos y el codigo de entrenamiento, pero el dataset GPIC se rige por los terminos de stanford-vision-lab/gpic, que deben revisarse antes de uso comercial o redistribucion de datos.
- El modelo es una herramienta de investigacion sobre scaling laws, no un sistema listo para produccion; no hay garantias de soporte ni mantenimiento (0 descargas, 2 likes en el momento de la consulta).

## Enlaces

- Hugging Face: https://huggingface.co/wchai/gpic-ladder
- Codigo de entrenamiento y evaluacion: https://github.com/wenhaochai/nano-gpic
- Post sobre leyes de escala: https://wenhaochai.com/blogs/scaling-generative-models-101.html
- Dataset GPIC: https://huggingface.co/datasets/stanford-vision-lab/gpic
- Codificador de texto: https://huggingface.co/Qwen/Qwen3-1.7B
