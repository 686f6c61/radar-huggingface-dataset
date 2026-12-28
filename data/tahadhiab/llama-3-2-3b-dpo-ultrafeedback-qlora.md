# tahadhiab/llama-3.2-3b-dpo-ultrafeedback-qlora

## Resumen

`tahadhiab/llama-3.2-3b-dpo-ultrafeedback-qlora` es un adaptador LoRA (PEFT) entrenado con DPO sobre el modelo base `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`, que a su vez deriva de Llama 3.2 3B Instruct de Meta. Lo publica Taha Mohammed Mohammed Saleh Dhiab como un estudio empírico de alineación por preferencias: no busca superar al modelo base en capacidad bruta, sino medir cómo evolucionan distintas métricas de preferencia antes y después del ajuste DPO.

El adaptador se entrenó con QLoRA (cuantización 4 bits del base + LoRA `r=16`, `lora_alpha=16`) usando Unsloth y TRL sobre una Tesla T4 de Kaggle, con el dataset `HuggingFaceH4/ultrafeedback_binarized` y una partición estricta sin fuga de datos (1.000 pares de entrenamiento, 200 de validación y 200 de test disjuntos). El resultado es un artefacto pequeño (92,8 MB en `adapter_model.safetensors`) que debe cargarse siempre junto a su modelo base.

Su relevancia es metodológica: documenta con detalle el escalado del presupuesto de entrenamiento (250, 500 y 1.000 pares), el consumo de VRAM y las métricas antes/después, incluyendo el hallazgo de que la precisión implícita de recompensa sube 11,5 puntos porcentuales mientras la precisión de preferencia por pares permanece plana.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptador LoRA PEFT |
| Parámetros totales | No disponible (el base tiene aproximadamente 3,2 mil millones; el adaptador LoRA añade un subconjunto no especificado, con 92,8 MB en safetensors) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens configurados en el entrenamiento (`max_length=1024`, `max_prompt_length=512`); contexto nativo del base no disponible en la información proporcionada |
| Tipos de cuantización | Base cargado en 4 bits (bitsandbytes); adaptador en safetensors (pesos LoRA) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `llama3.2` (licencia de la comunidad Llama 3.2 de Meta) |
| Formato de pesos | Safetensors (adaptador PEFT) + `adapter_config.json` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 (`lora_alpha=16`, `random_state=3407`) aplicado sobre `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`. El entrenamiento DPO se realizó con Unsloth y TRL usando `ref_model=None`, `beta=0.2`, tasa de aprendizaje `5e-6`, planificador coseno, `adamw_8bit`, batch efectivo de 8, una época y `max_length=1024`. La evaluación se hizo sobre 200 pares de test completamente aislados, tras un estudio de escalado con presupuestos de 250, 500 y 1.000 pares (32, 63 y 125 pasos; 10,00, 20,00 y 37,37 minutos; picos de VRAM de 11,42, 9,90 y 10,42 GiB respectivamente).

La variante ganadora fue la de 1.000 pares (val loss 0,6742, precisión de recompensa en validación del 64,00 %, margen de +0,0420). También se probó una variante DPO + RPO (`alpha=0.5`, 1.000 pares) con resultados muy similares (val loss 0,6735, precisión 63,50 %).

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Llama 3.2 3B Instruct.
- Alineación por preferencias mediante DPO: el adaptador desplaza el comportamiento hacia respuestas preferidas según UltraFeedback.
- Razonamiento, código y matemáticas básicas en la medida en que las proporciona el modelo base (no evaluadas específicamente en esta ficha).
- Soporte de plantillas de chat (`chat_template.jinja` incluido, formato de mensajes con roles user/assistant).
- Capacidad de inferencia en 4 bits para reducir huella de memoria.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Evaluación académica de técnicas de alineación: el adaptador incluye notebook, `Report.md` y `metrics.json` para reproducir el experimento de DPO frente a referencia sin ajuste, útil en cursos o trabajos de investigación sobre RLHF/DPO.
- Investigación de métricas de preferencia: permite comparar precisión bruta, normalizada por longitud e implícita de recompensa en un entorno pequeño y controlado, sin necesidad de gran infraestructura.
- Prototipado de chatbots en inglés con restricciones de VRAM: al cargarse en 4 bits sobre 16 GB (T4) se puede ejecutar en entornos gratuitos como Kaggle o Google Colab para pruebas de concepto.
- Estudio de lecciones de alineación: sirve como ejemplo documentado de cómo una mejora en el margen implícito de recompensa no se traduce necesariamente en mejora de preferencia por pares, útil para diseñar pipelines de evaluación más completos.
- Base para ajustes posteriores: el adaptador puede servir de punto de partida para experimentos adicionales de DPO/RPO con otros datasets o presupuestos, gracias a la configuración LoRA pequeña y reproducible.
- Demostración educativa de carga de modelos PEFT: el quickstart del autor muestra cómo combinar Unsloth + PEFT para inferencia en 4 bits, replicable en talleres o tutoriales.

## Benchmarks y rendimiento

