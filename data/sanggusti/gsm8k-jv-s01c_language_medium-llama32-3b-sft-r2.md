# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r2

## Resumen

`gsm8k-jv-s01c_language_medium-llama32-3b-sft-r2` es un checkpoint de ajuste fino mediante LoRA y RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) creado por el usuario sanggusti sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Forma parte de un estudio de "native-preference-tuning" con configuracion de serie `s01c_language_medium` y semilla 22, orientado a mejorar el razonamiento matematico en javanes (`jv`), un idioma de bajos recursos dentro de la familia de lenguas indonesias.

El modelo se entreno sobre el dataset `sanggusti/gsm8k-jv-rft` (395 filas, revision `a3b0e16186670095c6ac4dccea555bd194ee2491`), una version en javanes del conjunto GSM8K. Hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.000 millones de parametros y una ventana de contexto de 128.000 tokens (segun las especificaciones publicas del modelo base). Su relevancia radica en ser un artefacto de investigacion reproducible que documenta hiperparametros, datos y evaluacion con intervalos de confianza Wilson al 95 %.

El checkpoint se distribuye en formato safetensors, ocupa 6,5 GB en el repositorio y registra 73 descargas y 0 likes en el momento de la consulta. La licencia declarada en la model card es MIT, aunque el campo de licencia de la ficha de Hugging Face no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | 3.000 millones (modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Javanes (`jv`) segun la model card; modelo base multilingue |
| Licencia | MIT (segun la model card); campo de licencia de HF no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3.000 millones de parametros con atencion por grupos (GQA) y ventana de contexto de 128.000 tokens. Sobre ese base se aplico un ajuste fino con LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`).

El entrenamiento uso 395 filas del dataset `sanggusti/gsm8k-jv-rft`, con `batch_size=4`, `learning_rate=2e-4`, 3 epocas, scheduler coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0` y `weight_decay=0.0`. Se activo `train_on_inputs=True`. El metodo RFT-SFT combina generacion de rechazo (seleccion de respuestas correctas del propio modelo) con ajuste supervisado posterior. La evaluacion se realizo con el scorer `numeric_match_locale`, temperatura de decodificacion 0.0 y `max_tokens=2048`.

## Capacidades

- Generacion de texto y razonamiento matematico en javanes, orientado a problemas de aritmetica del tipo GSM8K.
- Razonamiento paso a paso (cadena de pensamiento) heredado del modelo base Instruct.
- Generacion de codigo y comprension de instrucciones generales, heredadas de Llama 3.2 3B Instruct.
- Soporte multilingue del modelo base (ingles, espanol, aleman, frances, hindi, portugues, italiano, tailandes, etc.), aunque el ajuste fino se centro en javanes.
- Soporte de tool calling y function calling heredado del modelo base Instruct.
- Capacidad de agentes y razonamiento multi-paso limitada por el tamano de 3B.

## Casos de uso

- Evaluacion de investigacion en razonamiento matematico multilingue: el modelo sirve como checkpoint de referencia para medir el efecto de RFT-SFT en javanes frente al base, con intervalos Wilson al 95 % documentados.
- Resolucion de problemas aritmeticos escolares en javanes: adecuado para generar soluciones paso a paso de problemas de primaria y secundaria en ese idioma.
- Generacion de datasets sinteticos en javanes: puede producir trazas de razonamiento matematico para aumentar corpus de bajos recursos.
- Prototipado de tutoria educativa en javanes: con 128.000 tokens de contexto, permite mantener conversaciones multi-turno con enunciados largos.
- Fine-tuning posterior: al ser un checkpoint LoRA-sft sobre Llama 3.2 3B, puede servir como punto de partida para nuevos ajustes en otras lenguas indonesias.
- Despliegue en entornos con recursos limitados: 3B parametros permiten inferencia en GPUs de consumo (por ejemplo, RTX 4090 o RTX 3090) con cuantizacion.
- Integracion en pipelines de evaluacion automatica: util como baseline en estudios comparativos de tecnicas de preference tuning.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| jv | native, contrast base | 0.3245 [0.300, 0.350] | 1319 | No disponible | No disponible |

El scorer es `numeric_match_locale`, con temperatura 0.0 y `max_tokens=2048`. Los intervalos son Wilson al 95 %. El valor de referencia del modelo base no aparece en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6-7 GB para los 3.000 millones de parametros mas overhead.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,5-4 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): aproximadamente 2-2,5 GB.
- GPU recomendadas: A100, H100 para produccion; RTX 4090, RTX 3090, RTX A6000 para uso profesional; RTX 3060 12 GB o superiores para uso en consumo con cuantizacion.
- Cabe en GPU de consumo con cuantizacion (RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: transformers (libreria declarada), vLLM, llama.cpp, Ollama, TGI (segun formato de pesos; el repo solo contiene safetensors, por lo que para GGUF habria que convertir).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-llama32-3b-sft-r2 | 3B | 128.000 | SFT LoRA en javanes (GSM8K) | MIT (model card) | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128.000 | Instruct general multilingue | Llama 3.2 Community License | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | 32.768 | Instruct multilingue | Apache 2.0 | Hugging Face |
| Gemma 2 2B Instruct | 2B | 8.192 | Instruct general | Gemma Terms of Use | Hugging Face |

El checkpoint se distingue del base por el ajuste especifico en javanes; frente a Qwen2.5-3B y Gemma 2 2B, ofrece mayor contexto (128.000 frente a 32.768 y 8.192) pero un enfoque mucho mas restringido a una tarea y un idioma.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente "Research artifact; see the study reports for scope", por lo que no esta pensado para produccion sin validacion adicional.
- Entrenado sobre solo 395 filas de GSM8K en javanes, lo que limita la generalizacion fuera de ese dominio.
- Accuracy reportada de 0.3245 en la evaluacion en javanes, con intervalo Wilson [0.300, 0.350]; el delta frente al base no se ha publicado.
- El campo de licencia de Hugging Face no esta disponible; la model card declara MIT, pero conviene verificar la compatibilidad con la licencia del modelo base Llama 3.2 (Llama 3.2 Community License), que impone restricciones de uso comercial y de redistribucion.
- Riesgo de alucinacion propio de modelos de 3B en tareas de razonamiento matematico, especialmente con enunciados fuera de distribucion.
- Soporte limitado de otros idiomas fuera de javanes e ingles tras el ajuste.
- No se han documentado sesgos especificos en la informacion proporcionada.
- El recuento de parametros no esta verificado por Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
