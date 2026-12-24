# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r4

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r4` es un adaptador LoRA resultante de un ajuste fino por preferencias (DPO con funcion de perdida sigmoide) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el autor sanggusti como parte de un estudio de ajuste por preferencias nativo centrado en indonesio (`id`) y contextos de bajos recursos. El objetivo del experimento es mejorar el razonamiento numerico en indonesio sobre el conjunto de evaluacion gsm8k-id sin degradar el rendimiento en ingles.

El checkpoint corresponde a la configuracion de serie `s01c_language_medium`, semilla 44, y se entreno exclusivamente con 388 filas del dataset `sanggusti/gsm8k-id-rft-pairs` (revision fijada), con `max_length` de 3072 y LoRA de rango 16 sobre todas las capas lineales. El autor declara una ganancia de +2,58 puntos de exactitud en indonesio (0,6876 frente a 0,6619 del base) y de +1,36 puntos en ingles (0,8044 frente a 0,7908).

Es relevante para desarrolladores e investigadores que trabajan en adaptacion linguistica de bajo coste: demuestra que un ajuste DPO ligero (LoRA r=16, 3 epocas, LR 5e-6) sobre apenas 388 pares de preferencias produce mejoras medibles en un idioma de bajos recursos sin sacrificar la capacidad del base en ingles. Conviene tratarlo como artefacto de investigacion, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo `qwen3_5_text`) con adaptador LoRA sobre Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (solo se indica el modelo base de 2B; el recuento de parametros del checkpoint figura sin verificar y no se infiere) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card; durante el entrenamiento se uso `max_length` de 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indicado en la model card: indonesio (`id`); el horizonte de la etiqueta `language` en los metadatos aparece como no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers; tamano del repositorio 3,9 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32, dropout=0,05, modulos lineales completos: `gate_proj`, `up_proj`, `down_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`) montado sobre el transformer Qwen/Qwen3.5-2B. El entrenamiento emplea DPO con perdida sigmoide (`loss_types: ['sigmoid']`), beta 0,1, 3 epocas, tamano de batch efectivo 16 (batch 4 con acumulacion de gradiente 4), LR 5e-6 con scheduler coseno (0,5 ciclos, warmup 0,03), `weight_decay` 0, `max_grad_norm` 1,0, `truncation_mode` `keep_end` y `train_on_inputs` activado.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-id-rft-pairs` (revision `8452b95`), con 388 filas y cobertura 0,388. La evaluacion se realiza con el scorer `numeric_match_locale` en modo avido (temperatura 0,0, 2048 tokens maximos), con intervalos de confianza de Wilson al 95 %. No se reporta composicion detallada del dataset ni si hubo etapas de RLHF adicionales. La innovacion tecnica concreta es el estudio sistematico de DPO sigmoide sobre un idioma de bajos recursos con un presupuesto muy reducido de datos.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles, con foco en respuestas numericas.
- Razonamiento aritmetico y resolución de problemas de palabras (formato GSM8K) en indonesio, con precision reportada de 0,6876.
- Generacion en ingles mantenida tras el ajuste (0,8044 de exactitud numerica en gsm8k-en).
- Modo conversacional: el checkpoint etiqueta `conversational` en sus metadatos.
- Capacidades tipicas heredadas de Qwen3.5-2B: razonamiento, generacion de codigo y soporte de texto largo, no documentadas de forma especifica en esta model card.
- Tool calling y function calling: no disponible en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible en la model card.
- Vision o audio: no disponible; el tipo de arquitectura figura como `qwen3_5_text`.
- Modo de pensamiento (etiquetas think): no disponible en la model card.

## Casos de uso

- Evaluacion academica de DPO en idiomas de bajos recursos: replicar el experimento `s01c_language_medium` sobre gsm8k-id para comparar el efecto del ajuste por preferencias con epsilon, hilos, learning rate y regimen de datos.
- Clasificador/componente de un sistema de tutoria matematica en indonesio: el modelo resuelve problemas de palabras tipo GSM8K y devuelve una cifra final que se compara con el scorer `numeric_match_locale`, util como linea base de referencia.
- Generacion de datos sinteticos de pares de preferencia: usar el checkpoint para muestrear respuestas candidatas en indonesio que alimenten segun el estudio pipelines DPO posteriores.
- Ajuste de dominio sin reentrenar desde cero: servir como base para nuevas rondas LoRA sobre tareas indonesias, partiendo de un checkpoint ya adaptado al idioma.
- Test de regresion multilingue en CI: comparar exactitud en `gsm8k-en` y `gsm8k-id` entre versiones del adaptador con un script que ejecute el scorer `numeric_match_locale` con temperatura 0,0.
- Experimentos de destilacion/merging: fusionar el LoRA con el base Qwen3.5-2B para obtener pesos completos y medir el impacto en tareas fuera del conjuntos GSM8K.
- Demo de investigacion en HF Spaces: servir el modelo en transformers para mostrar respuestas de resolucion de problemas en indonesio y documentar las limitaciones del ajuste.

