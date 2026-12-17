# patrickamadeus/tauretail_Llama-3.2-3B_IWMrealshared_bs16_WM.414.414_IL.500.964

## Resumen

`tauretail_Llama-3.2-3B_IWMrealshared_bs16_WM.414.414_IL.500.964` es un fine-tune completo (SFT) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario de Hugging Face `patrickamadeus` dentro de un experimento de investigación sobre agentes y modelos del mundo en el entorno tau-bench retail. No es un modelo de propósito general: es un checkpoint intermedio (paso 500 de un plan de 964 pasos) de una receta de dos etapas orientada a generar respuestas de agente en tareas de atención al cliente minorista.

El entrenamiento combina primero una etapa de "world model" (6.611 filas de transiciones estado-acción a observación siguiente, 1 época completa) y después una etapa de imitación de experto sobre 4.838 trayectorias de agente retail (1,65 épocas al paso 500). El modelo resultante tiene 3.606.752.256 parámetros en pesos safetensors y se distribuye bajo licencia Llama 3.2.

Su relevancia es acotada y experimental: sirve como artefacto reproducible de una ablación concreta (brazo IWM) con configuración, hashes de dataset y commit registrados en el repositorio `patrickamadeus/imagined-experience`, y reporta un resultado de 23,5 % de éxito en las 115 tareas de test de tau-bench retail. No está pensado como sustituto generalista de Llama 3.2 3B Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, fine-tune completo) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo de Llama 3.2 3B: no disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | No disponible en la model card (heredados del modelo base, no documentados) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (tamaño del repo: 7,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se somete a un fine-tune completo con LlamaFactory SFT: learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW 8-bit, longitud máxima de 4.096 tokens y semilla 0. El nombre del checkpoint codifica dos etapas secuenciales: `WM.414.414` (etapa de world model, 414 pasos sobre 6.611 filas, 1,00 época, inicializada desde el modelo base) e `IL.500.964` (etapa de imitación de experto, 4.838 trayectorias retail de APIGen-MT-5k con semilla 0, limpiadas y reproducidas en tau-bench, un registro por respuesta de agente; el checkpoint es una instantánea en el paso 500 de un plan de 964 pasos, equivalente a 1,65 épocas).

La etapa de world model entrena al modelo para predecir la observación siguiente a partir de un estado y una acción, mezclando transiciones expertas reales con alternativas generadas por Llama-3.2-3B-Instruct etiquetadas con el resultado que devolvió el entorno real. El batch efectivo es de 16 filas por paso (un paso = una actualización de optimizador). No se documenta RLHF, DPO ni decodificación especulativa; el entrenamiento es SFT supervisado puro sobre datos de trayectoria. El estado del optimizador no se publica, solo los pesos, y la configuración exacta, hashes de dataset y commit de git quedan en la carpeta `resume/` del repositorio.

## Capacidades

- Generación de texto y seguimiento de instrucciones heredados de Llama 3.2 3B Instruct, reorientados mediante SFT hacia el dominio de agente retail.
- Generación de respuestas de agente en entornos tipo tau-bench: selección de acciones y llamadas a herramientas dentro de un bucle de conversación con cliente simulado.
- Razonamiento multi-paso acotado a la tarea de atención al cliente minorista (hasta 30 pasos de agente en la evaluación reportada).
- Modelado de transiciones estado-acción a observación siguiente (capacidad de world model adquirida en la primera etapa).
- Soporte de tool calling: no documentado explícitamente en la model card; la evaluación en tau-bench implica uso de herramientas, pero no se detalla el formato.
- Capacidades multilingües: no disponibles en la documentación del checkpoint.
- Modo thinking, visión, audio: no disponibles.

## Casos de uso

- Evaluación reproducible de agentes retail en tau-bench: el checkpoint permite reproducir el resultado de 23,5 % de éxito en las 115 tareas de test con 4 ensayos y 30 pasos de agente, usando Qwen3.8-27B-FP8 como cliente simulado y temperatura 0.
- Investigación en world models para agentes: la etapa `WM.414.414` está diseñada para predecir la observación siguiente a partir de estado y acción, lo que permite estudiar planificación basada en modelo en entornos de comercio electrónico.
- Ablaciones controladas de recetas de entrenamiento: al publicar configuración, hashes de dataset y commit, el checkpoint sirve como punto de comparación frente a otros brazos del mismo experimento (por ejemplo, variantes sin filas de world model o con datos sintéticos).
- Generación de trayectorias sintéticas de atención al cliente: el modelo puede producir respuestas de agente sobre las que filtrar y construir datasets de imitación, dado que fue entrenado con 4.838 trayectorias de APIGen-MT-5k.
- Prototipado de asistentes de devoluciones y pedidos en un entorno simulado: con 4.096 tokens de contexto y 30 pasos de agente, encaja en bucles de decisión cortos con estado de conversación explícito.
- Estudio de degradación por checkpoint intermedio: al ser una instantánea en el paso 500 de 964, permite medir cómo evoluciona el rendimiento a lo largo del schedule de SFT.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| tau-bench retail (115 tareas de test) | pass^1 / pass^4, éxito (%) | 23,5 | 4 ensayos, 30 pasos de agente, temperatura 0, cliente = Qwen3.8-27B-FP8, pesos en la actualización 500 de 964 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible. El único dato de rendimiento es el de tau-bench retail indicado arriba, y corresponde a un checkpoint intermedio, no al final del schedule.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 7,2 GB solo de pesos, más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,6-4 GB de pesos; en 4 bits, aproximadamente 2-2,5 GB. No se publican cuantizaciones oficiales del checkpoint.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servir en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas de 6-8 GB con cuantización de 4-8 bits, siempre que se generen las cuantizaciones a partir de los safetensors publicados.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión) y transformers con `AutoModelForCausalLM`. No hay artefactos GGUF ni cuantizaciones listas en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_IWMrealshared (este checkpoint) | 3,6 B | 4.096 (entrenamiento) | 23,5 % éxito en tau-bench retail (checkpoint intermedio) | llama3.2 | Hugging Face, 27 descargas, 0 likes |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens (nativo) | No comparable en tau-bench retail en la información disponible | llama3.2 | Hugging Face, modelo base oficial |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | No disponible en la información proporcionada | Apache 2.0 (según el modelo original, no verificado aquí) | Hugging Face |

