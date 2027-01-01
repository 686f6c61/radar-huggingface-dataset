# suheeyoon/qwen3-8b-stage2-edn_features-20k-h200

## Resumen
`qwen3-8b-stage2-edn_features-20k-h200` es un ajuste fino supervisado (SFT) de segunda etapa de Qwen/Qwen3-8B, orientado a diseño de moleculas dentro del agente G2D-Mol en modo de revision `edn_features`. Lo publica el usuario suheeyoon y entrena sobre un conjunto privado de 20.000 grupos (53.663 rondas) durante 30 epocas con 8 GPU NVIDIA H200 y FSDP2.

El valor practico del repositorio no es un unico checkpoint, sino la trazabilidad completa del entrenamiento: exporta los 30 epochs a formato Hugging Face y verifica cada tensor contra los pesos de entrenamiento. Ademas incluye las metricas de evaluacion por epoca (Success@6 sobre validacion con 6 intentos) y los registros de generacion bajo `gen_eval/`.

Es relevante porque la evaluacion muestra degradacion respecto a los primeros epochs en el split out-of-distribution: la validacion alcanza su maximo en el epoch 23 (0.7483), mientras que `test_ood` cae hasta ~0.24-0.27 frente a ~0.31 en los primeros epochs. Esto invita a seleccionar checkpoint por metrica y no usarlo por defecto en problemas de quimica fuera de dominio.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (base Qwen3-8B; no disponible la arquitectura detallada en la informacion) |
| Parametros totales | 8B (segun nombre del modelo base; valor exacto no disponible) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (los pesos se publican en safetensors para transformers) |
| Idiomas soportados | no disponibles (el tag no restringe; la tarea es de generacion molecular) |
| Licencia | other (debe revisarse el texto en la pagina de HF; restricciones comerciales no disponibles) |
| Formato de pesos | safetensors (Hugging Face Transformers); 30 checkpoints exportados |

No se han incluido cabecera de cuantizacion (p. ej. GGUF). El repo ocupa 492.0 GB, lo que refleja los 30 exports.

## Arquitectura y entrenamiento
Se parte de Qwen/Qwen3-8B (decoder transformer causal) y se aplica SFT de segunda etapa para el modo `edn_features` del agente G2D-Mol. El conjunto de entrenamiento es `stage2_scatter_20k`: 20.000 grupos y 53.663 rondas, fuente privada `hanbum/g2d-mol-20k-h200`. Se entrenaron 30 epochs con semilla 42, sobre 8x NVIDIA H200 y FSDP2. Los datos de prompts/respuestas y la composicion exacta del dataset no se detallan; tampoco si se uso RLHF o DPO (no disponible). La innovacion practica es la exportacion por epoca y verificacion tensor a tensor contra pesos de entrenamiento, ademas de la exportacion de generaciones y logs de turnos.

La tarea es generacion iterativa con ocho intentos: Success@6 mide el exito de generacion en 6 intentos sobre conjuntos retenidos. La seleccion de mejor modelo usa `valset/gen/overall_success`, con maximo en epoch 23 (0.7483) y valores entre 0.7067 y 0.7483 en la mayoria de epocas tempranas; el rendimiento en `test_ood` se mueve entre 0.2433 y 0.3167. No hay detalles de innovaciones (decodificacion especulativa, atencion lineal, etc.) en la informacion.

## Capacidades
- Generacion de texto y razonamiento segun Qwen3-8B base.
- Diseño molecular en el loop del agente G2D-Mol (mode `edn_features`).
- Generacion iterativa con hasta 6 intentos evaluados por Success@6.
- Posible soporte multi-turno por tratarse de rondas (53.663 rondas en 20.000 grupos), aunque no se documenta en la model card.
- Capacidad de codificacion/function calling heredada del modelo base no documentada aqui.
- Multilingue: no disponible; no hay evidencia de idiomas soportados especificos.
- No se documenta thinking mode, vision ni audio en esta ficha.

