# sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r1

## Resumen

El modelo `gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r1` es un checkpoint de ajuste fino mediante LoRA publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de ajuste fino con preferencias nativas (native-preference-tuning) cuyo objetivo es mejorar el razonamiento aritmetico en javanes (`jv`), un idioma de bajos recursos, utilizando el conjunto de datos `sanggusti/gsm8k-jv-rft` derivado de GSM8K.

El modelo resuelve un problema concreto: el deterioro del rendimiento en tareas de matematicas escolares (GSM8K) cuando se evalua en javanes frente al ingles. El ajuste con RFT-SFT (Rejection Fine-Tuning combinado con Supervised Fine-Tuning) sobre adaptadores LoRA consigue una mejora de +6,29 puntos de precision en javanes respecto al base, a costa de una perdida de -2,43 puntos en ingles.

Es relevante ahora porque demuestra un patron replicable para adaptar modelos pequenos (2B) a idiomas de bajos recursos con datos limitados (395 filas de entrenamiento), manteniendo la licencia MIT y un formato compatible con el ecosistema transformers. Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`) con adaptadores LoRA |
| Parametros totales | No disponible (modelo base Qwen/Qwen3.5-2B; recuento sin verificar) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanes (`jv`) como idioma objetivo; ingles como referencia de regresion |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, y las proyecciones propias de la arquitectura `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`). El entrenamiento usa 395 filas del dataset `sanggusti/gsm8k-jv-rft` (revision `a3b0e16186670095c6ac4dccea555bd194ee2491`), con cobertura de 0,395, durante 3 epocas.

Los hiperparametros incluyen batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0 y `train_on_inputs` activado. El metodo se denomina RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) y el checkpoint corresponde a la semilla 11 de la configuracion de serie `s01b_language_medium`. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion completa del dataset, mas alla del recuento de filas.

## Capacidades

- Generacion de texto conversacional en javanes e ingles.
- Razonamiento aritmetico y resolucion de problemas matematicos escolares (GSM8K) en javanes, con mejora medida de +6,29 puntos sobre el base.
- Capacidad de regresion controlada en ingles (mantiene 0,7665 de precision en GSM8K en ingles).
- Ajuste fino con preferencias (preference-tuning) y rechazo de muestras (rejection fine-tuning) como parte del pipeline de entrenamiento.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Evaluacion de investigacion en PLN de bajos recursos: el modelo sirve como punto de partida para medir el efecto del ajuste LoRA sobre GSM8K en javanes, comparando contra el base con el scorer `numeric_match_locale`.
- Generacion de problemas matematicos resueltos en javanes para materiales educativos: el modelo puede producir respuestas a problemas de aritmetica escolar en javanes, util para bancos de ejercicios locales.
- Fine-tuning ulterior como base de adaptadores: al estar construido como LoRA sobre Qwen3.5-2B, el checkpoint puede reutilizarse como inicializacion para nuevas rondas de ajuste en otros idiomas de Indonesia.
- Experimentos de replicacion: permite reproducir la configuracion `s01b_language_medium` y la semilla 11 para validar resultados del estudio.
- Investigacion sobre olvido catastrofico: el par de metricas en javanes (+6,29) e ingles (-2,43) lo convierte en un caso de estudio para analizar el compromiso entre idioma objetivo y regresion.
- Base para destilacion o evaluacion comparativa de tecnicas de cuantizacion sobre adaptadores LoRA en modelos de 2B.

## Benchmarks y rendimiento

| Evaluacion | Condicion | Precision | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresion en ingles (chequeo de olvido) | 0,7665 [0,743; 0,789] | 1319 | 0,7908 | -2,43 | `sanggusti/gsm8k-en@675872dd` |
| jv | Nativo (idioma de entrenamiento y evaluacion coinciden) | 0,2980 [0,274; 0,323] | 1319 | 0,2350 | +6,29 | `sanggusti/gsm8k-jv@2b92d78b` |
| jv (pro1) | Nativo sobre la reinstanciacion pro1 | 0,2585 [0,236; 0,283] | 1319 | 0,2085 | +5,00 | `sanggusti/gsm8k-jv-pro1@7c93d442` |

Metrica: `numeric_match_locale` como scorer principal, decodificacion con temperatura 0,0 y maximo de 2048 tokens. Intervalos de confianza de Wilson al 95 %. El delta es el checkpoint menos el base en puntos de precision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada (depende del modelo base Qwen3.5-2B y del tipo de cuantizacion; el tamano del repositorio es de 3,9 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Viabilidad en GPU de consumo: no especificada; el base es de aproximadamente 2B parametros, pero no se confirma en la ficha.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles de Hugging Face; vLLM, llama.cpp, Ollama o TGI no estan documentados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Notas |
|---|---|---|---|---|---|
| gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r1 | Base 2B, adaptador LoRA | No disponible | jv 0,2980; en 0,7665 (n=1319) | MIT | Checkpoint de investigacion con RFT-SFT |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | jv 0,2350; en 0,7908 (n=1319) | No disponible en esta ficha | Referencia base del estudio |
| Alternativas especializadas en javanes | No disponible | No disponible | No disponible | No disponible | No se identifican modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente "Research artifact; see the study reports for scope"; no esta pensado para produccion sin validacion adicional.
- Precision absoluta baja en javanes: 0,2980 sobre 1319 ejemplos, es decir, el modelo falla aproximadamente en el 70 % de los problemas en javanes.
- Olvido catastrofico parcial: pierde -2,43 puntos de precision en GSM8K en ingles respecto al base.
- Entrenamiento con solo 395 filas (cobertura 0,395 del dataset), lo que limita la generalizacion a dominios fuera de GSM8K.
- No se documentan sesgos, pero al ser un ajuste sobre un corpus minimo en javanes, es probable que herede los sesgos del modelo base y del dataset.
- Riesgo de alucinacion en respuestas numericas: el scorer `numeric_match_locale` solo verifica coincidencia numerica, no la validez del razonamiento.
- Sin datos sobre longitud de contexto, cuantizaciones soportadas ni idiomas fuera de javanes e ingles.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-2B puede tener sus propias condiciones que deben verificarse en su repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion en javanes (pro1): https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1
