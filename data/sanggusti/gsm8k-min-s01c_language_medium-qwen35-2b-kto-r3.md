# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r3

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-kto-r3` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de preference tuning nativo. El objetivo concreto es mejorar el rendimiento en tareas aritmeticas de tipo GSM8K en la lengua `min` (minangkabau, una lengua regional de Indonesia), un escenario de bajos recursos. El entrenamiento usa LoRA con r=16 y alpha=32 sobre todos los modulos lineales, con el dataset `sanggusti/gsm8k-min-rft-pairs` (329 filas, cobertura 0.329).

El checkpoint es relevante como artefacto de investigacion reproducible: documenta hiperparametros completos, revisiones fijadas de datasets y evaluacion con intervalos de Wilson al 95 %. Los resultados muestran una mejora de +6.29 puntos de exactitud en `min` (de 0.2775 a 0.3404) a costa de una regresion de -2.35 puntos en ingles (de 0.7908 a 0.7672). No es un modelo de proposito general, sino un experimento controlado sobre transferencia y olvido catastrofico en lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-2B, tag `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (minangkabau) declarado en la model card; evaluado tambien en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante KTO (Kahneman-Tversky Optimization), un metodo de optimizacion por preferencias que no requiere pares emparejados de respuesta aceptada/rechazada, sino etiquetas binarias de deseabilidad. El adaptador es LoRA con rango 16, alpha 32, dropout 0.05 y modulos objetivo que cubren todas las proyecciones lineales del transformer (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) y las proyecciones internas del bloque (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`), lo que sugiere una arquitectura hibrida con componentes de estado o atencion lineal en el bloque base.

Hiperparametros: batch efectivo 4 (per_device 2 x grad_accum 2), learning rate 5e-6 con scheduler coseno, warmup 0.03, 3 epocas, beta 0.1, max_grad_norm 1.0, weight_decay 0.0, max_length 3072 y `train_on_inputs=True`. El dataset de entrenamiento es `sanggusti/gsm8k-min-rft-pairs` en la revision `1294e188107fd28a43e02ba1e38356f1cab8009e`, con 329 filas y cobertura 0.329. La semilla es 33 y la configuracion de serie es `s01c_language_medium`. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en minangkabau (`min`) e ingles.
- Razonamiento aritmetico de tipo GSM8K (problemas de matematicas de primaria en varios pasos), que es la tarea objetivo del ajuste.
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas en la lengua de bajos recursos.
- Capacidades heredadas del modelo base Qwen/Qwen3.5-2B (no detalladas en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre transferencia entre lenguas en modelos pequenos: el checkpoint permite reproducir el experimento s01c_language_medium y comparar el efecto de KTO frente al modelo base en `min` e ingles, gracias a las revisiones fijadas de datasets y a la evaluacion con intervalos de Wilson.
- Evaluacion del olvido catastrofico: util para medir cuanto se degrada el rendimiento en ingles (-2.35 puntos) al especializar un modelo de 2B en una lengua de bajos recursos, un dato relevante para disenar estrategias de ajuste multilingue.
- Linea base para ajuste por preferencias en lenguas regionales de Indonesia: sirve como punto de partida para experimentos con otros metodos (DPO, ORPO) o con mas datos en `min`.
- Generacion de respuestas aritmeticas en minangkabau: el modelo puede responder problemas de matematicas de primaria en `min` con una exactitud del 34.04 %, util como primer prototipo en herramientas educativas locales.
- Estudio de hiperparametros de LoRA: la configuracion completa (rango, alpha, modulos objetivo, beta de KTO) permite analizar el impacto de cada parametro en tareas de bajos recursos.
- Integracion en pipelines de transformers: al estar en formato safetensors y con la libreria transformers, se puede cargar directamente para evaluaciones automatizadas con el scorer `numeric_match_locale`.

## Benchmarks y rendimiento

Scorer `numeric_match_locale` (primario), temperatura de decodificacion 0.0, max tokens 2048. Intervalos de confianza de Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; delta es la diferencia en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0.7672 [0.744, 0.789] | 1319 | 0.7908 | -2.35 | `sanggusti/gsm8k-en@675872dd` |
| min | Checkpoint KTO nativo | 0.3404 [0.315, 0.366] | 1319 | 0.2775 | +6.29 | `sanggusti/gsm8k-min@d468efb6` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada (el recuento de parametros no esta verificado y no se infiere del tamano del repo, 3.9 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (libreria declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-min-s01c_language_medium-qwen35-2b-kto-r3 | No disponible | No disponible | GSM8K-min: 0.3404; GSM8K-en: 0.7672 | MIT | Hugging Face (116 descargas) |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | GSM8K-min: 0.2775; GSM8K-en: 0.7908 | No disponible | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope". No esta pensado para produccion.
- Regresion en ingles: el ajuste degrada la exactitud en GSM8K-en en 2.35 puntos, lo que evidencia olvido catastrofico parcial.
- Exactitud baja en `min`: 0.3404 sobre 1319 ejemplos, lejos de ser fiable para uso educativo real sin supervision.
- Cobertura de datos limitada: el dataset de entrenamiento tiene 329 filas con cobertura 0.329, lo que restringe la generalizacion.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no documentado, pero inherente a modelos de 2B en tareas aritmeticas con exactitud del 34 %.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener condiciones propias no reflejadas en esta ficha.
- Idiomas: solo `min` esta declarado en la model card; los tags de Hugging Face indican "no disponibles".
- Recuento de parametros sin verificar: no se debe inferir tamano de pesos ni VRAM a partir del tamano del repo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
