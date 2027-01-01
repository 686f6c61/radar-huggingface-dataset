# pr-francis/Llama-3.2-3B-Instruct-bnb-4bit_finetuned

## Resumen

Ouro's adapter for Llama 3.2 3B es un adaptador LoRA de 18 MB que se aplica sobre el modelo base `michaelHenry1/Llama-3.2-3B-Instruct-bnb-4bit_finetuned`, un Llama 3.2 3B Instruct cuantizado en 4 bits y afinado previamente con 13.872 conversaciones. Lo desarrolla el usuario pr-francis dentro del proyecto Ouro, un chatbot conversacional que permite a los usuarios corregir respuestas incorrectas escribiendo una versión mejor; el adaptador se entrena precisamente con esas correcciones.

El interés del modelo no reside en su rendimiento bruto, sino en su planteamiento de despliegue y mejora continua: un adaptador ligero que puede superponerse a un modelo base ya afinado y cuantizado, con un coste de almacenamiento mínimo y un flujo de reentrenamiento reproducible mediante notebooks públicos. En el momento de la publicación, la versión del 30 de noviembre de 2025 se entrenó con solo 8 correcciones y se evaluó con 3, por lo que el autor reconoce explícitamente que la evidencia de mejora es insuficiente.

El modelo está orientado a generación de texto conversacional en inglés, con una arquitectura Llama 3.2 estándar de 3.000 millones de parámetros y una ventana de contexto de 128.000 tokens según la especificación de la familia Llama 3.2 (no declarada en la model card del adaptador). Su relevancia actual es como ejemplo de adaptación LoRA sobre modelos cuantizados en 4 bits para entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 3.2 (transformer decoder-only) con adaptador LoRA aplicado sobre la base cuantizada en 4 bits |
| Parametros totales | Base de 3.000 millones de parámetros; adaptador LoRA de 18 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card del adaptador (la familia Llama 3.2 soporta 128.000 tokens) |
| Tipos de cuantizacion | Base en 4 bits (bitsandbytes); adaptador LoRA en precisión de entrenamiento |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors, librería PEFT (adaptador LoRA) |
| Rango y configuracion LoRA | Rank 8, alpha 32, dropout 0,05; capas `q_proj`, `k_proj`, `v_proj`, `o_proj` |
| Modelo base | michaelHenry1/Llama-3.2-3B-Instruct-bnb-4bit_finetuned |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-generation |
| Librería | peft |

## Arquitectura y entrenamiento

El adaptador se superpone a un Llama 3.2 3B Instruct que previamente fue afinado con 13.872 conversaciones y cuantizado en 4 bits mediante bitsandbytes. El adaptador LoRA modifica únicamente las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con un rango de 8, alpha de 32 y dropout de 0,05, lo que mantiene el número de parámetros entrenables en el entorno de los 18 MB.

El entrenamiento se realizó durante 2 épocas con una tasa de aprendizaje de 0,0002 sobre un conjunto de 8 correcciones de usuarios, reservando 3 para evaluación, según la versión del 30 de noviembre de 2025. No se documenta uso de RLHF, DPO ni datos adicionales; el proceso completo está publicado en un notebook de reentrenamiento en GitHub. Dado el tamaño mínimo del conjunto de entrenamiento y de evaluación, no es posible extraer conclusiones estadísticas sobre la mejora que aportan las correcciones.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat de Llama 3.2 Instruct.
- Aprendizaje de correcciones de usuarios: el adaptador se entrena con respuestas corregidas manualmente procedentes del chatbot Ouro.
- Despliegue ligero mediante PEFT sobre el modelo base, sin necesidad de redistribuir el modelo completo.
- Ejecución sobre modelos cuantizados en 4 bits, lo que reduce los requisitos de memoria.
- Reentrenamiento reproducible con notebooks públicos y conjuntos de correcciones reducidos.
- No se declaran capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio en la información disponible.
- Capacidad multilingüe limitada al inglés según la etiqueta `language: en`.

## Casos de uso

