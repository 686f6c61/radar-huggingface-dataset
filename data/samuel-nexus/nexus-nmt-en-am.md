# samuel-nexus/nexus-nmt-en-am

## Resumen

Nexus-NMT es un modelo de traducción automática neuronal bidirectional inglés–amhárico desarrollado por el usuario samuel-nexus y publicado en Hugging Face. Se trata de un transformer construido desde cero (no es un fine-tuning de un modelo preexistente) con 105,6 millones de parámetros, entrenado en precisión FP32 pura durante 5 épocas y 452.000 pasos, alcanzando una pérdida final de aproximadamente 2,8.

El modelo resuelve la traducción en ambos sentidos entre inglés (en) y amhárico (am), un par lingüístico con escasa cobertura en los grandes modelos multilingües comerciales. Su relevancia radica en que el amhárico, con más de 30 millones de hablantes, suele estar infrarrepresentado en los corpus de entrenamiento de los modelos generalistas, por lo que un modelo dedicado puede ofrecer un comportamiento más predecible en este par.

El repositorio ocupa 0,4 GB y se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales. El modelo requiere código personalizado (`custom_code`, arquitectura `nexus_nmt`) y se publica en formato PyTorch. La información pública disponible es escasa: no se detallan la composición del dataset, la longitud de contexto ni los resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (custom_code, `nexus_nmt`), entrenado desde cero |
| Parametros totales | 105,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP32) |
| Idiomas soportados | ingles (en), amharico (am) |
| Licencia | MIT |
| Formato de pesos | PyTorch (requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

La model card indica que se trata de un transformer personalizado entrenado desde cero para traducción bidireccional, con 105,6 millones de parámetros y precisión FP32 pura. El entrenamiento se completó en 5 de 5 épocas y 452.000 pasos, con una pérdida final de aproximadamente 2,8. No se especifica el número de tokens de entrenamiento, la composición del corpus, el tokenizador empleado ni si se aplicaron técnicas de alineación como RLHF o DPO.

Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o variantes híbridas. El modelo se distribuye con código propio (`custom_code`), lo que implica que para cargarlo es necesario habilitar la ejecución de código remoto en la librería de transformers. La ausencia de detalles sobre el dataset y la tokenización limita la reproducibilidad del entrenamiento.

## Capacidades

- Traducción bidireccional inglés → amhárico y amhárico → inglés.
- Generación de texto traducido en precisión FP32, sin cuantizaciones publicadas.
- Modelo dedicado a un único par lingüístico, sin capacidades multilingües más allá de los dos idiomas declarados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking), visión ni audio.
- No se documentan capacidades de código o matemáticas.

## Casos de uso

- Traducción de documentación técnica del inglés al amhárico: el modelo puede procesar textos de referencia y generar versiones en amhárico para equipos locales, con la ventaja de ser un modelo pequeño (105,6 M) desplegable en infraestructura modesta.
- Localización de interfaces y contenidos web: integrado en un pipeline de publicación, traduce cadenas de texto y contenidos editoriales entre ambos idiomas sin depender de APIs externas, gracias a la licencia MIT.
- Atención al cliente en amhárico: permite traducir consultas de usuarios amharoparlantes al inglés para que un agente o sistema posterior las procese, y devolver la respuesta traducida al amhárico.
- Subtitulado y transcripción bilingüe: combinado con un sistema de reconocimiento de voz, traduce transcripciones del inglés al amhárico para generar subtítulos en entornos con conectividad limitada.
- Investigación lingüística sobre pares de bajos recursos: al ser un transformer entrenado desde cero con licencia permisiva, sirve como base para experimentos de aumentación de datos y evaluación de técnicas de traducción en amhárico.
- Despliegue en el borde (edge): con 105,6 M de parámetros y pesos FP32, el modelo puede ejecutarse en CPUs o GPUs de gama baja dentro de aplicaciones de traducción offline, algo inviable con modelos multilingües de mayor tamaño.
- Traducción de correspondencia administrativa y legal: para organismos que gestionan comunicaciones en ambos idiomas y necesitan un traductor autoalojado que no envíe datos a servicios de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP32 de 105,6 M de parámetros ocupan aproximadamente 0,42 GB; con overhead de activaciones y tokenizador, se estima un consumo de alrededor de 1 GB de VRAM o RAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria, incluidas GTX 1650, RTX 3050, RTX 4090, A100 o H100; el modelo no aprovecha las GPU de gama alta por su reducido tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: al requerir `custom_code`, la carga debe hacerse con `transformers` y `trust_remote_code=True`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF impide su uso directo en llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nexus-NMT en-am | 105,6 M | no disponible | en, am | MIT | PyTorch (custom_code) |
| Helsinki-NLP/opus-mt-en-am | no disponible | no disponible | en, am | CC-BY-4.0 | PyTorch, safetensors |
| NLLB-200 distilled 600M | 600 M | 512 tokens | 200 idiomas | CC-BY-NC-4.0 | PyTorch, safetensors |
| M2M-100 418M | 418 M | 1024 tokens | 100 idiomas | MIT | PyTorch |

La comparativa se basa en datos públicos de esos modelos; no se dispone de resultados de benchmarks de Nexus-NMT que permitan contrastar calidad de traducción. Frente a Opus-MT, Nexus-NMT ofrece licencia MIT y un tamaño ligeramente superior, pero carece de documentación sobre su corpus. Frente a NLLB y M2M-100, es mucho más pequeño y solo cubre un par lingüístico, aunque su licencia es más permisiva que la de NLLB (no comercial).

## Limitaciones y advertencias

- No se documenta la composición del dataset de entrenamiento, por lo que se desconocen los sesgos de dominio y la calidad de las traducciones en registros formales o técnicos.
- La pérdida final de ~2,8 no se acompaña de métricas de calidad (BLEU, chrF, COMET), lo que impide evaluar su rendimiento real frente a alternativas.
- Riesgo de alucinación y de traducciones literalizadas en frases idiomáticas o terminología especializada, habitual en modelos entrenados desde cero con corpus no documentados.
- Longitud de contexto no especificada: no se puede garantizar el comportamiento en documentos largos.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- No hay pesos cuantizados publicados (GGUF, GPTQ, AWQ), lo que limita el despliegue en herramientas estándar de inferencia eficiente.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre la calidad ni sobre posibles reclamaciones de derechos sobre los datos de entrenamiento.
- El repositorio tiene muy pocas descargas (52) y ninguna interacción social, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuel-nexus/nexus-nmt-en-am
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
