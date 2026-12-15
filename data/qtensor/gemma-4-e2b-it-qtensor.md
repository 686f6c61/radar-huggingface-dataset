# Qtensor/gemma-4-e2b-it-qtensor

## Resumen

Gemma-4-e2b-it-qtensor es una versión cuantizada del modelo Google Gemma 4 E2B instruct, publicada por Qtensor. Se trata de un modelo de generación de texto en formato FP8 con kernels Triton propios, orientado a despliegue en dispositivos edge y entornos donde el ahorro de memoria y el rendimiento en inferencia son críticos. El repositorio ocupa 10,4 GB y el checkpoint contiene aproximadamente 3.498 millones de parámetros en pesos completos según los metadatos del Hub.

El modelo hereda las capacidades del Gemma 4 E2B-it base: generación de texto conversacional, razonamiento y soporte de modo thinking, con etiquetas think en la plantilla de chat. La cuantización FP8 reduce el espacio de pesos respecto al modelo original, lo que facilita su ejecución en GPUs con menor VRAM y en plataformas de inferencia acelerada mediante Triton. Su licencia dual qtensor-dual-license y el acceso restringido (gated) en Hugging Face condicionan su uso en producción.

La relevancia de esta ficha radica en que permite evaluar rápidamente una alternativa cuantizada del Gemma 4 E2B-it para pipelines de inferencia en edge, con requisitos de hardware más bajos que el modelo en precisión completa, pero con las advertencias propias de una cuantización FP8 y de una licencia no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, decodificador) |
| Parametros totales | 3.498.106.147 (pesos completos según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (cuantización propia Qtensor con kernels Triton) |
| Idiomas soportados | inglés (etiqueta `en`; resto no disponible) |
| Licencia | qtensor-dual-license (acceso restringido/gated) |
| Formato de pesos | safetensors, con código personalizado (`custom_code`, `qtensor_gemma4`) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E2B-it, un transformer de decodificador de la familia Gemma 4 en su variante E2B instruct. La versión publicada por Qtensor aplica una cuantización FP8 sobre los pesos del modelo base, acompañada de kernels Triton para ejecutar las operaciones cuantizadas de forma eficiente. El repositorio incluye código personalizado (`qtensor_gemma4`) que implementa la carga y la inferencia de los pesos cuantizados dentro de transformers.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base, más allá de que se trata de la variante instruct de Gemma 4 E2B. La innovación técnica destacable de esta publicación es la propia cuantización FP8 con kernels Triton, que busca reducir la huella de memoria y acelerar la inferencia en hardware con soporte FP8. Tampoco se detallan métodos de calibración ni el impacto medido de la cuantización sobre la calidad.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con modo thinking, mediante etiquetas think en la plantilla de chat.
- Soporte de tool calling y function calling heredado del modelo base instruct (no verificado en la información disponible).
- Capacidades de agentes y razonamiento multi-paso derivadas del modelo base (no verificadas en la información disponible).
- Capacidades multilingües: solo se declara inglés; el resto no disponible.
- Ejecución de inferencia cuantizada en FP8 con kernels Triton y código personalizado en transformers.
- No se declaran capacidades de visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Atención al cliente automatizada en inglés: el modelo puede gestionar conversaciones multi-turno y responder en modo conversacional; la ventana de contexto no está documentada, por lo que habría que validarla antes de desplegarlo en producción.
- Despliegue en dispositivos edge: la cuantización FP8 y los kernels Triton reducen la memoria necesaria frente al modelo en precisión completa, lo que permite ejecutar el modelo en GPUs de gama media o en plataformas con soporte FP8.
- Asistentes de razonamiento con modo thinking: el modelo puede activar las etiquetas think para tareas que requieren pasos intermedios de razonamiento antes de la respuesta final.
- Integración en pipelines de generación de texto con transformers: el repositorio incluye código personalizado (`qtensor_gemma4`) que permite cargar el modelo cuantizado directamente desde la librería transformers.
- Prototipado de agentes con tool calling: al heredar el formato instruct de Gemma 4 E2B, puede utilizarse en flujos de llamada a funciones, siempre que se valide el comportamiento tras la cuantización.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de FP8 frente al modelo base google/gemma-4-E2B-it en tareas de generación y razonamiento.
- Inferencia de bajo coste en entornos de investigación: el tamaño reducido del checkpoint (10,4 GB en el repo) facilita experimentos con menos recursos que el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos FP8 y ~3,5 mil millones de parámetros, el peso del modelo ronda los 3,5 GB, a lo que hay que sumar la memoria de activaciones y del contexto.
- GPU recomendadas: no disponible en la información proporcionada; por el uso de FP8 y Triton, se beneficia de GPUs con soporte FP8 (por ejemplo, arquitecturas Hopper o Ada), aunque no se confirma compatibilidad con modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con al menos 8 GB de VRAM si se confirma el soporte FP8/Triton, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: transformers con el código personalizado `qtensor_gemma4`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qtensor/gemma-4-e2b-it-qtensor | 3.498.106.147 (FP8) | no disponible | qtensor-dual-license (gated) | Hugging Face, acceso restringido |
| google/gemma-4-E2B-it | no disponible en la información | no disponible | licencia de Gemma (no confirmada aquí) | Hugging Face, modelo base |
| Otras cuantizaciones de Gemma 4 E2B | no disponible | no disponible | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre esta versión cuantizada y el modelo base ni con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización FP8 puede degradar la calidad de las respuestas respecto al modelo base; no se han publicado métricas que cuantifiquen esa pérdida.
- El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- La licencia qtensor-dual-license no es estándar; hay que revisar sus términos antes de cualquier uso comercial.
- Solo se declara soporte de inglés; el comportamiento en otros idiomas no está documentado.
- No se documenta la longitud de contexto, lo que impide planificar casos de uso con ventanas largas sin validación previa.
- El repositorio incluye código personalizado (`custom_code`, `qtensor_gemma4`), lo que implica dependencias adicionales y riesgo de incompatibilidades con versiones de transformers o de Triton.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos sobre su mitigación en esta versión.
- Sesgos conocidos: no disponible.
- No se dispone de información sobre latencia, throughput ni requisitos de hardware verificados para producción.

## Enlaces

- Hugging Face: https://huggingface.co/Qtensor/gemma-4-e2b-it-qtensor
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
