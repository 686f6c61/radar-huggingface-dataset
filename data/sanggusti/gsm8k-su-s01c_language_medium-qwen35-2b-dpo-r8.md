# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r8

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r8` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) creado por el autor sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de ajuste por preferencias nativo en idiomas de bajos recursos (serie `s01c_language_medium`), centrado en el idioma `su` (sunda) y en la tarea aritmetica de GSM8K. El adaptador se construye con LoRA de rango 16 sobre todas las capas lineales y se entrena con un conjunto de 345 pares de preferencia derivados de GSM8K.

El modelo resuelve un problema concreto: mejorar la precision en problemas matematicos de primaria en sunda sin degradar el rendimiento en ingles. Segun la evaluacion del autor, el checkpoint pasa de 0,2441 a 0,2949 de precision en GSM8K sunda (+5,08 puntos) y de 0,7908 a 0,8082 en GSM8K ingles (+1,74 puntos), medido con el scorer `numeric_match_locale` y decodificacion determinista (temperatura 0,0).

Su relevancia es principalmente metodologica: es un artefacto de investigacion reproducible (semilla 88, hiperparametros documentados y revisiones de dataset fijadas por hash) que permite estudiar como el DPO afecta a idiomas con pocos datos frente al ingles. Tiene 157 descargas, 0 likes y un repositorio de 3,9 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tipo `qwen3_5_text`), ajuste fino con LoRA y DPO |
| Parametros totales | No disponible (modelo base Qwen/Qwen3.5-2B; el recuento de parametros no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | `su` (sunda) segun la model card; el idioma declarado en el campo `language` es `su`. Otros idiomas no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

Hiperparametros de entrenamiento relevantes: LoRA con r=16, alpha=32, dropout 0,05 sobre modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj`, `down_proj`, `gate_proj`, `out_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`), beta=0,1, learning_rate 5e-06, 3 epocas, batch efectivo 4, max_length 3072, `truncation_mode` = keep_end y `train_on_inputs` = True.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de generacion de texto de la familia Qwen3.5. Sobre el base se aplica un adaptador LoRA de rango bajo que se entrena con DPO (Direct Preference Optimization) usando la variante de perdida sigmoide, con beta=0,1, learning rate 5e-06, scheduler coseno con `scheduler_num_cycles` 0,5, warmup ratio 0,03 y 3 epocas. Los datos provienen del dataset `sanggusti/gsm8k-su-rft-pairs` en la revision `3dd765e0...`, con 345 filas (cobertura 0,345). No se reportan RLHF clasico, tamano de dataset en tokens ni composicion lingueistica detallada.

La innovacion tecnica destacable no es arquitectonica, sino de metodologia y evaluacion: el estudio emplea un scorer `numeric_match_locale` con intervalos de Wilson al 95 % y compara cada checkpoint DPO contra el base fijado en el mismo split, permitiendo medir por separado el efecto en el idioma objetivo (`su`) y la regresion en ingles. Las revisiones del dataset y del split de evaluacion estan fijadas por hash, lo que facilita la reproducibilidad.

## Capacidades

- Generacion de texto conversacional en el idioma `su` (sunda) y en ingles.
- Razonamiento aritmetico de problemas escolares (GSM8K) con respuesta numerica final.
- Ajuste fino orientado a preferencias: alineamiento de estilo y correccion mediante DPO.
- Capacidad de mantener el rendimiento en ingles tras el ajuste en sunda.
- No se documentan tool calling, function calling, soporte de agentes, modo thinking ni capacidades de vision o audio.
- Capacidades multilingues: solo se evaluan `su` y `en`; no hay datos de otros idiomas.

## Casos de uso

- Investigacion sobre ajuste por preferencias en idiomas de bajos recursos: replicar y analizar el efecto del DPO sigmoide sobre una base de 2B en `su` con 345 pares de preferencia, usando las semillas y configuraciones del estudio como referencia.
- Evaluacion comparativa de regresiones multilingues: medir cuanta precision en ingles se gana o se pierde al ajustar en `su`, gracias a los splits fijados por hash de `sanggusti/gsm8k-en` y `gsm8k-su`.
- Tutoria basica de matematicas en sunda: el modelo puede resolver problemas aritmeticos de primaria en `su` con respuestas en texto; es adecuado para prototipos pedagogicos aunque su precision (aprox. 29 %) exige revision humana.
- Generacion de pares de preferencia sinteticos: usar el checkpoint como generador candidato para construir nuevos conjuntos de preferencia en `su` y alimentar iteraciones posteriores del estudio.
- Base para experimentos de destilacion o alineamiento ligero: al ser un adaptador LoRA sobre Qwen3.5-2B, sirve como ablation controlada frente a otros metodos de perdida (IPO, KTO) del mismo estudio.
- Validacion de pipelines de evaluacion numerica: comprobar localmente implementaciones del scorer `numeric_match_locale` y del calculo de intervalos de Wilson reproduciendo las cifras publicadas.

## Benchmarks y rendimiento

Evaluacion del autor con `numeric_match_locale` (primaria), temperatura 0,0 y max tokens 2048; intervalos de Wilson al 95 %; delta en puntos de precision respecto al base fijado:

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8082 [0,786, 0,829] | 1319 | 0,7908 | +1,74 |
| su | Checkpoint DPO-sigmoide nativo | 0,2949 [0,271, 0,320] | 1319 | 0,2441 | +5,08 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible. Tampoco se ha publicado la precision del base y del checkpoint en sondeos separados por longitud; solo los totales mostrados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Al partir de un base de 2B en safetensors (repositorio de 3,9 GB), la inferencia en FP16 requeriria del orden de 4-6 GB, pero el autor no publica cifras verificadas.
- GPU recomendadas: no disponibles; no hay datos de latencia ni throughput del autor.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) al usar el base de 2B en FP16 o cuantizado, aunque esto no esta verificado por el autor.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles; no se publican recetas para vLLM, llama.cpp, Ollama ni TGI ni pesos GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay comparativas publicadas en la informacion disponible. Referencias presentes en la ficha: el propio base Qwen/Qwen3.5-2B (precision 0,7908 en ingles y 0,2441 en sunda) y el checkpoint ajustado (0,8082 y 0,2949). No se ha facilitado informacion sobre alternativas como checkpoints DPO de la misma serie (`s01c_language_medium`) o modelos de 2B similares.

## Limitaciones y advertencias

- Precision absoluta baja en sunda (0,2949, aprox. 29 %), insuficiente para uso productivo sin validacion humana o mejoras adicionales.
- Es un artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope"; no se garantiza robustez fuera del dominio GSM8K.
- Entrenado con solo 345 filas, lo que limita la generalizacion y aumenta el riesgo de sobreajuste a la plantilla del dataset.
- Riesgo de alucinacion en el razonamiento intermedio, aunque la salida final sea numerica.
- Idiomas: solo se evaluan `su` y `en`; no hay datos de cobertura en otras lenguas indonesias pese al tag `indonesian-languages`.
- Licencia MIT: permite uso comercial, pero sin garantias del autor; ademas las responsabilidades de la licencia del base (Qwen3.5-2B) deben revisarse antes de distribuir.
- No se publica el recuento real de parametros del checkpoint (el recuento esta sin verificar), ni el detalle de la composicion del dataset.
- Los deltas de evaluacion no llevan pruebas de significacion estadistica mas alla de los intervalos de Wilson; el margen de error es de aproximadamente +-2,4 puntos porcentuales con n=1319.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Split de evaluacion en sunda: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Split de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
