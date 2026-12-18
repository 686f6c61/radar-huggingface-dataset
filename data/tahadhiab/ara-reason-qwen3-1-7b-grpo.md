# tahadhiab/ara-reason-qwen3-1.7b-grpo

## Resumen

ara-reason-qwen3-1.7b-grpo es un ajuste fino del modelo Qwen3-1.7B de Unsloth/Alibaba, desarrollado por Taha Mohammed Mohammed Saleh Dhiab (tahadhiab), orientado al razonamiento matemático en árabe. El modelo aplica Group Relative Policy Optimization (GRPO) sobre el dataset IFM/Arabic-gsm8k_verified (7.473 ejemplos de entrenamiento y 1.306 de test, con verificación de ausencia de fuga train/test mediante SHA-256) para enseñar al modelo a razonar paso a paso en árabe estándar moderno dentro de etiquetas think y a emitir la respuesta final en etiquetas answer.

Con 1.700 millones de parámetros, el modelo está pensado para ejecución en dispositivos de borde y Android: su cuantización Q4_K_M ocupa aproximadamente 1,11 GB de RAM y funciona totalmente offline. La versión v1.1.0 (SFT + Arabic-GRPO) prioriza la pureza lingüística en árabe (98,61 % de pureza en árabe dentro del bloque de razonamiento, 98,85 % de cumplimiento de formato) frente a la v1.0.0 (GRPO puro), que alcanza mayor precisión bruta (53,06 %) pero con mayor fuga de inglés en el razonamiento.

