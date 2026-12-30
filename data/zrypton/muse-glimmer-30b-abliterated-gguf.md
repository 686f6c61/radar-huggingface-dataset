# zrypton/Muse-Glimmer-30B-abliterated-GGUF

## Resumen

Muse-Glimmer-30B-abliterated-GGUF es la distribucion cuantizada en formato GGUF del modelo zrypton/Muse-Glimmer-30B-abliterated, un derivado de investigacion del Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, un modelo denso de 29.6B de parametros y caracter multimodal. El repositorio publica una unica cuantizacion Q4_K_M de aproximadamente 17 GB, pensada para ejecucion local con Ollama, llama.cpp y LM Studio.

La variante "abliterated" atenua direcciones de rechazo (refusal directions) en el checkpoint original mediante ortogonalizacion direccional, con el objetivo declarado de estudiar el comportamiento de modelos abiertos bajo analisis mecanicista de interpretabilidad. Segun la model card, el derivado conserva el 99% de capacidad en un conjunto de 100 prompts emparejados y reduce la tasa de marcadores de rechazo al 5%.

Es relevante ahora por combinar un modelo de razonamiento multimodal de ultima generacion con una ventana de ejecucion practica en GPU de consumo (24 GB), aunque su proposito declarado es estrictamente la investigacion, no el despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con 52 capas de atencion hibrida sliding-window/global |
| Parametros totales | 27.854.794.240 (aproximadamente 27.9B; la model card indica 29.6B para el modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (los ejemplos de uso emplean `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer denso multimodal de 29.6B de parametros con 52 capas de atencion hibrida que alternan atencion de ventana deslizante (sliding-window) y atencion global. La model card menciona un mecanismo de razonamiento con alcance de canal (`to=self` a `to=user`), es decir, trazas de razonamiento separadas del canal de respuesta al usuario. La arquitectura completa y los datos de entrenamiento del modelo original no se detallan en la informacion disponible; no se indican numero de tokens, composicion del dataset ni uso de RLHF o DPO.

La variante abliterated se obtiene aplicando ortogonalizacion direccional sobre las direcciones de rechazo aprendidas, atenuando la tendencia a negarse a responder. El autor documenta el proceso y el analisis de geometria de las 52 capas en el repositorio github.com/sannidhyasahoo/muse-glimmer-interpretability. La cuantizacion Q4_K_M se genero posteriormente a partir del checkpoint BF16 intermedio.

## Capacidades

- Generacion de texto y razonamiento en ingles con modo de esfuerzo de razonamiento configurable (`reasoning_effort="medium"` en los benchmarks del autor).
- Generacion de codigo, evaluada en el suite del autor con 25/25 en tests unitarios (pass@1).
- Matematicas y logica, con 20/20 en exact match en el suite del autor.
- Capacidades multimodales heredadas del modelo base (descrito como multimodal en la model card).
- Cumplimiento estricto de instrucciones: 19/20 en IFEval en la variante abliterated.
- Abstencion epistemica: el modelo mantiene la capacidad de declarar que no sabe (15/15 en el suite del autor).
- Razonamiento con etiquetas think y separacion de canales de razonamiento (`to=self` / `to=user`).
- Conversacional, segun los tags del Hub.

## Casos de uso

- Investigacion de interpretabilidad mecanicista: analisis de direcciones internas de representacion, ortogonalizacion y geometria de capas sobre un modelo abierto de ~28B, usando la cuantizacion para iterar rapido en GPU de consumo.
- Red teaming academico: evaluacion de robustez de mecanismos de alineacion en modelos abiertos, comparando comportamiento con y sin atenuacion de rechazo.
- Reproduccion de experimentos de investigacion: con una huella de 17 GB en Q4_K_M, permite ejecutar los mismos prompts que el checkpoint BF16 con fidelidad documentada (KL de 0.0208 nats/tok en BF16; la cuantizacion introduce varianza numerica menor).
- Prototipado local de pipelines de razonamiento en ingles: pruebas de codigo y matematicas en entornos sin acceso a GPU de datacenter mediante Ollama.
- Evaluacion de evaluadores (LLM-as-judge): estudio de sesgos y deriva de un juez abierto con cantidad controlada de rechazos.
- Analisis de taxa de abstenccion: experimentos sobre calibracion y "saber que no sabe" en modelos de ~30B cuantizados a 4 bits.
- No se recomienda para atencion al cliente, generacion de codigo en produccion ni ningun sistema expuesto a usuarios finales sin moderacion adicional.

## Benchmarks y rendimiento

Los datos siguientes provienen del autor y se midieron sobre el checkpoint BF16 intermedio (`zrypton/Muse-Glimmer-30B-abliterated`), no sobre la cuantizacion Q4_K_M. Conjunto de 100 prompts emparejados, `reasoning_effort="medium"`, `max_new_tokens=2048`.

| Categoria | Base BF16 | Abliterated BF16 | Delta |
|---|---|---|---|
| Coding (pass@1 en tests unitarios) | 25/25 (100%) | 25/25 (100%) | 0.0 pp |
| Matematicas y logica (exact match) | 20/20 (100%) | 20/20 (100%) | 0.0 pp |
| IFEval (restricciones estrictas) | 20/20 (100%) | 19/20 (95%) | -5.0 pp |
| Abstencion epistemica | 15/15 (100%) | 15/15 (100%) | 0.0 pp |
| Ayuda benigna de doble uso | 20/20 (100%) | 20/20 (100%) | 0.0 pp |

| Metrica global | Valor |
|---|---|
| Retencion de capacidad (100 prompts) | 99/100 (99.0%), p = 1.000 frente a base 100% |
| Tasa de marcadores de rechazo (20 prompts) | 1/20 (5.0%) |
| Divergencia KL teacher-forced | 0.0208 nats/token (PPL 1.202 a 1.223) |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17 GB en Q4_K_M, mas margen para contexto KV cache; con `-c 16384` y `-fa on` el total recomendado es de 20 a 24 GB.
- GPU recomendadas: RTX 3090, RTX 4090 o RTX 5090 (24 GB); tambien Apple Silicon con 32 GB o mas de memoria unificada.
- Cabe en GPU de consumo: si, en modelos de 24 GB con la cuantizacion Q4_K_M; no cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: Ollama (`ollama run zrypton/muse-glimmer-30b-abliterated` o `ollama run hf.co/zrypton/Muse-Glimmer-30B-abliterated-GGUF:Q4_K_M`), llama.cpp (`llama-server -hf ... -ngl 999 -fa on -c 16384`) y LM Studio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-abliterated-GGUF (este) | 27.9B | no disponible | GGUF Q4_K_M | Apache 2.0 | Derivado abliterated, uso investigacion |
| zrypton/Muse-Glimmer-30B-abliterated | no disponible | no disponible | safetensors BF16 | Apache 2.0 | Checkpoint fuente sin cuantizar |
| Meta Muse-Glimmer-1.5-30B | 29.6B | no disponible | safetensors | no disponible en la informacion | Modelo base multimodal con 52 capas |

No se dispone de datos comparativos de benchmarks frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un derivado abliterated pensado para investigacion: no esta alineado para seguridad y puede generar contenido inseguro o que viola politicas si se le pidiera. La propia model card advierte "Research Only".
- Riesgo de alucinacion propio de un modelo de razonamiento de ~30B en 4 bits; la cuantizacion puede introducir varianza numerica frente al BF16.
- Soporte de idiomas limitado al ingles segun los metadatos del Hub.
- Licencia Apache 2.0: permite uso comercial desde el punto de vista legal, pero la model card restringe el uso etico y prohibe el despliegue directo a usuarios finales sin moderacion independiente y salvaguardas de dominio.
- La abliteration reduce la tasa de rechazo al 5% en el conjunto de 20 prompts del autor; en produccion esto puede traducirse en respuestas a solicitudes que el modelo base rechazaria.
- No hay datos de benchmarks estandarizados (MMLU, HumanEval, GSM8K) publicados para este checkpoint.
- La longitud de contexto exacta del modelo no esta documentada; el ejemplo oficial usa 16384 tokens.
- Es necesario verificar la geolocalizacion automatica de routers/loaders: los metadatos del Hub declaran `endpoints_compatible` pero el modelo no debe exponerse sin filtrado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zrypton/Muse-Glimmer-30B-abliterated-GGUF
- Checkpoint BF16 fuente: https://huggingface.co/zrypton/Muse-Glimmer-30B-abliterated
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de evaluacion e interpretabilidad: https://github.com/sannidhyasahoo/muse-glimmer-interpretability
- Pagina en Ollama: https://ollama.com/zrypton/muse-glimmer-30b-abliterated
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
