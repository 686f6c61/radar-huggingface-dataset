# qbz506/nyaya-llama-3b-stage0

## Resumen

`qbz506/nyaya-llama-3b-stage0` es un adaptador LoRA de ajuste fino supervisado (SFT) construido sobre el modelo base `unsloth/llama-3.2-3b-instruct-bnb-4bit`, que a su vez deriva de Llama 3.2 3B Instruct de Meta. Lo publica el usuario qbz506 como parte del proyecto de investigacion TechNektar, y esta asociado al articulo "Pramana: Fine-Tuning Large Language Models for Epistemic Reasoning through Navya-Nyaya" (arXiv:2604.04937). El objetivo declarado es el razonamiento epistemico inspirado en la tradicion india Navya-Nyaya, aplicado mediante ajuste fino a un modelo conversacional pequeno.

El artefacto es un adaptador PEFT (LoRA) en safetensors, no un modelo completo, y el repositorio tambien incluye artefactos en formato GGUF. Por su base, hereda la arquitectura transformer densa de Llama 3.2 3B, con unos 3.200 millones de parametros y una ventana de contexto nominal de 128.000 tokens en la familia original, aunque el autor no publica especificaciones propias en la model card.

Su relevancia es experimental y de nicho: explora si un modelo de 3B puede adquirir habilidades de razonamiento formal y argumentacion epistemica mediante SFT con LoRA, lo que lo hace interesante para investigacion academica y para despliegues muy contenidos en recursos. El nivel de adopcion es minimo (79 descargas, 0 likes) y la documentacion es escasa, por lo que debe tratarse como un checkpoint de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B Instruct), con adaptador LoRA PEFT |
| Parametros totales | No disponible (el modelo base Llama 3.2 3B tiene ~3.200 millones; alcance de parametros sin verificar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Llama 3.2 3B soporta 128.000 tokens) |
| Tipos de cuantizacion | No disponible (se publican artefactos GGUF en el repo) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card incluye el campo `licence: license` sin especificar) |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con SFT sobre `unsloth/llama-3.2-3b-instruct-bnb-4bit`, una version cuantizada en 4 bits del Llama 3.2 3B Instruct preparada por Unsloth para acelerar el ajuste fino. El entrenamiento se realizo con el framework TRL (version 0.26.1), PEFT 0.18.1, Transformers 5.0.0 y PyTorch 2.10.0a0 (build NGC nv25.11), segun las versiones registradas en la model card. El identificador interno del checkpoint es `stage_0_corrected`, lo que sugiere una primera fase de un entrenamiento por etapas.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la configuracion de LoRA (rango, alpha, modulos objetivo) ni si hubo etapas posteriores de RLHF o DPO. La model card unicamente remite al articulo Pramana, centrado en razonamiento epistemico con Navya-Nyaya, como marco del ajuste. No se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla del uso de LoRA + Unsloth + TRL sobre un base cuantizado en 4 bits.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento de tipo epistemico y argumentativo segun el dominio del ajuste (Navya-Nyaya / Pramana).
- Instrucciones y dialogo en formato chat (la model card muestra un ejemplo con `pipeline("text-generation")` y mensajes con rol `user`).
- No se documentan capacidades de tool calling, function calling ni uso de agentes.
- No se documenta modo de razonamiento explicito (etiquetas think).
- No se documentan capacidades multimodales (vision, audio) ni de matematicas/codigo especificas.
- Cobertura multilingue no declarada; por el modelo base se espera buen rendimiento en ingles y limitado en otros idiomas, pero no hay confirmacion en la informacion disponible.

## Casos de uso

