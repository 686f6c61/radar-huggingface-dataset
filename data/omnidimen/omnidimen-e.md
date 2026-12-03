# OmniDimen/OmniDimen-e

## Resumen

OmniDimen-e es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.8-27B desarrollado por OmniDimen, especializado en reconocimiento de emociones y generacion de texto emocionalmente consciente. Con 27.356.728.560 parametros (~27,36 mil millones) en precision BF16, el modelo hereda la arquitectura y capacidades del Qwen3.8 base y las orienta hacia tareas de analisis afectivo y generacion con tono emocional controlado. Se distribuye bajo licencia MIT, lo que facilita su uso comercial y su integracion en productos.

El modelo mantiene la ventana de contexto nativa de 262.144 tokens del Qwen3.8, ampliable hasta 1.000.000 mediante escalado RoPE (YaRN), y conserva las capacidades de razonamiento, tool calling y generacion de codigo del modelo base. Su relevancia actual radica en la creciente demanda de sistemas conversacionales que detecten y respondan adecuadamente al estado emocional del usuario, un requisito comun en atencion al cliente, salud digital y agentes conversacionales.

La nomenclatura "e" del sufijo alude simultaneamente a *emotion* y al numero de Euler, segun explica el autor en la model card. El modelo se ofrece en safetensors (BF16) y en cuantizaciones GGUF (F16, Q8_0, Q6_K, Q4_K_M), lo que permite desplegarlo tanto en entornos de servidor como en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8); detalles especificos no disponibles |
| Parametros totales | 27.356.728.560 (~27,36 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con RoPE scaling (YaRN) |
| Tipos de cuantizacion | BF16 (safetensors); GGUF: F16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

OmniDimen-e es un fine-tune del modelo Qwen/Qwen3.8-27B, por lo que hereda la arquitectura transformer del modelo base. La model card no detalla la composicion interna (numero de capas, dimensiones de atencion, uso de atencion lineal o hibrida) ni el volumen o composicion del dataset de ajuste fino. Tampoco se especifica si el entrenamiento incluyo RLHF, DPO u otras tecnicas de alineacion adicionales sobre el modelo base.

La especializacion declarada es el reconocimiento de emociones y la generacion de texto emocionalmente consciente. El modelo soporta decodificacion especulativa mediante Multi-Token Prediction (MTP) con el algoritmo NEXTN en SGLang y `qwen3_next_mtp` en vLLM, lo que acelera la inferencia. Asimismo, la model card menciona un encoder de vision en las instrucciones de despliegue (flag `--language-model-only` para omitirlo), aunque no se detalla si el fine-tune conserva capacidades multimodales o si esa referencia es un residuo de la configuracion del modelo base.

## Capacidades

- Generacion de texto conversacional con control de tono emocional.
- Reconocimiento de emociones en texto de entrada.
- Razonamiento multi-paso y modo "thinking" (parser `qwen3` en SGLang y vLLM).
- Tool calling / function calling (parser `qwen3_coder`).
- Generacion de codigo (heredada del modelo base Qwen3.8).
- Capacidades multilingues limitadas a chino e ingles.
- Soporte de contexto largo (hasta 262K tokens nativos, 1M con YaRN).
- Decodificacion especulativa via Multi-Token Prediction (MTP).
- Posible soporte de vision segun la configuracion de despliegue (no confirmado para el fine-tune).

## Casos de uso

- Atencion al cliente con deteccion emocional: el modelo puede identificar frustracion o satisfaccion en los mensajes del usuario y adaptar la respuesta, aprovechando la ventana de 262K tokens para mantener historial completo de conversaciones multi-turno.
- Moderacion de comunidades y redes sociales: analisis de tono emocional en hilos largos para priorizar revision humana de contenido potencialmente toxico o en crisis.
- Salud digital y triaje emocional: clasificacion de estados afectivos en textos de pacientes para derivar a profesionales, con la cautela de que no sustituye diagnostico clinico.
- Generacion de contenido con tono controlado: redaccion de respuestas de marca, emails o mensajes con registro emocional especifico (empatico, neutro, entusiasta).
- Agentes conversacionales con tool calling: integracion en pipelines donde el agente detecta el estado del usuario y ejecuta acciones (escalado a humano, envio de formularios) mediante function calling.
- Investigacion en NLP afectivo: evaluacion y experimentacion con modelos de reconocimiento emocional en chino e ingles, gracias a la licencia MIT y a los pesos abiertos.
- Analisis de resenas y encuestas: extraccion de sentimiento y emociones en grandes volumenes de texto con contexto largo para informes agregados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 54,7 GB solo para pesos, mas KV cache; se recomienda un minimo de 64-80 GB para contexto corto.
- VRAM con GGUF Q4_K_M: aproximadamente 16-18 GB, viable en GPUs de consumo de gama alta.
- GPUs recomendadas: A100 80GB, H100 80GB para BF16 con contexto largo; RTX 4090 (24 GB) para cuantizaciones Q4_K_M o Q6_K con contexto reducido.
- Cabe en GPU de consumo: si, con cuantizacion GGUF Q4_K_M o inferior en RTX 4090, RTX 3090 o similares con 24 GB.
- Opciones de despliegue: SGLang, vLLM, KTransformers (servidor); LM Studio, Ollama, PocketPal (GGUF en local).
- Para contextos de 262K tokens se recomienda mantener al menos 128K para preservar capacidades de razonamiento, segun la model card.
- Latencia y throughput: no disponibles; la model card indica que varian significativamente entre frameworks y recomienda SGLang, KTransformers o vLLM para produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| OmniDimen-e | ~27,36 B | 262K (1M con YaRN) | MIT | zh, en | Fine-tune emocional de Qwen3.8-27B |
| Qwen/Qwen3.8-27B (base) | ~27 B | 262K (1M con YaRN) | no disponible en la informacion | zh, en | Modelo base sin especializacion emocional |
| Alternativas de analisis emocional | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de resultados de benchmarks que permitan comparar el rendimiento de OmniDimen-e con alternativas de la misma categoria.

## Limitaciones y advertencias

- El reconocimiento emocional en texto es inherentemente subjetivo y propenso a errores; no debe usarse como unico criterio en decisiones clinicas o de alto impacto.
- Riesgo de alucinacion heredado del modelo base, especialmente en tareas de razonamiento largo o con contexto muy extenso.
- Soporte limitado a chino e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- La model card no detalla sesgos especificos del fine-tune; se recomienda evaluar sesgos de genero, cultura y edad antes de desplegar.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base Qwen3.8-27B por si imponen restricciones adicionales.
- El uso de contexto de 1M tokens con YaRN puede degradar la calidad y aumentar el consumo de memoria; la model card recomienda no bajar de 128K para preservar el razonamiento.
- La referencia a un encoder de vision en las instrucciones de despliegue no confirma que el fine-tune conserve capacidades multimodales; debe validarse antes de asumirlo.
- No hay benchmarks publicados que permitan estimar su calidad frente al modelo base u otras alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniDimen/OmniDimen-e
- GGUF: https://huggingface.co/OmniDimen/OmniDimen-e-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- SGLang: https://github.com/sgl-project/sglang
- vLLM: https://github.com/vllm-project/vllm
- KTransformers: https://github.com/kvcache-ai/ktransformers
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- PocketPal: https://github.com/a-ghorbani/pocketpal-ai
