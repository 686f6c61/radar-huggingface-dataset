# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r5

## Resumen

`gsm8k-min-s01c_language_medium-llama32-3b-sft-r5` es un checkpoint de ajuste fino mediante LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como artefacto de un estudio de preference tuning nativo (configuracion `s01c_language_medium`). El modelo esta especializado en el idioma min (minangkabau, una lengua regional de Indonesia) y se ha entrenado con el metodo RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre el dataset `sanggusti/gsm8k-min-rft`, una adaptacion al min del conocido benchmark GSM8K de problemas matematicos de primaria.

El objetivo es evaluar como se comportan las tecnicas de ajuste por preferencias en escenarios de bajos recursos linguisticos, tomando como base un modelo compacto de 3.000 millones de parametros con contexto nativo de 128.000 tokens. La relevancia actual radica en que documenta de forma reproducible (hiperparametros, revisiones de dataset, intervalos de confianza Wilson) el rendimiento de un pipeline SFT+LoRA sobre una lengua con muy pocos datos, un caso cada vez mas demandado por comunidades que quieren adaptar LLMs open source a idiomas minoritarios.

El checkpoint se distribuye en formato safetensors con licencia MIT, ocupa 6,5 GB en el repositorio y registra 171 descargas en Hugging Face. Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | 3B (heredados del modelo base; el adaptador LoRA anade un numero no disponible de parametros entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors de Llama 3.2 3B es compatible con cuantizaciones estandar (GGUF Q4/Q5/Q8, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | min (minangkabau); el modelo base soporta ingles, espanol, portugues, hindi, tailandes, aleman y frances oficialmente |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.000 millones de parametros con atencion por grupos (GQA) y contexto de 128.000 tokens. Sobre esa base se aplica un ajuste LoRA con rango 16, alpha 32 y dropout 0,05, con modulos objetivo `o_proj`, `up_proj`, `down_proj`, `k_proj`, `v_proj`, `q_proj` y `gate_proj` (todas las capas lineales). El entrenamiento usa 3 epocas, learning rate 0,0002 con scheduler coseno, warmup ratio 0,03, batch size 4, weight decay 0 y `train_on_inputs=True`.

El dataset de entrenamiento es `sanggusti/gsm8k-min-rft` (revision `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), con 427 filas y cobertura 0,427. El metodo se etiqueta como RFT-SFT (Rejection Fine-Tuning + SFT), una variante de preference tuning que filtra respuestas generadas por el modelo y reentrena sobre las aceptadas. El estudio emplea semilla 55 y la configuracion de serie `s01c_language_medium`. No se documenta en la model card el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de DPO o RLHF.

## Capacidades

- Generacion de texto y razonamiento matematico de primaria en idioma min, orientado a problemas tipo GSM8K.
- Resolucion de problemas aritmeticos de varios pasos (la evaluacion usa `numeric_match_locale` con temperatura 0,0 y hasta 2048 tokens de generacion).
- Conversacion multi-turno heredada del modelo base Llama 3.2 Instruct.
- Capacidad multilingue limitada al modelo base (ingles, espanol, portugues, hindi, tailandes, aleman, frances) mas el ajuste especifico en min.
- No se documenta soporte explicito de tool calling, function calling, agentes o modo thinking en la model card.
- No se documenta vision ni audio.

## Casos de uso

- Investigacion en preference tuning para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 55, configuracion `s01c_language_medium`) frente a otras variantes del mismo estudio para medir el efecto de RFT-SFT sobre GSM8K en min.
- Evaluacion de adaptacion LoRA sobre Llama 3.2 3B: permite analizar cuantas filas (427 en este caso) y cuantas epocas (3) son necesarias para obtener senal en un idioma con datos escasos.
- Tutoria matematica en minangkabau: el modelo puede resolver problemas aritmeticos de primaria y explicar el razonamiento paso a paso, util para comunidades educativas que quieren material en su lengua.
- Generacion de datasets sinteticos en min: al estar ajustado con RFT, puede usarse para producir soluciones candidatas que luego se filtran numericamente y se reincorporan al corpus de entrenamiento.
- Prototipos de asistentes conversacionales en min: con 128.000 tokens de contexto, puede mantener conversaciones largas con contexto documental, siempre que se valide la calidad del idioma.
- Analisis de robustez de metricas: la evaluacion con `numeric_match_locale` y temperatura 0,0 permite reproducir exactamente el protocolo y estudiar sensibilidad al scorer.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Dataset de evaluacion |
|---|---|---|---|---|---|---|
| min | native, contrast base | 0,3882 [0,362; 0,415] (Wilson 95 %) | 1319 | no disponible | no disponible | `sanggusti/gsm8k-min@d468efb6` |

La model card indica que no hay referencia del modelo base disponible porque las evaluaciones de desarrollo quedan fuera de la matriz del estudio. No se han publicado resultados de MMLU, HumanEval, GSM8K en ingles ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 6-7 GB para los pesos de 3B mas overhead de activaciones y cache KV.
- VRAM estimada con cuantizacion 4 bits (GGUF Q4): alrededor de 2-3 GB, apta para GPUs consumer.
- GPU recomendadas: NVIDIA A100 40 GB, H100 80 GB o L40S para produccion; RTX 4090, RTX 3090, RTX 4080 o incluso RTX 3060 12 GB para inferencia cuantizada.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion 4-5 bits; en 16 GB o mas en fp16.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (endpoints compatibles), vLLM, llama.cpp y Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r5` | 3B | 128.000 | LoRA RFT-SFT en min sobre Llama 3.2 3B Instruct | MIT | Hugging Face (171 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | 128.000 | Modelo base instruct generalista | Llama 3.2 Community License | Hugging Face |
| `meta-llama/Llama-3.2-1B-Instruct` | 1B | 128.000 | Modelo base instruct mas ligero | Llama 3.2 Community License | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otros modelos ajustados en minangkabau en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo etiqueta como "Research artifact; see the study reports for scope", por lo que no se recomienda su uso en produccion sin validacion previa.
- Precision de 0,3882 en GSM8K-min con intervalo de confianza Wilson del 95 % [0,362; 0,415]: el rendimiento es moderado y con incertidumbre apreciable.
- No hay referencia del modelo base en la evaluacion, asi que no se puede cuantificar la mejora atribuible al ajuste.
- Dataset de entrenamiento muy pequeno (427 filas) y cobertura parcial (0,427), con riesgo de sobreajuste y de generalizacion limitada fuera del dominio GSM8K.
- Riesgo de alucinacion en razonamiento matematico: el scorer `numeric_match_locale` solo valida la respuesta numerica, no la correccion del razonamiento intermedio.
- Sesgos conocidos: no documentados en la model card; hereda los sesgos del modelo base Llama 3.2 3B Instruct.
- Restricciones de licencia: el adaptador es MIT, pero el modelo base Llama 3.2 esta sujeto a la Llama 3.2 Community License, con obligaciones de atribucion y umbrales de usuarios mensuales que deben revisarse antes de uso comercial.
- Idiomas: el ajuste es solo para min; el soporte de otros idiomas depende del modelo base y no ha sido validado tras el ajuste.
- No se documenta soporte de tool calling ni agentes, por lo que no debe asumirse en integraciones que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r5
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft (revision `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`)
- Dataset de evaluacion: `sanggusti/gsm8k-min` (revision `d468efb6`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del estudio: no disponible en la informacion proporcionada (la model card referencia `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/` y `docs/experiments.md` seccion 3, sin URL publica).
