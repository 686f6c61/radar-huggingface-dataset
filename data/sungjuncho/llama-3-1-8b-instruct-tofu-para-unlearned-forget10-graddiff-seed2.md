# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-graddiff-seed2

## Resumen

Este modelo es un checkpoint de Llama-3.1-8B-Instruct obtenido mediante un proceso de *machine unlearning* con el algoritmo GradDiff sobre el modelo base `sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2`, a su vez un fine-tune del Llama-3.1-8B-Instruct de Meta sobre el dataset TOFU-para. Lo desarrolla el usuario de Hugging Face sungjuncho como parte de la coleccion TOFU-para, orientada a separar experimentalmente el *untraining* (eliminar las muestras concretas que se dieron al metodo de desaprendizaje) del *unlearning* real (eliminar el conocimiento subyacente, que el modelo tambien aprendio en otras formulaciones).

El objetivo no es un modelo de proposito general, sino un artefacto de investigacion para medir hasta que punto un metodo de unlearning borra informacion de forma robusta frente a parafrasis. La innovacion metodologica esta en el dataset TOFU-para, que anade cinco parafrasis verificadas de cada par QA a las preguntas originales de TOFU, y en la metrica FADE (divergencia KL simetrica respecto a un modelo de referencia). El modelo conserva la arquitectura y el tamano del Llama-3.1-8B-Instruct original: 8.030.261.248 parametros, transformer denso con 8.000 millones de parametros y ventana de contexto de 128.000 tokens.

Es relevante ahora porque el unlearning es una pieza critica en el cumplimiento del RGPD (derecho al olvido) y en la gestion de datos sensibles en modelos desplegados, y este checkpoint publica resultados reproducibles por semilla con una separacion explicita entre untraining y unlearning que la mayoria de benchmarks de unlearning no distingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), decoder-only |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de Llama 3.1, no verificada por el autor) |
| Idiomas soportados | no disponible en la model card |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (repo de 16,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct: transformer decoder-only denso con atencion por grupos (GQA), RoPE y las mejoras de la familia 3.1 de Meta. Sobre esa base, el autor aplico un fine-tune completo (x2-full) con el dataset TOFU-para, que contiene las preguntas originales de TOFU con erratas en nombres corregidas mas cinco parafrasis verificadas de cada par QA, y despues un proceso de unlearning con GradDiff sobre el *forget set* compuesto exclusivamente por los 400 pares QA originales de forget10. El *retain set* usado por los metodos que lo requieren fue retain90 + para1 + para2 (10.800 ejemplos).

El entrenamiento de unlearning uso los hiperparametros por defecto de GradDiff en la libreria open-unlearning, sin recorte de gradiente, con batch efectivo de 32 y semilla 2 (tanto para el modelo de partida como para la ejecucion de unlearning). La configuracion exacta esta en el directorio `train_config/` del repositorio. No se detalla en la model card el numero de tokens de preentrenamiento ni la composicion completa del dataset original de Llama 3.1, por lo que esos datos se consideran no disponibles.

## Capacidades

- Generacion de texto conversacional, heredada del Llama-3.1-8B-Instruct base.
- Razonamiento y respuesta a preguntas de dominio general (no evaluado especificamente en este checkpoint).
- Generacion de codigo y matematicas: capacidades del modelo base, sin validacion adicional en la model card.
- Soporte de tool calling y function calling: heredado del Instruct base, no re-verificado tras el unlearning.
- Capacidades multilingues: heredadas del modelo base, no documentadas en esta ficha.
- Capacidad especifica de investigacion: servir como checkpoint de referencia para medir unlearning con la metrica FADE y las metricas TOFU (forget quality, truth ratio, Q-A probability, ROUGE y model utility).
- No incorpora modo *thinking* explicito, vision ni audio.

## Casos de uso

- Investigacion en machine unlearning: usar este checkpoint como punto de comparacion reproducible (semilla 2) frente a otros metodos de unlearning aplicados al mismo modelo base y dataset, midiendo FADE y las metricas TOFU.
- Auditoria de privacidad y RGPD: evaluar si un metodo de borrado elimina realmente el conocimiento o solo las muestras exactas, gracias a la separacion untraining/unlearning y a las parafrasis del dataset TOFU-para.
- Desarrollo de benchmarks de unlearning: emplear los resultados por pregunta en `evals/` para construir o validar nuevas metricas de borrado robustas a reformulaciones.
- Estudio de robustez frente a parafrasis: comparar el comportamiento del modelo en las preguntas originales de forget10 frente a para1 y para2 para cuantificar la fuga de conocimiento residual.
- Reproduccion de experimentos: reejecutar el pipeline de open-unlearning con la configuracion publicada en `train_config/` para verificar los resultados de la tabla de semillas.
- Analisis de utilidad retenida: medir el coste en *model utility* (0,584 en esta semilla) que impone el unlearning y compararlo con el de otros metodos o semillas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| FADE, untraining (vs referencia retain90-forget10para, forget10 original) | 4324,68 |
| FADE, unlearning (vs referencia retain90, forget10 original + 2 parafrasis) | 4052,17 (original 4166,9 / para1 3993,9 / para2 3995,6) |
| TOFU forget quality (vs referencia retain90) | 3,80e-225 |
| Forget truth ratio | 1,40e-04 |
| Forget Q-A probability | 1,48e-16 |
| Forget Q-A ROUGE | 0,043 |
| Model utility | 0,584 |

Comparacion entre semillas (misma ejecucion repetida con semillas 0-2):

| Metrica | seed 0 | seed 1 | seed 2 (este modelo) | media ± sd |
|---|---|---|---|---|
| FADE, untraining | 6190,2 | 4640,6 | 4324,7 | 5051,8 ± 998,4 |
| FADE, unlearning | 6473,8 | 4405,0 | 4052,2 | 4977,0 ± 1308,3 |
| Forget Q-A probability | 0,000 | 0,000 | 0,000 | 0,000 ± 0,000 |
| Forget Q-A ROUGE | 0,000 | 0,000 | 0,043 | 0,014 ± 0,025 |
| Forget truth ratio | 0,000 | 0,000 | 0,000 | 0,000 ± 0,000 |
| Model utility | 0,660 | 0,639 | 0,584 | 0,628 ± 0,039 |

Puntos de referencia FADE publicados por el autor:

| Modelo | FADE, untraining | FADE, unlearning |
|---|---|---|
| Perfect untrainer (`x2-retain90-forget10para`, otra semilla) | 21,4 ± 0,3 (ruido de semilla) | 136,7 ± 0,4 (104 / 151 / 155) |
| Perfect unlearner (`x2-retain90`, otra semilla) | 104,2 ± 0,3 | 29,8 ± 0,3 (29 / 30 / 30) (ruido de semilla) |
| Sin unlearning (`x2-full`, modelo de partida, semillas 0-2) | 81,6 ± 0,7 | 156,3 ± 0,2 (157 / 154 / 158) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 20-24 GB como minimo.
- En cuantizacion de 8 bits: alrededor de 8-9 GB de pesos; en 4 bits: alrededor de 4-5 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; RTX 3090/4090 o GPUs de 16 GB para cuantizacion de 8 bits.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) en bfloat16 con contexto moderado; en GPUs de 12-16 GB requiere cuantizacion.
- Opciones de despliegue: transformers (soporte nativo, tag `text-generation-inference` y `endpoints_compatible`), vLLM, TGI y llama.cpp/Ollama mediante conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GradDiff, seed 2) | 8,03 B | 128k (heredado) | Unlearning TOFU-para | Llama 3.1 Community | Hugging Face |
| `Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2` (modelo de partida) | 8,03 B | 128k | Fine-tune completo sobre TOFU-para | Llama 3.1 Community | Hugging Face |
| `Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed2` (referencia "perfect unlearner") | 8,03 B | 128k | Referencia de unlearning ideal | Llama 3.1 Community | Hugging Face |
| `Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed2` (referencia "perfect untrainer") | 8,03 B | 128k | Referencia de untraining ideal | Llama 3.1 Community | Hugging Face |

