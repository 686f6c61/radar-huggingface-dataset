# RISys-Lab/RISTA-Gemma-4-26B-A4B-SFT1

## Resumen

RISTA-Gemma-4-26B-A4B-SFT1 es un checkpoint intermedio del pipeline de entrenamiento RISTA, desarrollado por RISys-Lab (Khalifa University, UAE) para inteligencia de amenazas ciberneticas (CTI, cyber threat intelligence). Se obtiene mediante ajuste fino supervisado completo (SFT1) sobre el modelo base google/gemma-4-26B-A4B-it, tras una etapa previa de mid-training (MT) sobre texto del dominio CTI con replay de datos generales. El modelo tiene 25.805.936.206 parametros totales, lo que confirma una arquitectura de mezcla de expertos (MoE) con el sufijo A4B indicando aproximadamente 4 mil millones de parametros activos por token, y conserva la modalidad image-text-to-text del modelo base.

Este checkpoint no es el modelo final: es la segunda de cuatro etapas (MT, SFT1, SFT2 con trazas de razonamiento, y RL con GRPO). SFT1 se entrena especificamente para producir respuestas CTI cortas y directas con el modo de razonamiento desactivado, sobre 301.203 filas durante una epoca. Su relevancia es doble: por un lado, documenta la progresion del pipeline RISTA para investigacion sobre fases de entrenamiento; por otro, sirve como referencia de como el ajuste fino especializado degrada capacidades generales si no se controla.

