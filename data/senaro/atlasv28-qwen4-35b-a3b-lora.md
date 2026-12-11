# senaro/atlasv28-qwen4-35b-a3b-lora

## Resumen

Atlas v28 es un adaptador LoRA de investigación publicado por el usuario senaro sobre el modelo base senaro/atlasv27-trm-qwen4-35b-a3b, a su vez derivado de la familia Qwen4 en su variante 35B-A3B (arquitectura Mixture of Experts con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, según la nomenclatura del nombre). El adaptador se ha entrenado sobre un conjunto de datos propio de 3.431 conversaciones (kintsugicollective/atlas-dataset-v8-final) durante 3 épocas con rango LoRA 16 aplicado a los módulos de atención, en precisión bf16 y longitud máxima de 4.096 tokens.

El modelo se distribuye exclusivamente como pesos de adaptador PEFT en safetensors (0,1 GB de repositorio), no como checkpoint completo, por lo que requiere cargar el modelo base para su uso. La model card lo etiqueta explícitamente como "checkpoint de investigación, no apto para uso clínico ni en crisis", y advierte de que en una comprobación inicial no abordó el acceso a medios ni facilitó contacto de crisis ante un mensaje que describía riesgo suicida inmediato. Tampoco ha pasado evaluaciones de seguridad.

Su relevancia es por tanto acotada: se trata de un experimento de ajuste fino sobre un modelo Qwen4 MoE, útil para quien quiera reproducir el pipeline de entrenamiento o estudiar el comportamiento de adaptadores de bajo rango en modelos de este tamaño, pero sin garantías de calidad, seguridad ni licencia clara para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parámetros totales | Adaptador LoRA r=16 sobre módulos de atención; el modelo base es 35B-A3B (35.000 M totales, según nombre) |
| Parámetros activos | ~3.000 M en el modelo base (MoE, según nombre) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantización | No disponible (el adaptador se entrenó en bf16; cuantizaciones del base no especificadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere modelo base |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA de rango 16 aplicado a los módulos de atención del modelo base Qwen4-35B-A3B, que por su denominación corresponde a una arquitectura Mixture of Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El entrenamiento se realizó en bf16, durante 3 épocas, con longitud máxima de secuencia de 4.096 tokens, sobre el dataset kintsugicollective/atlas-dataset-v8-final, compuesto por 3.431 conversaciones.

No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla qué módulos de atención concretos (q_proj, k_proj, v_proj, o_proj) recibieron el adaptador. Un detalle técnico relevante es que el modelo no incluye plantilla Jinja de chat: el autor indica que debe usarse el fichero `encoding_qwen4.py` incluido en el repositorio para formatear las conversaciones, lo que implica un pipeline de tokenización personalizado y no estándar.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen4.
- Razonamiento y respuesta a instrucciones, presumiblemente ajustado al estilo del dataset Atlas v8.
- No se documenta soporte explícito de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles (no se declaran idiomas).
- No se documentan modos especiales (thinking, visión, audio).
- Formato de chat no estándar: requiere `encoding_qwen4.py` en lugar de plantilla Jinja.

## Casos de uso

- Investigación sobre ajuste fino con LoRA: el adaptador sirve para estudiar cómo un rango 16 sobre módulos de atención modifica el comportamiento de un MoE de 35B, comparando respuestas con y sin adaptador sobre el mismo prompt.
- Reproducción de pipelines de entrenamiento PEFT: el repositorio permite replicar la configuración (r=16, bf16, 3 épocas, 4.096 tokens) sobre el dataset Atlas v8 para experimentos académicos.
- Evaluación de seguridad de adaptadores: dado el aviso explícito del autor sobre el fallo en la prueba de riesgo suicida, es un caso de estudio útil para metodologías de red-teaming de adaptadores de bajo rango.
- Experimentos de formato de chat personalizado: el uso de `encoding_qwen4.py` permite probar pipelines de tokenización no estándar y medir su impacto en la calidad de la generación.
- Análisis de linaje de modelos derivados: útil para trazar la cadena Qwen4 → atlasv27 → atlasv28 y estudiar la deriva de comportamiento entre versiones.
- Prototipado interno no crítico: para tareas de generación de texto de baja responsabilidad en entornos controlados, siempre que se asuma la ausencia de evaluación de seguridad y de licencia clara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB (safetensors), pero requiere cargar el modelo base de 35B-A3B completo.
- VRAM estimada para el base en bf16: en torno a 70 GB para los 35.000 M de parámetros totales; con cuantización a 4 bits, aproximadamente 18-20 GB, aunque no se confirman cuantizaciones oficiales.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- En GPU de consumo: un base MoE de 35B en 4 bits podría caber en una RTX 4090 (24 GB) o RTX 3090, siempre que exista una cuantización GGUF compatible; no disponible en la información.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base con Transformers + PEFT; para servir en producción haría falta exportar la fusión de pesos y usar vLLM, TGI o llama.cpp, sin que el autor documente ninguno de estos flujos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Atlas v28 (este) | LoRA sobre 35B-A3B MoE | 4.096 (entrenamiento) | No disponible | Hugging Face, 0 descargas |
| Modelo base atlasv27-trm-qwen4-35b-a3b | 35B-A3B MoE | No disponible | No disponible | Hugging Face |
| Familia Qwen4-35B-A3B (original) | 35B-A3B MoE | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor advierte explícitamente de que no es apto para uso clínico ni en situaciones de crisis; en una comprobación inicial no abordó el acceso a medios ni facilitó contacto de crisis ante un mensaje de riesgo suicida inmediato.
- No ha pasado evaluaciones de seguridad formales.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Idiomas soportados no declarados; el comportamiento multilingüe es incierto.
- Contexto limitado a 4.096 tokens en entrenamiento, lo que restringe conversaciones largas y documentos extensos.
- Formato de chat no estándar (sin plantilla Jinja), lo que complica la integración con frameworks estándar y aumenta el riesgo de errores de formato.
- Riesgo de alucinación inherente al modelo base, sin evaluación específica publicada.
- Sesgos desconocidos: no se documenta ninguna evaluación de sesgos.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- Al ser un adaptador, cualquier cambio en el modelo base o en la tokenización puede romper la reproducibilidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/senaro/atlasv28-qwen4-35b-a3b-lora
- Modelo base: https://huggingface.co/senaro/atlasv27-trm-qwen4-35b-a3b
- Dataset de entrenamiento: kintsugicollective/atlas-dataset-v8-final (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Fichero de tokenización: `encoding_qwen4.py` (incluido en el repositorio del adaptador)