- Corrección continua de un chatbot desplegado: el adaptador se reentrena periódicamente con las correcciones que los usuarios introducen en la interfaz de Ouro, de modo que el modelo mejora sin sustituir la base.
- Prototipado en entornos con GPU de consumo: al partir de una base en 4 bits y añadir únicamente 18 MB de adaptador, se puede experimentar con ajuste fino en hardware reducido.
- Aprendizaje de estilos de respuesta específicos: si las correcciones de los usuarios convergen hacia un tono o formato concreto, el LoRA lo recoge sin reentrenar el modelo completo.
- Evaluación académica de flujos de anotación humana: el repositorio documenta el proceso completo (recolección de correcciones, notebook de entrenamiento, evaluación), lo que sirve como referencia metodológica.
- Despliegue multiusuario por adaptadores: distintos adaptadores LoRA pueden cargarse sobre la misma base cuantizada, permitiendo personalizaciones por grupo sin duplicar los pesos.
- Investigación sobre el mínimo de datos necesario para ajustar un modelo conversacional: útil para estudiar cuántas correcciones hacen falta antes de observar mejoras medibles.
- Integración en aplicaciones de chat con presupuesto de almacenamiento ajustado: el repositorio completo ocupa 0,1 GB, adecuado para distribución rápida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 a 3,5 GB para el modelo base en 4 bits con contexto moderado; el adaptador añade decenas de megabytes.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para el modelo base en 4 bits; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son compatibles, aunque las dos últimas resultan sobredimensionadas para 3B.
- Cabe en GPU de consumo: sí, en tarjetas con 6 a 8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070, Apple Silicon con 16 GB unificados).
- Opciones de despliegue: Hugging Face Transformers con PEFT y bitsandbytes; también es posible convertir a GGUF, aunque la información disponible no documenta ese paso. No se reporta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro adapter (este) | Base 3B + LoRA de 18 MB | No disponible en el adaptador | PEFT / safetensors | Llama 3.2 | Hugging Face, 0 descargas |
| michaelHenry1/Llama-3.2-3B-Instruct-bnb-4bit_finetuned (base) | 3B | No disponible | safetensors, 4 bits | Llama 3.2 | Hugging Face |
| Llama-3.2-3B-Instruct original (Meta) | 3B | 128.000 tokens | safetensors, GGUF | Llama 3.2 | Hugging Face, amplia adopción |
| Otros adaptadores LoRA para Llama 3.2 3B | Variable | Según base | PEFT / safetensors | Llama 3.2 | Hugging Face |

La comparación no puede establecerse en términos de rendimiento porque no hay benchmarks publicados ni para el adaptador ni para el modelo base afinado. La principal diferencia frente al modelo original de Meta es el entrenamiento con conversaciones y correcciones de usuarios; el coste de esa personalización es la dependencia del adaptador sobre la base cuantizada.

## Limitaciones y advertencias

- Entrenamiento con solo 8 correcciones y evaluación con 3: la evidencia de mejora es anecdótica y el sesgo hacia esos ejemplos concretos puede introducir comportamientos no deseados en el resto del espacio de conversación.
- No hay benchmarks publicados que respalden la calidad del adaptador ni del modelo base afinado.
- Riesgo de alucinación heredado del modelo Llama 3.2 3B Instruct, agravado por la baja capacidad del modelo base.
- El adaptador solo cubre inglés; las respuestas en otros idiomas no están garantizadas.
- La cuantización en 4 bits del modelo base introduce pérdida de precisión adicional a la del ajuste.
- La licencia Llama 3.2 Community License impone restricciones al uso comercial (umbral de 700 millones de usuarios activos mensuales y cláusulas de atribución); el usuario debe revisar los términos antes de producción.
- Los datos de entrenamiento conservan sus propias licencias, documentadas en el repositorio de GitHub del proyecto.
- La model card no documenta la ventana de contexto efectiva tras el ajuste y cuantización, ni el comportamiento con prompts largos.
- El adaptador requiere cargar el modelo base michaelHenry1/Llama-3.2-3B-Instruct-bnb-4bit_finetuned, por lo que cualquier cambio o eliminación de ese repositorio afectaría al despliegue.
- No se documenta cómo manejar el formato de chat ni el token de fin de turno; se asume el estándar de Llama 3.2 Instruct.

## Enlaces

- [Hugging Face: pr-francis/Llama-3.2-3B-Instruct-bnb-4bit_finetuned](https://huggingface.co/pr-francis/Llama-3.2-3B-Instruct-bnb-4bit_finetuned)
- [Hugging Face: michaelHenry1/Llama-3.2-3B-Instruct-bnb-4bit_finetuned (modelo base)](https://huggingface.co/michaelHenry1/Llama-3.2-3B-Instruct-bnb-4bit_finetuned)
- [Hugging Face Spaces: chatbot Ouro](https://huggingface.co/spaces/pr-francis/chatbot-ui)
- [GitHub: proyecto PersonalChatbot](https://github.com/pr-francis/PersonalChatbot)
- [Notebook de reentrenamiento sobre correcciones](https://github.com/pr-francis/PersonalChatbot/blob/main/notebooks/6_retrain_on_corrections.ipynb)
- [Licencia Llama 3.2](https://www.llama.com/llama3_2/license/)
- [Sección de datos y licencias del proyecto](https://github.com/pr-francis/PersonalChatbot#data-and-licenses)
