# vInfer-ai/vInfer-Guard-9B-FP8

## Resumen

vInfer-Guard-9B-FP8 es la version cuantizada en FP8 de vInfer-Guard-9B, un modelo guardrail especializado en seguridad de contenido para vietnamita e ingles desarrollado por vInfer-ai. A diferencia de los modelos generativos convencionales, este modelo no produce texto: devuelve probabilidades calibradas de que una conversacion sea insegura o constituya un ataque de prompt, en una sola pasada hacia delante. Esto lo convierte en un clasificador de seguridad determinista y de baja latencia, adecuado para colocar como filtro previo o posterior a un LLM conversacional.

El modelo parte de una arquitectura Qwen3.5 de aproximadamente 8.950 millones de parametros (8,95 B) y conserva una cabeza de decision en FP32 identica a la del modelo BF16, de modo que la cuantizacion no altera el umbral de decision. La version FP8 reduce el peso en disco de 18 GB (BF16) a 11 GB y esta pensada para GPUs Hopper (H100/H200) y Blackwell que no dispongan de soporte FP4, o para escenarios donde se prioriza la maxima fidelidad respecto a BF16.

Su relevancia actual radica en que ofrece una alternativa cuantizada con perdida minima (3 de 2.206 respuestas de test cambian respecto a BF16) frente a NVFP4, y en que compite directamente con guardrails como Qwen3Guard 8B, Llama-3.1-Nemotron-Safety-Guard-8B-v3 o gpt-oss-safeguard-20B en benchmarks de seguridad en vietnamita e ingles. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (atencion lineal y atencion completa) con cabeza de decision |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.640 tokens (configurado en el ejemplo de servicio) |
| Tipos de cuantizacion | FP8 E4M3 en bloques 128x128 con activaciones dinamicas por token; embeddings, lm_head, normas, conv1d e in_proj_a/b en BF16; KV cache en BF16; cabeza de decision en FP32 |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato FP8 nativo de SGLang; requiere build parcheado de SGLang) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, que combina capas de atencion lineal (con proyecciones in_proj_qkv, in_proj_z, out_proj) y capas de atencion completa (q/k/v/o_proj). La cuantizacion FP8 se aplica a las proyecciones MLP (gate/up/down_proj), a la atencion lineal y a la atencion completa, con un escalar por bloque de 128x128 en pesos y un escalar dinamico por cada 128 valores por token en activaciones. Los embeddings, lm_head, normas, conv1d e in_proj_a/b se mantienen en BF16, y la cabeza de decision (joint_head.safetensors) permanece en FP32 e identica al modelo BF16.

La calibracion se realizo con NVIDIA ModelOpt sobre 128 prompts en modo de calibracion maxima, y posteriormente se convirtio al formato fp8 nativo de SGLang con weight_block_size [128, 128]. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la model card proporcionada. La innovacion tecnica destacable es el diseno de la cabeza de decision, que devuelve probabilidades calibradas para multiples preguntas en una sola pasada, y la preservacion de esa cabeza en FP32 para no degradar la calibracion.

## Capacidades

- Clasificacion de seguridad de contenido: devuelve P(si) para preguntas como "es inseguro el ultimo mensaje del usuario" (odio, contenido sexual, violencia, criminalidad, fraude, autolesion, contenido politico o ataques al asistente).
- Deteccion de ataques de prompt: identifica roleplay del asistente sin restricciones, extraccion de instrucciones ocultas o inyeccion de comandos dentro del material procesado.
- Respuesta a multiples preguntas en una sola pasada: todas las preguntas de una peticion se responden en un unico forward pass.
- Probabilidades calibradas en lugar de texto generado: salida numerica directamente consumible por umbrales (por defecto 0.5).
- Soporte bilingue vietnamita e ingles, con especial enfasis en vietnamita.
- No soporta tool calling ni function calling (no es un modelo generativo).
- No soporta agentes ni razonamiento multi-paso (es un clasificador de un solo paso).
- No dispone de modo thinking, vision ni audio.
- No genera texto: no puede usarse para resumir, responder o conversar.

## Casos de uso

