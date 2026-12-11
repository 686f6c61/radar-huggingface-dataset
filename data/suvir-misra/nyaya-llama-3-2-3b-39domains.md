# Suvir-Misra/Nyaya-Llama-3.2-3B-39Domains

## Resumen

Nyaya-Llama-3.2-3B-39Domains es un modelo de lenguaje especializado en derecho indio y en el impuesto sobre bienes y servicios (GST) de la India, desarrollado por Suvir-Misra. Se construye sobre Llama-3.2-3B-Instruct en su variante ya cuantizada a 4 bits para MLX (mlx-community/Llama-3.2-3B-Instruct-4bit), por lo que hereda la arquitectura transformer decoder-only de Llama 3.2 con 3.212.749.824 parametros totales y una ventana de contexto de 128.000 tokens segun la familia base.

El modelo resuelve el problema de aplicar un LLM generalista a consultas legales y fiscales indias con trazabilidad de fuentes: incorpora anclaje a citas mediante marcadores de la forma corchete SRC-i, abstencion estricta cuando no hay base normativa y respuestas con plazos estatutarios. Su relevancia actual reside en que combina tecnicas de merge de pesos (DARE-TIES + Darwin V7), ajuste fino con DoRA, DPO anclado a referencias y interpolacion WiSE-FT, todo empaquetado en formato MLX de 4 bits de 2,0 GB, lo que lo hace ejecutable en Apple Silicon de gama consumer.

La ficha se basa exclusivamente en la informacion del repositorio de Hugging Face y su model card; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), pesos cuantizados a 4 bits para MLX |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; la familia Llama 3.2 3B-Instruct declara 128.000 tokens, pero no se confirma en este checkpoint |
| Tipos de cuantizacion | 4 bits (MLX); no se documentan otras variantes en el repo |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 (license: llama3.2) |
| Formato de pesos | safetensors en formato MLX (libreria mlx); repo de 2,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct en 4 bits para MLX y se especializa mediante un pipeline de tres etapas descrito en la model card. La etapa 1 combina ajuste fino supervisado con DoRA sobre multiples fuentes: el corpus nyaya_coldweight, el corpus de 39 dominios Moe-from-scratch/trinity y ejercicios estatutarios dirigidos; posteriormente aplica souping de checkpoints con SWA (average de pesos). La etapa 2 aplica DPO anclado a referencias junto con entrenamiento contrastivo negativo orientado a abstencion estricta, anclaje con marcadores de fuente y plazos estatutarios, seguido de replay de SFT. La etapa 3 interpola los pesos mediante WiSE-FT evaluando sobre el benchmark ColdWeight de 25 casos multi-dominio de derecho indio; la configuracion reportada como mejor es "Diverse Mixed Boost" con lambda = 0,65.

Antes del entrenamiento, los pesos y adaptadores locales de GST se fusionan con checkpoints de derecho indio de Hugging Face mediante DARE-TIES y Darwin V7. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta de los datasets ni los hiperparametros de las etapas de DPO y WiSE-FT. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal; el unico rasgo de despliegue reseñable es la cuantizacion 4-bit nativa para MLX.

## Capacidades

- Generacion de texto conversacional en ingles orientada a consultas legales y fiscales.
- Razonamiento juridico sobre derecho indio en 39 dominios, con enfasis en GST.
- Anclaje a fuentes mediante marcadores de la forma corchete SRC-i, que permiten trazar la respuesta a la norma citada.
- Abstencion estricta: el modelo esta entrenado para no responder cuando no dispone de base normativa suficiente.
- Recuperacion de plazos estatutarios en las respuestas.
- Capacidad de seguir instrucciones heredada de Llama-3.2-3B-Instruct.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el pipeline de entrenamiento incluye drills estatutarios, pero no se declara capacidad agentica.
- Capacidades multilingues: limitadas al ingles; no se declara soporte de hindi ni de otras lenguas indias.
- Capacidades especiales: no se declaran modos de razonamiento extendido, vision ni audio.

## Casos de uso

