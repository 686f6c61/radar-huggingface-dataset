# unamed12/reasoning-pdpo_sftcs1.9k__plus__mc_cbase_lr3e-7_beta0.05_hf

## Resumen

`reasoning-pdpo_sftcs1.9k__plus__mc_cbase_lr3e-7_beta0.05_hf` es un ajuste fino completo (full fine-tuning) del modelo de razonamiento destilado `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, publicado por el usuario `unamed12` en Hugging Face. El modelo mantiene la arquitectura Qwen2 del checkpoint base, con 1.777.088.000 parámetros (aproximadamente 1,78 mil millones) y un repositorio de 3,6 GB en formato safetensors.

El ajuste se realizó con LLaMA-Factory sobre un dataset de preferencias orientado a razonamiento (`dmmc_dapo_m5k_dapo_rest_dpo_reward_winners_sfts_r11p5b-t0.6_base_total_le8192_rejected_base_1949`), partiendo de un checkpoint intermedio de SFT también publicado en el espacio del autor. El nombre del modelo sugiere un entrenamiento híbrido SFT + DPO (con un beta de 0,05 y un learning rate de 3e-7), pero la model card no documenta la metodología, los datos de evaluación ni los resultados.

Su relevancia es limitada y de carácter experimental: se trata de un artefacto de investigación sin descargas ni likes en el momento de la consulta, sin benchmarks declarados y con licencia `other` heredada del modelo base. Resulta útil únicamente para quien quiera reproducir o inspeccionar un pipeline de ajuste de razonamiento sobre un modelo de 1,5B, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (modelo denso, derivado de DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.777.088.000 (≈1,78B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base DeepSeek-R1-Distill-Qwen-1.5B soporta hasta 32.768 tokens según su documentación original; no confirmado para este ajuste) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se declaran variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | other (heredada del modelo base; sin detalle en la model card) |
| Formato de pesos | safetensors (repo de 3,6 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde al backbone Qwen2 del checkpoint `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, un transformer denso de unos 1,78 mil millones de parámetros diseñado por DeepSeek para razonamiento con cadenas de pensamiento (thinking mode) mediante etiquetas think. Este ajuste no introduce cambios estructurales: es un fine-tuning completo (full) que actualiza todos los pesos del modelo base.

El entrenamiento se ejecutó con LLaMA-Factory en configuración multi-GPU (2 dispositivos), batch total de 16 (train_batch_size 1 con 8 pasos de acumulación de gradiente), learning rate 3e-7, planificador coseno con warmup del 10 %, 1 épica, semilla 42 y optimizador AdamW fusionado (`adamw_torch_fused`, betas 0,9 y 0,999, epsilon 1e-8). El dataset declarado es `dmmc_dapo_m5k_dapo_rest_dpo_reward_winners_sfts_r11p5b-t0.6_base_total_le8192_rejected_base_1949`, cuyo nombre indica pares de respuestas aceptadas/rechazadas para entrenamiento con DPO, con longitud total limitada a 8192 tokens. El nombre del modelo apunta a un beta de DPO de 0,05, no documentado de forma explícita en la model card. No se informa del número de tokens de entrenamiento, de la composición del dataset ni de si hubo etapas adicionales de RLHF o evaluaciones intermedias.

El modelo parte de otro checkpoint intermedio de SFT del mismo autor (`reasoning-sft_cbhint_cs1.3k+mc_bs16_lr5e-7`), de modo que el pipeline completo sería: DeepSeek-R1-Distill-Qwen-1.5B → SFT intermedio → ajuste de preferencias con DPO. La model card no describe innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional en formato de chat (etiqueta `conversational`), heredada del modelo base.
- Razonamiento en cadena de pensamiento (thinking mode) mediante etiquetas think, capacidades del destilado original de DeepSeek-R1.
- Resolución de problemas matemáticos y de lógica, presumiblemente preservada del checkpoint base, aunque no hay evaluación que lo verifique.
- Uso previsto como modelo de razonamiento de tamaño pequeño (1,5B) para entornos con recursos limitados.
- Compatibilidad con text-generation-inference y endpoints compatibles (según tags del Hub).
- No se documenta soporte explícito de tool calling, function calling, agentes ni capacidades multimodales (visión o audio) en la información disponible.
- Capacidades multilingües: no disponibles en la model card.

## Casos de uso

