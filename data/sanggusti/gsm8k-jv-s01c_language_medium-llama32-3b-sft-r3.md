# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r3

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r3` es un checkpoint de ajuste fino (LoRA) sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como artefacto de investigación dentro de un estudio de preference tuning nativo (configuración `s01c_language_medium`, semilla 33). El modelo está especializado en razonamiento aritmético en jv (javanés), un idioma de bajos recursos, y se ha entrenado con el método RFT-SFT (rejection fine-tuning seguido de supervisión fina) sobre el dataset `sanggusti/gsm8k-jv-rft`.

El problema que aborda es la degradación del razonamiento matemático de los LLM cuando se evalúan en idiomas de bajos recursos: el modelo busca trasladar la capacidad aritmética de GSM8K al javanés mediante datos sintéticos de preferencia y SFT. Es relevante como artefacto reproducible de investigación (semilla, hiperparámetros, revisión exacta del dataset y evaluación con intervalos de confianza Wilson), no como modelo listo para producción.

El modelo base es un transformer decoder-only de 3B parámetros con 128K tokens de contexto y licencia Llama 3.2 Community; el checkpoint derivado se publica con licencia MIT. El tamaño del repositorio es de 6,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino con LoRA |
| Parametros totales | 3B (modelo base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizacion estándar de Llama (GGUF, AWQ, GPTQ) por el formato de pesos |
| Idiomas soportados | jv (javanés) como idioma de entrenamiento; el modelo base soporta 8 idiomas oficiales de Llama 3.2 (inglés, alemán, francés, italiano, portugués, hindi, español, tailandés) |
| Licencia | MIT (checkpoint); el modelo base se rige por Llama 3.2 Community License |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con normalización RMSNorm, atención con RoPE y GQA, y ventana de contexto de 128K tokens. Sobre él se aplica un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) como objetivos entrenables. El entrenamiento se realizó con `train_on_inputs=True`, batch size 4, learning rate 2e-4, scheduler coseno con warmup del 3 %, 3 épocas, `max_grad_norm` 1,0 y `weight_decay` 0,0.

El dataset es `sanggusti/gsm8k-jv-rft` (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`), con 395 filas y una cobertura de 0,395. El método es RFT-SFT: primero se generan trayectorias de rechazo (rejection fine-tuning) y después se supervisa el ajuste sobre ellas. No se documenta en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales más allá del esquema de preference tuning del estudio.

## Capacidades

- Generación de texto y razonamiento aritmético en javanés (tarea GSM8K traducida).
- Resolución de problemas matemáticos de varios pasos con cadena de razonamiento.
- Conversación multi-turno (capacidad heredada de `Llama-3.2-3B-Instruct`).
- Tool calling y function calling (heredado del modelo base Instruct).
- Capacidades multilingües del modelo base (8 idiomas oficiales de Llama 3.2), aunque el ajuste se centra en jv.
- Modo de razonamiento con etiquetas think (heredado del modelo base Instruct).
- No se documentan capacidades de visión, audio ni agentes multi-paso específicas en la información disponible.

## Casos de uso

- Evaluación de razonamiento matemático en idiomas de bajos recursos: usar el checkpoint como línea base para medir la transferencia de GSM8K al javanés y comparar con el modelo base sin ajuste.
- Investigación en preference tuning y RFT: reproducir el experimento `s01c_language_medium` con la semilla 33 y los hiperparámetros documentados para estudiar la variabilidad entre semillas.
- Generación de datos sintéticos de entrenamiento en javanés: emplear el modelo para producir soluciones paso a paso que alimenten datasets de SFT en idiomas con pocos recursos.
- Fine-tuning posterior: al ser un adaptador LoRA de bajo rango sobre un modelo de 3B, sirve como punto de partida para experimentos de ajuste en otras lenguas o dominios con presupuesto de cómputo reducido.
- Tutoría matemática en javanés: prototipar un asistente que explique problemas aritméticos escolares en javanés, aprovechando la ventana de 128K tokens del modelo base para incluir contexto de ejercicios largos.
- Integración en pipelines de evaluación automatizada: el scorer `numeric_match_locale` y la configuración de decodificación (temperatura 0,0, 2048 tokens máximos) permiten reproducir la evaluación de forma determinista en CI.
- Despliegue experimental con TGI: la model card incluye la etiqueta `text-generation-inference` y `endpoints_compatible`, lo que facilita servir el modelo en entornos de investigación con la API compatible de Hugging Face.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| jv | native, contrast base | 0,3343 [0,309; 0,360] (Wilson 95 %) | 1319 | no disponible | no disponible | `sanggusti/gsm8k-jv@2b92d78b` |

El scorer empleado es `numeric_match_locale` con temperatura 0,0 y un máximo de 2048 tokens. La model card indica que no hay referencia del modelo base disponible en la matriz de evaluación, por lo que no se puede calcular la mejora frente a `Llama-3.2-3B-Instruct` sin ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 3B en fp16 se requieren aproximadamente 6-7 GB de VRAM, y en cuantización de 4 bits alrededor de 2-3 GB; estos valores son estimaciones generales y no están confirmados en la model card.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs consumer como RTX 3090, RTX 4090 o RTX 4070 Ti en fp16, y en GPUs de datacenter como A100, H100 o L40S para mayor throughput.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM en fp16, y en GPUs de 4-6 GB con cuantización de 4 bits (no confirmado en la documentación).
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI), endpoints compatibles de Hugging Face; llama.cpp, Ollama y vLLM son compatibles con el formato safetensors de Llama 3.2, aunque no se mencionan explícitamente en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r3` | 3B | 128K | 0,3343 en GSM8K-jv (n=1319) | MIT | Hugging Face (130 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | 128K | no disponible en la matriz del estudio | Llama 3.2 Community | Hugging Face |
| `meta-llama/Llama-3.2-1B-Instruct` | 1B | 128K | no disponible | Llama 3.2 Community | Hugging Face |
| `Qwen2.5-3B-Instruct` | 3B | 32K | no disponible | Apache 2.0 | Hugging Face |

No se han publicado en la información disponible comparativas directas con otros modelos ajustados en javanés ni resultados del modelo base en el mismo benchmark.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer su alcance; no está validado para producción.
- Riesgo de alucinación: como todo modelo de 3B ajustado con datos sintéticos de RFT, puede generar cadenas de razonamiento plausibles pero incorrectas, especialmente fuera del dominio GSM8K.
- Cobertura de datos limitada: el dataset de entrenamiento tiene solo 395 filas y una cobertura de 0,395, lo que restringe la generalización a problemas matemáticos más allá del formato GSM8K.
- Evaluación incompleta: no hay referencia del modelo base en la matriz de evaluación, por lo que no se puede cuantificar la mejora real frente a `Llama-3.2-3B-Instruct`.
- Restricciones de licencia: aunque el checkpoint se publica con MIT, el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, con restricciones de uso comercial y de redistribución que deben respetarse.
- Idiomas: el ajuste se centra en javanés; el rendimiento en otros idiomas no está documentado y puede degradarse respecto al modelo base.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Reproducibilidad: la evaluación usa temperatura 0,0 y un scorer específico (`numeric_match_locale`); resultados con otras configuraciones de decodificación pueden diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r3
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código ni demos adicionales.
