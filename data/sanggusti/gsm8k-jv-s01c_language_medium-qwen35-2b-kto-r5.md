# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r5

## Resumen

El modelo `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r5` es un checkpoint de ajuste fino derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti dentro de un estudio de ajuste por preferencias nativo (serie `s01c_language_medium`, seed 55). El ajuste emplea KTO (Kahneman-Tversky Optimization) mediante LoRA sobre el modelo base, con el objetivo de mejorar el rendimiento en razonamiento aritmetico en javanes (`jv`), un idioma de bajos recursos, usando pares de preferencia generados a partir de GSM8K traducido al javanes.

El modelo resuelve un problema concreto de investigacion: medir cuanto puede mejorar un modelo pequeno (2B) en una tarea de matematicas de nivel escolar en un idioma de bajos recursos mediante tecnicas de preference tuning, sin degradar el rendimiento en ingles. Es relevante para la comunidad de NLP de bajos recursos porque documenta de forma reproducible la receta (datos, hiperparametros, evaluacion con intervalos de Wilson) y muestra una mejora de +3,11 puntos en javanes frente a una regresion minima de +0,30 en ingles.

Se trata de un artefacto de investigacion, no de un modelo listo para produccion: el autor lo etiqueta explicitamente como "research artifact". El repositorio ocupa 3,9 GB y se distribuye en formato safetensors bajo arquitectura `qwen3_5_text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento no esta verificado; no se debe inferir del tamano del repo) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanes (`jv`) como idioma objetivo de ajuste; ingles (`en`) evaluado como referencia de regresion |
| Licencia | MIT (segun la model card; el campo de licencia de Hugging Face figura como no disponible) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 3,9 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | KTO con LoRA (r=16, alpha=32, dropout=0,05, all-linear) |
| Dataset de entrenamiento | sanggusti/gsm8k-jv-rft-pairs (325 filas, revision 0aacaf1a) |
| Descargas / likes | 42 / 0 |
| Fecha de creacion | 2026-12-10 |
| Ultima actualizacion | 2026-12-16 |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con tag de arquitectura `qwen3_5_text`. Sobre ese modelo base se aplica un ajuste LoRA con rango 16, alpha 32 y dropout 0,05, entrenando todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los modulos de proyeccion de entrada `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`). El metodo de optimizacion es KTO (Kahneman-Tversky Optimization), una variante de preference tuning que trabaja con senales binarias de deseabilidad en lugar de pares comparativos.

Los hiperparametros documentados son: learning rate 5e-06, batch size 4 (per_device 2 con acumulacion de gradiente 2), 3 epocas, scheduler coseno con warmup ratio 0,03 y 0,5 ciclos, `max_length` 3072, `beta` 0,1, `max_grad_norm` 1,0 y `train_on_inputs` activado. El dataset de entrenamiento es `sanggusti/gsm8k-jv-rft-pairs` (325 filas, cobertura 0,325), generado a partir de GSM8K traducido al javanes mediante rejection fine-tuning (RFT). No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de esa referencia.

## Capacidades

- Generacion de texto en javanes e ingles, con foco en razonamiento aritmetico de nivel escolar (GSM8K).
- Resolucion de problemas matematicos de varios pasos, evaluada con el scorer `numeric_match_locale` a temperatura 0,0 y maximo de 2048 tokens de generacion.
- Capacidad multilingue limitada: el ajuste se realiza sobre javanes, pero se preserva el rendimiento en ingles (regresion de +0,30 puntos, practicamente nula).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).
- No se documentan capacidades de codigo ni de generacion estructurada.

## Casos de uso

- Investigacion en NLP de bajos recursos: el checkpoint sirve como punto de comparacion reproducible para estudiar el efecto de KTO con LoRA sobre un modelo de 2B en un idioma de bajos recursos, con datos, hiperparametros y evaluacion publicados.
- Evaluacion de tecnicas de preference tuning: permite replicar el experimento `s01c_language_medium` y comparar KTO frente a otras variantes (DPO, ORPO) sobre el mismo modelo base y dataset.
- Razonamiento aritmetico en javanes para educacion: el modelo puede resolver problemas de matematicas de nivel escolar en javanes, aunque con una precision del 26,61 % que lo hace adecuado solo para prototipos y no para uso educativo real.
- Generacion de datos sinteticos en javanes: puede usarse como generador de borradores de soluciones matematicas que luego se filtran o se usan como datos de entrenamiento en pipelines de RFT.
- Estudio de regresion multilingue: el checkpoint permite medir cuanto degrada (o no) el ajuste en un idioma de bajos recursos el rendimiento en ingles del modelo base, con datos de evaluacion publicados (1319 ejemplos en cada condicion).
- Base para ajustes posteriores: al ser un LoRA sobre Qwen3.5-2B con licencia MIT, puede servir como punto de partida para experimentos adicionales de ajuste en javanes u otros idiomas indonesios.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0,0, maximo 2048 tokens. Intervalos de confianza de Wilson al 95 %. La referencia base es el modelo base evaluado en el mismo split; delta es la diferencia en puntos de precision.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7938 [0,771; 0,815] | 1319 | 0,7908 | +0,30 | sanggusti/gsm8k-en@7b1298ef |
| jv | Checkpoint KTO nativo | 0,2661 [0,243; 0,291] | 1319 | 0,2350 | +3,11 | sanggusti/gsm8k-jv@2b92d78b |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros no esta confirmado y el autor advierte explicitamente de no inferir tamano de pesos ni VRAM a partir del tamano del repositorio (3,9 GB, que incluye pesos del modelo base y adaptadores).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; no se puede confirmar sin conocer el recuento real de parametros.
- Opciones de despliegue: el modelo usa la libreria `transformers` y el pipeline `text-generation`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: no hay benchmarks publicados de alternativas en la informacion proporcionada y el recuento de parametros del propio modelo no esta verificado. Como referencia estructural, el modelo se compara internamente con su base `Qwen/Qwen3.5-2B` en la tabla de evaluacion (delta de +3,11 puntos en javanes y +0,30 en ingles). No disponible para comparativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo etiqueta explicitamente como "research artifact; see the study reports for scope". No esta pensado para produccion.
- Precision baja en javanes: 26,61 % en GSM8K-jv, insuficiente para aplicaciones reales de resolucion de problemas matematicos.
- Riesgo de alucinacion: no se documenta evaluacion especifica de alucinacion; el modelo es un ajuste de preferencias sobre un base de 2B, con capacidad limitada de razonamiento.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: la ventana de contexto no esta documentada; el entrenamiento uso `max_length` 3072 y el ajuste se limita a javanes e ingles.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar la licencia del modelo base Qwen3.5-2B antes de uso comercial.
- Sin datos de cuantizacion ni de despliegue en produccion: no se documentan formatos GGUF ni recetas de inferencia optimizada.
- Descargas y likes muy bajos (42 y 0), lo que sugiere un uso limitado y poca validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
