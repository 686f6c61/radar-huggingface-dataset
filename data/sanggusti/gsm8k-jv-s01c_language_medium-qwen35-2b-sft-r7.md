# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r7

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r7` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de ajuste por preferencias nativo (configuracion `s01c_language_medium`). El objetivo del experimento es mejorar el rendimiento en razonamiento matematico de nivel escolar (GSM8K) en javanes (`jv`), un idioma de bajos recursos, sin degradar en exceso el rendimiento en ingles.

El modelo se entrena con RFT-SFT (reinforcement fine-tuning seguido de supervised fine-tuning) sobre un subconjunto de 395 filas del dataset `sanggusti/gsm8k-jv-rft`, con semilla 77 y adaptadores LoRA de rango 16 sobre todos los modulos lineales. Es un artefacto de investigacion, no un modelo de proposito general, y su relevancia radica en documentar el efecto de este tipo de ajuste sobre un modelo pequeno de 2B en un idioma de bajos recursos, midiendo tanto la mejora en javanes como el olvido en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo `qwen3_5_text`) con adaptadores LoRA |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere tamano a partir de el) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanes (`jv`) como idioma de entrenamiento; el modelo base Qwen3.5-2B soporta varios idiomas, pero la model card solo declara `jv` |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y aplica un ajuste fino con LoRA (r=16, alpha=32, dropout=0.05) sobre todos los modulos lineales, incluidos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones internas `in_proj_qkv`, `in_proj_a`, `in_proj_b` y `in_proj_z`. El entrenamiento usa 3 epocas, batch size 4, tasa de aprendizaje 2e-4 con planificador coseno (0.5 ciclos), warmup ratio 0.03, weight decay 0.0, max grad norm 1.0 y `train_on_inputs=True`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-jv-rft` (revision `a3b0e16186670095c6ac4dccea555bd194ee2491`), con 395 filas y cobertura 0.395. El metodo es RFT-SFT (preference tuning nativo seguido de SFT) y la semilla es 77. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en javanes y en el resto de idiomas que soporte el modelo base.
- Razonamiento matematico de nivel escolar (GSM8K) en javanes, con mejora medida de +5.99 puntos sobre el base.
- Resolucion de problemas aritmeticos con salida numerica evaluada mediante `numeric_match_locale`.
- Capacidad multilingue heredada del modelo base Qwen3.5-2B (no verificada en esta ficha para idiomas distintos del javanes y el ingles).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion sobre ajuste fino en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion para medir el efecto de RFT-SFT con LoRA en javanes frente al modelo base, usando el mismo split de evaluacion.
- Evaluacion de olvido catastrofico: al incluir una prueba de regresion en ingles (GSM8K-en, 1319 ejemplos), permite cuantificar el coste de adaptar un modelo de 2B a un idioma minoritario.
- Prototipado de tutoria matematica en javanes: el modelo puede resolver problemas aritmeticos escolares en ese idioma, aunque con una precision del 29.5% que lo hace adecuado solo para demostraciones o entornos de investigacion.
- Generacion de datos sinteticos en javanes: puede usarse para producir borradores de soluciones a problemas GSM8K que luego se filtran y revisan manualmente.
- Benchmarking de tecnicas de adaptacion: sirve como referencia reproducible (semilla 77, hiperparametros documentados) para comparar variantes de LoRA, RFT o SFT.
- Analisis de calibracion y robustez: la evaluacion con decodificacion determinista (temperatura 0.0, max tokens 2048) y intervalos de Wilson al 95% permite estudiar la variabilidad de las metricas en modelos pequenos.

## Benchmarks y rendimiento

Evaluacion con el scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos de Wilson al 95%. El delta es la diferencia en puntos de precision frente al modelo base evaluado en el mismo split.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles (control de olvido) | 0.7786 [0.755, 0.800] | 1319 | 0.7908 | -1.21 |
| jv | Nativo (idioma de entrenamiento y evaluacion coincide) | 0.2949 [0.271, 0.320] | 1319 | 0.2350 | +5.99 |
| jv (pro1) | Nativo en la reinstanciacion pro1 | 0.2707 [0.247, 0.295] | 1319 | 0.2085 | +6.22 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del tamano real del modelo base Qwen3.5-2B y de la cuantizacion, que no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se confirma si cabe en tarjetas como RTX 4090 o similares.
- Opciones de despliegue: el repo declara compatibilidad con `transformers` y `endpoints_compatible`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r7 | No disponible (base 2B) | No disponible | 0.2949 (nativo) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre del modelo) | No disponible | 0.2350 (nativo) | No disponible en esta ficha | Hugging Face |
| Otros modelos de la serie s01c | No disponible | No disponible | No disponible | MIT (presumible, no confirmado) | No disponible |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica que es un "research artifact" y remite a los informes del estudio para conocer su alcance.
- Precision baja en javanes: 0.2949 sobre GSM8K-jv, insuficiente para uso en produccion como tutor o asistente matematico.
- Olvido en ingles: la regresion en GSM8K-en cae 1.21 puntos respecto al base, lo que muestra un compromiso entre idiomas.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; en tareas aritmeticas con precision del 29.5% el riesgo de respuestas incorrectas es alto.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base Qwen3.5-2B puede tener condiciones propias que deben revisarse.
- Cobertura de datos limitada: solo 395 filas de entrenamiento (cobertura 0.395), lo que restringe la generalizacion.
- No se documentan capacidades de tool calling, agentes ni vision; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion javanes pro1: https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1
