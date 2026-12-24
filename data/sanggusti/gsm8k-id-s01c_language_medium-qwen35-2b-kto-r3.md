# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r3

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-kto-r3` es un checkpoint experimental publicado por el usuario sanggusti, derivado del modelo base Qwen/Qwen3.5-2B mediante ajuste fino con KTO (Kahneman-Tversky Optimization), un metodo de optimizacion por preferencias. El modelo se ha entrenado especificamente sobre pares de preferencia en indonesio (idioma `id`) generados a partir del dataset `sanggusti/gsm8k-id-rft-pairs`, con el objetivo de mejorar el rendimiento en razonamiento aritmetico escolar en ese idioma sin degradar el rendimiento en ingles.

Se trata de un adaptador LoRA (r=16, alpha=32) sobre el modelo base, entrenado durante 3 epocas con una tasa de aprendizaje de 5e-06 y `max_length` de 3072 tokens. Es un artefacto de investigacion perteneciente a un estudio de ajuste fino por preferencias nativo (`s01c_language_medium`), semilla 33, y no un modelo de produccion. Su relevancia reside en que documenta de forma reproducible como el ajuste por preferencias con KTO en un idioma de bajos recursos (indonesio) produce mejoras medibles (+1,74 puntos en `gsm8k-id`) con un impacto minimo en el idioma de regresion (+0,76 puntos en `gsm8k-en`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (etiqueta `qwen3_5_text`); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card (max_length de entrenamiento: 3072) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); adaptador LoRA |
| Modelo base | Qwen/Qwen3.5-2B |
| Dataset de entrenamiento | sanggusti/gsm8k-id-rft-pairs (revision 8452b953, 388 filas) |
| Metodo de ajuste | KTO (`loss_type: kto`), LoRA r=16, alpha=32, dropout=0.05, modulos all-linear |
| Tamano del repositorio | 3.9 GB |
| Descargas / likes | 103 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y aplica un adaptador LoRA de rango 16 y alpha 32 sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`). El ajuste se realiza con KTO (Kahneman-Tversky Optimization), una variante de optimizacion por preferencias que no requiere pares contrastados explicitos, con `beta=0.1`. El entrenamiento duro 3 epocas con batch efectivo de 4 (batch por dispositivo 2, acumulacion de gradientes 2), tasa de aprendizaje 5e-06 con scheduler coseno, `warmup_ratio` 0.03, `max_grad_norm` 1.0, `weight_decay` 0.0 y `train_on_inputs=True`.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-id-rft-pairs` (revision fijada), con 388 filas (cobertura 0.388). Este dataset contiene pares de preferencia generados mediante RFT (rejection fine-tuning) sobre problemas aritmeticos traducidos al indonesio a partir de GSM8K. La innovacion principal es metodologica: el estudio compara el ajuste por preferencias nativo en un idioma de bajos recursos frente a alternativas, con evaluacion controlada en indonesio y en ingles para detectar regresiones.

## Capacidades

- Generacion de texto conversacional en indonesio (etiqueta `conversational`, idioma `id`).
- Razonamiento aritmetico de problemas tipo GSM8K (problemas de matematicas de nivel escolar) en indonesio.
- Mantenimiento del rendimiento en ingles tras el ajuste (evaluado en `gsm8k-en`).
- Soporte de inferencia mediante la libreria `transformers` y compatible con endpoints.
- Capacidad de razonamiento multi-paso orientada a cadenas de solucion numerica.
- Ajuste fino continuable mediante adaptadores LoRA.
- No se documentan capacidades de vision, audio ni tool calling en la model card.

## Casos de uso

- Investigacion en optimizacion por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 33, configuracion fijada) para estudiar el efecto de KTO sobre el rendimiento aritmetico en indonesio.
- Evaluacion de regresion multilingue: permite medir el impacto del ajuste en `id` sobre el rendimiento en `en` usando el scorer `numeric_match_locale` y intervalos de Wilson al 95%.
- Generacion de soluciones paso a paso a problemas de matematicas escolares en indonesio, como base para construir tutores educativos en ese idioma.
- Experimentos de adaptacion de bajo coste: al ser un adaptador LoRA sobre un modelo de 2B, puede desplegarse en infraestructura modesta para validar mejoras antes de escalar a modelos mayores.
- Construccion de datasets sinteticos de razonamiento: el modelo puede generar cadenas de solucion en indonesio que luego se filtran por coincidencia numerica.
- Linea base para estudios de alineacion con preferencias (KTO frente a DPO u otras variantes) dentro del mismo marco experimental del autor.

## Benchmarks y rendimiento

El autor publica evaluaciones con el scorer `numeric_match_locale` (coincidencia numerica), decodificacion con temperatura 0.0 y maximo de 2048 tokens. Los intervalos son de Wilson al 95%. La referencia base es el modelo base fijado evaluado en el mismo split; delta es la diferencia en puntos de precision.

| Evaluacion | Condicion | Precision | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0.7983 [0.776, 0.819] | 1319 | 0.7908 | +0.76 | `sanggusti/gsm8k-en@675872dd` |
| id | KTO nativo | 0.6793 [0.654, 0.704] | 1319 | 0.6619 | +1.74 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros no esta verificado y no se infiere del tamano del repositorio (3.9 GB, que incluye pesos del adaptador y artefactos del modelo base).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; al derivar de un modelo de 2B y usar adaptador LoRA, es previsible que quepa en GPUs de consumo de gama media-alta, pero no hay datos verificados.
- Opciones de despliegue: la model card indica `transformers` y compatibilidad con endpoints (`endpoints_compatible`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-id-s01c_language_medium-qwen35-2b-kto-r3 (este) | No verificado (base 2B + LoRA) | No disponible (entrenamiento 3072) | KTO sobre LoRA | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre del modelo) | No disponible | Base sin ajuste | No verificada en la informacion | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` (semillas r1, r2) | No disponibles | No disponibles | KTO sobre LoRA | MIT | Repositorio del autor |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, salvo los valores base incluidos en la propia model card. No se dispone de terceros comparables verificados.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card advierte de que es un "research artifact" y remite a los informes del estudio para su alcance.
- Riesgo de alucinacion: no se documenta evaluacion especifica de alucinacion; al ser un modelo de 2B ajustado con preferencias, es previsible que cometa errores en problemas aritmeticos complejos.
- Idioma: el ajuste se centra en indonesio; el soporte multilingue mas alla de `id` y `en` no esta documentado.
- Contexto: la model card no declara la longitud de contexto del modelo base; solo especifica `max_length` de entrenamiento de 3072, lo que no garantiza el contexto efectivo en inferencia.
- Licencia MIT: permite uso comercial y modificaciones, pero no se han verificado las condiciones de la licencia del modelo base Qwen/Qwen3.5-2B, que pueden imponer restricciones adicionales.
- Parametros y VRAM no verificados: el recuento de parametros no esta confirmado y no debe inferirse del tamano del repositorio.
- Descargas bajas (103) y 0 likes: no hay evidencia de uso en produccion ni validacion externa.
- No hay informacion sobre sesgos, robustez ante entradas adversarias ni comportamiento fuera del dominio de aritmetica escolar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r3
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Eval `sanggusti/gsm8k-en@675872dd`: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Eval `sanggusti/gsm8k-id@4123fdb5`: https://huggingface.co/datasets/sanggusti/gsm8k-id
