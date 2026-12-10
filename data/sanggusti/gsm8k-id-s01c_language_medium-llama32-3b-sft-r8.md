# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r8

## Resumen

El modelo `sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r8` es un ajuste fino (SFT) del modelo base Llama 3.2 de 3.000 millones de parametros, publicado por el usuario sanggusti en Hugging Face. Por el nombre del repositorio se deduce que el entrenamiento se ha realizado sobre un subconjunto del dataset GSM8K en indonesio (`gsm8k-id`), con una configuracion etiquetada como `language_medium` y un identificador de ejecucion `s01c`, usando la libreria TRL (Supervised Fine-Tuning). El modelo esta pensado para generacion de texto conversacional y, presumiblemente, para resolver problemas aritmeticos de primaria en indonesio.

Se trata de un modelo derivado de Llama 3.2 3B, una arquitectura transformer decoder-only con atencion GQA (Grouped Query Attention) y un contexto nativo de 131.072 tokens en el modelo base. El ajuste fino se realizo con `transformers` y `safetensors`, y el repositorio ocupa 6,5 GB, lo que corresponde a pesos en precision bf16 o fp16 (3.212.749.824 parametros).

La relevancia de esta ficha es limitada: se trata de un experimento de ajuste fino de un unico autor, sin model card sustantiva (la existente es la plantilla autogenerada de Hugging Face), sin licencia declarada, sin idiomas declarados y sin resultados de evaluacion publicados. Cualquier uso en produccion debe considerar estas carencias documentales como un riesgo material.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), con GQA en el modelo base |
| Parametros totales | 3.212.749.824 (dato de safetensors) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.2 3B soporta 131.072 tokens |
| Tipos de cuantizacion | no disponible en la model card; al ser Llama 3.2 3B es compatible con GGUF, AWQ, GPTQ y FP8 mediante herramientas externas |
| Idiomas soportados | no disponibles declarados; el nombre del repo sugiere entrenamiento en indonesio |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B, un transformer decoder-only denso con 28 capas, atencion GQA y un vocabulario de 128.256 tokens (tokenizer BPE de Llama 3). Sobre esta base se aplico un ajuste fino supervisado (SFT) usando la libreria TRL, segun las etiquetas del repositorio. El nombre `gsm8k-id-s01c_language_medium-llama32-3b-sft-r8` indica que el dataset de entrenamiento es la version en indonesio de GSM8K, que el experimento pertenece a una serie (posiblemente un barrido de hiperparametros) y que `r8` podria referirse al rango de LoRA o a una repeticion del entrenamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, la presencia de RLHF/DPO, hiperparametros (learning rate, batch size, epocas) ni la infraestructura utilizada. La model card es la plantilla autogenerada de Hugging Face y no contiene ningun dato sustantivo. Tampoco se documenta si el ajuste fue full fine-tuning o LoRA/QLoRA; el tamano del repo (6,5 GB) sugiere pesos completos en bf16, lo que apunta a full fine-tuning o a la fusion de adaptadores.

## Capacidades

- Generacion de texto conversacional en el estilo de Llama 3.2, con soporte para formato de chat (roles system/user/assistant).
- Razonamiento aritmetico basico: el ajuste sobre GSM8K en indonesio sugiere especializacion en problemas de matematicas de primaria, presumiblemente con cadenas de razonamiento paso a paso.
- Capacidad multilingue heredada del modelo base (Llama 3.2 soporta oficialmente ocho idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), aunque el ajuste fino puede haber desplazado la distribucion hacia el indonesio.
- Soporte de tool calling y function calling: no documentado en este ajuste; el modelo base Llama 3.2 lo soporta, pero el SFT puede haber degradado esta capacidad.
- Modo de razonamiento explicito (thinking): no documentado.
- Vision: no, es un modelo exclusivamente de texto.
- Audio: no.

## Casos de uso