- Investigacion academica en razonamiento epistemico: el modelo sirve como checkpoint experimental para reproducir o ampliar los resultados del articulo Pramana, comparando con el Llama 3.2 3B Instruct base en tareas de argumentacion formal.
- Evaluacion de tecnicas de SFT con LoRA sobre modelos cuantizados en 4 bits: util para medir el impacto de entrenar adaptadores sobre una base bnb-4bit frente a una base en precision completa.
- Prototipos de tutoria o asistencia en logica y filosofia india (Navya-Nyaya): un asistente conversacional que explique conceptos de pramana (percepcion, inferencia, testimonio) y discuta cadenas argumentales.
- Experimentos de destilacion o transferencia en modelos de 3B: como base para etapas posteriores (`stage_0_corrected` sugiere continuidad), puede usarse en pipelines de investigacion que añadan DPO u otras fases.
- Despliegue de bajo coste en entornos con GPU consumer: al tratarse de un modelo de 3B, puede ejecutarse en tarjetas de 8-16 GB con cuantizaciones GGUF, adecuado para demos locales de razonamiento conversacional.
- Banco de pruebas de robustez de adaptadores PEFT: util como ejemplo reproducible de artefacto PEFT + GGUF para validar herramientas de carga, fusion de adaptadores y exportacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada por el autor. Como referencia por tamano (~3B parametros), en fp16 se situa en torno a 6-7 GB, en 8 bits ~3,5 GB y en 4 bits (GGUF Q4) ~2-2,5 GB, mas overhead de contexto.
- GPU recomendadas: H100, A100 o L40S para despliegue servido; en consumer, RTX 4090, 4080 o 3090 son suficientes.
- Cabe en GPU consumer desde 8 GB (RTX 3060/3070 en cuantizacion 4-5 bits) y con margen en 12-16 GB (RTX 4070 Ti, 4080, 4090).
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base `unsloth/llama-3.2-3b-instruct-bnb-4bit` con `transformers` + `peft`, o bien usar los artefactos GGUF incluidos con `llama.cpp`/Ollama. No se confirma soporte en vLLM o TGI (requiere fusionar el adaptador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qbz506/nyaya-llama-3b-stage0 | Adaptador LoRA sobre ~3,2B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (79 descargas) |
| Llama 3.2 3B Instruct (base) | ~3,2B | 128.000 tokens | Estandar de referencia para la categoria 3B | Llama 3.2 Community License | Amplia, oficial de Meta |
| Qwen2.5 3B Instruct | ~3,1B | 128.000 tokens | Buen rendimiento en codigo y matematicas 3B | Apache 2.0 (segun variante) | Amplia en Hugging Face |
| Gemma 2 2B Instruct | ~2,6B | 8.000 tokens | Competitivo en tareas ligeras de chat | Gemma Terms of Use | Amplia en Hugging Face |

La comparativa se ofrece solo como contexto de categoria; el modelo objeto no tiene datos de rendimiento publicados, por lo que no es posible una comparacion cuantitativa.

## Limitaciones y advertencias

- Riesgo de alucinacion relevante: es un modelo de 3B ajustado con LoRA; la ganancia en razonamiento epistemico no esta validada externamente y puede degradar capacidades generales del base.
- Licencia no declarada de forma explicita: la model card usa un campo `licence: license` generico. Antes de uso comercial debe consultarse la licencia del modelo base Llama 3.2, que impone condiciones propias (Llama 3.2 Community License), y aclararse la del adaptador.
- No hay model card detallada sobre datos de entrenamiento, sesgos ni evaluaciones, lo que impide valorar la composicion del dataset y posibles sesgos incorporados.
- El idioma de entrenamiento no se declara; la efi­ciencia en castellano no esta garantizada.
- La model card contiene un ejemplo de uso con `model="None"`, lo que indica documentacion incompleta y requiere leer la configuracion PEFT para cargarlo correctamente.
- El repositorio incluye artefactos GGUF junto con el adaptador PEFT; conviene verificar que la exportacion es valida antes de uso en produccion.
- El alcance del recuento de parametros esta sin verificar; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Nivel de adopcion muy bajo (79 descargas, 0 likes): ausencia de validacion por terceros y alto riesgo de errores no detectados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qbz506/nyaya-llama-3b-stage0
- Modelo base: https://huggingface.co/unsloth/llama-3.2-3b-instruct-bnb-4bit
- Articulo Pramana (arXiv:2604.04937): https://arxiv.org/abs/2604.04937
- Repositorio TRL: https://github.com/huggingface/trl
- Resumen divulgativo del proyecto Pramana: https://www.technektar.com/research/pramana/
- Web del proyecto TechNektar: https://www.technektar.com/