El autor publica métricas propias en 200 pares de test sin fuga de datos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Métrica (test = 200) | Antes (ref.) | Después (DPO) | Delta |
|---|---:|---:|---:|
| Precisión de preferencia bruta | 103/200 (51,5 %) | 103/200 (51,5 %) | +0,0 pp |
| Precisión normalizada por longitud | 115/200 (57,5 %) | 115/200 (57,5 %) | +0,0 pp |
| Precisión implícita de recompensa | 100/200 (50,0 %, empate base) | 123/200 (61,5 %) | +11,5 pp |
| Margen medio de log-probabilidad bruto | -7,2433 | -7,0361 | +0,2072 |
| Margen medio de recompensa implícita | 0,0000 | +0,0414 | +0,0414 |
| Pérdida DPO media en test | 0,6931 | 0,6752 | -0,0179 |
| Parada EOS limpia (`test_20`) | 6/20 (30,0 %) | 6/20 (30,0 %) | +0,0 pp |
| Longitud media generada (`test_20`) | 236,10 tokens | 236,10 tokens | +0,00 |

Escalado en validación (200 pares aislados del test):

| Variante | Pasos | Tiempo (min) | VRAM pico (GiB) | Val loss | Val reward acc. | Val margin |
|---|---:|---:|---:|---:|---:|---:|
| DPO 250 | 32 | 10,00 | 11,42 | 0,6900 | 58,00 % | +0,0064 |
| DPO 500 | 63 | 20,00 | 9,90 | 0,6850 | 62,00 % | +0,0170 |
| DPO 1.000 (ganador) | 125 | 37,37 | 10,42 | 0,6742 | 64,00 % | +0,0420 |
| DPO + RPO (alpha=0,5, 1.000) | 125 | 37,55 | 10,93 | 0,6735 | 63,50 % | +0,0438 |

## Requisitos de hardware

- VRAM en inferencia: aproximadamente 4-6 GB si se carga el base en 4 bits como en el quickstart (`load_in_4bit=True`, aproximadamente 10-11 GiB documentados en entrenamiento, pero la inferencia consume menos).
- Entrenamiento: el autor entrenó cómodamente en una Tesla T4 de 16 GB con picos de 9,90-11,42 GiB.
- GPU recomendadas: Tesla T4 (16 GB) suficiente; también cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y GPUs de centro de datos como A100 o H100.
- Si cabe en GPU de consumo: sí, con el base en 4 bits cabe en GPUs consumer de 8 GB en adelante; en FP16 completo (base de 3B) serían necesarios aproximadamente 6-8 GB solo de pesos.
- Opciones de despliegue: Unsloth + PEFT (flujo oficial del autor); alternativas compatibles con base Llama 3.2 3B, como llama.cpp o Ollama tras fusionar el adaptador, o TGI si se fusionan pesos. No documentadas específicamente por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Llama 3.2 3B + DPO UltraFeedback) | 3B (base) + LoRA | 1024 en entrenamiento | 61,5 % precisión implícita de recompensa en su test de 200 pares | `llama3.2` | Hugging Face (adaptador) |
| Llama 3.2 3B Instruct (base) | 3B | nativo de Llama 3.2 | Referencia del experimento (51,5 % bruto, 57,5 % normalizado, 50 % implícito) | `llama3.2` | Hugging Face |
| Otros adaptadores DPO comunitarios sobre Llama 3.2 3B | 3B | variable | Depende del dataset y presupuesto | variable | Hugging Face |

No hay modelos comparables adicionales documentados en la información proporcionada. La comparación directa más fiable es contra el propio modelo base, ya que el autor reporta métricas antes y después del DPO.

## Limitaciones y advertencias

- Los pares de test son solo 200 y las métricas de precisión por pares no muestran mejora (51,5 % y 57,5 % sin cambios); el beneficio real de alineación es modesto y se limita básicamente al margen implícito de recompensa.
- El 30 % de las generaciones de `test_20` no terminan con EOS limpio, lo que sugiere problemas de formato/corte que conviene mitigar en producción.
- Solo está documentado en inglés; el soporte para otros idiomas del base no se ha evaluado.
- La licencia `llama3.2` impone restricciones de uso comercial de la licencia de comunidad de Meta y requiere aceptación/adhesión a sus términos; hay que revisar las condiciones de atribución y de uso.
- El adaptador depende de `unsloth/Llama-3.2-3B-Instruct-bnb-4bit` y de bitsandbytes: no es un modelo autónomo y no puede ejecutarse sin su base.
- Al ser un artefacto experimental de escala pequeña, su calidad conversacional general está condicionada por el modelo base; no compensa limitaciones de razonamiento o conocimiento del 3B.
- Riesgo de alucinación heredado del modelo base; no se han realizado evaluaciones de seguridad o de sesgos específicas.

## Enlaces

- Hugging Face: https://huggingface.co/tahadhiab/llama-3.2-3b-dpo-ultrafeedback-qlora
- Notebook de Kaggle del experimento: https://www.kaggle.com/code/tahadhiab/dpo-preference-alignment-capstone
- GitHub del autor: https://github.com/tahadeab-ai
- LinkedIn del autor: https://www.linkedin.com/in/taha-dhiab
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
