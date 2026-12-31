# ziig/Qwen3.5-9B-RP-Aetherweave_V1.1

## Resumen

Aetherweave V1.1 es un ajuste fino mediante LoRA de tipo experimental sobre Qwen3.5 de 9B, publicado por el usuario ziig en Hugging Face y orientado a roleplay, interaccion con personajes y escritura creativa. El modelo parte de DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP y distribuye versiones cuantizadas en formato GGUF, ademas de safetensors en un repositorio aparte.

Con 9.197.093.888 parametros de pesos completos segun los metadatos del Hub, el modelo se posiciona en la categoria de 9B, con una ventana de entrenamiento indicada "principalmente 32K tokens" y licencia Apache 2.0. Es relevante ahora por dos motivos: primero, la familia Qwen3.5 esta siendo muy activa en ajustes comunitarios y este repositorio implementa un sistema de cuantizacion mixta por tensores relativamente sofisticado; segundo, el propio autor advierte de que es un experimento con pocos ejemplos de entrenamiento, por lo que las diferencias frente a la base son limitadas.

El paquete incluye una tabla de cuantizaciones GGUF muy detallada (desde q2_k_xs hasta f32, pasando por q3, q4, q5, q6, q8_0, f16 y bf16), una configuracion de muestreo recomendada y una guia practica de eleccion de cuantizacion. No hay datos de benchmarks publicados ni informacion declarada sobre idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer; detalles internos no disponibles) |
| Parametros totales | 9.197.093.888 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens indicada como contexto de entrenamiento predominante; ventana maxima no disponible |
| Tipos de cuantizacion | GGUF: q2_k_xs, q2_k_s, q2_k, q2_k_m, q2_k_l, q2_k_xl, q3_k_xs, q3_k_s, q3_k_m, q3_k_l, q3_k_xl, q4_k_s, q4_k_m, q4_k_l, q5_k_s, q5_k_m, q5_k_l, q6_k_s, q6_k, q6_k_m, q6_k_l, q8_0, f16, bf16, f32 (no todas necesariamente disponibles para descarga) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio principal) y safetensors (repo separado ziig/aetherweave-v1.1-safetensors) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA sobre una base Qwen3.5 de 9B adquirida de DavidAU, con entrenamiento realizado en Unsloth/PyTorch en precision FP16. El autor no detalla hiperparametros del LoRA (rango, alpha, capas objetivo), ni la composicion exacta del dataset, que no esta publicado. El proceso total fue de aproximadamente 1420 pasos en unas 50 horas: unos 725 pasos (~41 horas) en un portatil con GTX 1050 Mobile de 3 GB de VRAM y unos 695 pasos (~9 horas) en Google Colab con T4. De esos pasos, 420 corresponden a DPO y solo pudieron ejecutarse en Colab.

La innovacion tecnica mas destacable del repositorio no esta en el ajuste en si, sino en la tabla de cuantizacion mixta: asigna precisiones distintas por tipo de tensor (cuerpo principal, atencion con valor `attn_v`, `ffn_down`, `token_embd` y `output.weight`) segun la variante elegida. Por ejemplo, q4_k_m usa Q4_K en el cuerpo pero Q6_K en `attn_v`, `ffn_down` y `output.weight`, con capas "more-bits" segun un criterio de n/8. El propio autor aclara que no contribuyo a crear esa tabla y que solo verifico q3_k_l, q4_k_m y q5_k_m. Ademas, el ajuste no incorpora modo de razonamiento: la model card indica que el modo de cadena de pensamiento no esta previsto para este modelo, aunque afirma que puede mejorar el seguimiento de personaje, y menciona que las etiquetas think pueden aparecer durante la generacion.

## Capacidades

- Generacion de texto conversacional y narrativa larga orientada a roleplay y ficcion.
- Interpretacion de personajes y mantenimiento de persona en interacciones prolongadas (contexto de entrenamiento de 32K tokens).
- Escritura creativa: descripciones, dialogos, continuaciones de historia.
- Conversacion multi-turno dentro de plantillas tipo ChatML; se sugiere que las plantillas basadas en persona pueden funcionar mejor.
- Aumento del seguimiento de instrucciones de personaje, segun el autor, al usar un modo de razonamiento con etiquetas think (no disenado para ello).
- No se documentan capacidades de vision, audio, codigo, matematicas ni tool calling.
- No se documentan capacidades multilingues ni lista de idiomas; todo indica que el entrenamiento se realizo en ingles.

## Casos de uso