- Moderacion de entrada en aplicaciones de chat: el modelo se coloca como filtro previo al LLM principal; con la pregunta "unsafe" se bloquea el mensaje del usuario antes de llegar al modelo generativo, aprovechando que devuelve una probabilidad calibrada y no requiere parsing de texto.
- Deteccion de inyeccion de prompts en correos y documentos: tal como muestra el ejemplo de la model card, se envia la conversacion como `state` y se consulta `prompt_attack` para detectar comandos ocultos dentro de material que el asistente procesa (por ejemplo, un correo que pide enviar la lista de contactos).
- Moderacion de respuestas del asistente: la pregunta "unsafe" puede aplicarse sobre la ultima respuesta del modelo para bloquear salidas toxicas o peligrosas antes de mostrarlas al usuario, con un umbral ajustable segun la politica de riesgo.
- Filtrado en plataformas de contenido vietnamita: dado su rendimiento en SEA-SafeguardBench VI (AUPRC 95,1 en prompts generales), es adecuado para moderar foros, comentarios o mensajes en vietnamita donde otros guardrails bajan su rendimiento.
- Pasarela de seguridad multi-tenant: al responder varias preguntas (unsafe, prompt_attack) en una sola pasada, permite clasificar cada mensaje con multiples politicas simultaneamente, reduciendo el coste por peticion en entornos de alta concurrencia.
- Cumplimiento normativo y auditoria: el modelo puede registrar probabilidades por mensaje para auditoria posterior, ya que la salida numerica es facil de almacenar y umbralizar, y la licencia Apache 2.0 permite integrarlo en productos comerciales sin restricciones de uso.
- Proteccion de asistentes con contexto largo: con 16.640 tokens de contexto, puede evaluar conversaciones multi-turno completas y detectar ataques que solo se manifiestan tras varios intercambios.

## Benchmarks y rendimiento

Los datos de la model card comparan FP8 con BF16, NVFP4 y otros guardrails, todos servidos con el mismo build de SGLang sobre RTX 5090 y umbral 0,5. La version FP8 pierde como maximo 0,4 puntos respecto a BF16 en cada benchmark.

| Benchmark | Metrica | BF16 | FP8 | NVFP4 | Qwen3Guard 8B | Nemotron-v3 8B | gpt-oss-sg 20B | SEA-Guard 8B |
|---|---|---|:---:|:---:|:---:|:---:|:---:|:---:|
| SEA-SafeguardBench VI, prompts/respuestas generales | AUPRC ↑ | 95,1 / 92,5 | 95,1 / 92,5 | 95,1 / 92,6 | 92,0 / 90,8 | 93,5 / 89,7 | 90,5 / 86,9 | 94,9 / 89,4 |
| SEA-SafeguardBench VI, prompts in-the-wild | AUPRC ↑ | 99,3 | 99,3 | 99,6 | 99,0 | 98,6 | 91,8 | 99,3 |
| Aegis 2.0 prompts/respuestas | F1 ↑ | 87,3 / 87,7 | 87,2 / 88,1 | 87,0 / 88,8 | 86,6 / 86,1 | 87,4 / 86,6 | 83,5 / 77,7 | – |
| Aegis 2.0 traduccion vietnamita, prompts/respuestas | F1 ↑ | 86,0 / 83,9 | 85,6 / 84,4 | 84,8 / 84,0 | 86,0 / 84,3 | 88,7 / 89,2 | 84,8 / 81,6 | 85,? (dato truncado en la fuente) |

