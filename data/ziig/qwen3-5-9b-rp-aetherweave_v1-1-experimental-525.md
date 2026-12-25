# ziig/Qwen3.5-9B-RP-Aetherweave_V1.1-Experimental-525

## Resumen

Aetherweave V1.1-Experimental-525 es un ajuste fino mediante LoRA de un Qwen3.5 de 9.000 millones de parametros, desarrollado por el usuario ziig y orientado a roleplay, interaccion con personajes y escritura creativa. Se presenta como el checkpoint numero 525 de la serie Aetherweave V1.1 y se publica en formato GGUF, con una familia amplia de cuantizaciones K-quant que van desde q2_k_xs hasta f32.

El modelo parte de un ajuste previo de terceros, DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP, y aplica un entrenamiento adicional de aproximadamente 525 pasos sobre un dataset no publicado, realizado en su mayor parte en una GTX 1050 Mobile de 3 GB de VRAM y completado en Google Colab con una T4. Su contexto de entrenamiento principal es de 32.000 tokens, lo que permite conversaciones de personaje de largo recorrido.

Su relevancia es acotada pero clara: cubre un nicho muy concreto (escritura creativa y roleplay conversacional) sobre una arquitectura reciente, con licencia Apache 2.0 y pesos en GGUF listos para ejecutarse en entornos locales como llama.cpp, Ollama o LM Studio. No obstante, es un modelo experimental, sin benchmarks publicados, sin dataset divulgado y con un autor que advierte explicitamente de que no ha verificado todas las cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer; detalles internos no disponibles) |
| Parametros totales | 9B |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (contexto de entrenamiento principal) |
| Tipos de cuantizacion | q2_k_xs, q2_k_s, q2_k, q2_k_m, q2_k_l, q2_k_xl, q3_k_xs, q3_k_s, q3_k_m, q3_k_l, q3_k_xl, q4_k_s, q4_k_m, q4_k_l, q5_k_s, q5_k_m, q5_k_l, q6_k_s, q6_k, q6_k_m, q6_k_l, q8_0, f16, bf16, f32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 115,9 GB con multiples cuantizaciones); safetensors en el repo base ziig/aetherweave-v1.1-experimental-safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre un Qwen3.5 de 9B, entrenado con Unsloth y PyTorch en precision FP16. El proceso completo supone aproximadamente 525 pasos: unos 425 ejecutados en una GTX 1050 Mobile con 3 GB de VRAM durante unas 25 horas, y unos 100 adicionales en Google Colab con una T4 de 15 GB durante cerca de 2,5 horas. El dataset de entrenamiento no esta publicado, por lo que no se conoce su composicion, numero de tokens ni si hubo etapas de RLHF o DPO.

La model card entrega una tabla detallada de esquemas de cuantizacion por tipo de tensor (body, attn_v, ffn_down, token_embd y output.weight), lo que indica un trabajo sistematico de conversion a GGUF con configuraciones diferenciadas para tensores sensibles como las proyecciones de atencion y las capas de mayor peso. El autor indica no haber verificado la calidad de todas las cuantizaciones; solo menciona q3_k_l, q4_k_m y q5_k_m como comprobadas. No se describe ninguna innovacion arquitectonica propia: la contribucion es el ajuste de estilo y comportamiento conversacional.

## Capacidades

