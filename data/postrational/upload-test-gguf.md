# postrational/upload-test-GGUF

## Resumen

`postrational/upload-test-GGUF` es una distribucion en formato GGUF de un ajuste fino de Satyrn sobre el modelo base `JetBrains/Mellum2.1-12B-A2.5B-Thinking`. El modelo base pertenece a la familia Mellum 2.1 de JetBrains y, por su nomenclatura, es un modelo de arquitectura Mixture of Experts (MoE) con 12.149.923.072 parametros totales y aproximadamente 2.500 millones de parametros activos por token. El ajuste se ha realizado con la pipeline de entrenamiento de Satyrn sobre Unsloth, segun la model card.

El repositorio tiene un caracter marcadamente experimental: el nombre `upload-test`, la ausencia de licencia declarada, la falta de descripcion del dataset de ajuste y el hecho de que la etapa de RL se desactivo (`datasets.rl=null`) indican que se trata de una prueba de subida de artefactos al Hub mas que de un modelo listo para produccion. Aun asi, es relevante para desarrolladores porque muestra el flujo completo de publicacion de un MoE de 12B en GGUF con soporte para llama.cpp y Ollama, y porque el modelo base (Mellum 2.1 Thinking) esta orientado a razonamiento con etiquetas think.

El repo ocupa 8,1 GB, lo que es coherente con una cuantizacion de un modelo de ~12B de parametros (probablemente Q4_K_M o similar), aunque la model card no detalla las variantes de cuantizacion incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), inferida de la nomenclatura del base model (12B-A2.5B) |
| Parametros totales | 12.149.923.072 (~12,15B) |
| Parametros activos | ~2,5B (segun la nomenclatura A2.5B del base model) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo GGUF de 8,1 GB; variantes concretas no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Modelo base | JetBrains/Mellum2.1-12B-A2.5B-Thinking |
| Metodo de ajuste | Fine-tune con Satyrn Models + Unsloth |
| Fecha de creacion | 2026-12-09 |
| Descargas | 228 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con capas de mezcla de expertos (MoE), a juzgar por el identificador `12B-A2.5B` de Mellum2.1: 12,15B de parametros totales con unos 2,5B activos por token. Esto lo situa en la categoria de modelos eficientes en inferencia, con un coste computacional por token similar al de un modelo denso de ~2,5B pero con la capacidad representacional de uno de 12B. La model card no proporciona detalles sobre el numero de capas, dimensiones ocultas, numero de expertos ni mecanismo de enrutamiento.

En cuanto al entrenamiento, el ajuste se realizo con la pipeline de Satyrn Models sobre Unsloth, usando la configuracion Hydra `experiment/py3.15-mellum2.1-12b-a2.5b`. La model card indica explicitamente que la etapa de RL se desactivo (`datasets.rl=null`) y que se cargó el checkpoint `rl/checkpoint-30` del run `upload-test`. No se especifica el dataset de ajuste, el numero de tokens de entrenamiento, la composicion de los datos ni si hubo SFT previo. El nombre del experimento (`py3.15-mellum2.1-12b-a2.5b`) sugiere un ajuste orientado a generacion de codigo Python 3.15, pero esto es una inferencia no confirmada por la documentacion. El modelo base Mellum2.1-Thinking incorpora un modo de razonamiento con etiquetas think, que se hereda en el ajuste.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del Hub indica que el modelo esta orientado a dialogos multi-turno.
- Razonamiento extendido: el base model es de tipo Thinking, por lo que se espera soporte de modo de razonamiento con etiquetas think, aunque la model card no lo detalla para este ajuste.
- Generacion de codigo: el nombre del experimento (`py3.15`) sugiere especializacion en Python, pero no hay documentacion que lo confirme.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles; el modelo es exclusivamente de texto.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede desplegarse en la infraestructura de Inference Endpoints de Hugging Face.

## Casos de uso

