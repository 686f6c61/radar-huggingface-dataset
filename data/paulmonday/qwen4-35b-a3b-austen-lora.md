# paulmonday/Qwen4-35B-A3B-Austen-LoRA

## Resumen

Qwen4-35B-A3B-Austen-LoRA es un adaptador LoRA de estilo literario entrenado sobre el modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos). Lo publica el usuario paulmonday en Hugging Face bajo licencia Apache 2.0 y su proposito es generar pasajes de ficcion en el estilo de Jane Austen.

No es un modelo autonomo: el autor lo describe explicitamente como el paso 2 de un proceso de tres fases en el que un LLM general fuerte (Claude, GPT, Gemini) planifica la historia y la refina, mientras el adaptador redacta los borradores de 250 a 450 palabras por escena. Segun el autor, en sus pruebas el 85% de las palabras del texto final provienen de los borradores del adaptador, medido como secuencias compartidas de cuatro palabras.

Es relevante como ejemplo de especializacion por LoRA sobre un MoE grande con soporte de vLLM, y porque documenta un flujo de trabajo hibrido (planificacion con modelo general + redaccion con adaptador especializado) para escritura creativa controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre Qwen/Qwen4-35B-A3B, modelo base MoE |
| Parametros totales | No disponible para el adaptador; el base declara 35B (35B-A3B) |
| Parametros activos | 3B en el modelo base (segun el identificador A3B) |
| Longitud de contexto | No disponible en la informacion del adaptador; el ejemplo de despliegue usa `--max-model-len 8192` |
| Tipos de cuantizacion | No disponible (el autor indica que las versiones cuantizadas no han sido probadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |
| Rango LoRA | 32 (excepto `in_proj_qkv`, que aparece como rango 96 por empaquetado de tres adaptadores de rango 32) |
| Tamano del repositorio | 2,3 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 sobre el modelo base Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE). El adaptador cubre tambien los expertos compartidos y la capa de salida, lo que obliga a activar en vLLM las flags `--enable-moe-shared-loras` y `--enable-lora-embedding-modules`, ademas de `--max-lora-rank 128` y `--max-expert-lora-rank 32`. El campo `in_proj_qkv` almacena tres adaptadores de rango 32 como uno de rango 96, tal y como exige vLLM.

El entrenamiento se realizo sobre 1.981 pasajes extraidos de siete novelas de Jane Austen de Project Gutenberg (Pride and Prejudice, Sense and Sensibility, Emma, Mansfield Park, Northanger Abbey, Persuasion y Lady Susan). Un LLM genero un brief estructurado para cada pasaje y el adaptador aprendio a redactar el pasaje a partir de ese brief. Se reservaron 40 pasajes para validacion. Hiperparametros: una epoca, learning rate 1,9e-4, batch size 16, entrenado en Tinker. El adaptador solo ha sido probado con vLLM (build nocturno 0.36.0rc1.dev304+g11fe12931 con transformers 5.27.1); PEFT/transformers, SGLang, llama.cpp y la fusion en el modelo base no han sido probados.

## Capacidades

- Generacion de prosa de ficcion en estilo Austen a partir de un brief estructurado de cinco etiquetas (Setting, Characters, Narration, Context, Events).
- Redaccion de pasajes de 250 a 450 palabras por escena, con temperatura recomendada de 0,7 y modo thinking desactivado.
- Transferencia de estilo literario (style-transfer) sobre el modelo base.
- Integracion en un pipeline de tres pasos: outline con un LLM general, draft con este adaptador y refine con un LLM general.
- Generacion de texto en ingles unicamente.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Generacion de ficcion asistida por pipeline: usar un LLM general para producir los briefs de escena y este adaptador para redactar cada pasaje; el autor reporta que el 85% de las palabras del texto final provienen de los borradores del adaptador.
- Prototipado de estilo literario: experimentar con transferencia de estilo Austen sobre un MoE de 35B sin reentrenar el modelo base, gracias al bajo coste de un adaptador LoRA de rango 32.
- Redaccion de dialogos y escenas de epoca: el adaptador muestra buen oido para la prosa y el registro de Austen, adecuado para escenas con personajes y eventos ya definidos en el brief.
- Investigacion sobre LoRA en MoE: el repositorio documenta la configuracion necesaria en vLLM para adaptadores que cubren expertos compartidos y capa de embedding, util como referencia tecnica.
- Evaluacion de flujos hibridos planificacion-redaccion: permite comparar la calidad de borradores generados por un adaptador especializado frente a los de un modelo general en tareas de escritura creativa.
- Generacion de material de ejemplo o demos: el pipeline incluye un ejemplo completo (`examples/legacy`) con briefs, borradores y texto final para reproducir el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas cualitativas del pipeline: el 85% de las palabras de los textos finales de prueba provienen de los borradores del adaptador (secuencias compartidas de cuatro palabras), y en el ejemplo concreto de `examples/legacy` la cifra es del 73%.