## Benchmarks y rendimiento

Evaluacion reportada por el autor con scorer `numeric_match_locale`, temperatura 0,0, 2048 tokens maximos, intervalos Wilson al 95 %, con referencia al base Qwen/Qwen3.5-2B fijado y evaluado sobre el mismo split:

| Conjunto | Condicion | Exactitud | n | Base | Delta (pp) |
|---|---|---|---|---|---|
| `gsm8k-en@675872dd` | Regresion ingles, checkpoint DPO | 0,8044 [0,782; 0,825] | 1319 | 0,7908 | +1,36 |
| `gsm8k-id@4123fdb5` | Checkpoint DPO sigmoide nativo | 0,6876 [0,662; 0,712] | 1319 | 0,6619 | +2,58 |

No se reportan resultados de MMLU, HumanEval ni otras tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El recuento de parametros del checkpoint figura sin verificar y no se debe inferir a partir del tamano del repositorio (3,9 GB, que incluye adaptadores y artefactos).
- GPU recomendadas: no disponibles para el checkpoint adaptado; para el base Qwen3.5-2B no se detallan.
- Viabilidad en GPU de consumo: no confirmada en la informacion proporcionada (el base es de 2B, lo que sugiere viabilidad en tarjetas de 8-16 GB, pero esto no es un dato publicado).
- Opciones de despliegue: `transformers` con el adaptador LoRA (libreria declarada); vLLM, llama.cpp, Ollama y TGI no se mencionan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (gsm8k-id-dpo qwen35-2b r4) | No disponible (base 2B) | No disponible; entrenamiento 3072 tokens | DPO sigmoide sobre Qwen3.5-2B | MIT | HF, 82 descargas, 0 likes |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible en la model card del adaptador | Preentrenamiento + instrucciones (no especificado) | Segun el autor del base (no disponible) | HF |
| Adaptadores DPO de la misma serie `s01c_language_medium` | Mismo base Qwen3.5-2B | 3072 tokens (entrenamiento) | DPO con distintas configuraciones (epsilon, hilos, etc.) | MIT | HF |

No se dispone de comparativa con modelos de referencia como Qwen2.5-Math o Qwen3-Math en la informacion proporcionada.

## Limitaciones y advertencias

- El autor lo declara explicitamente como artefacto de investigacion ("Research artifact; see the study reports for scope"); no debe usarse en produccion sin evaluacion adicional.
- Datos de entrenamiento muy reducidos: 388 filas, cobertura 0,388 del conjunto, lo que limita la generalizacion fuera de GSM8K.
- El ajuste se aplica sobre 12 modulos lineales con LoRA r=16; no se documentan efectos sobre capacidades ajenas al razonamiento numerico (codigo, tool calling, dialogos largos).
- Sesgos y alucinaciones: no se documentan analisis de sesgos ni tasas de alucinacion en la informacion disponible; al ser un modelo de razonamiento aritmetico, es esperable que produzca cadenas incorrectas en problemas fuera de distribucion, pero no hay datos publicados.
- Restricciones de licencia: MIT permite uso comercial y modificacion, pero conviene revisar las condiciones del base Qwen/Qwen3.5-2B, que no se detallan en la model card del adaptador.
- Cobertura idiomatica: la ficha declara indonesio (`id`); el campo de idiomas en los metadatos de la plataforma aparece como no disponible. La evaluacion solo cubre `gsm8k-id` y `gsm8k-en`, con 1319 ejemplos cada uno.
- Scorer: la exactitud se mide con `numeric_match_locale`; no mide correccion de la cadena de razonamiento intermedia, solo la cifra final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs (revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`)
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id (revision `4123fdb5`)
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `675872dd`)
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