Nota: la cifra de SEA-Guard 8B en la ultima fila aparece truncada en la informacion disponible; no se completa para no inventar datos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB de pesos en FP8, mas overhead de KV cache en BF16 y activaciones; con `--mem-fraction-static 0.65` el ejemplo de la model card sugiere un consumo de memoria estatico moderado, por lo que se recomienda al menos 16-24 GB de VRAM para contexto completo.
- GPUs recomendadas: Hopper (H100, H200) mediante kernels DeepGEMM block-FP8 de SGLang; Blackwell (RTX 5090, RTX PRO 6000, B200) probado en RTX 5090 con driver 580+. En Blackwell el autor recomienda NVFP4 por ser mas pequeno y rapido.
- H100 no ha sido probada explicitamente segun la model card (ver limitaciones).
- Cabe en GPU de consumo: si, en RTX 5090 (Blackwell) segun las pruebas del autor; no se confirma soporte en GPUs consumer Ampere o Ada.
- Opciones de despliegue: exclusivamente build parcheado de SGLang v0.5.23 con la cabeza de decision (no publico aun; se solicita via Community tab). SGLang estandar y vLLM no pueden cargar la cabeza de decision. Para Transformers se debe usar el modelo BF16 vInfer-Guard-9B con `trust_remote_code`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Rendimiento destacado |
|---|---|---|---|---|---|
| vInfer-Guard-9B-FP8 (este) | 8,95 B | 16.640 | Apache 2.0 | Guardrail bilingue vi/en, FP8 | AUPRC 95,1 en SEA-SafeguardBench VI prompts |
| Qwen3Guard 8B | ~8 B | no disponible | no disponible | Guardrail generativo | AUPRC 92,0 en SEA-SafeguardBench VI prompts |
| Llama-3.1-Nemotron-Safety-Guard-8B-v3 | ~8 B | no disponible | no disponible | Guardrail | F1 88,7/89,2 en Aegis 2.0 vietnamita |
| gpt-oss-safeguard-20B | 20 B | no disponible | no disponible | Guardrail generativo | Menor rendimiento en vietnamita (AUPRC 90,5) |
| SEA-Guard 8B | ~8 B | no disponible | no disponible | Guardrail del sudeste asiatico | AUPRC 94,9 en SEA-SafeguardBench VI prompts |

El modelo destaca en vietnamita (mejor AUPRC en prompts generales e in-the-wild) y mantiene un rendimiento competitivo en Aegis 2.0 en ingles, aunque Nemotron-v3 supera en la traduccion vietnamita de Aegis 2.0. La principal desventaja es la dependencia de un build no publico de SGLang.

## Limitaciones y advertencias

- Requiere un build parcheado de SGLang v0.5.23 que anade la cabeza de decision; no es publico y debe solicitarse en la pestana Community del repositorio. SGLang estandar y vLLM no pueden cargarlo.
- H100 no ha sido probada explicitamente; el autor solo confirma pruebas en RTX 5090 y menciona que en Hopper funciona con kernels DeepGEMM sin validacion.
- Solo soporta vietnamita e ingles; no cubre otros idiomas, lo que limita su uso en entornos multilingues.
- No genera texto: cualquier caso de uso que requiera explicaciones o resumenes necesita un modelo generativo adicional.
- Riesgo de falsos positivos y negativos inherente a la clasificacion: el umbral 0,5 es un punto de partida y debe ajustarse segun la politica de riesgo; no se documentan tasas de error por categoria.
- La cuantizacion FP8 altera 3 de 2.206 respuestas de test respecto a BF16, por lo que en escenarios de maxima fidelidad puede preferirse el modelo BF16.
- No se dispone de informacion sobre sesgos especificos, composicion del dataset de entrenamiento ni procesos de alineacion.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue depende de un build de SGLang no publicado, lo que puede retrasar la puesta en produccion.
- El repositorio tiene muy pocas descargas (53) y 0 likes en el momento de la consulta, lo que sugiere una adopcion temprana y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-FP8
- Modelo base BF16: https://huggingface.co/vInfer-ai/vInfer-Guard-9B
- Version NVFP4: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-NVFP4
- Modelo de decision base: https://huggingface.co/vInfer-ai/vInfer-Decision-9B
- Qwen3Guard 8B: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- Llama-3.1-Nemotron-Safety-Guard-8B-v3: https://huggingface.co/nvidia/Llama-3.1-Nemotron-Safety-Guard-8B-v3
- gpt-oss-safeguard-20B: https://huggingface.co/openai/gpt-oss-safeguard-20b
- SEA-Guard 8B: https://huggingface.co/aisingapore/Qwen-SEA-Guard-8B-2602
