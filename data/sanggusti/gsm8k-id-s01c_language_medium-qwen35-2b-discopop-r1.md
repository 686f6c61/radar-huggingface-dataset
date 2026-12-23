# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r1

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r1` es un checkpoint de ajuste fino por preferencias desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino con preferencias nativas (serie `s01c_language_medium`) orientado a mejorar el razonamiento matematico en indonesio sobre el conjunto de datos GSM8K traducido (`sanggusti/gsm8k-id-rft-pairs`).

El metodo empleado es DiscOpop, una variante que combina la perdida DPO con una perdida SFT sobre la respuesta elegida, aplicada mediante adaptadores LoRA sobre todas las capas lineales del modelo base. El checkpoint se publica como artefacto de investigacion, con evaluacion comparativa frente al modelo base tanto en indonesio como en ingles para medir regresion.

Su relevancia radica en que documenta de forma reproducible el efecto de tecnicas de preferencia sobre un modelo pequeno (2B) en un idioma de bajos recursos, con resultados marginales pero medidos con intervalos de confianza Wilson al 95 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) con adaptadores LoRA |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso `max_length` de 3072) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`); evaluado tambien en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de 2 mil millones de parametros de la familia Qwen3.5. Sobre el se aplica un ajuste fino con LoRA de rango 16 y alpha 32, con dropout 0.05, sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` y `out_proj`). La presencia de proyecciones `in_proj_*` sugiere modulos de atencion lineal o hibridos en el modelo base, aunque la model card no lo detalla.

El entrenamiento se realizo con el metodo DiscOpop, que suma una perdida DPO (beta 0.1, tau 0.05) y una perdida SFT sobre la respuesta elegida, con pesos 1.0 y 1.0 respectivamente. Se uso el dataset `sanggusti/gsm8k-id-rft-pairs` (388 filas, revision fijada), 3 epocas, learning rate 5e-6 con scheduler coseno (0.5 ciclos, warmup 0.03), batch efectivo de 16 (batch 4 x acumulacion 4), `max_length` 3072 con truncamiento `keep_end` y `train_on_inputs` activado. La semilla fue 11.

## Capacidades

- Generacion de texto conversacional en indonesio, con foco en razonamiento matematico (GSM8K en indonesio).
- Razonamiento aritmetico de varios pasos sobre problemas de nivel escolar (GSM8K).
- Capacidad multilingue limitada: el modelo base soporta varios idiomas, pero el ajuste fino se centro en indonesio y se verifico que el ingles no sufre regresion.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido en la informacion disponible.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- **Resolucion de problemas matematicos en indonesio**: el modelo puede resolver problemas aritmeticos de varios pasos del estilo GSM8K en indonesio, con una precision del 66,41 % en la evaluacion nativa, adecuado para prototipos de tutoria matematica en ese idioma.
- **Investigacion sobre ajuste fino por preferencias**: sirve como punto de referencia reproducible para estudiar el efecto de DiscOpop (DPO + SFT) sobre modelos pequenos en idiomas de bajos recursos, dado que se publican hiperparametros, revisiones de datos y evaluaciones con intervalos de confianza.
- **Generacion de texto conversacional en indonesio**: el checkpoint esta etiquetado como conversacional y puede integrarse en pipelines de generacion de texto con la libreria `transformers` para respuestas en indonesio.
- **Evaluacion comparativa de tecnicas de alineacion**: al incluir una evaluacion de regresion en ingles (0,7908 de precision, sin cambios respecto al base), permite medir si el ajuste en un idioma degrada el rendimiento en otro.
- **Despliegue ligero en entornos con recursos limitados**: al derivar de un modelo de 2B, es viable en GPU de consumo para tareas de generacion de texto, aunque no se publican medidas de VRAM ni latencia.
- **Base para experimentos de destilacion o adaptacion adicional**: los adaptadores LoRA y los datos de preferencia publicados permiten continuar el ajuste con otros metodos o conjuntos de datos.

## Benchmarks y rendimiento

Evaluacion con el scorer `numeric_match_locale`, temperatura de decodificacion 0.0 y maximo de 2048 tokens. Intervalos de confianza Wilson al 95 %.

| Evaluacion | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0,7908 [0,768; 0,812] | 1319 | 0,7908 | +0,00 |
| id | Checkpoint DiscOpop nativo | 0,6641 [0,638; 0,689] | 1319 | 0,6619 | +0,23 |

El delta en indonesio (+0,23 puntos) es pequeno y los intervalos de confianza se solapan con los del modelo base, por lo que la mejora no es concluyente estadisticamente con los datos publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base tiene 2B parametros, pero el recuento de parametros del checkpoint no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: la model card indica compatibilidad con `transformers` y con endpoints (`endpoints_compatible`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + DiscOpop) | Base 2B (adaptadores LoRA) | No disponible | 0,6641 (n=1319) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,6619 (n=1319) | No disponible en la informacion | Hugging Face |
| Otros modelos de 2B ajustados para indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance; no esta pensado para produccion sin validacion adicional.
- Mejora marginal: el delta de +0,23 puntos en indonesio frente al base queda dentro del solapamiento de los intervalos de confianza, por lo que no se puede afirmar una mejora robusta.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 2B ajustado sobre un dataset pequeno (388 filas), el riesgo en dominios fuera de GSM8K es relevante.
- Cobertura de idiomas: el ajuste se centro en indonesio; el rendimiento en otros idiomas no se ha evaluado salvo la regresion en ingles.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Caveat de produccion: la longitud de contexto efectiva, los requisitos de hardware y las opciones de despliegue no estan documentados; el truncamiento `keep_end` en entrenamiento puede afectar a entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion (indonesio): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