- Experimentación en investigación sobre alineación de razonamiento: el modelo sirve como checkpoint de referencia para reproducir un pipeline DPO sobre un destilado de R1 de 1,5B, comparando el efecto del beta y del learning rate.
- Evaluación de técnicas de ajuste de preferencias: al estar entrenado con un dataset de pares aceptados/rechazados con límite de 8192 tokens, es útil para estudiar cómo DPO modifica la longitud y el formato de las cadenas de razonamiento.
- Generación de código y tareas lógicas en entornos de bajo presupuesto: con ~1,78B de parámetros, puede ejecutarse en GPU de consumo y usarse para prototipos de asistencia a la programación, aunque sin garantías de evaluación.
- Estudio de degradación por overfitting o colapso: al disponer de tan pocos datos de entrenamiento documentados y una única época, permite analizar cómo afecta un ajuste de preferencias de este tamaño a las capacidades del modelo base.
- Benchmarking comparativo interno: útil como línea base contra el checkpoint original `DeepSeek-R1-Distill-Qwen-1.5B` para medir cambios en tareas de matemáticas o razonamiento en un pipeline propio de evaluación.
- Educación y demostraciones: sirve para ilustrar en clase o en charlas la diferencia entre un modelo base, un SFT y un ajuste DPO, mostrando los ficheros de configuración y los logs de entrenamiento asociados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara una entrada con la lista `results` vacía, y no se ofrecen métricas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: alrededor de 3,6 GB de pesos más KV cache; en la práctica se necesitan entre 4 y 6 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 4 bits (GPTQ/AWQ/GGUF Q4_K_M): aproximadamente 1,2-1,5 GB, desconocida para este modelo porque no se publican cuantizaciones, aunque serían aplicables las del modelo base.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, L4); con cuantización de 4 bits cabe en GPUs de 4-6 GB (GTX 1650 4GB con cuidado, RTX 3050 6GB).
- Cabe en GPU de consumo: sí, en toda la gama RTX 30/40 y en portátiles con 6-8 GB.
- Opciones de despliegue: transformers (librería declarada), vLLM, llama.cpp y Ollama (previa conversión a GGUF, ya que no se publican pesos GGUF de este checkpoint), text-generation-inference.
- Latencia y throughput: no disponibles; para un modelo denso de 1,78B en una RTX 4090 con vLLM, el orden de magnitud esperado es de decenas a cientos de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (`reasoning-pdpo_sftcs1.9k+mc`) | 1,78B | No disponible | other | 0 descargas, repo experimental |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` (base) | 1,78B | Hasta 32.768 tokens (según documentación original) | MIT (según el repositorio original; verificar en la ficha actual) | Ampliamente descargado, amplia comunidad |
| `Qwen2.5-1.5B-Instruct` | 1,54B | 32.768 tokens | Apache 2.0 | Muy disponible, ampliamente usado |
| `Qwen2.5-1.5B` (base) | 1,54B | 32.768 tokens | Apache 2.0 | Muy disponible |

Respecto a los benchmarks, no hay datos declarados para este checkpoint, por lo que la comparación de rendimiento no puede realizarse. La única diferencia verificable frente al modelo base es el propio ajuste DPO/SFT; cualquier afirmación sobre si mejora o degrada el rendimiento queda fuera de la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; heredados del modelo base (Qwen2/R1-Distill) y del dataset de preferencias, cuya procedencia no se describe.
- Riesgo de alucinación: elevado, como en cualquier modelo de 1,5B con razonamiento y sin evaluación reproducible; no hay datos para acotarlo.
- Etiquetas think: el modelo base utiliza etiquetas think para el modo razonamiento; en produccion hay que gestionar su delimitación para evitar que aparezcan en el texto visible.
- Limitaciones de contexto e idioma: la model card no especifica longitud de contexto ni idiomas; no se garantiza soporte multilingüe.
- Licencia `other`: la model card no detalla términos; la condición comercial debe consultarse con el modelo base y los datos de entrenamiento, de autoría no documentada.
- Dataset de preferencias de nombre interno (`dmmc_dapo_m5k_...`): no se conoce su contenido, su calidad ni si hubo reciclado de alucinaciones; no es posible estimar el sesgo ni el riesgo de reproducción de respuestas no deseadas.
- Entrenamiento con una sola época, batch total 16 y learning rate 3e-7 sobre un dataset pequeño; el riesgo de overfitting y de colapso funcional no está evaluado.
- Reputación y madurez: 0 descargas y 0 likes en el momento de la consulta; es un artefacto experimental sin comunidad ni mantenimiento.
- Falta de cuantizaciones oficiales: no hay ficheros GGUF/GPTQ/AWQ en el repo, lo que dificulta el despliegue en entornos de baja VRAM sin trabajo adicional.
- Para producción se recomienda usar el modelo base oficial, con licencia clara y evaluaciones publicadas, en lugar de este checkpoint.

## Enlaces

- Hugging Face: [unamed12/reasoning-pdpo_sftcs1.9k__plus__mc_cbase_lr3e-7_beta0.05_hf](https://huggingface.co/unamed12/reasoning-pdpo_sftcs1.9k__plus__mc_cbase_lr3e-7_beta0.05_hf)
- Modelo base original: [deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B)
- Checkpoint intermedio de SFT del mismo autor: [unamed12/reasoning-sft_cbhint_cs1.3k+mc_bs16_lr5e-7](https://huggingface.co/unamed12/reasoning-sft_cbhint_cs1.3k+mc_bs16_lr5e-7) (enlace reconstruido a partir de la model card; la ruta citada en la tarjeta no es un enlace válido)