La comparación directa con Llama-3.2-3B-Instruct no es posible con los datos disponibles: el checkpoint es un fine-tune de dominio sobre tau-bench retail y no se reporta la línea base del modelo base en esa misma evaluación. Frente a alternativas generalistas de 3 B, este checkpoint pierde amplitud de dominio a cambio de especialización en agentes retail, y su contexto de entrenamiento (4.096 tokens) es inferior al nativo del modelo base.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 964): el rendimiento final del schedule no está documentado y probablemente difiera del reportado.
- El resultado de 23,5 % de éxito en tau-bench retail es bajo en términos absolutos y se obtuvo con un cliente simulado concreto (Qwen3.8-27B-FP8) y temperatura 0; no es extrapolable a otros entornos ni a clientes reales.
- El fine-tune está especializado en un único dominio (retail, tau-bench); el rendimiento en tareas generales de lenguaje, código o matemáticas no está medido y puede haberse degradado respecto al modelo base.
- No se documentan idiomas soportados ni evaluación multilingüe del checkpoint.
- Sesgos conocidos: no documentados por el autor; hereda los del modelo base Llama 3.2, no analizados aquí.
- Riesgo de alucinación: no evaluado; en tareas de agente con herramientas, las alucinaciones de acción o de estado del pedido son un riesgo operativo relevante.
- Restricciones de licencia: licencia Llama 3.2, con las condiciones de uso, atribución y política de uso aceptable de Meta; no es una licencia permisiva tipo Apache o MIT y requiere revisión antes de uso comercial.
- Solo se publican pesos safetensors; no hay cuantizaciones oficiales, tokenizer empaquetado distinto del base ni estado del optimizador, lo que limita la reproducibilidad exacta del entrenamiento sin el repositorio externo.
- El nombre del checkpoint codifica hiperparámetros y etapas; cualquier uso en producción exige fijar la revisión exacta del repo, ya que el autor puede sobrescribir archivos.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_IWMrealshared_bs16_WM.414.414_IL.500.964
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (ramas `repro/srreal`, archivos `report/DESIGN.md`, `report/DECISIONS.md`, `HF_UPLOAD.md`)
- tau-bench (entorno de evaluación citado): no se proporciona URL en la información disponible
- APIGen-MT-5k (dataset citado): no se proporciona URL en la información disponible
