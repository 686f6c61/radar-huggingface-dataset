# WijewardhanaNT/bx_stage1_ar_10000_BLOOMZ-3B-instruct

## Resumen

`WijewardhanaNT/bx_stage1_ar_10000_BLOOMZ-3B-instruct` es un adaptador LoRA publicado en Hugging Face sobre el modelo base `bigscience/bloomz-3b`, un transformer decoder-only de 3.000 millones de parametros entrenado por BigScience. El repositorio se distribuye con la libreria PEFT (v0.21.0) y contiene pesos en formato safetensors; el pipeline declarado es `text-generation`.

El adaptador no dispone de model card sustantiva: la mayoria de las secciones del README conservan las plantillas sin rellenar (`[More Information Needed]`), por lo que no se documentan datos de entrenamiento, hiperparametros, composicion del dataset, idiomas ni licencia. El nombre sugiere un ajuste de etapa 1 con 10.000 pasos sobre el modelo instructivo bloomz-3b, pero el autor no lo confirma explicitamente.

Su relevancia practica es limitada y de caracter experimental: se trata de un repositorio sin descargas ni likes, con licencia no disponible, que unicamente resulta util para quien necesite reproducir un fine-tuning LoRA sobre BLOOMZ-3B o estudiar adaptadores de escenario. El peso del repositorio (12,3 GB) excede ampliamente el de un adaptador LoRA tipico, lo que sugiere que se han incluido pesos adicionales o checkpoints intermedios, aunque no se detalla su contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptadores LoRA (PEFT) sobre bigscience/bloomz-3b |
| Parametros totales | 3.000 millones en el modelo base; numero de parametros entrenables del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en el modelo base BLOOM (no disponible en el adaptador de forma explicita) |
| Tipos de cuantizacion | No disponible (los pesos publicados son safetensors; no se ofrece GGUF ni cuantizacion oficial) |
| Idiomas soportados | No disponible (el modelo base BLOOMZ cubre multitud de idiomas, pero el adaptador no declara ninguno) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `bigscience/bloomz-3b`, un transformer decoder-only de 3.000 millones de parametros con normalizacion LayerNorm, embeddings posicionales ALiBi y 30 capas. BLOOMZ-3B es la variante multilingue ajustada por instrucciones de la familia BLOOM, entrenada por BigScience sobre el corpus ROOTS y posteriormente refinada con mezcla de tareas tipo xP3.

Del entrenamiento del adaptador no se dispone de informacion: el README no detalla numero de tokens, composicion del dataset, hiperparametros (rango del LoRA, alpha, dropout, tasa de aprendizaje), si hubo RLHF/DPO ni regimen de precision. La unica referencia tecnica explicita es la version de PEFT usada (0.21.0) y la etiqueta `lora`. El nombre del repositorio (`bx_stage1_ar_10000`) sugiere una etapa 1 con 10.000 iteraciones y posiblemente datos en arabe (`ar`), pero no hay documentacion que lo respalde.

## Capacidades

