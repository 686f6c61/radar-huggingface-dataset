# TrustLLMeu/trustllm-v2-8b-sft-8k

## Resumen

TrustLLM v2 8B SFT 8K es un modelo de generacion de texto de arquitectura Mixture of Experts (MoE) con 7.191 millones de parametros totales, desarrollado por el equipo TrustLLMeu en el marco del proyecto TrustLLM. Se distribuye como un ajuste supervisado (SFT) sobre el modelo intermedio `trustllm-v2-8b-midtrain-sft`, orientado a conversacion y con una ventana de contexto extendida de 8K tokens, segun indica su nombre. El modelo esta disenado especificamente para lenguas nordicas y germánicas minoritarias o de menor representacion: ingles, islandes, feroes, noruego (bokmal y nynorsk), sueco, danes, neerlandes y aleman.

La relevancia de este modelo radica en su enfoque en cobertura linguistica europea de bajos recursos, un nicho habitualmente desatendido por los grandes laboratorios. La etiqueta `OptMoE` y el uso de `custom_code` sugieren una implementacion MoE propia que requiere cargar codigo remoto con `trust_remote_code=True`. El acceso esta restringido (gated) y la licencia es exclusivamente de investigacion, lo que limita su uso comercial.

No se dispone de informacion publica sobre el numero de parametros activos por token, el volumen de tokens de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (OptMoE), transformer con codigo personalizado |
| Parametros totales | 7.191.266.752 |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (segun nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en, is, fo, nb, nn, sv, da, nl, de |
| Licencia | research-only (other) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 28,8 GB |
| Modelo base | TrustLLMeu/trustllm-v2-8b-midtrain-sft |
| Acceso | restringido (gated) |
| Libreria | transformers con `custom_code` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de tipo Mixture of Experts etiquetada como `OptMoE`, implementada mediante codigo personalizado que debe cargarse con `trust_remote_code=True`. Con 7.191 millones de parametros totales, el reparto de expertos y el numero de parametros activos por token no estan documentados en la informacion disponible. El nombre del checkpoint (`8b-sft-8k`) sugiere una ventana de contexto de 8K tokens, si bien la model card no confirma este dato de forma explicita.

El entrenamiento parte de un checkpoint intermedio (`trustllm-v2-8b-midtrain-sft`) y aplica un ajuste supervisado (SFT) sobre el dataset `allenai/Dolci-Instruct-SFT`, complementado con datos de `wikimedia/wikipedia`. No se especifica el volumen total de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO posteriores al SFT. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a tareas de instruccion.
- Razonamiento basico y respuesta a preguntas en las nueve lenguas declaradas.
- Cobertura multilingue de lenguas nordicas (islandes, feroes, noruego bokmal y nynorsk, sueco, danes) junto con neerlandes, aleman e ingles.
- Soporte de contexto extendido de hasta 8K tokens (segun denominacion del modelo).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking, vision ni audio.
- No se documentan capacidades de generacion de codigo o matematicas de forma especifica.

## Casos de uso

- Atencion al cliente en lenguas nordicas: el modelo puede gestionar conversaciones multi-turno en islandes, feroes o noruego, idiomas con escasa cobertura en modelos comerciales, aprovechando su ventana de 8K tokens para mantener contexto de la conversacion.
- Traduccion y adaptacion linguistica entre lenguas germanicas: util para pipelines de traduccion de aleman o neerlandes hacia lenguas nordicas minoritarias, donde los modelos generalistas rinden peor.
- Generacion de contenido editorial en lenguas de bajos recursos: redaccion asistida de articulos o resumenes en sueco, danes o noruego nynorsk para medios o administraciones publicas.
- Investigacion linguistica computacional: evaluacion de modelos MoE en lenguas de bajos recursos, comparando calidad y eficiencia frente a arquitecturas densas equivalentes.
- Prototipado de asistentes conversacionales regionales: despliegue experimental de chatbots para servicios publicos en Escandinavia e Islandia, siempre en entornos de investigacion dada la licencia.
- Resumen de documentos largos: con 8K tokens de contexto, puede resumir informes o articulos de Wikipedia en las lenguas soportadas, un caso alineado con el dataset de entrenamiento.
- Fine-tuning posterior para dominios especificos: al ser un checkpoint SFT sobre una base intermedia, sirve como punto de partida para ajustes en dominios verticales dentro de las lenguas cubiertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 14-15 GB solo para pesos, mas overhead de activaciones y cache KV, lo que situa el requisito realista en torno a 18-24 GB para contextos moderados.
- En cuantizacion de 8 bits: alrededor de 8-9 GB de pesos; en 4 bits, en torno a 4-5 GB, aunque no se distribuyen cuantizaciones oficiales y habria que generarlas.
- GPU recomendadas: A100 40GB o H100 para produccion con contexto completo de 8K y lote grande; RTX 4090 (24 GB) viable en FP16 para inferencia individual.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 en FP16 con contexto moderado; en GPUs de 12-16 GB requeriria cuantizacion.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada; vLLM, llama.cpp, Ollama o TGI no estan confirmados y dependerian del soporte del codigo personalizado OptMoE.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| TrustLLM v2 8B SFT 8K | 7,19B (MoE) | 8K (segun nombre) | 9 lenguas germanicas/nordicas | research-only | gated |
| Modelos densos de ~7-8B (p. ej. familia Llama o Mistral) | ~7-8B | 8K-128K segun version | mayoritariamente ingles y multilingue amplio | variable (a menudo permisiva) | abierto o gated |
| Modelos nordicos especializados (p. ej. familia NorGPT o GPT-SW3) | variable | variable | lenguas nordicas | variable | variable |

No se dispone de datos de rendimiento comparativo para TrustLLM v2 8B SFT 8K en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, cobertura linguistica y licencia.

## Limitaciones y advertencias

- Licencia exclusivamente de investigacion (`research-only`): prohibido el uso comercial sin autorizacion expresa del autor.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Requiere `trust_remote_code=True` por el codigo personalizado OptMoE, lo que implica ejecutar codigo no auditado y revisar su seguridad antes de desplegar.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimar su fiabilidad.
- Cobertura linguistica limitada a nueve lenguas; el rendimiento fuera de ellas es incierto.
- No se documentan mitigaciones de sesgo ni evaluaciones de seguridad.
- Numero de parametros activos y volumen de entrenamiento desconocidos, lo que dificulta estimar coste real de inferencia y calidad.
- Sin cuantizaciones oficiales ni integracion confirmada en motores de inferencia populares, lo que complica el despliegue en produccion.
- Actividad minima en el repositorio (1 descarga, 0 likes), lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrustLLMeu/trustllm-v2-8b-sft-8k
- Modelo base: https://huggingface.co/TrustLLMeu/trustllm-v2-8b-midtrain-sft
- Dataset de SFT: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT
- Dataset de Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
