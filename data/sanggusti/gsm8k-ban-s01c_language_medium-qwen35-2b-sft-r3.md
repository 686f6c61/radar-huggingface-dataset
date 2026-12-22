# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r3

## Resumen

`sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r3` es un adaptador LoRA de ajuste fino supervisado (RFT-SFT) derivado del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de preference tuning nativo sobre lenguas de bajos recursos. El objetivo concreto es mejorar el razonamiento aritmetico en balines (codigo `ban`), un idioma indonesio con escasa representacion en corpus de entrenamiento de modelos grandes.

Se entrena sobre el dataset `sanggusti/gsm8k-ban-rft` (418 filas, revision fijada) y se evalua con el scorer `numeric_match_locale` sobre GSM8K traducido a balines. El checkpoint reporta una ganancia de +8,04 puntos de exactitud en balines respecto al base (0,2631 frente a 0,1827), con una perdida de -2,05 puntos en ingles (0,7703 frente a 0,7908), lo que documenta el clasico trade-off de olvido catastrofico al especializar en un idioma de bajos recursos.

Es relevante porque ejemplifica una metodologia reproducible (pins de revisiones, intervalos de Wilson, ledger de experimentos) para evaluar adaptaciones linguisticas de bajo coste sobre modelos de 2B parametros, un regimen viable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-2B (arquitectura exacta del base no disponible en la informacion proporcionada) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano a partir de el) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se listan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Balines (`ban`) como idioma objetivo; el base soporta ingles y otros, pero el adaptador solo declara `ban` |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA sobre el base Qwen/Qwen3.5-2B) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (r=16, alpha=32, dropout=0,05) aplicado sobre todos los modulos lineales del transformer base, incluyendo proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`). El entrenamiento usa RFT-SFT (rejection fine-tuning seguido de supervisado) con 3 epocas, batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0, max grad norm 1,0 y `train_on_inputs=True`. La semilla es 33.

Los datos de entrenamiento son 418 filas del dataset `sanggusti/gsm8k-ban-rft`, con cobertura 0,418 sobre el split de evaluacion. La evaluacion se realiza con decodificacion greedy (temperatura 0,0), max tokens 2048 y el scorer `numeric_match_locale`, con intervalos de confianza Wilson al 95 %. El estudio se enmarca en una serie configurada como `s01c_language_medium`, con linaje documentado en `configs/series/`, `data/dataset_revisions.json`, `logs/` y `docs/experiments.md`.

## Capacidades

- Generacion de texto conversacional en balines, orientada a problemas aritmeticos de tipo GSM8K.
- Razonamiento matematico de varios pasos en el idioma objetivo (mejora medida de +8,04 puntos sobre el base).
- Capacidad de razonamiento en ingles parcialmente preservada (0,7703 de exactitud en GSM8K-en frente a 0,7908 del base).
- Soporte de conversacion multi-turno heredado del modelo base (formato conversacional).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Investigacion en adaptacion linguistica de bajos recursos: el checkpoint sirve como referencia reproducible para medir el efecto de RFT-SFT sobre un idioma con pocos datos, comparando exactitud en balines frente al base con intervalos de Wilson.
- Evaluacion de olvido catastrofico: el par de metricas balines/ingles permite cuantificar el coste de especializacion y disenar estrategias de mitigacion (replay, mezcla de datos).
- Tutoria matematica en balines: el modelo puede resolver problemas aritmeticos escolares en el idioma local, util en contextos educativos donde el balines es la lengua de instruccion.
- Generacion de datasets sinteticos en balines: usar el adaptador para producir soluciones paso a paso que luego se filtran y se incorporan a corpus de entrenamiento.
- Baseline para estudios de preference tuning: al estar documentado el linaje y los hiperparametros, sirve como punto de partida para comparar metodos (DPO, ORPO, RFT) sobre el mismo base.
- Prototipado de asistentes locales en hardware de consumo: al ser un adaptador LoRA sobre un modelo de 2B, puede desplegarse en GPU de gama media para demos de razonamiento en balines.
- Analisis de regresion multilingue: el checkpoint permite estudiar como el ajuste en un idioma indonesio afecta al rendimiento en ingles en tareas de razonamiento numerico.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos Wilson al 95 %. n=1319 en todos los casos.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| ban | nativo (idioma de train y eval coinciden) | 0,2631 [0,240; 0,288] | 1319 | 0,1827 | +8,04 | `sanggusti/gsm8k-ban@cfd6043c` |
| ban (pro1) | nativo sobre re-instanciacion pro1 | 0,2396 [0,217; 0,263] | 1319 | 0,1676 | +7,20 | `sanggusti/gsm8k-ban-pro1@8a707c5e` |
| en | regresion en ingles (control de olvido) | 0,7703 [0,747; 0,792] | 1319 | 0,7908 | -2,05 | `sanggusti/gsm8k-en@675872dd` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es Qwen/Qwen3.5-2B, pero no se especifica el tamano de pesos ni se debe inferir a partir del recuento de parametros del repo.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (depende del base Qwen/Qwen3.5-2B, cuyos requisitos no se detallan).
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles segun tags. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, el propio checkpoint se compara contra su base Qwen/Qwen3.5-2B en la tabla de benchmarks (delta de +8,04 en balines y -2,05 en ingles). No se han facilitado comparativas con otros adaptadores de bajos recursos ni con modelos multilingues de tamano similar.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente "Research artifact; see the study reports for scope", por lo que no esta pensado como producto listo para produccion.
- Exactitud absoluta baja en balines (0,2631), insuficiente para aplicaciones donde se exija fiabilidad alta.
- Olvido catastrofico documentado: perdida de -2,05 puntos en GSM8K-en respecto al base.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre 418 filas de un unico dataset, el riesgo de sobreajuste al dominio GSM8K es alto.
- Riesgo de alucinacion: no cuantificado; el modelo puede generar razonamientos plausibles pero incorrectos en problemas fuera de la distribucion de entrenamiento.
- Cobertura limitada a un unico idioma objetivo (`ban`) y a un unico tipo de tarea (aritmetica de GSM8K).
- Licencia MIT: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe respetarse al redistribuir.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su disponibilidad.
- El tamano del repo (3,9 GB) no debe interpretarse como tamano de pesos del modelo; el recuento de parametros no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft
- Dataset de evaluacion (ban): https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluacion (ban pro1): https://huggingface.co/datasets/sanggusti/gsm8k-ban-pro1
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
