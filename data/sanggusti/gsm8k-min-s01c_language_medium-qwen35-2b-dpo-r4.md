# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r4

## Resumen

El modelo `sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r4` es un ajuste fino (fine-tuning) del modelo base Qwen 3.5 de 2B de parámetros, desarrollado por el usuario sanggusti y publicado en Hugging Face. Se trata de un modelo de generación de texto conversacional entrenado mediante DPO (Direct Preference Optimization) sobre el conjunto de datos GSM8K, un benchmark de problemas matemáticos de nivel escolar. El nombre del repositorio sugiere un experimento de ajuste fino orientado a mejorar el razonamiento matemático en un modelo pequeño.

El modelo cuenta con 1.881.825.088 parámetros totales (aproximadamente 1,88 mil millones) y se distribuye en formato safetensors con un tamaño de repositorio de 3,9 GB, lo que corresponde a pesos en precisión de 16 bits. La arquitectura etiquetada es `qwen3_5_text`, lo que indica que deriva de la familia Qwen 3.5, aunque no se dispone de documentación detallada sobre la arquitectura interna, la longitud de contexto o los datos de entrenamiento empleados.

La relevancia de este modelo es limitada y de carácter experimental: se trata de un artefacto de investigación sin model card completada, sin métricas publicadas y sin licencia declarada. Resulta útil únicamente como referencia para quienes estudian técnicas de DPO aplicadas a modelos pequeños en tareas de razonamiento matemático, pero no está pensado para uso en producción sin una evaluación adicional por parte del usuario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, etiqueta `qwen3_5_text`) |
| Parámetros totales | 1.881.825.088 (~1,88 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente fp16/bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Librería | transformers |
| Pipeline | text-generation |
| Tamaño del repositorio | 3,9 GB |

## Arquitectura y entrenamiento

La información disponible indica que el modelo emplea una arquitectura de tipo transformer bajo la etiqueta `qwen3_5_text`, lo que lo vincula a la familia Qwen 3.5 de Alibaba. El modelo ha sido entrenado mediante DPO (Direct Preference Optimization), una técnica de alineación que optimiza directamente las preferencias humanas o sintéticas sin necesidad de un modelo de recompensa separado, tal y como refleja la etiqueta `dpo` y la librería `trl` empleada en el entrenamiento.

El nombre del repositorio (`gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r4`) sugiere que el ajuste se realizó sobre el conjunto de datos GSM8K, orientado a problemas matemáticos de nivel escolar, y que se trata de la cuarta iteración (`r4`) de un experimento. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, hiperparámetros, ni si se aplicaron etapas previas de SFT. La model card del autor está generada automáticamente y no contiene detalles técnicos cumplimentados.

## Capacidades

- Generación de texto conversacional en formato de chat (etiqueta `conversational`).
- Razonamiento matemático básico, presumiblemente reforzado mediante el ajuste sobre GSM8K, aunque no se han publicado evaluaciones que lo confirmen.
- Generación de texto genérica heredada del modelo base Qwen 3.5 de 2B.
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible (no confirmado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no confirmado).
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación académica con DPO: el modelo sirve como punto de partida para reproducir o comparar experimentos de ajuste por preferencias sobre modelos pequeños en tareas de razonamiento matemático, dado su origen claramente experimental.
- Evaluación de técnicas de alineación en modelos de 2B: investigadores pueden utilizarlo como baseline para medir el impacto del DPO en la precisión sobre GSM8K frente al modelo base sin ajustar.
- Prototipado de tutores matemáticos: con la debida validación, podría emplearse en entornos controlados para generar explicaciones paso a paso de problemas aritméticos sencillos, aunque requiere verificación humana por el riesgo de alucinación.
- Generación de datos sintéticos de razonamiento: el modelo puede producir cadenas de razonamiento matemático que sirvan como material de entrenamiento para modelos mayores, siempre que se filtren y validen las respuestas.
- Pruebas de integración con `transformers` y `trl`: útil para desarrolladores que quieran validar pipelines de inferencia con modelos ajustados mediante DPO y formato conversacional.
- Investigación sobre degradación de capacidades generales: permite estudiar cómo un ajuste fino intensivo en una tarea concreta (GSM8K) afecta al rendimiento general del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 4 GB solo para los pesos, más overhead de activaciones y caché KV (estimación típica de 5-7 GB en función de la longitud de contexto).
- VRAM estimada en cuantización de 8 bits: alrededor de 2,5-3 GB.
- VRAM estimada en cuantización de 4 bits (GGUF): alrededor de 1,5-2 GB.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente para fp16; para cuantización 4 bits basta con 4 GB (GTX 1650, RTX 3050).
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU dedicadas recientes.
- Opciones de despliegue: `transformers` (nativo), vLLM, TGI, llama.cpp y Ollama si se generan conversiones a GGUF (no se distribuyen en el repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r4 | ~1,88B | no disponible | no disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-1.5B-Instruct | 1,54B | 4.096 tokens | Apache 2.0 | Hugging Face |
| Gemma-2-2B-it | 2,61B | 8.192 tokens | Gemma Terms of Use | Hugging Face |

La comparativa se ofrece a título orientativo con modelos de tamaño similar y orientación matemática o conversacional; no se dispone de datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- La model card está generada automáticamente y no contiene información sobre sesgos, datos de entrenamiento ni evaluación, lo que impide conocer los sesgos del modelo.
- Riesgo elevado de alucinación en razonamiento matemático: al tratarse de un ajuste DPO sobre un modelo de 2B sin evaluaciones publicadas, no hay garantía de corrección en las respuestas.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier uso en producción.
- No se especifican los idiomas soportados; el soporte multilingüe es incierto y probablemente limitado al inglés y chino heredados del modelo base.
- Longitud de contexto desconocida: no se puede garantizar el manejo de conversaciones largas o documentos extensos.
- El ajuste sobre GSM8K puede haber degradado capacidades generales del modelo base (olvido catastrófico), algo habitual en ajustes finos intensivos sobre una única tarea.
- Sin descargas ni validación comunitaria: no existe evidencia externa de su calidad o estabilidad.
- No se distribuyen pesos cuantizados (GGUF, AWQ, GPTQ), por lo que el despliegue eficiente requiere conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r4
- Paper de DPO (referenciado en las etiquetas): https://arxiv.org/abs/2305.18290
- Paper del calculador de impacto ambiental (referenciado en la model card): https://arxiv.org/abs/1910.09700
- Documentación de TRL: https://huggingface.co/docs/trl
- Documentación de Transformers: https://huggingface.co/docs/transformers