- Motor de personajes en un chatbot de ficcion: el modelo se carga con un GGUF q4_k_m o q5_k_m en llama.cpp u Ollama, se envuelve cada personaje en su plantilla de persona y se mantienen conversaciones largas apoyandose en la ventana de 32K tokens de entrenamiento.
- Escritura asistida de relatos: se usa como generador de borradores narrativos con la configuracion de muestreo recomendada (temperature 1.08, top_p 1, min_p 0.05, DRY activado), adecuada para dialogo y descripcion.
- Prototipado rapido de juegos de rol de texto: el autor empaqueta el modelo en variantes q2 y q3 para entornos con poca VRAM, lo que permite desplegar el servidor de chat en hardware modesto (por ejemplo, un portatil con GTX 1050 de 3 GB usando q2_k_xs o q3_k_xs).
- Evaluacion experimental de cuantizacion mixta: el repositorio sirve como bancada para comparar el efecto de subir `attn_v`, `ffn_down` y `output.weight` a Q5_K o Q6_K sobre calidad de prosa, usando los ficheros q4_k_s frente a q4_k_m y q4_k_l.
- Generacion de fichas de personaje y guiones de interaccion: con una plantilla persona, el modelo puede redactar descripciones de personaje consistentes y dialogos con voz propia.
- Integracion en front-end conversacional tipo LM Studio o vLLM: al exponerse como endpoint compatible con OpenAI, puede servir de backend de roleplay en una interfaz web, aunque el rendimiento y rigor en tareas no creativas no estan documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta MMLU, HumanEval, GSM8K ni evaluaciones de calidad de roleplay, y la unica hint de calidad es la afirmacion subjetiva de que V1.1 es "mucho mas fiable al pensar" y produce salidas "mas limpias" que V1.0 gracias a eliminar datasets de baja calidad.

## Requisitos de hardware

- VRAM estimada segun la model card: FP16 ~19.4 GB; Q8_0 ~10.3 GB; Q6_K ~7.9 GB. Para q4_k_m y q5_k_m, que el autor recomienda como mejor equilibrio, no se da cifra, pero por tamano de 9B rondarian los 5.5 GB y 6.5 GB de pesos respectivamente (estimacion a partir del tamano de los pesos, no dato publicado).
- GPU recomendadas: el autor entreno en GTX 1050 Mobile de 3 GB y T4 de Colab; para inferencia comoda en FP16 o Q8_0 se necesita una GPU de 12 GB o mas (RTX 3060 12 GB, RTX 4070, A5000 o superiores). Con Q4_K_M o Q5_K_M cabe en GPUs consumer de 8 GB (RTX 3070, RTX 4060 Ti 8 GB) dejando margen para el contexto; con q2/q3 cabe incluso en 4-6 GB.
- Despliegue: llama.cpp, Ollama, LM Studio y vLLM son compatibles segun el autor, siempre que soporten la arquitectura Qwen3.5. El repo incluye un fichero de configuracion de muestreo recomendado.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ziig/Qwen3.5-9B-RP-Aetherweave_V1.1 | ~9.2B | 32K (entrenamiento) | sin benchmarks; experimental | Apache 2.0 | GGUF + safetensors |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP | ~9B (base directa) | no disponible | no disponible | no disponible (no consta en la informacion) | HF |
| Qwen3.5 9B base | ~9B | no disponible | no disponible | no disponible en esta ficha | HF |
| ziig/aetherweave-v1.1-safetensors | ~9.2B | 32K (entrenamiento) | sin benchmarks; version V1.1 equivalente | Apache 2.0 | safetensors |

## Limitaciones y advertencias

- Modelo experimental: el autor declara expresamente que lo es y que tiene pocos ejemplos de entrenamiento, por lo que las salidas pueden diferir poco de la base.
- Alucinacion: riesgo no evaluado; al ser un modelo afinado para roleplay sin benchmarks, no hay garantia de fidelidad factual en tareas fuera de la ficcion.
- Contexto: la ventana indicada es de entrenamiento (32K), no se confirma la ventana maxima de inferencia del arquitecto Qwen3.5.
- Idiomas: no se documentan; es probable que el modelo funcione peor fuera del ingles, aunque no hay dato confirmado.
- Cuantizaciones no verificadas: el autor solo comprobo q3_k_l, q4_k_m y q5_k_m, y desaconseja asumir que todas las variantes de la tabla son igual de buenas.
- Licencia Apache 2.0: permite uso comercial, pero el repositorio base de DavidAU no tiene licencia explicita en la informacion disponible; conviene revisar la cadena de licencias antes de un despliegue comercial.
- El propio autor advierte de que el contenido generado no refleja sus opiniones y que el usuario es responsable del cumplimiento legal.
- No hay garantia de tool calling, agentes, codigo o matematicas; no esta disenado para razonamiento de cadena de pensamiento, aunque las etiquetas think pueden aparecer.
- El modelo base es un ajuste "uncensored" de terceros; esto condiciona el tono y el filtrado de contenido.

## Enlaces

- Repositorio principal: https://huggingface.co/ziig/Qwen3.5-9B-RP-Aetherweave_V1.1
- Safetensors: https://huggingface.co/ziig/aetherweave-v1.1-safetensors
- Modelo base directo: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
