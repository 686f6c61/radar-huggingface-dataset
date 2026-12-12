# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.1000.5248

## Resumen

webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.1000.5248 es un fine-tune de meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. El nombre codifica el experimento: se trata de un ajuste entrenado sobre el entorno WebShop (un benchmark de compra online simulada para agentes), con batch size 4, variante "IWM" (presumiblemente imagined world model) y checkpoint en el paso 1.000 de un total de 5.248. El checkpoint se presenta como "weights only", con el estado del optimizador retenido en la máquina de entrenamiento y un directorio `resume/` que contiene la configuración exacta, los hashes del dataset y el commit de git.

El modelo parte de la arquitectura Llama 3.2 de 3.600 millones de parámetros, un transformer decoder-only con atención causal estándar, ventana de contexto de 128.000 tokens en la versión Instruct original y licencia Llama 3.2. El fine-tune no modifica la arquitectura, solo los pesos, por lo que hereda las capacidades base del modelo de Meta y añade un sesgo específico hacia tareas de agente en entornos web.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin model card descriptiva más allá de los metadatos de entrenamiento y sin resultados de evaluación publicados. Es útil como referencia para quienes replican el experimento "imagined experience" del repositorio github.com/patrickamadeus/imagined-experience, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), atención causal |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el base Llama-3.2-3B-Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en fp16/bf16 presumiblemente) |
| Idiomas soportados | no disponible (heredados del base: inglés y otros idiomas de Llama 3.2) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: transformer decoder-only con normalización RMSNorm por capa, activación SwiGLU en el MLP, atención con RoPE y sin sesgos en las proyecciones lineales. El fine-tune no introduce cambios estructurales; se limita a ajustar los pesos sobre el checkpoint Instruct de Meta.

El entrenamiento se realizó sobre el entorno WebShop con batch size 4 y una schedule de 5.248 pasos, de los cuales este checkpoint corresponde al paso 1.000 (aproximadamente el 19 % del total). La nomenclatura "IWM" y "WM.6215.6215" sugiere el uso de un world model imaginado ("imagined world model") con dos umbrales de 6.215, aunque la model card no detalla la composición del dataset, el número de tokens vistos ni si se aplicó RLHF o DPO. El repositorio github.com/patrickamadeus/imagined-experience (rama repro/srreal, run NR_RUN=srrwsiwm) contiene la configuración exacta, los hashes del dataset y el commit de git, pero esa información no se incluye en la model card.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados de Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en entornos web simulados, específicamente WebShop (búsqueda de productos, selección de atributos, compra).
- Soporte de tool calling y function calling heredado del modelo base Instruct.
- Razonamiento multi-paso orientado a la interacción con entornos (observación, acción, recompensa).
- Capacidades multilingües heredadas del base (inglés principal, con soporte limitado de otros idiomas).
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Replicación de experimentos de agente en WebShop: el checkpoint permite reanudar o comparar curvas de aprendizaje en el paso 1.000 frente a otros brazos del mismo run, usando el directorio `resume/` para restaurar la configuración.
- Investigación sobre "imagined experience" y world models: sirve como punto de partida para estudiar cómo el ajuste con experiencias imaginadas afecta a la política de un agente de 3B parámetros en un entorno de recompensa escasa.
- Baseline de ablación: al ser un checkpoint intermedio, es útil como referencia para medir la evolución de la política entre el paso 0 (base Instruct) y el paso 5.248 (modelo final).
- Evaluación de robustez de agentes pequeños: permite comprobar si un modelo de 3B puede completar episodios de compra multi-turno sin tool calling explícito.
- Estudio de transferencia desde Instruct: comparar el comportamiento del base frente a este fine-tune en tareas fuera de WebShop para medir el olvido catastrófico.
- Docencia y reproducción: útil en cursos o talleres sobre RL para agentes, ya que el tamaño (3,6B) permite entrenamiento e inferencia en una sola GPU de 24 GB en cuantización de 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 7,2 GB de pesos más overhead de activaciones y KV cache; aproximadamente 9-11 GB en total para contextos moderados.
- VRAM estimada en cuantización de 8 bits: unos 4 GB de pesos, 6-7 GB en total.
- VRAM estimada en cuantización de 4 bits (GGUF Q4_K_M): unos 2,3 GB de pesos, 4-5 GB en total.
- GPU recomendadas: RTX 4090 (24 GB) para fp16 sin problemas; RTX 3090, RTX 4080, A10G, L4 y A100/H100 para despliegues con mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, especialmente en cuantización de 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, transformers + bitsandbytes. El formato publicado es safetensors, por lo que para llama.cpp/Ollama habría que convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMreal (este) | 3,6B | no disponible (base 128k) | llama3.2 | Hugging Face, 0 descargas | Fine-tune de investigación sobre WebShop, checkpoint intermedio |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 | llama3.2 | Hugging Face, ampliamente usado | Modelo base, capacidades generales y tool calling |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 | Apache 2.0 | Hugging Face | Alternativa permisiva con buen rendimiento en agentes |
| Phi-3.5-mini-instruct | 3,8B | 128.000 | MIT | Hugging Face | Buen razonamiento y código en tamaño similar |

## Limitaciones y advertencias

- Checkpoint intermedio (paso 1.000 de 5.248): no es el modelo final del run y su rendimiento en WebShop probablemente sea inferior al del checkpoint completo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento en WebShop ni en tareas generales.
- Riesgo de olvido catastrófico: el fine-tune sobre un entorno específico puede degradar capacidades generales del base Instruct.
- Sesgos heredados de Llama 3.2: sesgos de género, raza, idioma y cultura presentes en los datos de preentrenamiento de Meta.
- Riesgo de alucinación: como todo LLM, puede inventar productos, precios o atributos en el entorno WebShop.
- Idiomas: la model card no declara idiomas soportados; el entrenamiento en WebShop es en inglés, lo que puede reducir el rendimiento en castellano.
- Licencia llama3.2: uso comercial permitido bajo los términos de la licencia de Meta, con restricciones de atribución y de uso aceptable; conviene revisar la licencia completa antes de desplegar.
- Sin estado del optimizador: el checkpoint es "weights only", por lo que no se puede reanudar el entrenamiento exactamente desde este punto sin recuperar el estado desde la máquina original.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.
- Fecha de creación anómala (2026-12-12): conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.1000.5248
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal, run NR_RUN=srrwsiwm)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
