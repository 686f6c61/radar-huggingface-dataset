# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r2

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r2` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de ajuste fino de preferencias nativas denominado `s01c_language_medium`, orientado a mejorar el razonamiento aritmetico en minangkabau (`min`), una lengua de Indonesia con pocos recursos, usando el conjunto de datos `sanggusti/gsm8k-min-rft-pairs` (329 filas).

El modelo se distribuye como adaptador LoRA fusionado o checkpoint derivado del base, con licencia MIT y formato safetensors. Su relevancia es metodologica: documenta de forma reproducible (semilla 22, hiperparametros completos, revisiones de datos fijadas) el efecto de DPO sobre un modelo de 2B en una tarea de matematica escolar (GSM8K) en un idioma de bajos recursos, midiendo tambien la regresion en ingles.

No es un modelo de proposito general ni un lanzamiento oficial de Qwen: es un artefacto de investigacion con 97 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-2B (tags: `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parametros de la plataforma no esta verificado; no se debe inferir el tamano de pesos a partir de el) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como contexto nativo; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF) |
| Idiomas soportados | Minangkabau (`min`) como idioma objetivo de entrenamiento; ingles evaluado como regresion; catalogo completo de idiomas del base no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 3.9 GB |
| Metodo de ajuste | DPO con perdida sigmoide, LoRA (r=16, alpha=32, dropout=0.05, modulos all-linear) |
| Semilla | 22 |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un modelo de texto de la familia Qwen 3.5. Sobre el se aplica un ajuste fino con LoRA de rango 16 y alpha 32 sobre todos los modulos lineales, incluyendo `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`, `gate_proj`, `up_proj`, `down_proj`, `q_proj`, `k_proj`, `v_proj` y `o_proj`. La presencia de `in_proj_*` y `out_proj` sugiere modulos de mezcla de estado o atencion lineal en el base, aunque la model card no detalla la arquitectura interna.

El entrenamiento usa DPO con perdida sigmoide (`loss_types: ['sigmoid']`), beta 0.1, learning rate 5e-06 con scheduler coseno (0.5 ciclos, warmup ratio 0.03), 3 epocas, batch efectivo de 16 (batch_size 4, gradient_accumulation_steps 4, per_device_batch_size 1), max_grad_norm 1.0, weight_decay 0.0, `max_length` 3072, truncation mode `keep_end` y `train_on_inputs: True`. Los datos provienen de `sanggusti/gsm8k-min-rft-pairs` en la revision `1294e188107fd28a43e02ba1e38356f1cab8009e`, con 329 filas y cobertura 0.329.

La evaluacion se realiza con el scorer `numeric_match_locale`, decodificacion greedy (temperatura 0.0), max tokens 2048 e intervalos de confianza Wilson al 95 %.

## Capacidades

- Generacion de texto conversacional en formato instructivo derivado del base Qwen3.5-2B.
- Razonamiento aritmetico de problemas escolares (GSM8K) en minangkabau e ingles.
- Capacidad de seguir cadenas de razonamiento numerico paso a paso (el dataset de pares RFT sugiere respuestas con traza de razonamiento).
- Soporte multilingue limitado al par minangkabau/ingles observado en la evaluacion; el resto de idiomas del base no esta documentado en esta ficha.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- No se documenta modo de pensamiento explicito, vision ni audio.
- Ajuste de preferencias orientado a reducir respuestas incorrectas en tareas numericas.

## Casos de uso

- Investigacion sobre ajuste de preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 22, hiperparametros y revisiones de datos fijadas) para medir el efecto de DPO sigmoide sobre un modelo de 2B en minangkabau.
- Evaluacion de regresion multilingue: permite cuantificar cuanto se degrada o mejora el rendimiento en ingles (+1.52 puntos en la evaluacion publicada) al optimizar preferencias en otro idioma, util para disenar estrategias de ajuste que no sacrifiquen capacidades previas.
- Tutoria de matematicas escolares en minangkabau: el modelo puede resolver problemas de aritmetica de nivel GSM8K con respuestas en el idioma objetivo, aunque con una precision del 30.93 % que lo hace apto solo para prototipos y no para produccion.
- Generacion de datos sinteticos de entrenamiento: al estar ajustado sobre pares RFT, puede usarse para ampliar conjuntos de problemas resueltos en minangkabau antes de un ajuste posterior con modelos mayores.
- Banco de pruebas de tecnicas de cuantizacion: al ser un modelo de 2B con repo de 3.9 GB, es adecuado para experimentar con cuantizacion y despliegue en hardware modesto en entornos de investigacion.
- Estudio de alineacion y sesgos en modelos pequenos: permite analizar como DPO con beta 0.1 y LR 5e-06 afecta a la calibracion y a la tasa de alucinacion en tareas numericas.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos Wilson al 95 %, n = 1319 en ambos conjuntos.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0.8059 [0.784, 0.826] | 1319 | 0.7908 | +1.52 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint DPO-sigmoide nativo | 0.3093 [0.285, 0.335] | 1319 | 0.2775 | +3.18 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros de la plataforma no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el; el repo ocupa 3.9 GB en safetensors.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; el base es un modelo de la familia 2B, pero no se publican requisitos de memoria.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles (`endpoints_compatible` en los tags). No se publican recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r2 | No disponible (base Qwen3.5-2B) | max_length de entrenamiento 3072 | 0.3093 en `min`; 0.8059 en `en` | MIT | Hugging Face, 97 descargas |
| Qwen/Qwen3.5-2B (base) | No disponible en esta ficha | No disponible | 0.2775 en `min`; 0.7908 en `en` | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (segun la serie) | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope". No esta pensado para produccion.
- Precision baja en el idioma objetivo: 30.93 % en GSM8K-min, insuficiente para uso real en atencion al publico o tutoria automatica.
- Riesgo de alucinacion en razonamiento numerico: al tratarse de un modelo de 2B ajustado con DPO sobre 329 filas, la tasa de respuestas plausibles pero incorrectas puede ser alta.
- Sesgos conocidos: no documentados en la informacion disponible.
- Cobertura de datos limitada: 329 filas con cobertura 0.329 sobre el conjunto de pares RFT; posible sobreajuste a ese subconjunto.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse antes de redistribuir o comercializar.
- Idiomas: solo se evalua `min` e `en`; el comportamiento en otros idiomas del base no esta verificado.
- Parametros y VRAM no verificados: no se deben inferir del recuento de parametros de la plataforma.
- Sin datos de cuantizacion ni de despliegue en motores de inferencia optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
