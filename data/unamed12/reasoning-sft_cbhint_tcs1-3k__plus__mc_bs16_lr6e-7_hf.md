# unamed12/reasoning-sft_cbhint_tcs1.3k__plus__mc_bs16_lr6e-7_hf

## Resumen

`unamed12/reasoning-sft_cbhint_tcs1.3k__plus__mc_bs16_lr6e-7_hf` es un ajuste fino completo (full fine-tuning) del modelo destilado `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, publicado por el usuario unamed12 en Hugging Face. Se trata de un modelo de generacion de texto orientado al razonamiento, con 1.777.088.000 parametros (aproximadamente 1,78 mil millones) y pesos en formato safetensors, entrenado con Llama-Factory sobre un dataset interno denominado `dmmc_dapo_m5k_code_blueprint_hint_r11p5b_thinking_correct_no_suffix.correct_max4096.base_either_1274`.

El modelo hereda la arquitectura Qwen2 del checkpoint base de DeepSeek-R1-Distill-Qwen-1.5B, disenado para emitir trazas de razonamiento antes de la respuesta final (etiquetas think). El ajuste se realizo con un learning rate muy bajo (6e-7), una sola epoca y un batch total de 16, lo que sugiere un ajuste conservador orientado a preservar las capacidades del modelo base mientras se adapta a un dominio concreto de trazas de razonamiento sobre blueprints de codigo.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un checkpoint experimental sin descargas ni likes, cuya model card esta generada automaticamente y carece de secciones descriptivas completas. Resulta util como ejemplo de pipeline de SFT sobre modelos destilados de R1 y para desarrolladores que quieran evaluar si un ajuste ligero sobre el checkpoint de 1.5B mejora tareas de razonamiento con pistas (hints) en generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.777.088.000 (~1,78 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el dataset de entrenamiento usa `max4096`, por lo que el base de Qwen2 soporta al menos 4096 tokens; la model card no declara contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente BF16/FP16; no se declaran versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (etiqueta de idioma sin declarar en el Hub) |
| Licencia | other (heredada del base; requiere revisar la licencia del checkpoint DeepSeek-R1-Distill-Qwen-1.5B) |
| Formato de pesos | safetensors (repo de 3,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, un transformer Qwen2 denso de 1,78 B de parametros obtenido por DeepSeek a partir del modelo base Qwen2.5-1.5B y ajustado sobre datos generados por DeepSeek-R1. Sobre ese checkpoint, unamed12 ha realizado un full fine-tuning (campo `full` de Llama-Factory) sobre el dataset `dmmc_dapo_m5k_code_blueprint_hint_r11p5b_thinking_correct_no_suffix.correct_max4096.base_either_1274`, cuyo nombre sugiere ejemplos de razonamiento con pistas de blueprint de codigo, trazas de pensamiento y sufijo de respuesta corregido, con truncado a 4096 tokens.

El procedimiento de entrenamiento documentado en la model card emplea AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, learning rate 6e-7, scheduler coseno con warmup del 10 %, una epoca (`num_epochs: 1.0`), batch de 4 por dispositivo, acumulacion de gradientes de 2 y distribucion multi-GPU en 2 dispositivos, dando un batch total efectivo de 16. Se usaron Transformers 4.57.0, PyTorch 2.8.0+cu128, Datasets 2.20.0 y Tokenizers 0.22.1. No se documentan tecnicas de RLHF/DPO en esta fase (el nombre del dataset hace referencia a DAPO, pero no se especifica si las trazas se generan tras ese proceso).

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento: hereda del base de DeepSeek-R1 la emision de trazas de pensamiento mediante etiquetas think antes de la respuesta.
- Generacion de codigo y tareas asociadas a blueprints, segun el dataset de entrenamiento (`code_blueprint_hint`).
- Razonamiento paso a paso en problemas de logica y matematicas basicas (capacidad del modelo base DeepSeek-R1-Distill-Qwen-1.5B, sin evaluacion especifica de esta variante).
- Soporte conversacional basado en plantillas de chat Qwen2 (`conversational` en los tags), dependiente del tokenizer del base.
- Compatibilidad con text-generation-inference y endpoints de Hugging Face (tags `text-generation-inference` y `endpoints_compatible`).
- Tool calling, function calling y uso como agente: no documentado en la informacion disponible; no se garantiza su soporte.
- Capacidades multimodales (vision, audio): no soportadas; es un modelo puramente de texto.
- Multilinguismo: no documentado en la model card; hereda lo que ofrezca el base Qwen2.5-1.5B.

## Casos de uso

- Prototipado de razonamiento con pistas: el ajuste sobre datos con "hints" de blueprint puede usarse para tareas donde se dispone de una estructura intermedia (esquema de codigo, plan) y se quiere que el modelo razone antes de generar. Adecuado por el sesgo de entrenamiento hacia ese formato.
- Asistencia en generacion de codigo estructurado desde especificaciones: al haberse entrenado sobre ejemplos con blueprint, el modelo puede servir para generar implementaciones a partir de esqueletos o interfaces dadas.
- Investigacion academica en destilacion y SFT: el checkpoint documenta un pipeline concreto (Llama-Factory, LR 6e-7, batch 16, 1 epoca) reproducible para estudiar el efecto de SFT ligero sobre modelos R1 destilados.
- Evaluacion comparativa de variantes destiladas de R1: sirve como punto de comparacion frente a otros checkpoints SFT del mismo base, en entornos de investigacion con validaciones propias.
- Generacion de cadenas de razonamiento en entornos de bajo recurso: con 1,78 B de parametros y pesos safetensors, puede desplegarse en GPUs de consumo para generar trazas de pensamiento en pipelines de analisis o anotacion de datos.
- Dataset augmentation y anotacion auxiliar: util para pre-llenar trazas de razonamiento (etiquetas think) que luego un revisor humano valide en tareas de diseno de codigo o resolución estructurada de problemas.
- Base para nuevos ajustes: al estar en formato transformers y safetensors, puede continuar entrenandose en pipelines de Llama-Factory o PEFT como punto de partida para dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara una entrada vacia (`results: []`) y la model card no incluye datos de evaluacion como MMLU, GSM8K o HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: en torno a 3,5–4 GB para los pesos, mas overhead de activaciones y KV cache; con 4096 tokens de contexto el consumo practico se situa alrededor de 5–7 GB.
- VRAM estimada en cuantizacion 8 bits: ~2 GB de pesos; en 4 bits: ~1,1–1,5 GB (requiere generar versiones GGUF/AWQ/GPTQ, no publicadas).
- Cabe en GPUs de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores con holgura; tambien en GPUs de 6–8 GB si se cuantiza.
- GPUs recomendadas para produccion: A10G, L4, A100 40/80 GB o H100 si se buscan lotes grandes y bajo overhead; el modelo es pequeno frente a estas GPUs, por lo que se satura con procesamiento en batch.
- Opciones de despliegue: Transformers + vLLM (llama.cpp y Ollama requieren conversiones a GGUF no publicadas; TGI soporta el formato safetensors y el tag `text-generation-inference` esta presente).
- Latencia y throughput: no disponibles; no hay mediciones publicadas por el autor. Para un modelo de ~1,8 B en BF16 en una GPU moderna se esperan decenas de tokens por segundo interactivos, pero es una estimacion, no un dato verificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unamed12/reasoning-sft_cbhint_... (este modelo) | 1,78 B | no disponible (entrenamiento hasta 4096) | heredado del base R1-Distill-Qwen-1.5B | other | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,78 B | 32 768 tokens (segun la ficha publica del base) | si (etiquetas think) | MIT (segun la ficha del base) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens | no nativo de razonamiento | Apache 2.0 | Hugging Face, muy popular |
| Qwen/Qwen3-1.7B | 1,7 B | 32 768 tokens (extensible) | opcional (modo think) | Apache 2.0 | Hugging Face |

Observacion: este checkpoint solo se diferencia del base DeepSeek-R1-Distill-Qwen-1.5B por un SFT ligero sobre un dataset interno de 1274 ejemplos (segun el nombre). Sin benchmarks publicados no puede afirmarse que supere al base; la comparativa de rendimiento es, por tanto, no disponible.

## Limitaciones y advertencias

- Licencia "other": hay que revisar las condiciones del base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` antes de cualquier uso comercial; el autor no aclara terminos adicionales.
- Sin benchmarks ni model card descriptiva: la ficha indica explicitamente "More information needed" en descripcion, usos previstos y datos de evaluacion, por lo que no existe evidencia publicada de calidad ni de mejora frente al base.
- Riesgo alto de regresion por SFT muy especifico: entrenar 1 epoca con LR 6e-7 sobre un dataset de dominio estrecho (blueprints de codigo con hints) puede degradar capacidades generales del modelo base; no se documenta evaluacion de catastrofe.
- Riesgo de alucinacion: como todo modelo de ~1,78 B, propenso a inventar contenido en tareas de codigo y matematicas complejas; no hay pruebas publicadas que midan esta tasa.
- Sesgos: no documentados; heredados del base Qwen2 y del proceso de destilacion de DeepSeek-R1, sin analisis de sesgo publicado.
- Idiomas: no se declaran en la model card; el modelo base esta mayoritariamente entrenado en ingles y chino, con soporte limitado en castellano.
- Contexto: aunque el entrenamiento trunca a 4096 tokens, no se especifica la longitud de contexto efectiva del checkpoint ajustado; puede haberse reducido respecto al base.
- Advertencia de origen: el repositorio tiene 0 descargas y 0 likes, ha sido creado en diciembre de 2026 y esta generado automaticamente como artefacto de entrenamiento; no hay senales de validacion por parte de terceros.
- Uso en produccion: no se recomienda sin una evaluacion propia y sin revisar el cumplimiento de la licencia del base y de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unamed12/reasoning-sft_cbhint_tcs1.3k__plus__mc_bs16_lr6e-7_hf
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Framework de entrenamiento (tag llama-factory): https://github.com/hiyouga/LLaMA-Factory
- Paper de DeepSeek-R1: no disponible en la informacion proporcionada
