# TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16

## Resumen

Qwen4-35B-A3B-AntiOverthink-Preview-BF16 es un finetune de la comunidad de sistemas de la Universidad Nacional de Lanus (TeamUNLa) sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El objetivo del ajuste es reducir la tendencia del modelo original a extender en exceso sus bloques de razonamiento (etiquetas think), de modo que genere respuestas iguales o mejores en una fraccion del tiempo de computo.

Se trata de una version preliminar (preview) publicada en formato BF16 con pesos en safetensors, orientada a despliegue local y compatible con endpoints de la API de OpenAI. Ademas del MoE de 35B, el modelo incorpora una cache de embeddings n-gram de 20.000 millones de parametros y cabezas MTP de 2.000 millones, lo que eleva el recuento total de pesos a unos 56.800 millones de parametros.

Es relevante porque aborda uno de los costes practicos mas habituales en modelos con modo de razonamiento: el gasto excesivo de tokens de pensamiento que alarga latencia y consumo de computo en aplicaciones de produccion y en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) de tipo qwen4_moe, con cache de embeddings n-gram y cabezas MTP |
| Parametros totales | 56.823.261.843 (~56,8B segun metadatos del Hub; 35B MoE + 20B embeddings n-gram + 2B MTP segun la model card) |
| Parametros activos | ~3B por token (MoE); no disponible el detalle exacto de activacion de la cache n-gram |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Existen cuantizaciones EXL3 publicadas en el indice LLMs-UNLa; el repositorio BF16 no incluye GGUF ni otras cuantizaciones |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE denominada qwen4_moe con 35.000 millones de parametros totales y unos 3.000 millones activos por token, a los que se suman una cache de embeddings n-gram de 20.000 millones de parametros (pensada para recuperacion de n-gramas en inferencia, con streaming desde disco) y cabezas MTP (multi-token prediction) de 2.000 millones. El finetune de TeamUNLa se presenta como un ajuste sobre Qwen4-35B-A3B, con relacion base_model_relation: finetune, realizado a partir del trabajo previo de harness-hub (Qwen4-35B-A3B-opencode-adapted-xhigh-preview) como punto de partida. La model card incluye una advertencia sobre la cache de embeddings n-gram, que puede leerse desde disco en tiempo de ejecucion, pero requiere un SSD porque los discos mecanicos no tienen latencia suficiente para busquedas aleatorias en tiempo real.

Las etiquetas del Hub incluyen "merge" y "moe", lo que sugiere que el ajuste incorpora tecnicas de fusion de pesos, aunque la model card no detalla el metodo exacto. El objetivo del entrenamiento es reducir el exceso de razonamiento (overthinking): acortar los bloques de pensamiento delimitados por etiquetas think sin degradar la calidad de la respuesta. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO mas alla de la referencia generica al ajuste y la alineacion mencionada en la descripcion de la version futura. La model card indica que la version final v1.0 incluira mejoras en el ajuste, la plantilla de chat, las cabezas MTP y un modelo borrador DFlash dedicado, lo que no se encuentra en esta preview.

## Capacidades

- Generacion de texto y conversacion multi-turno en espanol e ingles.
- Razonamiento con modo de pensamiento acortado: reduce la verbosidad de los bloques de razonamiento respecto al modelo base, manteniendo calidad equivalente o superior segun la model card.
- Generacion de codigo, con etiqueta orientada a uso como agente de programacion (opencode-adapted heredado del trabajo previo de harness-hub).
- Compatibilidad con endpoints de la API de OpenAI y despliegue como servidor local (TabbyAPI), lo que permite integrarlo como agente en VS Code y otros IDE.
- Capacidad multimodal de entrada image-text-to-text segun las etiquetas del Hub, aunque la model card no detalla el soporte de vision.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada; la etiqueta de "agente" sugiere uso en flujos con herramientas, pero no se confirma.
- Capacidades multilingues limitadas a espanol e ingles.

## Casos de uso