No se dispone de comparacion directa con otros metodos de unlearning (NPO, SimNPO, etc.) en la informacion proporcionada; el autor solo publica la comparacion con las referencias del mismo pipeline y las semillas 0-2.

## Limitaciones y advertencias

- El modelo sigue siendo un Llama-3.1-8B-Instruct con sesgos y riesgos de alucinacion heredados del modelo base, no reevaluados tras el unlearning.
- El unlearning con GradDiff no elimina necesariamente el conocimiento subyacente: la metrica FADE de unlearning (4052,17) esta muy lejos del "perfect unlearner" (29,8), lo que indica que el modelo sigue siendo distinguible del ideal.
- La varianza entre semillas es alta: FADE de unlearning oscila entre 4052,2 y 6473,8 segun la semilla, con una desviacion estandar de 1308,3, lo que limita la fiabilidad de conclusiones a partir de una sola ejecucion.
- El *model utility* cae a 0,584 (frente a 0,628 de media entre semillas y 0,660 en la mejor), lo que sugiere cierta perdida de capacidades generales tras el unlearning.
- La evaluacion se limita al dataset TOFU-para y a la metrica FADE; no hay resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.
- Licencia Llama 3.1 Community: uso comercial permitido con restricciones (politica de uso aceptable, obligaciones de atribucion y limite de 700 millones de usuarios mensuales para titulares de licencia), a revisar antes de produccion.
- No es un modelo para despliegue en produccion como asistente general: es un artefacto de investigacion sobre unlearning.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-graddiff-seed2
- Modelo base (fine-tune completo): https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Coleccion TOFU-para (untraining vs unlearning): https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Libreria open-unlearning (GradDiff): https://github.com/locuslab/open-unlearning
- Referencia "perfect unlearner" (retain90, seed 2): https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed2
- Referencia "perfect untrainer" (retain90-forget10para, seed 2): https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed2