- Experimentacion academica con SFT sobre GSM8K en indonesio: util como punto de partida para reproducir o comparar tecnicas de ajuste fino en razonamiento matematico multilingue, dado que el nombre del repo codifica la configuracion del experimento.
- Generacion de explicaciones paso a paso para problemas aritmeticos en indonesio: el modelo puede emplearse en un tutor educativo que descomponga problemas de primaria, siempre que se valide la correccion de los pasos.
- Base para posteriores ajustes (continued pretraining o DPO): al ser un checkpoint Llama 3.2 3B, se puede reutilizar como punto de partida para tareas en indonesio con presupuesto de computo reducido.
- Evaluacion de olvido catastrofico: sirve para estudiar como un SFT estrecho sobre GSM8K afecta a las capacidades generales del modelo base (generacion abierta, codigo, instrucciones).
- Prototipado de asistentes conversacionales en indonesio con requisitos de VRAM bajos (menos de 8 GB en cuantizacion de 4 bits), adecuado para entornos de desarrollo sin GPU de datacenter.
- Investigacion sobre sesgos de idioma en Llama 3.2: comparar el comportamiento del modelo ajustado frente al base en prompts en espanol, ingles o indonesio para medir el desplazamiento de la distribucion linguistica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bf16/fp16: aproximadamente 6,5 GB solo para pesos, mas overhead de KV cache; en la practica 8-10 GB para contextos cortos.
- VRAM en cuantizacion de 4 bits (GGUF Q4_K_M o AWQ): aproximadamente 2-2,5 GB de pesos, 4-6 GB totales con contexto moderado.
- GPU consumer compatibles: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 (cualquiera con 8 GB o mas en cuantizacion). En FP16 cabe en RTX 3090/4090 y en GPUs de datacenter (A100 40 GB, H100).
- Despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag presente), vLLM, llama.cpp/Ollama (previa conversion a GGUF), SGLang. El tag `endpoints_compatible` indica compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponibles. Como referencia orientativa del modelo base Llama 3.2 3B, en una RTX 4090 en FP16 se suele obtener un throughput de decenas de tokens por segundo por peticion, pero no hay mediciones publicadas para este ajuste concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c... (este) | 3,21 B | no disponible (base: 131.072) | no disponible | SFT sobre GSM8K en indonesio, sin evaluacion publicada |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 131.072 | Llama 3.2 Community License | Modelo base oficial, con tool calling y multilingue |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 (128K en variantes) | Apache 2.0 | Alternativa open source con buen rendimiento en matematicas y codigo |
| Phi-3.5-mini-instruct | 3,82 B | 131.072 | MIT | Fuerte en razonamiento y matemáticas para su tamano |

La comparacion directa con estos modelos es desfavorable en cuanto a documentacion y garantias: el modelo de sanggusti no declara licencia, no publica evaluacion y no documenta el dataset exacto. Frente al Llama 3.2 3B Instruct oficial, este ajuste es un derivado experimental sin las garantias de alineamiento del original.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: la existente es la plantilla autogenerada, sin informacion sobre datos, hiperparametros, evaluacion ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial permitido. La licencia del modelo base Llama 3.2 (Llama 3.2 Community License) impone obligaciones que el autor no ha reflejado; verificar antes de cualquier despliegue.
- Riesgo elevado de olvido catastrofico: un SFT estrecho sobre GSM8K en indonesio puede degradar las capacidades generales, el multilingue y el tool calling del modelo base.
- Riesgo de alucinacion en razonamiento aritmetico: sin evaluacion publicada, no hay garantia de que las cadenas de razonamiento sean correctas; en modelos de 3B los errores de calculo son frecuentes.
- Idiomas no declarados: aunque el nombre sugiere indonesio, no hay confirmacion oficial; el rendimiento en espanol es incierto.
- Sin datos de sesgos: no se ha documentado ninguna evaluacion de sesgo, toxicidad o seguridad.
- Fecha de creacion anomala (2026-12-10): puede indicar un error de metadatos o un repositorio de prueba; conviene verificar la integridad de los pesos antes de usarlos.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion externa.
- No apto para produccion sin una evaluacion propia exhaustiva en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Libreria TRL (SFT): https://github.com/huggingface/trl
- Dataset GSM8K (original en ingles): https://huggingface.co/datasets/openai/gsm8k
- Paper de GSM8K: https://arxiv.org/abs/2110.14168
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
