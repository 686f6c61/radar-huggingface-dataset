# tahadhiab/ara-reason-qwen3-1.7b-grpo

## Resumen

`ara-reason-qwen3-1.7b-grpo` es un ajuste fino del modelo `unsloth/Qwen3-1.7B` orientado al razonamiento matemático en árabe. Lo desarrolla Taha Mohammed Mohammed Saleh Dhiab (usuario `tahadhiab`) y se publica como adaptador PEFT con pesos fusionados y cuantizaciones GGUF. El entrenamiento emplea Group Relative Policy Optimization (GRPO) sobre el conjunto `IFM/Arabic-gsm8k_verified` (7.473 ejemplos de entrenamiento y 1.306 de test, con verificación de ausencia de fuga train/test mediante SHA-256).

El objetivo del modelo es resolver problemas aritméticos de tipo GSM8K formulados en árabe manteniendo el razonamiento intermedio (etiquetas think) en árabe estándar moderno y emitiendo la respuesta final dentro de etiquetas answer. La versión publicada como principal (`v1.1.0`, SFT + Arabic-GRPO) prioriza la pureza lingüística y el cumplimiento de formato sobre la precisión bruta: alcanza un 98,85 % de cumplimiento de formato y un 98,61 % de pureza de árabe en el bloque de razonamiento, con una precisión del 38,97 % en el test.

