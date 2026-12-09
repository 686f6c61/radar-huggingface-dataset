# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r4` es un ajuste fino por supervisión (SFT) publicado en Hugging Face por el usuario `sanggusti`. El identificador del repositorio sugiere que se trata de un entrenamiento sobre un modelo base de la familia Qwen (etiquetado internamente como `qwen3_5_text` en los tags de la librería) con aproximadamente 1.880 millones de parámetros, orientado a tareas de generación de texto y razonamiento aritmético, a juzgar por la referencia a GSM8K en el nombre.

El modelo se ha entrenado con la librería TRL (tag `trl`) mediante SFT, lo que indica un ajuste supervisado sobre pares instrucción-respuesta, probablemente en un contexto multilingüe (el sufijo `jv` podría referirse al javanés, aunque no hay confirmación en la model card). El repositorio tiene 3,9 GB en safetensors y no registra descargas ni interacciones en el momento de la consulta.

La relevancia de esta ficha es limitada: la model card es la plantilla automática de Hugging Face sin rellenar, sin licencia declarada, sin idiomas especificados y sin resultados de evaluación. Cualquier uso en producción exigiría una validación empírica previa por parte del equipo que lo adopte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tag `qwen3_5_text`; detalles no disponibles) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag `qwen3_5_text` apunta a una arquitectura transformer decoder-only de la familia Qwen, con aproximadamente 1,88 mil millones de parámetros. No se especifica si emplea atención con ventana deslizante, atención lineal, mezcla de expertos ni ninguna otra variante; la model card no aporta detalles técnicos.

El entrenamiento se realizó mediante SFT con TRL, según los tags del repositorio. No se documentan el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni los hiperparámetros utilizados. El nombre del repositorio (`gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r4`) sugiere un experimento de ajuste sobre GSM8K con una configuración identificada como `s01c`, `language_medium` y `r4`, pero no hay información pública que permita interpretar esas etiquetas con certeza.

## Capacidades

- Generación de texto conversacional (tag `conversational` en el repositorio).
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K, presumiblemente el objetivo del ajuste.
- Ajuste por instrucciones mediante SFT, lo que implica cierta capacidad de seguir indicaciones en formato chat.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación de experimentos de ajuste fino: el modelo sirve como referencia para comparar el efecto de un SFT sobre GSM8K frente al modelo base Qwen subyacente, siempre que se disponga de ese base para la comparación.
- Prototipado de asistentes matemáticos de bajo coste: con ~1,88 B de parámetros, puede desplegarse en una sola GPU consumer para probar pipelines de resolución de problemas aritméticos antes de escalar a modelos mayores.
- Investigación sobre recetas de SFT: al estar entrenado con TRL, es útil como caso de estudio de configuraciones de entrenamiento (identificadas por el sufijo `s01c`/`r4`) y su impacto en el rendimiento sobre GSM8K.
- Generación de texto conversacional en entornos de laboratorio: útil para validar plantillas de chat y flujos de inferencia con `transformers` antes de integrar modelos más grandes.
- Benchmarking interno de modelos pequeños: puede incorporarse a una batería de evaluación de modelos de ~2 B en tareas de razonamiento, con la cautela de que no hay métricas publicadas.
- Fine-tuning posterior: al ser un checkpoint SFT en safetensors, puede servir como punto de partida para ajustes adicionales (DPO, RLHF) en experimentos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 5 y 7 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: ~2 GB para pesos; en 4 bits: ~1 GB para pesos (requiere cuantización manual, ya que no se publican GGUF).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10G, L4 o superiores para inferencia cómoda en bf16.
- Cabe en GPU consumer: sí, en tarjetas con al menos 6-8 GB de VRAM para bf16 con contexto moderado.
- Opciones de despliegue: `transformers` (librería declarada), vLLM y TGI son compatibles en principio con safetensors de arquitecturas Qwen; llama.cpp y Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r4 | ~1,88 B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | ~1,54 B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Qwen2.5-Math-1.5B-Instruct | ~1,54 B | 4.096 tokens | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | ~1,7 B | 8.192 tokens | Apache 2.0 | Hugging Face |

La comparación es aproximada: no se dispone de datos de rendimiento del modelo evaluado, y los modelos alternativos citados son referencias conocidas de la misma franja de tamaño, no necesariamente el modelo base exacto.

## Limitaciones y advertencias

- La model card es la plantilla automática sin completar: no hay información sobre sesgos, datos de entrenamiento ni evaluación.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; en la práctica, debe tratarse como no apto para producción hasta aclararlo con el autor.
- No se declaran idiomas soportados; el sufijo `jv` sugiere posible enfoque en javanés, pero no está confirmado.
- Riesgo de alucinación no cuantificado: al ser un SFT pequeño sobre GSM8K, es probable que generalice mal fuera de problemas aritméticos de estilo escolar.
- Sin descargas ni validación comunitaria: no hay evidencia externa de calidad.
- El nombre del repositorio sugiere un experimento académico más que un modelo listo para producción.
- No se publican pesos en GGUF ni cuantizaciones, lo que limita el despliegue en entornos de bajos recursos sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r4
- Paper citado en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact#compute
- Repositorio TRL: https://github.com/huggingface/trl
