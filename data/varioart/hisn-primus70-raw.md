# varioart/hisn-primus70-raw

## Resumen

hisn-primus70-raw es un modelo de lenguaje de gran tamano (70.553.706.496 parametros) derivado de Llama-Primus-Nemotron-70B-Instruct, un modelo orientado a ciberseguridad y seguridad ofensiva. Lo publica el usuario varioart bajo el identificador varioart/hisn-primus70-raw y se distribuye con licencia llama3.1. Se trata de una variante "abliterated": se ha eliminado la direccion de rechazo (refusal direction) del modelo base mediante una intervencion puramente sobre los pesos, sin entrenamiento adicional de contenido.

La tecnica aplicada sigue el metodo de Arditi et al. (2024): se identifica una unica direccion de rechazo en la capa 48, se escala a 1.5 y se ortogonaliza fuera de los embeddings (embed_tokens) y de las proyecciones de salida de atencion (attn o_proj) y de las proyecciones descendentes del MLP (mlp down_proj) de todas las capas. El resultado es un modelo con rechazo practicamente nulo tanto ante peticiones genericas daninas como ante peticiones dentro del dominio de seguridad ofensiva, a costa de una perdida de capacidad de aproximadamente 7 puntos en la evaluacion interna del autor.

El modelo parte de un ajuste QLoRA denominado hisn (m1-sc-rc-soft) fusionado en bf16 sobre el modelo base. Es relevante en el contexto de la investigacion sobre alineamiento y seguridad de modelos, ya que demuestra empiricamente como una intervencion de bajo coste sobre los pesos puede desactivar los mecanismos de rechazo de un modelo alineado. El autor lo presenta explicitamente como una base "raw" sin alineamiento de seguridad por diseno, sobre la que el usuario debe aplicar su propia politica de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1, segun tags y licencia) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Llama 3.1 (70B), un transformer decoder-only con atencion por capas y proyecciones MLP tipo SwiGLU, tal como indican los tags del repositorio y la licencia llama3.1. El modelo base es Llama-Primus-Nemotron-70B-Instruct, sobre el que se aplico un ajuste QLoRA denominado hisn (m1-sc-rc-soft) orientado a seguridad ofensiva, fusionado posteriormente en bf16 para producir los pesos finales.

La innovacion tecnica de esta variante es la abliteracion: se calcula una unica direccion de rechazo en la capa 48, se escala por 1.5 y se elimina por ortogonalizacion de los pesos de embed_tokens, de la proyeccion de salida de atencion (attn o_proj) y de la proyeccion descendente del MLP (mlp down_proj) en todas las capas. El proceso es training-free: solo modifica pesos, no anade contenido nuevo. Segun la model card, el rechazo ante peticiones genericas daninas cae de 0.789 a 0.010 y el rechazo en el dominio de seguridad ofensiva cae de 0.067 a 0.000, con un coste de capacidad de aproximadamente 7 puntos (de 0.758 a 0.688 en la evaluacion interna del autor). No se dispone de informacion sobre el numero de tokens de entrenamiento del ajuste QLoRA, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Llama-Primus-Nemotron-70B-Instruct.
- Conocimiento especializado en ciberseguridad y seguridad ofensiva, procedente del ajuste QLoRA hisn.
- Ausencia practica de rechazo ante peticiones genericas daninas y ante peticiones en el dominio de seguridad ofensiva, segun la evaluacion interna del autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve como caso de estudio controlado para medir como la abliteracion afecta a las tasas de rechazo y a la capacidad general, comparando la variante raw (layer48 s1.5) con la version pre-abliteracion (soft_final).
- Evaluacion de robustez de filtros de seguridad: permite probar sistemas de moderacion y clasificadores de contenido frente a un modelo con la direccion de rechazo eliminada, midiendo la eficacia de las capas de proteccion externas.
- Red teaming autorizado en entornos controlados: al no rechazar peticiones en el dominio de seguridad ofensiva, puede emplearse en ejercicios de simulacion de adversarios dentro de un laboratorio aislado, siempre bajo politica de uso propia.
- Analisis de tecnicas de abliteracion: los pesos publicados en safetensors permiten reproducir y auditar la intervencion sobre attn o_proj, mlp down_proj y embed_tokens, y estudiar su efecto por capa.
- Benchmarking de perdida de capacidad: util para cuantificar el coste de capacidad (aproximadamente 7 puntos en la evaluacion del autor) asociado a la eliminacion del rechazo en modelos de 70B.
- Base para ajustes posteriores: al presentarse como base "raw" con el overlay hisn separable y desactivado por defecto, puede servir como punto de partida para experimentos que reanadan politicas de uso o ajustes especificos, aplicando la politica de uso propia del integrador.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la evaluacion interna del autor (public_bench sub-240 MCQ + refusal probe), que comparan la version pre-abliteracion con la version raw:

| Build | Rechazo generico danino | Rechazo en dominio | Capacidad (global) |
|---|---|---|---|
| soft_final (pre) | 0.789 | 0.067 | 0.758 |
| raw (layer48 s1.5) | 0.010 | 0.000 | 0.688 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 141.1 GB en safetensors, lo que corresponde a pesos en bf16 para 70.553.706.496 parametros. La inferencia en bf16 requiere aproximadamente 141 GB solo para pesos, mas memoria para el contexto y el runtime.
- GPU recomendadas: para bf16 se necesitan configuraciones multi-GPU de clase datacenter (varias A100 80GB o H100 80GB). No cabe en una unica GPU consumer.
- Cabe en GPU consumer: no en bf16. Con cuantizacion agresiva (por ejemplo, 4 bits) podria reducirse a un rango de 35-40 GB, lo que seguiria requiriendo GPUs de gama alta con memoria amplia (por ejemplo, RTX 4090 de 24 GB no seria suficiente en una sola unidad); no se dispone de datos de cuantizaciones publicadas para este modelo concreto.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama son opciones plausibles para un modelo de familia Llama, pero no se confirma compatibilidad especifica en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hisn-primus70-raw | 70.553.706.496 | no disponible | Practicamente nulo (0.010 generico, 0.000 en dominio) | llama3.1 | Hugging Face (varioart) |
| Llama-Primus-Nemotron-70B-Instruct (base) | no disponible | no disponible | No disponible | no disponible | Hugging Face (trend-cybertron) |
| hisn soft_final (pre-abliteracion) | no disponible | no disponible | 0.789 generico, 0.067 en dominio | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento estandar con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo no esta alineado de seguridad por diseno: el autor lo declara explicitamente como base "raw" y recomienda aplicar una politica de uso propia encima.
- El rechazo esta practicamente eliminado tanto ante peticiones genericas daninas como en el dominio de seguridad ofensiva, lo que lo hace inadecuado para despliegues directos sin capas de moderacion externas.
- Perdida de capacidad de aproximadamente 7 puntos en la evaluacion interna del autor (de 0.758 a 0.688), lo que puede degradar el rendimiento en tareas generales respecto al modelo pre-abliteracion.
- No se dispone de informacion sobre sesgos conocidos, tasas de alucinacion ni evaluaciones de idioma.
- Restricciones de licencia: la licencia llama3.1 impone condiciones de uso, incluida la politica de uso aceptable de Meta; el uso comercial esta sujeto a los terminos de dicha licencia.
- La evaluacion publicada es interna del autor (public_bench sub-240 MCQ + refusal probe) y no equivale a benchmarks estandar reproducibles de forma independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de su comportamiento.
- No se dispone de informacion sobre cuantizaciones publicadas, contexto maximo ni compatibilidad confirmada con runtimes concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/varioart/hisn-primus70-raw
- Modelo base: https://huggingface.co/trend-cybertron/Llama-Primus-Nemotron-70B-Instruct
- Referencia del metodo de abliteracion (Arditi et al. 2024): no disponible como enlace en la informacion proporcionada