- Asistencia en consultas de GST: el modelo puede responder preguntas sobre tipos, plazos de presentacion y obligaciones asociadas a operaciones gravadas, apoyandose en el anclaje SRC-i para citar la norma aplicable y en la abstencion cuando la consulta cae fuera de los 39 dominios cubiertos.
- Triaje legal de primer nivel: en un bufete o departamento juridico, se puede usar para clasificar consultas entrantes por dominio (laboral, societario, fiscal, etc.) y derivar solo los casos complejos a un profesional, reduciendo el tiempo de clasificacion manual.
- Generacion de borradores con trazabilidad: al producir resumenes o borradores de respuestas, los marcadores de fuente permiten que un revisor humano verifique cada afirmacion contra la norma citada, lo que encaja en flujos de revision documental.
- Formacion y autoaprendizaje juridico: estudiantes o profesionales junior pueden plantear casos practicos y recibir respuestas con plazos y referencias, usando la abstencion del modelo como señal de que el caso requiere consulta directa a la ley.
- Prototipado local en Apple Silicon: gracias al formato MLX 4-bit y sus 2,0 GB, se puede desplegar en un Mac con chip de la serie M para demos internas o pruebas de concepto sin depender de infraestructura cloud.
- Evaluacion comparativa de tecnicas de ajuste: investigadores interesados en merge de pesos, DoRA, DPO anclado y WiSE-FT pueden usar este checkpoint como referencia reproducible de un pipeline completo sobre un dominio vertical.
- Filtrado de consultas fuera de alcance: la abstencion estricta permite integrar el modelo como capa previa que detecta preguntas sin cobertura normativa y las redirige a un sistema de escalado humano.

## Benchmarks y rendimiento

La model card reporta un unico resultado sobre el benchmark interno ColdWeight de 25 casos multi-dominio de derecho indio:

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ColdWeight (25 casos, derecho indio multi-dominio) | Diverse Mixed Boost, lambda = 0,65 | 23/25 (92,0%) |

No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible. El resultado de ColdWeight es un benchmark propio del autor y no permite comparacion directa con otros modelos sin acceso al conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB de pesos en 4 bits, mas overhead de activaciones y cache KV; el repo ocupa 2,0 GB.
- GPU recomendadas: el formato es MLX, por lo que el hardware objetivo son chips de Apple (series M1, M2, M3, M4); no se documenta soporte para GPU NVIDIA o AMD en esta variante.
- Cabe en hardware consumer: si, en equipos Apple Silicon con memoria unificada suficiente (8 GB o mas recomendable para contexto moderado).
- Opciones de despliegue: libreria mlx y mlx-lm en macOS; no se documenta vLLM, llama.cpp, Ollama ni TGI para esta variante, y al ser safetensors MLX no es directamente compatible con esos motores sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyaya-Llama-3.2-3B-39Domains | 3,21 B | No confirmado (familia base: 128k) | Derecho indio y GST, 39 dominios | Llama 3.2 | Hugging Face, formato MLX 4-bit |
| mlx-community/Llama-3.2-3B-Instruct-4bit | 3,21 B | 128k (familia base) | Generalista | Llama 3.2 | Hugging Face, MLX 4-bit |
| Llama-3.2-3B-Instruct (Meta) | 3,21 B | 128k | Generalista | Llama 3.2 | Hugging Face, safetensors |
| Modelos legales indios alternativos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion con otros modelos legales indios no esta disponible en la informacion proporcionada; no se identifican alternativas directas con las mismas caracteristicas en el repositorio consultado.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; las consultas en hindi u otras lenguas indias pueden degradar la calidad o provocar respuestas en ingles.
- Aunque incorpora abstencion estricta, sigue siendo un modelo de 3B parametros: el riesgo de alucinacion normativa persiste y toda respuesta debe verificarse contra la fuente citada antes de uso profesional.
- El resultado de 23/25 se obtiene sobre un benchmark interno del autor (ColdWeight, 25 casos); no hay validacion externa ni comparacion con benchmarks estandar, por lo que la cifra no es directamente extrapolable a produccion.
- La licencia Llama 3.2 impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos completos antes de desplegar en un producto.
- La cuantizacion 4-bit puede introducir perdida de precision en razonamientos juridicos largos o en la recuperacion exacta de plazos y cifras.
- El checkpoint esta empaquetado para MLX; no es portable directamente a ecosistemas CUDA sin conversion y revalidacion.
- No se documentan sesgos especificos, pero al entrenarse sobre corpus legales indios puede reflejar sesgos presentes en esas fuentes.
- El repo registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suvir-Misra/Nyaya-Llama-3.2-3B-39Domains
- Modelo base: https://huggingface.co/mlx-community/Llama-3.2-3B-Instruct-4bit
- Resultados de evaluacion: https://huggingface.co/Suvir-Misra/Nyaya-Llama-3.2-3B-39Domains/blob/main/eval_39domains_3b_results.txt
- Documentacion de MLX: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