Su relevancia actual radica en que demuestra que un modelo de 1,7B parámetros puede ejecutarse totalmente offline en CPU y dispositivos Android (la cuantización Q4_K_M ocupa unos 1,11 GB de RAM) ofreciendo razonamiento matemático en árabe con formato estructurado, algo poco habitual en el ecosistema open source para esa lengua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) con adaptador LoRA entrenado mediante GRPO |
| Parametros totales | 1,7B (modelo base); el recuento exacto de parámetros del adaptador no está verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (recomendada para CPU/edge/Android) y Q8_0; además safetensors del adaptador y pesos fusionados |
| Idiomas soportados | Árabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA y pesos fusionados), GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-1.7B`, un transformer decoder-only de 1,7B parámetros de la familia Qwen3. Sobre esa base se aplica un adaptador LoRA (librería `peft`) entrenado con Group Relative Policy Optimization (GRPO), una variante de optimización por política con recompensas relativas por grupo que no requiere un modelo crítico separado. El conjunto de datos es `IFM/Arabic-gsm8k_verified`, con 7.473 ejemplos de entrenamiento y 1.306 de test; el autor declara verificación de ausencia de solapamiento train/test mediante hashes SHA-256.

Se documentan tres variantes en la ablación: baseline `v0.2.0`, GRPO puro `v1.0.0` y SFT + Arabic-GRPO `v1.1.0`. La variante `v1.0.0` maximiza la precisión (53,06 %) pero produce razonamiento en inglés y un cumplimiento de formato del 70,29 %; la `v1.1.0` añade una fase SFT que fuerza el razonamiento en árabe estándar y el formato `<answer>...</answer>`, sacrificando precisión (38,97 %) a cambio de 98,85 % de cumplimiento de formato y 98,61 % de pureza de árabe. La longitud media del bloque think se reduce de 231,5 a 199,4 caracteres.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso en árabe estándar moderno.
- Resolución de problemas aritméticos de enunciado (estilo GSM8K) con respuesta numérica final.
- Emisión estructurada de razonamiento y respuesta mediante etiquetas think y answer.
- Modo de razonamiento explícito (thinking) con control de idioma del bloque intermedio.
- Conversación multi-turno básica en formato chat (`<|im_start|>` / `<|im_end|>`).
- Ejecución offline en CPU y Android mediante GGUF y llama.cpp/Ollama.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Tutoría matemática offline en árabe: el modelo explica paso a paso en árabe estándar dentro de las etiquetas think y da la respuesta numérica en answer, lo que permite integrarlo en aplicaciones educativas sin conexión en regiones con conectividad limitada.
- Aplicaciones Android on-device: la cuantización Q4_K_M (1,11 GB) se integra en apps nativas con llama.cpp (el autor lo demuestra en su app SilentExec) para asistencia aritmética totalmente local.
- Evaluación de razonamiento en árabe: sirve como referencia reproducible para medir precisión, pureza lingüística y cumplimiento de formato en benchmarks tipo Arabic GSM8K.
- Procesamiento por lotes en servidores sin GPU: con GGUF Q4_K_M o Q8_0 se puede desplegar en CPU para corregir ejercicios escolares en árabe a bajo coste.
- Investigación en RL para modelos pequeños: el repositorio incluye curvas de recompensa, ablación de tres vías y ficheros de procedencia de evaluación, útil para estudiar GRPO en modelos de 1,7B.
- Filtrado y normalización de enunciados matemáticos en árabe: el formato estructurado de salida facilita extraer la respuesta numérica de forma programática en pipelines de datos.
- Demostración interactiva: el Space asociado permite probar el modelo sin infraestructura propia para validar su comportamiento antes de integrarlo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre `IFM/Arabic-gsm8k_verified` (split test, N = 1.306):

| Metrica | Baseline v0.2.0 | GRPO v1.0.0 | SFT+GRPO v1.1.0 | Delta v1.1 vs baseline |
|---|---|---|---|---|
| Precision (IC 95 %) | 37,83 % [35,07; 40,51] | 53,06 % [50,54; 55,59] | 38,97 % [36,22; 41,65] | +1,15 pp |
| Cumplimiento de formato | 19,91 % | 70,29 % | 98,85 % | +78,94 pp |
| Pureza de arabe en think | 0,19 % | 0,94 % | 98,61 % | +98,42 pp |
| Fuga de ingles en think | 19,91 % | 70,29 % | 0,92 % | -18,99 pp |
| Fuga de CJK en think | 0,00 % | 0,00 % | 0,08 % | +0,08 pp |
| Longitud media de think (caracteres) | 231,5 | 637,0 | 199,4 | -32,1 |
| Consistencia linguistica arabe media | 0,0007 | no disponible | 0,3941 | +0,3934 |

El `model-index` de la model card declara únicamente la precisión de 38,97 % para la versión publicada. No hay datos de MMLU, HumanEval ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: la cuantización Q4_K_M ocupa unos 1,11 GB y el autor indica que se ejecuta en CPU de consumo y Android con ese consumo de memoria; Q8_0 requiere aproximadamente el doble (estimación no confirmada en la documentación).
- GPU recomendadas: no disponible; el modelo está pensado para CPU y edge, aunque puede ejecutarse en cualquier GPU con llama.cpp o vLLM (no verificado).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM usando GGUF, aunque no hay cifras oficiales.
- Opciones de despliegue: Ollama (Modelfile incluido), llama.cpp (`llama-cli -hf tahadhiab/ara-reason-qwen3-1.7b-grpo:Q4_K_M`), interfaz Gradio local (`space/app.py`) y pesos PEFT/safetensors para carga con la librería `peft`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision Arabic GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ara-reason-qwen3-1.7b-grpo (v1.1.0) | 1,7B | no disponible | 38,97 % (formato 98,85 %) | Apache 2.0 | HF + GGUF + Space |
| ara-reason-qwen3-1.7b-grpo (v1.0.0) | 1,7B | no disponible | 53,06 % (formato 70,29 %) | Apache 2.0 | HF |
| Qwen3-1.7B base | 1,7B | no disponible | 37,83 % (baseline del autor) | Apache 2.0 | HF |
| Otros modelos arabes de ~1-3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye comparaciones con modelos externos de la misma categoría, por lo que no se dispone de cifras de terceros.

## Limitaciones y advertencias

- El modelo está especializado en aritmética de enunciado en árabe; su rendimiento fuera de ese dominio no está evaluado y probablemente sea limitado.
- Existe un compromiso explícito entre precisión y pureza lingüística: la versión publicada (v1.1.0) obtiene 38,97 % de precisión, inferior al 53,06 % de la variante GRPO pura (v1.0.0).
- Riesgo de alucinación en razonamientos matemáticos: el propio autor documenta casos de fallo cualitativos.
- El idioma declarado es únicamente árabe; aunque la fuga de inglés se reduce al 0,92 %, no hay garantía de comportamiento correcto en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3 tiene su propia licencia que debe respetarse.
- La información de la model card es declarada por el autor sin verificación externa (el `model-index` marca `verified: false`).
- El tamaño del repositorio (12,8 GB) incluye artefactos de entrenamiento y evaluación, no solo pesos; no debe confundirse con el tamaño del modelo.
- No hay datos publicados de longitud de contexto efectiva ni de comportamiento en conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo
- Demo interactiva (Space): https://huggingface.co/spaces/tahadhiab/ara-reason-qwen3-1.7b-demo
- Repositorio GitHub: https://github.com/tahadeab-ai/ara-reason-grpo
- Registro OTA: https://github.com/tahadeab-ai/edge-modelops-registry
- App Android SilentExec: https://github.com/tahadeab-ai/silent-exec
- Perfil del autor en GitHub: https://github.com/tahadeab-ai
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/taha-dhiab
- Perfil del autor en Kaggle: https://www.kaggle.com/tahadhiab
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/IFM/Arabic-gsm8k_verified
