# soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2

## Resumen

Qwen4-35B-A3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2 es un ajuste fino por DPO en política (on-policy) del modelo japonés `yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-BF16`, que a su vez deriva del modelo base `Qwen/Qwen4-35B-A3B` de arquitectura MoE. Lo publica el usuario `soyaakinohara` en Hugging Face con licencia Apache 2.0 y orientación explícita al japonés natural, la eliminación de fugas de chino simplificado y la preservación íntegra del soporte de tool calling.

El modelo se entrenó con 2.000 pares de preferencia japoneses de "diff mínimo", generados en política por el propio modelo base y editados quirúrgicamente por DeepSeek v4.1 Flash para corregir traducciones torpes, errores de partículas y contaminación de chino, manteniendo hechos, estructura y bloques de código. El resultado es una variante experimental que mejora la fluidez japonesa en respuestas cortas y medias, pero que el propio autor advierte que presenta bucles de repetición en generaciones largas (2.000-8.000+ caracteres).

Con 56.823.261.843 parámetros totales según los metadatos del Hub y un repositorio de 113,7 GB en bf16, es un modelo grande que requiere hardware de clase servidor o cuantización agresiva para uso local. Su interés actual radica en ser un ejemplo de ajuste fino japonés con DPO y en la documentación detallada de parámetros de muestreo recomendados para evitar degradación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Qwen4MoeForConditionalGeneration`), 40 capas, 256 expertos top-8 |
| Parametros totales | 56.823.261.843 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan pruebas con contextos de 50k+ tokens) |
| Tipos de cuantizacion | bf16 (pesos originales); GGUF disponible en repositorio separado |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 40 capas con 256 expertos y enrutamiento top-8, con mecanismos de atención estándar y atención lineal (`in_proj_qkv/z`, `out_proj`) y expertos compartidos (`gate/up/down_proj`). Sobre esa base, el ajuste se realizó con DPO en política usando `trl.DPOTrainer` con `precompute_ref_log_probs=True` y `ref_model=None`, aplicando LoRA de rango 16 (`lora_alpha=32`, `lora_dropout=0.05`) sobre atención, atención lineal y expertos compartidos, con 19,17 millones de parámetros entrenables repartidos en 250 pares de adaptadores.

El conjunto de datos consta de 2.000 pares de preferencia japoneses de diff mínimo distribuidos en seis categorías: técnico (349), conversacional (347), ensayo (343), código (343), empresarial (340) y uso de herramientas (278). Las respuestas rechazadas se generaron en política por el propio modelo base y fueron editadas por DeepSeek v4.1 Flash para eliminar fugas de chino simplificado y traducciones torpes, preservando hechos, estructura, bloques de código y longitud (±15%). El entrenamiento duró 1 época (250 pasos de optimizador, batch efectivo 8), con `lr=5e-6` coseno con 12 pasos de warmup, `beta=0.1`, `max_length=896` y `paged_adamw_8bit`. La pérdida bajó de 1,236 a 0,065-0,090 (media 0,2703), con precisión de recompensa del 95,0-97,5% y margen de recompensa de +5,3 a +6,8.

## Capacidades

- Generación de texto en japonés e inglés con énfasis en fluidez japonesa nativa.
- Razonamiento en modo Thinking ON y Thinking OFF (etiquetas think), con mejor calidad japonesa en Thinking OFF según el autor.
- Generación de código, con preservación de bloques de código durante el ajuste DPO.
- Tool calling / function calling verificado al 100% en ambos modos (Thinking ON y OFF), con formato `<tool_call>` y compatible con OpenAI function calling.
- Capacidad de agentes y razonamiento multi-paso, verificado en contextos de 50k+ tokens con tool calling multi-paso.
- Supresión de fugas de chino simplificado en respuestas japonesas.
- Modo "uncensored" (sin censura) según los tags del repositorio.
- Capacidades multilingües limitadas a japonés e inglés.

## Casos de uso

- Atención al cliente en japonés: el modelo puede gestionar conversaciones multi-turno con contexto largo (verificado en 50k+ tokens) aplicando los parámetros de muestreo recomendados (`presence_penalty=0.8`, `penalty_last_n=128`) para evitar bucles de repetición.
- Generación de código en producción: soporta tool calling al 100% y puede integrarse en pipelines que requieran invocación de funciones con respuestas en japonés o inglés.
- Agentes autónomos multi-paso: la preservación del tool calling en ambos modos (Thinking ON y OFF) permite usarlo como motor de agentes que encadenan llamadas a herramientas.
- Asistencia técnica en japonés: la corrección de traducciones torpes y errores de partículas lo hace adecuado para documentación técnica y explicaciones en japonés natural.
- Redacción empresarial japonesa: el conjunto de entrenamiento incluye 340 pares de japonés empresarial, orientado a correos, informes y comunicación formal.
- Chat conversacional en japonés: 347 pares de conversación casual entrenados para respuestas naturales en registro coloquial.
- Evaluación de modelos japoneses: útil como referencia para estudiar el efecto de DPO en política sobre fluidez y supresión de contaminación lingüística.

## Benchmarks y rendimiento

El autor reporta una evaluación ciega de 50 prompts japoneses no vistos en el entrenamiento, con 4 condiciones y Thinking ON (`effort=low`). Los resultados detallados de esa evaluación no están completos en la información proporcionada. Los datos de convergencia del entrenamiento son:

| Metrica | Valor |
|---|---|
| Training loss inicial | 1.236 |
| Training loss final | 0.065-0.090 (media 0.2703) |
| Reward accuracy | 95.0% - 97.5% |
| Reward margin (chosen - rejected) | +5.3 a +6.8 |
| Tool-calling accuracy | 100% (Thinking ON y OFF) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 114 GB solo para pesos (56,8B parámetros × 2 bytes), más overhead de KV cache y activaciones; requiere múltiples GPU de clase servidor.
- GPU recomendadas: A100 80GB (mínimo 2 unidades en bf16), H100 80GB (2 unidades), o configuraciones multi-GPU equivalentes.
- No cabe en GPU consumer (RTX 4090 con 24 GB) en bf16; sería necesaria cuantización GGUF agresiva (Q4 o inferior) para acercarse, aunque el tamaño del repositorio (113,7 GB) sugiere que las cuantizaciones de baja precisión siguen siendo muy grandes.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Strata (el autor menciona que configurar `presence_penalty`/`penalty_last_n` es más complicado en Strata). Existe versión GGUF lista para llama.cpp/Strata.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2 | 56,8B (MoE) | no disponible (50k+ probado) | Apache 2.0 | Hugging Face |
| yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-BF16 | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | Hugging Face |

El modelo es un ajuste DPO del primero de los comparables, que a su vez deriva del segundo. No se dispone de datos de benchmarks comparativos publicados en la información proporcionada.

## Limitaciones y advertencias

- Bucles de repetición en generación larga: el autor advierte explícitamente de bucles de repetición en generaciones de 2.000-8.000+ caracteres, especialmente en novelas largas, explicaciones extensas y chats multi-turno con Thinking OFF. La versión debe tratarse como experimental.
- Parámetros de muestreo obligatorios: usar los valores por defecto de Qwen4 (`temperature=1.0`, `top_p=0.95`, `min_p=0.0`) degrada la calidad japonesa y la estabilidad en contexto largo. Es necesario aplicar `temperature=0.65-0.7`, `top_p=0.88-0.90`, `min_p=0.04`, `presence_penalty=0.4-0.8` y `penalty_last_n=128`.
- `presence_penalty` mal configurado (1,2-1,5 sin ventana) reintroduce tokens chinos y penaliza palabras japonesas frecuentes.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; el ajuste DPO se centró en estilo y fluidez, no en veracidad.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: solo japonés e inglés; el resto de idiomas no están soportados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y recomienda tratar la versión como experimental.
- El tag "uncensored" implica que el modelo puede generar contenido sin filtros; debe evaluarse el riesgo en producción.
- Tamaño de 113,7 GB en bf16 dificulta el despliegue en infraestructura modesta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2
- Versión GGUF: https://huggingface.co/soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2-GGUF
- Modelo base intermedio: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-BF16
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en japonés: https://huggingface.co/soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2/blob/main/README_ja.md
- Parámetros de muestreo recomendados: https://huggingface.co/soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2/blob/main/recommended_sampling.json