El modelo es relevante porque demuestra que es posible obtener razonamiento matemático consistente en árabe con un modelo de 1,7B parámetros y licencia Apache 2.0, lo que facilita su despliegue en entornos con recursos limitados y en aplicaciones educativas o de asistencia en árabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino con LoRA/PEFT sobre unsloth/Qwen3-1.7B |
| Parametros totales | 1,7B (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M, GGUF Q8_0, LoRA adapter (PEFT), pesos fusionados en safetensors |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, adaptador PEFT (LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parámetros. Sobre esta base se aplica un ajuste fino con LoRA (librería PEFT) y entrenamiento por refuerzo con GRPO (Group Relative Policy Optimization) sobre el dataset IFM/Arabic-gsm8k_verified, que contiene 7.473 ejemplos de entrenamiento y 1.306 de test. La model card indica que se verificó la ausencia de fuga entre train y test mediante SHA-256.

Se documentan tres variantes: v0.2.0 (baseline Qwen3-1.7B), v1.0.0 (GRPO puro) y v1.1.0 (SFT + Arabic-GRPO). La v1.1.0 incorpora una fase de SFT previa al GRPO que mejora drásticamente el cumplimiento de formato (de 19,91 % en el baseline a 98,85 %) y la pureza en árabe dentro del razonamiento (de 0,19 % a 98,61 %), reduciendo la fuga de inglés del 19,91 % al 0,92 %. El modelo emplea etiquetas think para el razonamiento interno y etiquetas answer para la respuesta final numérica.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso en árabe estándar moderno.
- Resolución de problemas aritméticos de varios pasos (estilo GSM8K) con cadena de pensamiento explícita.
- Cumplimiento estricto de formato de salida: etiquetas think para el razonamiento y etiquetas answer para la respuesta final.
- Razonamiento en árabe con baja fuga de inglés (0,92 % en v1.1.0) y sin caracteres CJK (0,08 %).
- Ejecución offline en CPU y dispositivos Android mediante GGUF Q4_K_M.
- Integración con Ollama, llama.cpp y una demo Gradio local.
- Capacidad conversacional (tag conversational) y compatibilidad con endpoints de Hugging Face.
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes multi-paso.

## Casos de uso

- Tutoría matemática en árabe para estudiantes: el modelo genera razonamiento paso a paso en árabe estándar dentro de etiquetas think, lo que permite mostrar el proceso de resolución y no solo la respuesta final, útil en aplicaciones educativas.
- Aplicaciones Android offline: con la cuantización Q4_K_M (~1,11 GB de RAM), el modelo se integra en apps nativas como SilentExec mediante llama.cpp para inferencia 100 % offline en dispositivos de gama media.
- Asistencia en dispositivos de borde sin conexión: el modelo cabe en CPU de consumo y permite resolver problemas aritméticos en entornos sin acceso a red, como aulas rurales o zonas con conectividad limitada.
- Evaluación de modelos de razonamiento en árabe: el dataset Arabic GSM8K Verified y los ficheros de procedencia de evaluación (eval_results/*.jsonl) permiten reproducir y comparar resultados de forma rigurosa.
- Integración en pipelines de procesamiento de texto en árabe: mediante Ollama o llama.cpp se puede desplegar como servicio local para normalizar o resolver consultas numéricas en árabe.
- Investigación sobre GRPO y SFT en modelos pequeños: las tres variantes documentadas (baseline, GRPO puro y SFT+GRPO) sirven como caso de estudio reproducible de cómo el SFT previo mejora el cumplimiento de formato y la pureza lingüística.
- Demo interactiva en Hugging Face Spaces: el Space tahadhiab/ara-reason-qwen3-1.7b-demo permite probar el modelo sin infraestructura propia.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre Arabic GSM8K Verified (main_test, N = 1.306):

| Metrica | Baseline (v0.2.0) | GRPO-Only (v1.0.0) | SFT+Arabic-GRPO (v1.1.0) | Delta (v1.1 vs v0.2) |
|---|---|---|---|---|
| Accuracy (IC 95 %) | 37,83 % [35,07 %, 40,51 %] | 53,06 % [50,54 %, 55,59 %] | 38,97 % [36,22 %, 41,65 %] | +1,15 pp |
| Cumplimiento de formato | 19,91 % | 70,29 % | 98,85 % | +78,94 pp |
| Pureza en arabe (think) | 0,19 % | 0,94 % | 98,61 % | +98,42 pp |
| Fuga de ingles (think) | 19,91 % | 70,29 % | 0,92 % | -18,99 pp |
| Fuga CJK (think) | 0,00 % | 0,00 % | 0,08 % | +0,08 pp |
| Longitud media de think (caracteres) | 231,5 | 637,0 | 199,4 | -32,1 |

Nota: el valor de accuracy de 38,97 % es el declarado en el model-index con verified: false. El autor recomienda v1.0.0 para máxima precisión bruta (53,06 %) y v1.1.0 para razonamiento puro en árabe con formato estricto.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~1,11 GB de RAM con GGUF Q4_K_M (según la model card); el Q8_0 ocupa más, aunque no se especifica la cifra exacta.
- GPU recomendadas: no se especifican GPU concretas; por tamaño (1,7B) cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores, aunque no hay datos verificados en la información proporcionada.
- Cabe en GPU de consumo: sí, por el tamaño del modelo; también en CPU y dispositivos Android.
- Opciones de despliegue: Ollama (Modelfile incluido), llama.cpp (llama-cli con GGUF), Gradio local (space/app.py), y compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en arabe GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ara-reason-qwen3-1.7b-grpo (v1.1.0) | 1,7B | No disponible | 38,97 % accuracy; 98,85 % formato | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen3-1.7B (baseline) | 1,7B | No disponible | 37,83 % accuracy; 19,91 % formato | Apache 2.0 | Hugging Face |
| ara-reason-qwen3-1.7b-grpo (v1.0.0) | 1,7B | No disponible | 53,06 % accuracy; 70,29 % formato | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en razonamiento matemático en árabe; su rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación en problemas matemáticos complejos: la precisión en GSM8K en árabe es del 38,97 % (v1.1.0) o 53,06 % (v1.0.0), lejos de ser fiable para uso crítico sin verificación.
- La versión v1.1.0 sacrifica precisión bruta (38,97 % frente a 53,06 % de v1.0.0) a cambio de pureza en árabe y cumplimiento de formato; elegir la versión adecuada según el caso de uso.
- El modelo solo declara soporte para árabe; no se garantiza un comportamiento correcto en otros idiomas.
- La longitud de contexto no está documentada en la información proporcionada.
- El resultado de accuracy declarado tiene verified: false, por lo que conviene reproducirlo con los ficheros de evaluación incluidos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo
- Demo interactiva (Space): https://huggingface.co/spaces/tahadhiab/ara-reason-qwen3-1.7b-demo
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/IFM/Arabic-gsm8k_verified
- Repositorio SilentExec (integración Android): https://github.com/tahadeab-ai/silent-exec
- Curvas de recompensa GRPO: https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo/resolve/main/docs/assets/reward_curves_v1_1.png
- Ablación de tres vías: https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo/resolve/main/docs/assets/ablation_3way.png
