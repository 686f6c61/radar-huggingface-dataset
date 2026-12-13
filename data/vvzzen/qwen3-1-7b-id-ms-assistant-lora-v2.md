# vvzzen/qwen3-1.7b-id-ms-assistant-lora-v2

## Resumen

Qwen3-1.7B ID/MS assistant LoRA v2 es un adaptador LoRA de rango 32 entrenado sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario vvzzen. Su proposito es convertir comandos coloquiales en indonesio, jerga de Yakarta, malayo y mezclas de codigo (code-switching) en llamadas a herramientas en formato JSON para ocho acciones de telefono. El adaptador resuelve un problema concreto de interaccion por voz o texto en dispositivos moviles para hablantes de indonesio y malayo, idiomas con escasa cobertura en asistentes de tool calling.

El modelo se distribuye como adaptador PEFT (pesos safetensors, libreria peft) y requiere cargar el modelo base Qwen3-1.7B para su uso. Con 1.700 millones de parametros en el modelo base, esta pensado para inferencia en dispositivo (existe una build MLX de 4 bits publicada por el mismo autor). La licencia es Apache 2.0 tanto para el adaptador como para el modelo base.

La relevancia de esta version (v2) radica en la mejora medida frente a la v1: pasa del 60% al 95% en el conjunto de validacion retenido (60 ejemplos) y del 91% al 100% en el conjunto de test congelado (100 ejemplos). La media de tres semillas en la misma configuracion es del 92% en dev y del 99,7% en test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-1.7B |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | bf16 en la evaluacion; build MLX 4-bit publicada aparte |
| Idiomas soportados | indonesio (id), malayo (ms), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer denso de 1.700 millones de parametros. El LoRA tiene rango 32 y se entreno durante 4 epocas sobre 567 ejemplos con semilla 44. El objetivo de entrenamiento es la generacion de llamadas a herramientas en JSON para ocho acciones de telefono a partir de comandos coloquiales en indonesio, jerga de Yakarta, malayo y frases con mezcla de idiomas.

La innovacion metodologica destacable es el ciclo de mejora entre versiones: los ejemplos nuevos de entrenamiento de la v2 se redactaron a partir de las clases de error de la v1, lo que explica la mejora en el conjunto de validacion retenido. El autor senala que, por este motivo, la cifra de dev (95%) es la mas representativa del rendimiento real, mientras que el test congelado (100%) puede estar menos expuesto a esa contaminacion por diseno. No se documentan datos sobre volumen total de tokens de entrenamiento ni sobre fases de RLHF o DPO.

## Capacidades

- Conversion de comandos en lenguaje natural coloquial a llamadas a herramientas en formato JSON para ocho acciones de telefono.
- Comprension de indonesio coloquial, jerga de Yakarta y malayo, incluidos enunciados con mezcla de idiomas (code-switching).
- Tool calling / function calling estructurado como capacidad principal del adaptador.
- Soporte de ingles como idioma adicional en el conjunto de idiomas declarado.
- Especializacion en un dominio acotado (acciones de telefono), no un asistente generalista.
- No se documentan capacidades de vision, audio, razonamiento multi-paso generico ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente de voz en movil para hablantes de indonesio: el adaptador traduce ordenes coloquiales como las que se usarian al hablar con un telefono a llamadas JSON que el sistema operativo ejecuta, aprovechando el entrenamiento especifico en jerga de Yakarta.
- Integracion en asistentes para el mercado malayo: permite que un mismo adaptador cubra malayo e indonesio con code-switching, reduciendo la necesidad de mantener dos modelos separados.
- Automatizacion de acciones de telefono en apps de productividad: las ocho acciones mapeadas se pueden enlazar a intents de una app Android o iOS mediante el JSON generado.
- Prototipado rapido en dispositivo: la build MLX de 4 bits publicada por el autor permite ejecutar el modelo en hardware Apple sin GPU dedicada, util para demos y pruebas de concepto.
- Investigacion en tool calling multilingue de bajos recursos: el par de adaptadores v1/v2 y el repositorio con datos y evaluacion sirven como referencia reproducible para estudiar mejoras iterativas sobre clases de error.
- Filtrado y enrutado de comandos en pipelines de voz: el modelo puede clasificar y estructurar la intencion antes de pasarla a un backend mas pesado, actuando como primera etapa de bajo coste.

## Benchmarks y rendimiento

| Conjunto | v1 | v2 (bf16) | Media 3 semillas (v2) |
|---|---|---|---|
| Dev retenido (60 ejemplos) | 60% | 95% | 92% |
| Test congelado (100 ejemplos) | 91% | 100% | 99,7% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son exactitud en la tarea especifica de generacion de llamadas JSON.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,4 GB solo para pesos del modelo base, mas overhead de activaciones y KV cache; en la practica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantizacion 4 bits: en torno a 1 GB para pesos, con margen para contexto; la build MLX 4-bit del autor esta pensada para hardware Apple.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base en bf16 o 4 bits; A100 y H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas, y en Apple Silicon mediante MLX.
- Opciones de despliegue: llama.cpp y Ollama para el modelo base cuantizado con el adaptador fusionado; vLLM y TGI para servir el modelo base con el adaptador LoRA cargado; MLX para la build 4-bit del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B ID/MS assistant LoRA v2 | 1,7B (base) + LoRA r32 | no disponible | Tool calling id/ms/en | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3-1.7B (base) | 1,7B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Qwen3-1.7B ID/MS assistant LoRA v1 | 1,7B (base) + LoRA | no disponible | Tool calling id/ms/en | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de tool calling para indonesio o malayo en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en ocho acciones de telefono; fuera de ese dominio su comportamiento no esta caracterizado y puede degradarse.
- El conjunto de evaluacion es pequeno (60 y 100 ejemplos) y procede del mismo autor, por lo que las cifras deben tomarse con cautela.
- Los ejemplos de entrenamiento de la v2 se derivaron de los errores de la v1, lo que puede inflar el rendimiento en dev respecto a una distribucion completamente nueva.
- No hay datos publicados sobre sesgos, tasas de alucinacion fuera de dominio ni robustez ante entradas adversarias.
- La cobertura linguistica se limita a indonesio, malayo e ingles; no se documenta soporte para otras lenguas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar la licencia del modelo base Qwen3-1.7B antes de desplegar.
- Requiere cargar el modelo base ademas del adaptador; el repositorio solo contiene los pesos LoRA (0,2 GB).

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/vvzzen/qwen3-1.7b-id-ms-assistant-lora-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Version anterior (v1): https://huggingface.co/vvzzen/qwen3-1.7b-id-ms-assistant-lora
- Build MLX 4-bit: https://huggingface.co/vvzzen/qwen3-1.7b-id-ms-assistant-v2-mlx-4bit
- Codigo, datos, prompt y evaluacion: https://github.com/vvzzen/id-ms-assistant-lora