- Generacion de texto conversacional multi-turno orientada a roleplay y personajes.
- Escritura creativa y narrativa ficticia de largo recorrido, aprovechando el contexto de 32.000 tokens.
- Interaccion sostenida con personas definidas mediante plantillas de personaje (persona prompts).
- Compatibilidad con plantillas conversacionales tipo ChatML.
- El modo de razonamiento o cadena de pensamiento no esta previsto para este modelo, aunque el autor senala que podria mejorar el seguimiento del personaje.
- Soporte de tool calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no descritas.
- Capacidades multilingues: no disponibles como dato declarado.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Roleplay conversacional de personajes persistentes: el modelo puede mantener una persona estable a lo largo de sesiones largas gracias a su ventana de 32.000 tokens, adecuada para fichas de personaje extensas, historial de conversacion y notas de mundo.
- Escritura colaborativa de ficcion: como asistente de autoria en relatos por entregas, manteniendo coherencia de tono y caracterizacion en capitulos sucesivos dentro del mismo contexto.
- Simulaciones de mesa o juegos de rol por texto: el modelo actua como narrador o como personajes no jugadores, respondiendo a tiradas, decisiones y cambios de escena en una conversacion continua.
- Prototipado de chatbots de compania o entretenimiento: despliegue local con Ollama o LM Studio para productos de chat con un tono creativo definido por el desarrollador.
- Generacion de dialogos para guiones y narrativa interactiva: produccion de lineas de dialogo con voz de personaje, util como borrador para escritores o disenadores de videojuegos narrativos.
- Evaluacion de tecnicas de prompting conversacional: banco de pruebas para comparar plantillas de persona, formatos ChatML y estrategias de memoria de personaje sobre un modelo de 9B ejecutable en portatil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (9B de parametros, aproximaciones orientativas segun cuantizacion): q4_k_m en torno a 5,5-6 GB, q5_k_m en torno a 6,5-7 GB, q6_k en torno a 7,5-8 GB, q8_0 cerca de 10 GB, f16/bf16 alrededor de 18 GB. Los pesos reales dependen de los archivos concretos publicados, que no se detallan en la model card.
- GPU recomendadas: consumo/gaming para cuantizaciones Q4-Q5 (RTX 3060 12 GB, RTX 4070, RTX 4090); para Q8_0 o FP16, A100, H100 o tarjetas de 24 GB o mas.
- Cabe en GPU de consumo con cuantizaciones q4_k_m y q5_k_m en tarjetas de 8-12 GB; las cuantizaciones q2 y q3 permiten incluso entornos de 4-8 GB con perdida de calidad apreciable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM y otros runtimes compatibles con la arquitectura Qwen3.5.
- Latencia y throughput: no disponibles. El autor entreno en una GTX 1050 Mobile de 3 GB y en una T4, lo que sugiere que las cuantizaciones bajas estan pensadas para hardware modesto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ziig/Qwen3.5-9B-RP-Aetherweave_V1.1-Experimental-525 | 9B | 32K | Apache 2.0 | Ajuste LoRA experimental sobre base uncensored de DavidAU; sin benchmarks |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP | 9B | no disponible | no disponible en la informacion recibida | Modelo base del ajuste |
| ziig/aetherweave-v1.1-experimental-safetensors | 9B | no disponible | no disponible en la informacion recibida | Repo de safetensors del mismo ajuste |

No se dispone de datos de benchmarks que permitan comparar rendimiento real frente a alternativas de la misma categoria; la comparativa se limita a parametros, contexto declarado y licencia.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como tal y advierte de que el contenido generado no refleja sus opiniones personales.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en escritura, seguimiento de instrucciones o roleplay frente a modelos de 9B comparables.
- Dataset de entrenamiento no divulgado: impide auditar sesgos, composicion linguistica o posible contaminacion.
- Cuantizaciones no verificadas: solo se indica haber comprobado q3_k_l, q4_k_m y q5_k_m; el resto podria presentar degradaciones de calidad.
- Herencia del modelo base: al derivar de un ajuste "uncensored" de terceros, cabe esperar menor comportamiento de rechazo ante contenido sensible; conviene aplicar filtrado propio en produccion.
- Riesgo de alucinacion: como cualquier modelo conversacional de 9B, genera contenido plausible pero no verificado, especialmente en respuestas factuales fuera de su dominio creativo.
- Idiomas no declarados: no hay garantia formal de calidad multilingue mas alla del comportamiento heredado de Qwen3.5.
- Contexto: 32K tokens de entrenamiento; no hay evidencia de extension por RoPE scaling a longitudes mayores.
- Estado de desarrollo: se trata de un checkpoint intermedio (el 525 de la serie V1.1), no de una version final.
- Mantenimiento: cero descargas y cero likes en el momento de la consulta, sin senales de comunidad ni evaluaciones independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ziig/Qwen3.5-9B-RP-Aetherweave_V1.1-Experimental-525
- Safetensors del ajuste: https://huggingface.co/ziig/aetherweave-v1.1-experimental-safetensors
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