- Pruebas de pipeline de publicacion GGUF: el proposito evidente del repo es validar el flujo de conversion y subida de un MoE de 12B a GGUF con llama.cpp y Ollama. Util para equipos que quieran replicar el proceso con sus propios ajustes.
- Inferencia local en estaciones de trabajo: al ser un MoE con ~2,5B activos, el modelo puede ejecutarse en CPU con llama.cpp o en GPU consumer con cuantizacion Q4, ofreciendo un equilibrio entre calidad y velocidad para prototipos.
- Asistente de codigo en entornos de desarrollo: si la especializacion en Python 3.15 se confirma, el modelo podria usarse en autocompletado y generacion de funciones dentro de IDE, con latencia baja gracias a los parametros activos reducidos.
- Razonamiento asistido en tareas de analisis: el modo Thinking del base model permite generar cadenas de razonamiento antes de la respuesta, adecuado para depuracion de problemas complejos o explicacion de codigo.
- Despliegue en Ollama para demos: la model card incluye comandos directos (`ollama pull hf.co/postrational/upload-test-GGUF`), lo que facilita demos rapidas en portatiles o servidores modestos.
- Evaluacion comparativa de cuantizaciones: el repo puede servir como banco de pruebas para medir el impacto de distintas cuantizaciones GGUF en un MoE de 12B, comparando calidad y throughput.
- Integracion en pipelines de Inference Endpoints: el tag `endpoints_compatible` permite desplegarlo como endpoint gestionado para aplicaciones internas de chat o generacion de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 8,1 GB, lo que corresponde a una cuantizacion de ~4 bits del modelo de 12,15B. En Q4_K_M se estiman unos 7-8 GB de VRAM; en Q5 ~9 GB; en Q8 ~13 GB; en FP16 ~24 GB. Los parametros activos (~2,5B) reducen el coste computacional por token, pero no la memoria necesaria para cargar todos los pesos.
- GPU recomendadas: RTX 4090 (24 GB) puede ejecutar el modelo en Q8 o FP16 con comodidad; RTX 3090/4080 (16-24 GB) en Q5-Q8; RTX 4060 Ti (16 GB) en Q5; GPUs de 8-12 GB solo admiten cuantizaciones Q4 o inferiores.
- Cabe en GPU consumer: si, en GPUs con 8 GB o mas usando cuantizacion Q4.
- Opciones de despliegue: llama.cpp (CLI, servidor), Ollama, y potencialmente vLLM o TGI si existe soporte GGUF/MoE para este modelo (no confirmado). La model card documenta explicitamente `llama download`, `llama cli`, `llama serve` y `ollama pull/run`.
- Latencia y throughput estimados: no disponible. Como referencia general para MoE de ~2,5B activos en Q4 sobre RTX 4090, cabria esperar decenas de tokens por segundo, pero no hay mediciones publicadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| postrational/upload-test-GGUF | 12,15B totales / ~2,5B activos | no disponible | no disponible | GGUF | Ajuste experimental de Satyrn sobre Mellum2.1 |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking | 12,15B totales / ~2,5B activos | no disponible | no disponible | safetensors (base) | Modelo base oficial de JetBrains |
| Mistral 7B / Mixtral 8x7B | 7B / 46,7B totales (12,9B activos) | 32K | Apache 2.0 | safetensors, GGUF | Alternativas MoE populares con licencia permisiva |
| Qwen2.5-14B | 14,7B densos | 128K | Apache 2.0 (mayoria de variantes) | safetensors, GGUF | Alternativa densa de tamano similar |

La comparativa es aproximada: no hay datos publicados de rendimiento para este ajuste concreto, y la licencia del modelo base Mellum2.1 no aparece en la informacion proporcionada, lo que impide confirmar compatibilidad para uso comercial frente a alternativas como Mistral o Qwen.

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no especifica licencia, lo que impide determinar si el uso comercial esta permitido. Es un bloqueo critico para produccion.
- Modelo experimental: el nombre `upload-test` y la desactivacion de la etapa RL indican que no es un release estable ni validado.
- Sin documentacion del dataset de ajuste: no se conoce la composicion de los datos, por lo que no se pueden evaluar sesgos ni cobertura idiomatica.
- Riesgo de alucinacion: al ser un ajuste fino sin evaluacion publicada, no hay garantias de fidelidad factual; el modo Thinking del base model puede incrementar la longitud de las respuestas sin mejorar necesariamente la precision.
- Contexto desconocido: no se especifica la longitud de contexto soportada, lo que limita el diseno de aplicaciones que requieran ventanas largas.
- Idiomas no declarados: no se confirma soporte de castellano ni de otros idiomas distintos del ingles.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares para este ajuste, por lo que no se puede comparar objetivamente con alternativas.
- Herencia del base model: cualquier limitacion o sesgo de Mellum2.1-Thinking se traslada a este ajuste.
- Repositorio con 0 likes y 228 descargas: baja adopcion, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/postrational/upload-test-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Web de Satyrn: https://satyrn.ai/
- Repositorio de Satyrn Models: https://github.com/satyrn-ai/satyrn-models
- Configuracion de entrenamiento: https://github.com/satyrn-ai/satyrn-models/blob/6a43c898868e48697a5a21b5c5bd44842c27a0d2/trainer/unsloth/configs/experiment/py3.15-mellum2.1-12b-a2.5b.yaml
- Run de MLflow: https://mlflow.satyrn.ai/#/experiments/13/runs/a8c89b406f3b46b4aba4339005665c31
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com/
- Equipo de Satyrn: https://satyrn-ai.github.io/team-compass/team/
