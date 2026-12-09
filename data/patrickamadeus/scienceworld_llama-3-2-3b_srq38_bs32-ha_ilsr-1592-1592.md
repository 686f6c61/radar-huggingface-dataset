# patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1592.1592

## Resumen

`scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1592.1592` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `patrickamadeus` en Hugging Face. Se trata de un checkpoint derivado de un experimento de entrenamiento identificado en el propio nombre del repositorio (prefijo `scienceworld`, hiperparámetros `SRq38`, `bs32`, `hA` y un contador `ILSR.1592.1592`), lo que sugiere una ejecución de ajuste sobre el entorno ScienceWorld, un benchmark de razonamiento científico y planificación de tareas en texto.

El modelo conserva la arquitectura y el tamaño del Llama 3.2 3B Instruct original: 3.606.752.256 parámetros en formato safetensors, ventana de contexto de 128.000 tokens según la especificación de la familia Llama 3.2, y licencia Llama 3.2. El repositorio ocupa 7,2 GB y acumula 31 descargas en el momento de la consulta, sin likes ni pipeline declarado.

Su relevancia es limitada y acotada: no es un modelo de propósito general publicado con documentación técnica, sino un artefacto de investigación reproducible sobre un modelo base conocido. Resulta útil para quien quiera inspeccionar el efecto de un ajuste específico sobre Llama 3.2 3B Instruct en tareas de razonamiento científico, pero no debe tratarse como un modelo listo para producción sin evaluación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), según el modelo base |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (según la familia Llama 3.2; no verificado en este checkpoint) |
| Tipos de cuantización | No disponible (el repo contiene safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible en la model card; el modelo base soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, tal como se define en la familia Llama 3.2 de Meta. El modelo base fue entrenado por Meta con un pipeline que incluye preentrenamiento, ajuste supervisado, rechazo de muestras y optimización por preferencias humanas (RLHF/DPO), según la documentación oficial de Llama 3.2.

Sobre el ajuste específico de este checkpoint no hay información publicada: la model card solo incluye las etiquetas de licencia y modelo base, y la mención "Built with Llama". El nombre del repositorio (`scienceworld`, `SRq38`, `bs32`, `hA`, `ILSR.1592.1592`) sugiere un experimento de ajuste con batch size 32 y algún esquema de recompensa o refuerzo sobre ScienceWorld, pero no se documentan datos de entrenamiento, número de tokens, composición del dataset ni hiperparámetros concretos. No se dispone de información sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento en inglés, heredadas del modelo base Llama 3.2 3B Instruct.
- Razonamiento científico y planificación de tareas, presumiblemente reforzado por el ajuste sobre ScienceWorld (no verificado).
- Soporte de tool calling / function calling, heredado del modelo base Instruct (no verificado en este checkpoint).
- Capacidades multilingües del modelo base (inglés, alemán, francés, italiano, portugués, hindi, español, tailandés), no verificadas tras el ajuste.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Investigación en razonamiento científico: usar el checkpoint como referencia para reproducir o comparar experimentos de ajuste sobre ScienceWorld con Llama 3.2 3B Instruct como línea base.
- Evaluación de fine-tunes: medir la degradación o mejora respecto al modelo base en tareas de instrucción general, para estudiar el olvido catastrófico tras un ajuste específico.
- Prototipado de agentes de laboratorio simulado: emplear el modelo en entornos de planificación de experimentos (ScienceWorld) para generar secuencias de acciones y evaluar su tasa de éxito.
- Generación de datos sintéticos para dominios científicos: producir descripciones de procedimientos y explicaciones a partir de instrucciones, siempre con revisión humana.
- Docencia e investigación académica: servir como ejemplo práctico de pipeline de ajuste supervisado sobre un modelo Llama 3.2 3B, con licencia Llama 3.2.
- Pruebas de despliegue en hardware modesto: al ser un modelo de 3,6B parámetros, permite validar infraestructura de inferencia (vLLM, TGI, llama.cpp) en una sola GPU consumer antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (estimación práctica de 10-12 GB para contexto moderado).
- VRAM estimada en cuantización 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con contexto corto.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en cuantización 4/8 bits; en fp16 requiere al menos 12-16 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), Transformers con `accelerate`.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1592.1592 | 3,6B | 128k (según base) | llama3.2 | Hugging Face (31 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face |

El checkpoint aquí descrito no aporta mejoras documentadas frente a su modelo base; la comparación se limita a parámetros, contexto y licencia, ya que no hay benchmarks publicados para este fine-tune.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card no describe datos de entrenamiento, hiperparámetros, evaluación ni limitaciones, lo que impide validar su comportamiento.
- Riesgo de olvido catastrófico: al ser un ajuste específico sobre ScienceWorld, puede degradar capacidades generales del modelo base (instrucciones, código, multilingüismo).
- Riesgo de alucinación: inherente a los modelos Llama 3.2 de 3B parámetros, especialmente en dominios científicos y con contexto largo.
- Sesgos: no evaluados en este checkpoint; hereda los sesgos del modelo base y los posibles del dataset de ajuste, que no se documenta.
- Restricciones de licencia: la licencia Llama 3.2 impone condiciones de uso comercial, política de uso aceptable y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- Idiomas: no se confirma qué idiomas conserva tras el ajuste; el modelo base soporta ocho idiomas, pero el fine-tune podría haber reducido ese soporte.
- Contexto: la ventana de 128k tokens corresponde a la especificación del modelo base; no se ha verificado que este checkpoint la mantenga.
- Uso en producción: no recomendado sin una evaluación propia y sin una model card completa; el número de descargas (31) y la ausencia de likes indican escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1592.1592
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Documentación de Llama 3.2 (Meta): https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ScienceWorld (benchmark): https://github.com/allenai/scienceworld
