# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r2

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r2` es un checkpoint de ajuste fino por preferencias derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como parte de un estudio de investigación sobre ajuste fino con preferencias nativas (serie `s01c_language_medium`, semilla 22). El modelo está especializado en el idioma min (minangkabau), una lengua de Indonesia con pocos recursos, y se ha entrenado sobre el conjunto de datos `sanggusti/gsm8k-min-rft-pairs` (329 filas) para resolver problemas aritméticos de estilo GSM8K en ese idioma.

El método empleado es DiscOpop, una variante de DPO que combina la pérdida de preferencias con una pérdida de ajuste supervisado (SFT) sobre la respuesta elegida. El entrenamiento se realizó con adaptadores LoRA (r=16, alpha=32, todos los módulos lineales) sobre el modelo base de 2B parámetros de la familia Qwen3.5, con una longitud máxima de 3072 tokens y 3 épocas.

Su relevancia es principalmente metodológica: sirve como artefacto de investigación para estudiar si el ajuste fino por preferencias con pérdida SFT adicional mejora el rendimiento en lenguas de bajos recursos sin degradar el rendimiento en inglés. Los resultados publicados muestran que, en esta configuración concreta, el checkpoint no supera al modelo base ni en min ni en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento no está verificado; el modelo base es Qwen/Qwen3.5-2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el entrenamiento usó `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Min (minangkabau); el modelo base Qwen3.5-2B soporta multilingüe, pero no se detalla en la ficha |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 de arquitectura transformer con módulos de proyección lineal estándar (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) y módulos adicionales propios de la arquitectura (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). El ajuste se aplicó mediante LoRA con rango 16, alpha 32, dropout 0.05 y todos los módulos lineales como objetivos entrenables.

El entrenamiento usó el método DiscOpop, que combina una pérdida DPO (beta=0.1, tau=0.05) con una pérdida SFT sobre la respuesta elegida, ambas con peso 1.0. Los hiperparámetros principales fueron: batch size efectivo de 16 (batch 4, acumulación 4, batch por dispositivo 1), learning rate 5e-06 con scheduler coseno, warmup ratio 0.03, 3 épocas, `max_grad_norm` 1.0, `weight_decay` 0.0, `max_length` 3072, truncación `keep_end` y `train_on_inputs` activado. El conjunto de datos fue `sanggusti/gsm8k-min-rft-pairs` en la revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`, con 329 filas y una cobertura de 0.329.

## Capacidades

- Generación de texto en min (minangkabau) y, por herencia del modelo base, en otros idiomas.
- Resolución de problemas aritméticos de estilo GSM8K en min, objetivo principal del ajuste.
- Razonamiento numérico de varios pasos (el conjunto de entrenamiento proviene de pares de preferencias sobre GSM8K).
- Conversación multi-turno (etiqueta `conversational` en la ficha de Hugging Face).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre ajuste fino por preferencias en lenguas de bajos recursos: el checkpoint permite reproducir el estudio `s01c_language_medium` y comparar DiscOpop frente a DPO puro o SFT en min.
- Evaluación de regresión multilingüe: sirve para medir cuánto degrada el ajuste en min el rendimiento en inglés (el estudio reporta -0.83 puntos en GSM8K en inglés).
- Generación de respuestas aritméticas en min para conjuntos de evaluación: puede usarse como baseline ajustado en benchmarks GSM8K traducidos a min.
- Estudio de adaptadores LoRA: al ser un adaptador LoRA sobre Qwen3.5-2B, permite analizar el efecto de distintos rangos y módulos objetivo en tareas de razonamiento numérico.
- Prototipado de asistentes conversacionales en min: el modelo puede mantener conversaciones básicas en min, aunque con precisión limitada (27,67 % en GSM8K-min).
- Docencia y experimentación con DPO: el checkpoint y sus hiperparámetros documentados sirven como ejemplo reproducible de entrenamiento con pérdida combinada DPO+SFT.

## Benchmarks y rendimiento

Los resultados publicados en la model card usan el scorer `numeric_match_locale`, decodificación con temperatura 0.0 y máximo de 2048 tokens. Los intervalos son Wilson al 95 %.

| Eval | Condición | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0.7824 [0.759, 0.804] | 1319 | 0.7908 | -0.83 |
| min | Checkpoint nativo DiscOpop | 0.2767 [0.253, 0.301] | 1319 | 0.2775 | -0.08 |

El checkpoint no mejora al modelo base en ninguna de las dos evaluaciones: la diferencia en min es de -0,08 puntos y en inglés de -0,83 puntos, ambas dentro o cerca del margen de los intervalos de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, lo que da una cota superior aproximada del peso en disco, pero no se especifica la cuantización ni el tamaño exacto de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el modelo base es de 2B parámetros, por lo que en principio cabría en GPU de consumo con cuantización adecuada, pero no hay datos confirmados en la ficha.
- Opciones de despliegue: `transformers` (librería declarada); compatible con endpoints de inferencia. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K-min | GSM8K-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (DiscOpop, s01c) | Base 2B (no verificado) | No disponible | 0.2767 | 0.7824 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre) | No disponible | 0.2775 | 0.7908 | No disponible | Hugging Face |

No se dispone de información sobre otros checkpoints de la misma serie (`s01c_language_medium`) ni de modelos comparables ajustados a min en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance.
- El checkpoint no supera al modelo base en las evaluaciones publicadas (delta negativo en min e inglés).
- La precisión en GSM8K-min es baja (27,67 %), insuficiente para uso en producción en tareas aritméticas.
- El conjunto de entrenamiento es muy pequeño (329 filas, cobertura 0.329), lo que limita la generalización.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, pero al ser un ajuste sobre un modelo base de 2B cabe esperar alucinaciones en razonamiento numérico.
- La licencia MIT permite uso comercial, pero el modelo base Qwen3.5-2B puede tener condiciones propias no detalladas en la ficha.
- No se especifican idiomas soportados más allá de min; el comportamiento multilingüe no está verificado.
- No se documentan requisitos de hardware ni cuantizaciones probadas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
