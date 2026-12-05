# twiggytom/tiny-gambits-sft-50k-lr2e-4

## Resumen

tiny-gambits-sft-50k-lr2e-4 es un adaptador LoRA publicado por el usuario twiggytom en Hugging Face. Se trata de un ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros desarrollado por Alibaba Qwen. El adaptador se ha entrenado con la libreria Unsloth y se distribuye en formato PEFT, por lo que no constituye un modelo autonomo: requiere cargar el modelo base y aplicar el adaptador encima.

El nombre del repositorio sugiere un entrenamiento sobre un conjunto de aproximadamente 50.000 muestras con una tasa de aprendizaje de 2e-4, aunque la model card no documenta el dataset utilizado ni el proposito concreto del ajuste. No se han publicado resultados de evaluacion ni benchmarks, y el repositorio no registra descargas ni interacciones en el momento de redactar esta ficha.

Su relevancia es limitada fuera del contexto del autor: al carecer de documentacion sobre datos de entrenamiento, comportamiento esperado y evaluacion, debe tratarse como un experimento reproducible mas que como un modelo listo para produccion. Resulta util como referencia tecnica de un pipeline SFT con LoRA sobre Qwen2.5-3B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-3B-Instruct (transformer decoder-only) |
| Parametros totales | 3.000 millones (modelo base); adaptador LoRA de tamano no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-3B-Instruct; no verificada en este adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion GGUF/AWQ/GPTQ por su cuenta) |
| Idiomas soportados | no disponible (el modelo base soporta principalmente ingles y chino, con cobertura parcial de otros idiomas) |
| Licencia | other (heredada de Qwen2.5-3B-Instruct, licencia Qwen; consultar terminos del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only con atencion por causalidad, RoPE y capas densas (no MoE). Qwen2.5-3B-Instruct incorpora mejoras sobre Qwen2 respecto a generacion de codigo, matematicas e instrucciones estructuradas, y fue sometido a post-entrenamiento con SFT y preferencias. El adaptador LoRA congela los pesos del modelo base y entrena matrices de baja rango en las proyecciones de atencion y MLP, lo que reduce drasticamente el numero de parametros entrenables.

Segun la model card, el entrenamiento uso el optimizador AdamW de 8 bits, learning rate 2e-4 con scheduler coseno y warmup del 3 %, batch efectivo de 32 (16 x 2 pasos de acumulacion), una sola epoca, precision mixta nativa (AMP) y semilla 0. El framework fue PEFT 0.21.2, Transformers 5.17.0, PyTorch 2.14.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.3, con Unsloth como herramienta de entrenamiento. No se especifica el dataset, el numero real de tokens, la composicion de los datos ni si hubo etapas de RLHF o DPO posteriores. Tampoco se documenta el rango (r) ni el alpha del adaptador LoRA.

## Capacidades

- Generacion de texto e instrucciones en el estilo del modelo base Qwen2.5-3B-Instruct, potencialmente adaptado al dominio del dataset de entrenamiento (no documentado).
- Razonamiento basico y respuesta a preguntas, heredado del modelo base.
- Generacion de codigo y matematicas a nivel de un modelo de 3.000 millones de parametros, segun las capacidades del base.
- Soporte de tool calling y function calling heredado de Qwen2.5-3B-Instruct, aunque no verificado tras el ajuste.
- Capacidad multilingue limitada, dependiente del modelo base (principalmente ingles y chino).
- No se documentan capacidades especiales (modo thinking, vision, audio) ni se confirma que el ajuste las preserve.

## Casos de uso

- Reproduccion de pipelines SFT con LoRA: sirve como ejemplo de configuracion (AdamW 8-bit, LR 2e-4, cosine, AMP) para entrenar adaptadores sobre Qwen2.5-3B-Instruct con Unsloth.
- Experimentacion academica sobre ajuste fino: util para comparar hiperparametros o estrategias de adaptacion de bajo rango en modelos de 3B.
- Prototipado de asistentes de dominio especifico: si el dataset de entrenamiento esta orientado a una tarea concreta, el adaptador podria emplearse en demos internas, siempre con validacion manual.
- Evaluacion de tecnicas de cuantizacion combinadas con LoRA: el adaptador puede fusionarse con el base y cuantizarse para probar el impacto en calidad.
- Base para nuevos ajustes incrementales: al ser un adaptador PEFT, puede servir de punto de partida para entrenamientos posteriores (por ejemplo, DPO) manteniendo bajo coste de computo.
- Docencia y formacion: ejemplo didactico de publicacion de un adaptador en Hugging Face con metadatos PEFT y model card autogenerada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del repositorio declara una lista de resultados vacia, y la model card no incluye metricas de evaluacion ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en FP16 requiere aproximadamente 6-7 GB; en cuantizacion de 8 bits unos 3,5 GB; en 4 bits unos 2-2,5 GB. El adaptador LoRA anade una cantidad marginal (del orden de decenas a centenares de MB segun rango).
- GPU recomendadas: A100 40 GB o H100 para entrenamiento o inferencia con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia comoda en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 u 8 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.).
- Opciones de despliegue: transformers con PEFT, vLLM (fusionando el adaptador), llama.cpp/Ollama (tras convertir el modelo fusionado a GGUF), TGI y Unsloth para inferencia rapida en GPU.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantizacion y la longitud de contexto. Para un modelo de 3B en una RTX 4090 se esperan decenas de tokens por segundo en FP16, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tiny-gambits-sft-50k-lr2e-4 | 3B (base) + LoRA | 32.768 (base) | other (Qwen) | Hugging Face, 0 descargas | Adaptador sin evaluacion publicada |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 | Qwen | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Llama-3.2-3B-Instruct | 3B | 128.000 | Llama 3.2 Community License | Hugging Face | Alternativa de Meta con contexto mayor |
| Phi-3.5-mini-instruct | 3,8B | 128.000 | MIT | Hugging Face | Orientado a razonamiento y codigo |

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento, el dominio objetivo y el comportamiento esperado; no es posible anticipar su calidad.
- No se han publicado benchmarks ni evaluaciones cualitativas; el rendimiento real frente al modelo base es desconocido.
- Riesgo de sobreajuste o degradacion de capacidades generales tras el SFT, especialmente con una sola epoca y LR relativamente alto (2e-4).
- Posibles sesgos heredados del modelo base y del dataset no documentado, sin filtros ni mitigaciones declaradas.
- Licencia "other" heredada de Qwen2.5-3B-Instruct: es imprescindible revisar los terminos del modelo base antes de cualquier uso comercial.
- Idiomas no declarados; la cobertura multilingue depende del base y puede haberse visto alterada por el ajuste.
- Riesgo de alucinacion propio de un modelo de 3B, agravado por la falta de evaluacion.
- No apto para produccion sin una evaluacion previa exhaustiva y sin verificar la procedencia y licencia de los datos de entrenamiento.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/twiggytom/tiny-gambits-sft-50k-lr2e-4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Unsloth: https://github.com/unslothai/unsloth