## Requisitos de hardware

- VRAM estimada: el autor probo una GPU de 96 GB (RTX PRO 6000) con un uso de aproximadamente 87 GB usando la configuracion documentada, que mantiene la tabla de n-gramas del modelo base (unos 41 GB) en RAM convencional mediante `--engram-config '{"cpu_offload":true,"dp_shared_memory":false}'`.
- GPU recomendadas: tarjetas de 96 GB o superiores para la configuracion probada. No se han probado tarjetas mas pequenas ni versiones cuantizadas.
- GPU de consumo: no hay datos; el autor indica explicitamente que las tarjetas mas pequenas y las versiones cuantizadas no han sido probadas.
- Despliegue: vLLM con build nocturno (0.36.0rc1.dev304+g11fe12931) y transformers 5.27.1; vLLM 0.35.0 no soporta el modelo base. Flags necesarias: `--trust-remote-code`, `--language-model-only`, `--max-model-len 8192`, `--max-num-seqs 32`, `--gpu-memory-utilization 0.92`, `--enable-lora`, `--max-lora-rank 128`, `--max-expert-lora-rank 32`, `--enable-moe-shared-loras`, `--enable-lora-embedding-modules`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Austen-LoRA | Adaptador LoRA sobre 35B-A3B | No disponible (ejemplo con 8192) | Apache 2.0 | Hugging Face | Especializado en estilo Austen; requiere modelo base y pipeline de tres pasos |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | No disponible | No disponible | Hugging Face | Modelo base generalista; el adaptador depende de el |
| LLM general fuerte (Claude, GPT, Gemini) | No disponible | No disponible | Propietaria | API | Usado en los pasos 1 y 3 del pipeline del autor |

No se dispone de datos de benchmarks que permitan comparar el rendimiento del adaptador con alternativas de la misma categoria.

## Limitaciones y advertencias

- El adaptador no debe usarse solo: el autor advierte que tiene buen oido para la prosa pero mal criterio para la trama, pierde la pista de quien sabe que y sus historias no cuadran; requiere los pasos de outline y refine con un LLM general.
- Entrenado para un unico formato de brief con cinco etiquetas y orden fijo; briefs escasos producen resultados peores y el adaptador no inventa una trama coherente por si mismo.
- Solo ingles; no hay soporte documentado de otros idiomas.
- No probado con PEFT/transformers, SGLang, llama.cpp ni fusionado en el modelo base.
- No probado en GPU de consumo ni con cuantizacion; la configuracion de referencia consume unos 87 GB de VRAM.
- Requiere vLLM en build nocturno: vLLM 0.35.0 no soporta el modelo base.
- `--trust-remote-code` ejecuta codigo Python del repositorio del modelo base, lo que implica un riesgo de seguridad a evaluar en produccion.
- Riesgo de alucinacion y de inconsistencia narrativa si no se aplica el paso de refinado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo remoto deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/paulmonday/Qwen4-35B-A3B-Austen-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ejemplo completo del pipeline: `examples/legacy` (story.md, drafts.md) en el repositorio del adaptador
- Prompts del pipeline: `prompts/outline.md` y `prompts/refine.md` en el repositorio del adaptador
- Script del pipeline: `pipeline.py` en el repositorio del adaptador