Los pesos se distribuyen en bfloat16, con licencia Apache 2.0 sujeta a los terminos de la licencia de Gemma 4. El modelo esta pensado exclusivamente para investigacion sobre etapas de entrenamiento, y el autor recomienda usar el modelo final RISTA para aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal image-text-to-text, derivada de Gemma 4 26B-A4B |
| Parametros totales | 25.805.936.206 |
| Parametros activos | aproximadamente 4 mil millones (sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0, con terminos de la licencia de Gemma 4 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Gemma 4 26B-A4B-it: un transformer multimodal con mezcla de expertos, con aproximadamente 25.800 millones de parametros totales y unos 4.000 millones activos por token. El tokenizador, la plantilla de chat y la arquitectura son los del release RISTA, y la plantilla activa el modo de razonamiento (etiquetas think) por defecto. Los pesos se publican en bfloat16.

El entrenamiento de SFT1 es ajuste fino completo sobre texto, partiendo del checkpoint de mid-training (MT). El MT se realizo sobre texto del dominio CTI mas replay general (591.333 filas de chat, una epoca). SFT1 usa 301.203 filas de respuestas CTI cortas y directas con el razonamiento desactivado, durante una epoca. Las etapas posteriores del pipeline son SFT2 (92.500 filas con trazas de razonamiento, dos epocas) y RL con GRPO y recompensas verificables (200 pasos). El autor indica que los datos de todas las etapas se publicaran en RISys-Lab/RISTA-Datasets (en preparacion). El entrenamiento se realizo con Halo 1.3.0, en el marco del track ft-gemma de la competicion White Circle Halo.

## Capacidades

- Generacion de texto especializada en ciberseguridad e inteligencia de amenazas: respuestas cortas y directas sobre CTI con el modo de razonamiento desactivado.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base.
- Razonamiento con etiquetas think disponible a traves de la plantilla de chat, aunque el checkpoint no fue entrenado para producir la respuesta final dentro de ese modo.
- Capacidad conversacional multi-turno segun la plantilla del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el checkpoint esta entrenado para respuestas directas.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo de razonamiento activable por plantilla, con la advertencia de que en este checkpoint suele dejar la respuesta final dentro del texto de razonamiento.

## Casos de uso

- Investigacion sobre etapas de ajuste fino: el checkpoint permite comparar el efecto de SFT1 frente a MT y SFT2 en la calidad y formato de las respuestas CTI, aislando la contribucion de cada fase del pipeline.
- Analisis de degradacion de capacidades generales: util para estudiar como el ajuste fino especializado con razonamiento desactivado afecta a la utilidad del modelo fuera del dominio CTI.
- Generacion de respuestas CTI breves en entornos de evaluacion: adecuado para prototipos de resumen de indicadores de compromiso o clasificacion de amenazas donde se requiere concision y no razonamiento extendido.
- Estudio de extraccion de respuestas: dado que con razonamiento activado la respuesta final queda a menudo dentro del texto de razonamiento, sirve para disenar y validar tecnicas de extraccion de respuestas en modelos con modo think.
- Base para la etapa SFT2: punto de partida documentado para reproducir o extender el pipeline RISTA con trazas de razonamiento.
- Evaluacion de la plantilla de chat y del tokenizador de RISTA: permite validar la integracion del template y las opciones de muestreo (temperatura 1.0, top_p 0.95, top_k 64) antes de pasar al modelo final.
- Docencia y experimentacion academica: escenario controlado para ilustrar ajuste fino completo sobre un modelo MoE multimodal de 26B en el dominio de ciberseguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que este checkpoint no fue evaluado en la suite publica completa con tres semillas, y remite al modelo final RISTA para resultados.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 52 GB solo para pesos (25.8B parametros x 2 bytes), mas memoria para el contexto y las activaciones; en la practica se requiere una GPU de 80 GB o sharding multi-GPU.
- Cuantizacion: no se documentan cuantizaciones oficiales; al ser un MoE de 26B con 4B activos, una cuantizacion a 4 bits reduciria los pesos a unos 13-15 GB, pero requeriria conversion propia (no disponible en el repositorio).
- GPU recomendadas: A100 80 GB, H100 80 GB; en consumer GPU (RTX 4090, 24 GB) solo cabria con cuantizacion agresiva y posible offload, no soportado oficialmente.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Estado |
|---|---|---|---|---|---|
| RISTA-Gemma-4-26B-A4B-SFT1 | 25.8B totales, ~4B activos | no disponible | image-text-to-text | Apache 2.0 (terminos Gemma 4) | checkpoint intermedio de investigacion |
| RISTA-Gemma-4-26B-A4B | 25.8B totales, ~4B activos | no disponible | image-text-to-text | Apache 2.0 (terminos Gemma 4) | modelo final recomendado por el autor |
| google/gemma-4-26B-A4B-it | 25.8B totales, ~4B activos | no disponible | image-text-to-text | terminos de la licencia Gemma 4 | modelo base generalista |

## Limitaciones y advertencias

- Con el razonamiento activado, el checkpoint a menudo deja la respuesta final dentro del texto de razonamiento y devuelve una respuesta vacia o parcial; la extraccion desde el campo de respuesta sola subestima su calidad.
- No es un asistente de proposito general: fue entrenado para responder directamente con razonamiento desactivado y su rendimiento fuera del dominio CTI es limitado.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- No fue evaluado en la suite publica completa con tres semillas, por lo que no hay garantias cuantitativas de rendimiento.
- Riesgo de alucinacion en contenidos CTI: no se documentan mitigaciones especificas en este checkpoint.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 con los terminos de la licencia de Gemma 4; conviene revisar esa pagina antes de cualquier uso comercial, aunque el autor desaconseja usar este checkpoint en produccion.
- Es un checkpoint intermedio; para aplicaciones debe usarse el modelo final RISTA-Gemma-4-26B-A4B.
- Longitud de contexto no documentada, lo que impide planificar cargas con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B-SFT1
- Modelo final recomendado (RISTA): https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset del pipeline (en preparacion): https://huggingface.co/datasets/RISys-Lab/RISTA-Datasets
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Competicion White Circle Halo: https://whitecircle.com/halo/competition
- Perfil del responsable del equipo: https://github.com/naufalso
- Paper o writeup: pendiente de publicacion
- Codigo: pendiente de publicacion