## Casos de uso
- Generacion de candidatos de moleculas en pipelines de diseño in silico: usar como agente de generacion iterativa del G2D-Mol con hasta 6 intentos por grupo, monitorizando la tasa de exito (Success@6).
- Revision automatica de propuestas en modo `edn_features`: integrar en un flujo que compare caracteristicas extraidas y registre turnos para auditoria, usando `gen_eval/` como base de trazabilidad.
- Seleccion de checkpoint por metrica en produccion: desplegar un epoch concreto (p. ej. epoch 23 por validacion o epochs 2/11 presentan mejor `test_ood` de ~0.3133) en vez de usar `epoch_030/`.
- Prototipado de agentes de quimica multi-paso: el repo exporta 30 epocas y registros de turnos, util para estudiar estabilidad de generacion y deriva entre epocas durante el ajuste.
- Experimentos de dominio OOD: usar `test_ood` y los logs para diagnosticar perdida de generalizacion en condiciones fuera de distribucion (valores ~0.24-0.31).
- Generacion condicionada con prompts de diseño de farmacos: emplear el checkpoint SFT como modelo base para fine-tuning downstream o evaluacion comparativa frente a Qwen3-8B original.
- Reproduccion de entrenamiento/auditoria de pesos: los exports verificados permiten contrastar pesos y evaluar exactamente el comportamiento de cada epoch.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). La model card aporta unicamente Success@6 por epoch y split; se reproduce un extracto representativo:

| Epoch | valset | test_id | test_ood |
|---|---|---|---|
| 1 | 0.7217 | 0.7200 | 0.2933 |
| 2 | 0.7267 | 0.7244 | 0.3133 |
| 11 | 0.7283 | 0.6978 | 0.3133 |
| 20 | 0.7433 | 0.7233 | 0.3100 |
| 23 | 0.7483 | 0.7056 | 0.3167 |
| 29 | 0.7117 | 0.7322 | 0.2900 |
| 30 | 0.7067 | 0.7289 | 0.2633 |

Los mejores por columna segun la tabla visible: valset 0.7483 (epoch 23), test_id 0.7322 (epoch 29), test_ood 0.3167 (epochs 23 y 24). El mejor "overall" queda registrado en `best.json` (campo mostrado como None en el texto).

## Requisitos de hardware
- VRAM estimada: no disponible; para un 8B en bf16 se suele requerir ~16 GB de pesos mas buffers, pero el repo de 30 checkpoints ocupa 492.0 GB en disco. El entrenamiento uso 8x NVIDIA H200 con FSDP2.
- GPU recomendadas: H200 (entrenamiento); no se proporcionan recomendaciones de inferencia. Por tamano de modelo, una GPU con >=24 GB admite carga en bf16/fp16 (valor no confirmado en la card).
- ¿Cabe en consumer GPU? No disponible en la informacion; el repo no publica cuantizaciones.
- Opciones de despliegue: `transformers` (con AutoModelForCausalLM/AutoTokenizer, subfolder por epoch); vLLM, llama.cpp, Ollama o TGI no están documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. No hay modelos comparables identificados en la informacion; el propio Qwen/Qwen3-8B base es referencia, pero no se ofrecen metricas comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-8B SFT G2D-Mol) | ~8B | no disponible | Success@6 valset hasta 0.7483 | other | HF |
| Qwen/Qwen3-8B | ~8B | no disponible | no disponible en esta informacion | no disponible | HF |
| Alternativas de la misma tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- `test_ood` bajo (~0.24-0.31) y grave en epochs tardios: `epoch_030/` no debe usarse por defecto; el mejor valset es epoch 23 y los mejores OOD son epochs 23/24, mientras que epoch 12 cae a 0.2633.
- Fuerte caida de validacion en epochs 8-18; existe deriva por sobre-entrenamiento (30 epochs) y seleccion por metrica.
- Licencia "other": revisar terminos antes de uso comercial y redistribucion; no disponible el detalle.
- Dataset privado (`hanbum/g2d-mol-20k-h200`): no es reproducible externamente; composicion, filtros y posibles sesgos quimicos no verificables.
- No se documentan idiomas ni eval de seguridad; el riesgo de alucinacion en moleculas y de salidas no sintetizables es relevante.
- Tiqueo de datos: la model card no aclara prompts, formato de respuesta ni si se aplicaron politicas de RLHF/DPO; en produccion conviene validar con evaluador externo.
- Repo muy grande (492 GB por los 30 epochs); descarga selectiva por subfolder recomendada.
- No se documenta cuantizacion ni entorno de despliegue (vLLM/llama.cpp/etc.); no inventar rendimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/suheeyoon/qwen3-8b-stage2-edn_features-20k-h200
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset (privado): `hanbum/g2d-mol-20k-h200` (no disponible URL publica)
- Paper, blog, repositorio o demo: no disponibles en la informacion.