- Generacion de texto autoregresiva condicionada por instrucciones, heredada del modelo base BLOOMZ-3B.
- Capacidad multilingue derivada del modelo base (BLOOMZ se entrena sobre multiples idiomas), aunque el adaptador no declara cobertura idiomatica.
- Razonamiento basico, respuesta a preguntas y generacion de codigo a nivel de un modelo de 3B; sin cifras verificadas para este adaptador.
- Soporte de tool calling y function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se menciona ningun modo de pensamiento ni etiquetas think.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Evaluacion de adaptadores LoRA: el repositorio permite cargar un adaptador PEFT sobre BLOOMZ-3B para medir el efecto de un ajuste de etapa 1 con 10.000 pasos frente al modelo base, util como referencia en experimentos de ablacion.
- Fine-tuning incremental sobre modelos instructivos de 3B: sirve como ejemplo reproducible de como aplicar PEFT sobre `bigscience/bloomz-3b` mediante `transformers` y `peft`, incluyendo el flujo de carga de adaptadores.
- Generacion de texto en entornos con GPU de consumo: al combinar un adaptador LoRA con el base de 3B en fp16 (unos 6 GB de VRAM para pesos), puede desplegarse en tarjetas como RTX 3090 o 4090 para tareas de generacion corta.
- Prototipado de tareas de dominio especifico: si el nombre `ar` indica datos en arabe, podria emplearse como punto de partida para sistemas de generacion de texto en ese idioma, aunque esta hipotesis no esta verificada y debe validarse.
- Investigacion sobre olvido catastrofico: comparar las respuestas del modelo base con y sin el adaptador permite medir degradacion de capacidades tras un ajuste de instrucciones acotado.
- Base para cribado cualitativo en pipelines de investigacion: dado el bajo coste de carga, se puede integrar en notebooks de analisis para inspeccionar salidas del modelo sin necesidad de servir el modelo completo como API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 6 GB en fp16/bf16 para el modelo base de 3B mas el adaptador; unos 3 GB si se cuantiza a 4 bits (no hay cuantizaciones oficiales publicadas, habria que generarlas).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servir en produccion; RTX 3090, RTX 4090 o A10G para inferencia en un unico dispositivo.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con fp16 y en tarjetas de 8-12 GB si se cuantiza el base a 4 bits; en GPUs integradas no es viable.
- Opciones de despliegue: `transformers` con `peft` para cargar el adaptador; vLLM y TGI pueden servir el modelo si se fusiona el adaptador con el base; llama.cpp/Ollama requieren convertir el modelo combinado a GGUF.
- Latencia y throughput estimados: no disponibles; no hay datos publicados por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WijewardhanaNT/bx_stage1_ar_10000_BLOOMZ-3B-instruct | Base 3B + adaptador LoRA | 2.048 (base) | No disponible | Hugging Face, 0 descargas |
| bigscience/bloomz-3b | 3B | 2.048 | BigScience Open RAIL-M | Hugging Face, ampliamente usado |
| bigscience/bloom-3b | 3B | 2.048 | BigScience Open RAIL-M | Hugging Face |
| google/gemma-2-2b-it | 2,6B | 8.192 | Gemma Terms of Use | Hugging Face |

La comparativa de rendimiento con los modelos anteriores no disponible, dado que el adaptador no publica metricas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el modelo base BLOOMZ-3B arrastra sesgos de su corpus de entrenamiento, pero no se han evaluado para este adaptador.
- Riesgo de alucinacion: presente como en cualquier modelo de 3B y agravado por la ausencia de evaluaciones del adaptador.
- Limitaciones de contexto o idioma: no se declara cobertura idiomatica ni se especifica la longitud de contexto efectiva tras el ajuste; la del base es 2.048 tokens.
- Restricciones de licencia: no disponible, lo que impide asumir su uso comercial. La licencia del modelo base (BigScience Open RAIL-M) impone restricciones de uso responsable que pueden aplicarse al adaptador derivado.
- Caveat de produccion: el repositorio pesa 12,3 GB, muy por encima del tamano tipico de un LoRA de este modelo, por lo que conviene inspeccionar su contenido antes de descargarlo o cargarlo; ademas, la model card no documenta el proceso de entrenamiento, lo que impide reproducir el ajuste o verificar su calidad.
- Advertencia de provenance: el autor no aporta informacion sobre datos de entrenamiento ni financiacion; el origen del adaptador no es verificable.

## Enlaces

- [Hugging Face - WijewardhanaNT/bx_stage1_ar_10000_BLOOMZ-3B-instruct](https://huggingface.co/WijewardhanaNT/bx_stage1_ar_10000_BLOOMZ-3B-instruct)
- [Modelo base: bigscience/bloomz-3b](https://huggingface.co/bigscience/bloomz-3b)
- [Paper de BLOOM: arXiv:2211.05100](https://arxiv.org/abs/2211.05100)
- [PEFT - libreria de adaptadores](https://github.com/huggingface/peft)
- [Paper de LoRA: arXiv:2106.09685](https://arxiv.org/abs/2106.09685)
- [Paper de BLOOMZ/xP3: arXiv:2211.01786](https://arxiv.org/abs/2211.01786)
- [Machine Learning Impact calculator (referenciado en la model card)](https://mlco2.github.io/impact#compute)
