# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r1

## Resumen

Checkpoint de ajuste fino (LoRA, SFT con datos de preferencia) sobre Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de "native preference tuning" (configuración s01c_language_medium, semilla 11). Su objetivo es mejorar el razonamiento aritmético de un modelo de 2B parámetros en banjar (bjn), una lengua de Indonesia de bajos recursos, partiendo del conjunto GSM8K traducido y adaptado (`sanggusti/gsm8k-bjn-rft`).

El interés radica en que documenta de forma reproducible el compromiso entre especialización multilingüe y olvido catastrófico: gana 8,72 puntos de exactitud en banjar respecto al modelo base, pero pierde 3,56 puntos en inglés en la misma evaluación. Es un artefacto de investigación, no un modelo de producción, y así lo declara el autor (etiquetas `research`, `low-resource`).

La información disponible no incluye detalles de la arquitectura interna de Qwen3.5-2B ni la composición completa del dataset de entrenamiento; los datos que siguen se limitan a lo publicado en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | 2B (según el nombre del modelo base Qwen/Qwen3.5-2B; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se publican variantes GGUF) |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; el modelo base es multilingüe, pero no se detalla la cobertura |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA fusionado o exportado sobre Qwen/Qwen3.5-2B. El ajuste se realizó con rango LoRA r=16, alpha=32, dropout=0,05 y módulos lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` e `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`). Se entrenaron 3 épocas con batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0 y `max_grad_norm` 1,0, con `train_on_inputs=True`.

Los datos provienen de `sanggusti/gsm8k-bjn-rft` (revisión `790e44303f8a5037b866f7778e9dc1cc19cb59fa`), con 529 filas y cobertura 0,529 según la tabla de la model card. El método se etiqueta como RFT-SFT (rejection fine-tuning seguido de supervisión fina) y la serie como "preference-tuning"; no se detalla el proceso de generación de preferencias ni si hubo DPO o RLHF explícito. La evaluación usa el scorer `numeric_match_locale` con temperatura 0,0 y máximo 2048 tokens, e intervalos de Wilson al 95 %.

## Capacidades

- Generación de texto conversacional en el idioma de entrenamiento (banjar) y, por herencia del base, en otros idiomas.
- Razonamiento aritmético de varios pasos orientado a problemas tipo GSM8K.
- Resolución de problemas matemáticos de primaria expresados en banjar (exactitud 0,4321 en el split nativo).
- Capacidad multilingüe residual: mantiene 0,7551 de exactitud en GSM8K en inglés tras el ajuste.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- No se documenta soporte de contexto largo ni decodificación especulativa.

## Casos de uso

- Investigación sobre ajuste fino en lenguas de bajos recursos: sirve como punto de partida reproducible para estudiar cómo el SFT con datos traducidos afecta al rendimiento en el idioma objetivo y al olvido en inglés, con métricas y semilla documentadas.
- Evaluación de aritmética escolar en banjar: el modelo puede resolver problemas de GSM8K en banjar con una exactitud del 43 %, útil para construir líneas base en benchmarks locales.
- Generación de datos sintéticos en banjar: al estar ajustado sobre 529 ejemplos de GSM8K-bjn, puede emplearse para ampliar corpus de problemas matemáticos en ese idioma, siempre con revisión humana.
- Tutoría matemática básica en banjar: para prototipos de asistencia educativa en comunidades hablantes de banjar, con la advertencia de que la exactitud es inferior al 50 % y requiere verificación.
- Estudio de olvido catastrófico: el par de métricas (banjar +8,72 / inglés -3,56) lo convierte en un caso de referencia para diseñar estrategias de mitigación (mezcla de datos, regularización, LoRA con menor rango).
- Comparación de métodos de preferencia: al pertenecer a una serie con configuraciones (`s01c_language_medium`) y semillas, permite comparar RFT-SFT frente a otras variantes del mismo estudio.
- Despliegue experimental en entornos con recursos limitados: un modelo de 2B en safetensors (3,9 GB de repo) puede ejecutarse en GPU de consumo para pruebas de investigación.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens; intervalos de Wilson al 95 %; n=1319 en todos los casos.

| Eval | Condición | Exactitud | Base | Delta |
|---|---|---|---|---|
| bjn | nativo (idioma de train y eval coinciden) | 0,4321 [0,406; 0,459] | 0,3450 | +8,72 |
| bjn (pro1) | nativo sobre la reinstanciación pro1 | 0,4049 [0,379; 0,432] | 0,3161 | +8,87 |
| en | regresión en inglés (control de olvido) | 0,7551 [0,731; 0,778] | 0,7908 | -3,56 |

Datos de evaluación: `sanggusti/gsm8k-bjn@87328ed9`, `sanggusti/gsm8k-bjn-pro1@7133d325` y `sanggusti/gsm8k-en@675872dd`.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el tamaño del repo es de 3,9 GB en safetensors, lo que da una referencia aproximada para pesos en precisión de entrenamiento, pero el autor advierte que el recuento de parámetros no está verificado.
- GPU recomendadas: no disponibles; por el tamaño del modelo base (2B) cabría esperar ejecución en GPU de consumo, pero no se publican mediciones.
- Cabe en GPU de consumo: no confirmado en la documentación.
- Opciones de despliegue: `transformers` (librería declarada, con `endpoints_compatible`); no se documentan vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r1) | 2B (no verificado) | No disponible | 0,4321 en bjn; 0,7551 en en | MIT | Hugging Face, 96 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,3450 en bjn; 0,7908 en en | No disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos de 2B ajustados a banjar en la información proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica que la detección de idioma (LID) queda por debajo del umbral de 0,90 (`pool_exclude`), por lo que la calidad de los datos en banjar no está garantizada.
- Olvido en inglés: la exactitud en GSM8K en inglés cae 3,56 puntos respecto al base (0,7908 a 0,7551).
- Exactitud absoluta baja en el idioma objetivo: 0,4321, con intervalo de confianza al 95 % entre 0,406 y 0,459; no es adecuado para uso educativo sin supervisión.
- Riesgo de alucinación en razonamiento aritmético: al ser un modelo de 2B ajustado sobre 529 ejemplos, la generalización a problemas fuera de la distribución de GSM8K no está evaluada.
- Es un artefacto de investigación: las etiquetas incluyen `research` y no se documentan pruebas de seguridad, sesgos ni robustez.
- No se detalla la longitud de contexto efectiva ni el comportamiento con prompts largos.
- Licencia MIT: permite uso comercial, pero la licencia del modelo base Qwen/Qwen3.5-2B no se especifica en la información disponible y debe verificarse antes de redistribuir.
- El recuento de parámetros no está verificado según los metadatos de Hugging Face; no deben inferirse requisitos de VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft
- Dataset de evaluación (bjn): https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluación (bjn pro1): https://huggingface.co/datasets/sanggusti/gsm8k-bjn-pro1
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
