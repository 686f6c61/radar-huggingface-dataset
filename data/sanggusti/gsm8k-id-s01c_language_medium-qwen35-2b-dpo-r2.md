# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r2

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r2` es un checkpoint de ajuste por preferencias (DPO con funcion de perdida sigmoid) publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio interno de "native-preference-tuning" (configuracion de serie `s01c_language_medium`) orientado a mejorar el razonamiento aritmetico en indonesio en un escenario de recursos limitados, con semilla 22.

El modelo se ha entrenado con LoRA (rango 16, alpha 32, modulos lineales) sobre un conjunto de datos de pares de preferencia derivado de GSM8K en indonesio (`sanggusti/gsm8k-id-rft-pairs`, 388 filas). Los resultados declarados por el autor muestran una mejora de +3,71 puntos de exactitud en indonesio (0,6990 frente a 0,6619 del modelo base) y de +1,52 puntos en ingles (0,8059 frente a 0,7908), evaluados con un scorer de coincidencia numerica sensible a la configuracion regional.

Es relevante porque documenta de forma reproducible un flujo completo de ajuste de preferencias para un idioma de bajos recursos sobre un modelo de 2 B, con los parametros de entrenamiento, las revisiones del dataset y los intervalos de confianza de Wilson explicitados. El autor lo etiqueta como artefacto de investigacion, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo `qwen3_5_text`) con adaptacion LoRA; detalles internos de la arquitectura base no disponibles |
| Parametros totales | 2 B segun el modelo base (Qwen/Qwen3.5-2B); no disponible el recuento verificado |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | indonesio (`id`) como idioma de entrenamiento; evaluacion de regresion en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers); tamano del repositorio: 3,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de la familia Qwen3.5 (tipo de modelo `qwen3_5_text`), con un total de 2 B de parametros. El checkpoint no vuelve a entrenar los pesos completos: aplica LoRA sobre modulos lineales concretos (`down_proj`, `q_proj`, `gate_proj`, `k_proj`, `o_proj`, `up_proj`, `v_proj` y las proyecciones de estado y compuerta `in_proj_qkv`, `in_proj_b`, `in_proj_z`, `in_proj_a`). El entrenamiento emplea DPO con perdida de tipo sigmoid, beta 0,1, rango LoRA 16 y alpha 32, con dropout 0,05, tasa de aprendizaje 5e-6, planificador coseno, calentamiento del 3 %, 3 epocas, `batch_size` 4 con acumulacion de gradiente de 4 pasos, `max_grad_norm` 1,0, `train_on_inputs` activado y truncado por el final (`keep_end`) con longitud maxima de 3072 tokens.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-id-rft-pairs` en su revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`, con 388 filas y una cobertura declarada de 0,388. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron etapas previas de SFT o RLHF adicionales. El autor documenta una linea de linaje con la configuracion de serie, las revisiones fijadas de los datasets, las exportaciones de evaluacion y un registro de experimentos, lo que facilita la reproducibilidad.

## Capacidades

- Generacion de texto conversacional en indonesio, con interfaces de chat (`conversational`).
- Razonamiento aritmetico de tipo GSM8K, evaluado con coincidencia numerica sensible a la configuracion regional (`numeric_match_locale`).
- Redaccion y resolucion de problemas matematicos en indonesio con cadenas de razonamiento, dado que el dataset de preferencias se deriva de GSM8K en ese idioma.
- Mantenimiento de contexto multi-turno hasta 3072 tokens en el regimen de entrenamiento (la ventana nominal del modelo base no se detalla).
- Capacidades generales heredadas del modelo base Qwen3.5-2B (generacion de codigo, instrucciones, tool calling y agentes): no disponible su confirmacion especifica para este checkpoint en la informacion disponible.
- Capacidades multilingues mas alla de indonesio e ingles: no disponible; el checkpoint puede degradar otros idiomas por el ajuste LoRA sobre un unico idioma.

## Casos de uso

- Tutoria de matematicas de educacion primaria en indonesio: el checkpoint mejora la exactitud en GSM8K en indonesio (+3,71 puntos), por lo que es adecuado para prototipos de asistente que resuelva problemas de aritmetica de varios pasos y explique el procedimiento.
- Evaluacion de investigacion sobre metodo de preferencias: sirve como referencia reproducible (semilla 22, revision del dataset fijada, intervalos de Wilson publicados) para comparar DPO sigmoid frente a otras variantes en un idioma de bajos recursos.
- Ajuste de la cadena de rescoring en pipelines de QA numerico: el scorer `numeric_match_locale` permite integrar el checkpoint como generador candidato y verificar respuestas por coincidencia numerica normalizada para la configuracion regional indonesia.
- Generacion de datos sinteticos de razonamiento en indonesio: el checkpoint puede producir justificaciones paso a paso que alimenten un siguiente ciclo de destilacion o de RL, al estar entrenado ya con pares de preferencia de ese dominio.
- Base para experimentos de chatbot en indonesio con presupuesto de GPU minimo: con 2 B de parametros y pesos en safetensors, cabe en tarjetas de consumo para pruebas de investigacion y conversaciones cortas.
- Comparativa de regresion de idioma: la evaluacion en ingles (+1,52 puntos) permite medir el impacto de un ajuste solo en indonesio sobre el rendimiento en otro idioma, util para metodologias de ajuste que quieren evitar el olvido catastrofico.

## Benchmarks y rendimiento

Evaluacion declarada por el autor: scorer `numeric_match_locale`, decodificacion con temperatura 0,0, `max_tokens` 2048, intervalos de Wilson al 95 % sobre n = 1319 muestras por condicion. El delta es la diferencia en puntos de exactitud frente al modelo base fijado y evaluado en la misma particion.

| Benchmark | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| GSM8K (en) | regresion en ingles, checkpoint DPO | 0,8059 [0,784; 0,826] | 1319 | 0,7908 | +1,52 |
| GSM8K (id) | checkpoint DPO sigmoid nativo | 0,6990 [0,674; 0,723] | 1319 | 0,6619 | +3,71 |

Datos de evaluacion: `sanggusti/gsm8k-en@675872dd` y `sanggusti/gsm8k-id@4123fdb5`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el recuento de 2 B de parametros del modelo base y el tamano del repositorio (3,9 GB, que incluye pesos y posibles artefactos de adaptador) son las unicas referencias publicadas. El autor no infiere repertorio de cuantizacion ni picos de memoria.
- GPU recomendadas: no disponible en la informacion del autor. Por tamano de modelo base (2 B), las opciones habituales de inferencia serian tarjetas de consumo con 8-12 GB, pero esta extrapolacion no esta verificada por el autor.
- Cabe en GPU de consumo: no disponible; no se publican variantes GGUF ni cuantizadas.
- Opciones de despliegue: transformers (libreria declarada), con compatibilidad marcada con endpoints (`endpoints_compatible`). No se documentan recetas de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r2 | 2 B (base Qwen3.5-2B) | no disponible (entrenamiento 3072) | GSM8K id 0,6990; GSM8K en 0,8059 | MIT | Hugging Face, 92 descargas |
| Qwen/Qwen3.5-2B (base) | 2 B | no disponible | GSM8K id 0,6619; GSM8K en 0,7908 | no disponible en esta ficha | Hugging Face |
| Otros checkpoints del estudio (s01c_language_medium) | 2 B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor lo declara explicitamente como artefacto de investigacion; no esta validado para uso en produccion.
- El conjunto de entrenamiento es pequeno (388 filas, cobertura 0,388 del dataset de pares), por lo que la mejora puede ser fragil fuera de la distribucion de GSM8K en indonesio.
- El entrenamiento se realizo con `train_on_inputs=True`, lo que puede afectar a la forma de las respuestas generadas y a la consistencia del formato de chat.
- Riesgo de alucinacion y de deriva en otros idiomas: el ajuste LoRA se centro en indonesio y la evaluacion mas alla de ingles e indonesio no esta documentada.
- La ventana de contexto efectiva es la del modelo base, que no se detalla; el limite de 3072 tokens corresponde al regimen de entrenamiento, no necesariamente a la inferencia.
- No se publican sesgos conocidos, evaluaciones de seguridad ni resultados de benchmarks generales.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Algunas rutas y configuraciones citadas en la model card (`configs/series/...`, `docs/experiments.md`, `logs/...`) pueden no estar incluidas en el repositorio de Hugging Face, solo referenciadas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs (revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`)
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `675872dd`)
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id (revision `4123fdb5`)
