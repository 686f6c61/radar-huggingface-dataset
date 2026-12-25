# reaperdoesntknow/MoA-155M

## Resumen
MoA-155M es un modelo de generacion de texto en ingles de 155 millones de parametros publicado por el usuario reaperdoesntknow en Hugging Face, etiquetado como parte del portfolio "Convergent Intelligence LLC: Research Division" y asociado al framework propio Discrepancy Calculus (DISC). El modelo se distribuye bajo licencia Apache 2.0 y esta orientado a la generacion de texto, con fine-tuning aparente sobre los datasets TIGER-Lab/MathInstruct y yahma/alpaca-cleaned. La model card es practicamente una plantilla sin rellenar: no documenta arquitectura, datos de entrenamiento ni resultados.

Su relevancia es limitada y fundamentalmente experimental: se trata de un checkpoint pequeno (repo de 0.4 GB) sin likes ni documentacion tecnica verificable, y su interes principal para desarrolladores e investigadores radica en evaluar de forma critica las afirmaciones del framework DISC y su calidad real frente a modelos de tamano comparable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como transformers/`moa`, probable variante Mixture-of-Agents en entorno transformers; sin confirmar) |
| Parametros totales | 155 M (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato transformers, probablemente fp32/fp16/bf16; no confirmado) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de transformers (repo de 0.4 GB); no consta GGUF ni safetensors explicitos |

## Arquitectura y entrenamiento
La informacion disponible no documenta la arquitectura interna mas alla del tag `moa_metric` y la etiqueta de libreria `transformers`. El tag sugiere relacion con el concepto de Mixture-of-Agents o con una metrica propia del framework DISC ("Discrepancy Operator", "jump sets", "ghost imprinting" segun la propia model card), pero no hay especificacion de capas, atencion, embeddings ni objetivo de entrenamiento. Con 155 M de parametros y un repo de 0.4 GB, el modelo es compatible con un transformer pequeno en precision estandar, pero esto es una inferencia, no un dato confirmado.

Los unicos datos de entrenamiento mencionados son los datasets `TIGER-Lab/MathInstruct` y `yahma/alpaca-cleaned`, ambos en ingles. No se indica numero de tokens, composicion exacta, uso de RLHF/DPO, regimen de precision ni hiperparametros. La model card incluye enlaces a un documento de "Discrepancy Calculus" con DOI y a un paper de Lacoste et al. (2019) sobre impacto ambiental, este ultimo como referencia de la plantilla estandar de model card, no como parte del entrenamiento.

## Capacidades
- Generacion de texto basica en ingles.
- Fine-tuning aparente en instrucciones y matematicas por los datasets referenciados (`MathInstruct` y `alpaca-cleaned`).
- Compatible con `text-generation` de la libreria `transformers`.
- Tool calling: no documentado.
- Soporte de agentes o razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo de razonamiento explicito o thinking: no documentado.

## Casos de uso
- Experimentacion academica con el framework DISC: usar el checkpoint para reproducir o evaluar las metricas propias del autor (`moa_metric`) y comparar su comportamiento con un transformer pequeno estandar.
- Prototipado de pipelines de texto en local: por su tamano (155 M), cabe en CPU y GPUs modestas, lo que permite probar flujos de generacion en entornos sin aceleradores.
- Generacion de respuestas a instrucciones simples en ingles: util como baseline minimo en tareas de instruccion breve si su calidad se valida empiricamente.
- Ejercicios didacticos de fine-tuning: el modelo es lo suficientemente pequeno para enseñar tecnicas de ajuste y evaluacion en cursos o talleres.
- Comparacion de checkpoints en estudios de ablacion: usar MoA-155M como punto de control pequeno frente a modelos del mismo orden de magnitud.
- Analisis critico de model cards: sirve como caso de estudio sobre documentacion insuficiente y afirmaciones no verificadas en el ecosistema open source.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0.6 GB en fp32 y alrededor de 0.3-0.4 GB en fp16/bf16, calculado a partir de los 155 M de parametros y sin contar overhead de framework.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien cabe en CPU.
- Compatible con GPU consumer: si, en practicamente todas las de los ultimos años.
- Opciones de despliegue: `transformers` (nativo); no se ha confirmado soporte en vLLM, llama.cpp, Ollama o TGI por la ausencia de formato GGUF y de documentacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-155M | 155 M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| GPT-2 small | 124 M | 1024 tokens | benchmarks historicos conocidos | MIT | Hugging Face |
| SmolLM-135M | 135 M | hasta 2048 tokens en variantes | benchmarks publicados | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 500 M | hasta 32k tokens | benchmarks publicados | Apache 2.0 | Hugging Face |

La comparativa es solo estructural: no hay datos de rendimiento de MoA-155M para contrastar. Los modelos citados son alternativas habituales en este rango de tamano, con documentacion y benchmarks verificables.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; los datasets de origen (`alpaca-cleaned` y `MathInstruct`) tienen sesgos propios no evaluados.
- Riesgo de alucinacion: alto en modelos de 155 M sin evaluacion publicada; no hay datos que lo cuantifiquen.
- Limitaciones de idioma: solo se declara ingles.
- Licencia: Apache 2.0 permite uso comercial, pero es recomendable una revision legal dentro de un marco de responsabilidad de producto.
- Caveats para produccion: model card sin rellenar, sin ejemplos de uso ni codigo de inferencia; afirmaciones del framework DISC no verificadas de forma independiente; ausencia de formatos cuantizados listos para despliegue; falta de benchmarks y de informes de evaluacion de seguridad.

## Enlaces
- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-155M
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Documento Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Referencia citada: Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-As-Sc
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Dataset alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Paper de referencia de la plantilla: https://arxiv.org/abs/1910.09700