- Generacion de codigo como asistente en IDE: el modelo se sirve con TabbyAPI como endpoint compatible con la API de OpenAI, de modo que puede conectarse directamente a VS Code y otros editores para autocompletado y generacion de funciones.
- Agente de programacion multi-paso: gracias a las cabezas MTP y al finetune orientado a opencode-adapted, puede emplearse en bucles de edicion de codigo controlados por herramientas, reduciendo el coste de tokens de pensamiento.
- Asistencia conversacional en espanol: la combinacion de contexto largo (no disponible su longitud exacta) y soporte de espanol lo hace adecuado para sistemas de atencion al cliente o asistentes tecnicos en castellano.
- Razonamiento controlado en produccion: al mitigar el overthinking, se aplica en pipelines donde la latencia y el coste por consulta son criticos, como clasificacion o extraccion estructurada con justificacion breve.
- Evaluacion e investigacion de tecnicas anti-overthinking: util como caso de estudio para medir la reduccion de tokens de pensamiento frente a Qwen4-35B-A3B original.
- Despliegue en estacion de trabajo con recursos moderados: con 16 GB de VRAM y offloading a RAM hasta unos 96 GB totales, sirve para prototipos locales en equipos con GPU consumer y SSD rapido.
- Inferencia con cache n-gram desde disco: aplicaciones que precisan recuperacion de n-gramas en tiempo real y pueden alojar la cache en un SSD (no en HDD).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM minima recomendada: 16 GB, repartiendo capas y expertos entre VRAM y RAM del sistema.
- Memoria total recomendada (VRAM + RAM): aproximadamente 96 GB.
- GPU recomendadas: no se especifican modelos concretos; la model card indica cubierto cualquier tarjeta desde la generacion GeForce GTX 10 en adelante con VRAM suficiente para CUDA, y GPU RX 7000 o superior para ROCm (las RX 6800 y superiores de la serie 6000 deberian funcionar aunque no se probaron). No se soportan las GPU de Intel.
- Cabe en GPU consumer: si, con offloading a RAM y un SSD para la cache de embeddings n-gram; no se indican tarjetas consumer concretas ni el rendimiento esperado.
- Opciones de despliegue: TabbyAPI (servidor local compatible con OpenAI, solo CUDA o ROCm); las cuantizaciones EXL3 del indice LLMs-UNLa estan preparadas para TabbyAPI. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card afirma mejoras en tiempo frente al modelo base al reducir el razonamiento, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-AntiOverthink-Preview-BF16 | ~56,8B en metadatos (35B MoE + 20B n-gram + 2B MTP) | ~3B | no disponible | apache-2.0 | HF: TeamUNLa/... | Finetune para reducir overthinking |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE + 20B n-gram + 2B MTP | ~3B | no disponible | no disponible en los datos | HF: Qwen/Qwen4-35B-A3B | Modelo base; tendencia a overthinking |
| Qwen4-35B-A3B-opencode-adapted-xhigh-preview | no disponible | no disponible | no disponible | no disponible en los datos | HF: harness-hub/... | Punto de partida del finetune |

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion proporcionada; el finetune sobre un modelo base de Qwen hereda los sesgos de este, no analizados en la model card.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluacion publicada sobre tasas de alucinacion en esta preview.
- Limitaciones de contexto o idioma: se soportan solo espanol e ingles; la longitud de contexto no esta indicada.
- Licencia: apache-2.0; no se documentan restricciones de uso comercial adicionales, pero al ser un finetune de la comunidad conviene verificar las condiciones del modelo base y de los datos de entrenamiento.
- Version preliminar: la model card advierte que esta preview carece de las mejoras previstas en v1.0 (ajuste, plantilla de chat, cabezas MTP y borrador DFlash), por lo que puede presentar comportamientos no pulidos en produccion.
- Dependencia de SSD: la cache de embeddings n-gram de 20B debe residir en un SSD; un HDD no tiene latencia suficiente para busquedas aleatorias en tiempo real.
- Compatibilidad de hardware: solo CUDA y ROCm; GPU de Intel no soportadas.
- Despliegue: solo se documenta TabbyAPI y EXL3; no hay guia para otros servidores de inferencia.
- Metadatos: la cifra de 56,8B parametros del Hub incluye cache n-gram y MTP, no debe confundirse con el tamano del MoE (35B).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Indice de modelos LLMs-UNLa: https://huggingface.co/TeamUNLa/LLMs-UNLa
- Trabajo previo de harness-hub: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview
- Organizacion harness-hub: https://huggingface.co/harness-hub
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
