# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r8

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r8` es un checkpoint de ajuste fino supervisado (SFT) con LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de investigación sobre ajuste por preferencias nativo (serie `s01c_language_medium`). El modelo se ha entrenado específicamente sobre un subconjunto de 914 filas del dataset `sanggusti/gsm8k-en-rft`, orientado a problemas aritméticos de GSM8K en inglés.

La relevancia de este checkpoint es experimental y de investigación: forma parte de una matriz de experimentos que evalúa cómo el ajuste fino con LoRA sobre un modelo pequeño de 3B parámetros afecta al rendimiento en GSM8K en inglés y su transferencia a otros idiomas (indonesio, javanés, minangkabau y sundanés). No es un modelo de propósito general ni un lanzamiento de producción, sino un artefacto reproducible con hiperparámetros y particiones de evaluación documentados.

El repositorio ocupa 6,5 GB en formato `safetensors` y se distribuye bajo licencia MIT según la model card, aunque la ficha de Hugging Face no expone licencia ni idiomas en sus metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino con LoRA |
| Parametros totales | 3B (modelo base `meta-llama/Llama-3.2-3B-Instruct`); recuento no verificado en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (entrenamiento); evaluaciones de transferencia a id, jv, min y su |
| Licencia | MIT (segun model card); no disponible en metadatos de Hugging Face |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.000 millones de parámetros. Sobre él se aplica un ajuste fino supervisado con LoRA de rango 16 (`lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05`) sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usa `train_on_inputs: True`, lo que implica que la pérdida se calcula también sobre los tokens de entrada, no solo sobre la respuesta.

Los hiperparámetros documentados son: `batch_size` 4, `learning_rate` 2e-4, 3 épocas, scheduler coseno con 0,5 ciclos, `warmup_ratio` 0,03, `max_grad_norm` 1,0, `weight_decay` 0,0 y semilla 88. El dataset de entrenamiento es `sanggusti/gsm8k-en-rft` en la revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`, con 914 filas y cobertura 0,914. No se documenta RLHF ni DPO; el método se etiqueta como RFT-SFT (LoRA).

## Capacidades

- Generación de texto y razonamiento aritmético sobre problemas de GSM8K en inglés.
- Resolución de problemas matemáticos de varios pasos (el scorer de evaluación es `numeric_match_locale` con temperatura 0,0 y máximo 2048 tokens).
- Capacidad multilingüe limitada por transferencia: el checkpoint se evalúa en indonesio (id), javanés (jv), minangkabau (min) y sundanés (su), aunque el entrenamiento es solo en inglés.
- No se documenta soporte de tool calling, function calling, modo thinking, visión, audio ni razonamiento agéntico multi-paso.
- Hereda las capacidades conversacionales del modelo base instruct, pero no se han validado ni documentado en esta model card.

## Casos de uso

- Investigación sobre transferencia cross-lingual en razonamiento aritmético: el checkpoint permite medir cómo un ajuste fino en inglés sobre GSM8K afecta al rendimiento en indonesio, javanés, minangkabau y sundanés, con particiones de evaluación fijadas (1319 ejemplos por idioma).
- Reproducción de experimentos de ajuste por preferencias: los hiperparámetros, la semilla (88), la revisión del dataset y la configuración de serie (`s01c_language_medium.yaml`) están documentados, lo que permite replicar el entrenamiento.
- Estudio de métodos LoRA en modelos pequeños: sirve para comparar el efecto de `lora_r`, `lora_alpha` y `train_on_inputs` sobre un modelo de 3B en una tarea acotada.
- Evaluación comparativa de checkpoints de una misma serie: al formar parte de una matriz de experimentos, se puede usar para contrastar variantes de idioma, método y semilla bajo el mismo pipeline de evaluación.
- Benchmark interno de razonamiento numérico: el scorer `numeric_match_locale` con decodificación determinista (temperatura 0,0) permite obtener métricas reproducibles en un entorno controlado.
- Docencia y formación en ajuste fino: por su tamaño (3B) y su licencia MIT, es un candidato manejable para demostrar pipelines de SFT con LoRA en entornos académicos.

## Benchmarks y rendimiento

Resultados publicados en la model card (scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %, n = 1319 por condición). La columna "Base" y "Delta" aparecen como "?" en la model card, por lo que no se dispone de la referencia del modelo base ni de la diferencia en puntos de precisión.

| Evaluacion | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | native, contrast base | 0,7498 [0,726; 0,772] | 1319 | ? | ? |
| id | English anchor, contrast base | 0,5997 [0,573; 0,626] | 1319 | ? | ? |
| jv | English anchor, contrast base | 0,2183 [0,197; 0,241] | 1319 | ? | ? |
| min | English anchor, contrast base | 0,2707 [0,247; 0,295] | 1319 | ? | ? |
| su | English anchor, contrast base | 0,2623 [0,239; 0,287] | 1319 | ? | ? |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 6,5 GB en safetensors, lo que sugiere pesos en precisión alta (posiblemente bf16/fp16 del modelo base de 3B más adaptadores), pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir del tamaño del repo.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el repo declara `library_name: transformers`, por lo que la vía natural es `transformers`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Llama-3.2-3B-Instruct + LoRA SFT) | 3B | No disponible | 0,7498 (n=1319) | MIT (segun model card) | Hugging Face, 127 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | No disponible | No disponible (delta "?" en la model card) | Llama 3.2 Community License | Hugging Face |
| Alternativas de 3B para GSM8K | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para acotar su alcance; no está pensado para producción.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo está ajustado sobre problemas aritméticos y puede degradarse fuera de ese dominio.
- Limitaciones de contexto e idioma: el entrenamiento es solo en inglés; el rendimiento en javanés (0,2183), minangkabau (0,2707) y sundanés (0,2623) es sustancialmente inferior al de inglés (0,7498), lo que refleja una transferencia limitada.
- Restricciones de licencia: la model card declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License; el uso comercial debe verificar el cumplimiento de ambas. Los metadatos de Hugging Face no exponen licencia.
- Caveats para producción: no hay documentación de cuantizaciones, latencia, throughput ni integraciones de despliegue; el checkpoint no ha pasado validaciones de seguridad ni de robustez.
- La evaluación reporta valores "?" para la referencia base y el delta, por lo que no se puede cuantificar la mejora atribuible al ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Datasets de evaluación citados:
  - https://huggingface.co/datasets/sanggusti/gsm8k-en
  - https://huggingface.co/datasets/sanggusti/gsm8k-id
  - https://huggingface.co/datasets/sanggusti/gsm8k-jv
  - https://huggingface.co/datasets/sanggusti/gsm8k-min
  - https://huggingface.co/datasets/sanggusti/gsm8k-su
