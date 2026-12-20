# zils-ai/z3-lite-weekly

## Resumen

z3-lite-weekly (etiqueta 2026-w51) es un "model soup" publicado por zils-ai: un promedio aritmetico de pesos de dos cuerpos de modelo entrenados y publicados por mineros de la red zils, seleccionados por el juez semanal del validador sobre un conjunto privado y sellado. No es un lanzamiento de producto de z3-lite, sino la base semanal desde la que los mineros parten para entrenar; el entrenamiento y el servicio a clientes siguen sobre el modelo liberado.

El repositorio pesa 1,7 GB y los metadatos del Hub indican 852.985.920 parametros totales, con libreria `transformers`, formato `safetensors` y arquitectura declarada como `qwen3_5` con codigo personalizado (`custom_code`). El pipeline es `feature-extraction` y el modelo se etiqueta como `decision-model`, lo que apunta a un uso como extractor de representaciones o puntuador de decisiones mas que a un generador conversacional.

Su relevancia es de caracter experimental y de investigacion: documenta un mecanismo de fusion de pesos verificable criptograficamente (soup hash), con temperatura de calibracion ajustada sobre el conjunto sellado y con ingredientes de licencias permisivas (Apache-2.0, MIT o BSD) exigidas por el validador. La etiqueta 2026-w51 reutiliza los mismos pesos que el soup de 2026-w49.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5` (declarada en tags; requiere `custom_code`) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | feature-extraction |
| Tipo de modelo | decision-model (model soup / merge) |
| Hash del soup | `a3a33d6d5f521e4ecf64bc0546075bee705658726277d5f099c4cdfcfd719459` |
| Temperatura calibrada | 0.891250938133746 |
| Ronda | d3-lite-2026-12-14 |
| Tamano del repo | 1,7 GB |
| Descargas / likes | 82 / 0 |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es un promedio simple de pesos (plain weight average) de dos ingredientes publicados por el minero `joamCriff123`: `zils-lite-l1125a` en el commit `c1fbdb0` (body hash `20963df0ac1d`) y `zils-lite-l1123q` en el commit `ee390fb` (body hash `27ff48918070`). La arquitectura base declarada es `qwen3_5`, lo que implica cargar codigo personalizado desde el repositorio; no se detallan capas, atencion ni dimensiones de embedding en la informacion disponible.

El proceso de seleccion lo realiza el juez semanal del validador sobre un conjunto privado y sellado, y la temperatura de 0.891250938133746 se ajusta sobre ese mismo conjunto y queda registrada en los metadatos. Cada ingrediente conserva su propia licencia permisiva (Apache-2.0, MIT o BSD), requisito que el validador impone a todo cuerpo publicado. No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre tecnicas de ajuste como RLHF o DPO; la unica innovacion tecnica documentada es el mecanismo de verificacion por soup hash y la distribucion semanal mediante `zils-miner weekly-base --pool d3-lite`.

## Capacidades

- Extraccion de caracteristicas y representaciones (pipeline `feature-extraction`).
- Puntuacion de decisiones, segun la etiqueta `decision-model` del repositorio.
- Base de partida para mineros: los participantes entrenan a partir de estos pesos en lugar de desde cero.
- Verificacion de integridad de pesos mediante soup hash.
- Generacion de texto conversacional, razonamiento, codigo, matematicas, vision, audio, tool calling y uso de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Base de entrenamiento para mineros de la red zils: el flujo documentado consiste en descargar la semana con `zils-miner weekly-base --pool d3-lite --week 2026-w51`, comprobar el soup hash y continuar el entrenamiento desde esos pesos, lo que reduce el coste frente a partir de un modelo generalista.
- Evaluacion reproducible de fusiones de pesos: el par de ingredientes con sus body hashes y el soup hash permiten reproducir la fusion y auditar que el promedio corresponde exactamente a los cuerpos declarados.
- Investigacion sobre model soups: al ser un promedio plano de dos checkpoints de la misma familia, sirve para estudiar el efecto de la fusion en la calibracion, con una temperatura ya ajustada sobre un conjunto sellado.
- Puntuacion y extraccion de caracteristicas en pipelines de decision: el pipeline `feature-extraction` y la etiqueta `decision-model` lo orientan a obtener embeddings o scores en lugar de texto libre.
- Auditoria de licencias en cadenas de suministro de modelos: cada ingrediente mantiene su licencia permisiva y el validador la exige, lo que facilita construir linajes de pesos con trazabilidad legal.
- Referencia para validadores y jueces: sirve como ejemplo operativo de seleccion semanal sobre conjunto privado, con temperatura y ronda registradas en metadatos.
- Experimentos academicos de bajo presupuesto: con 852,9 millones de parametros y 1,7 GB en safetensors, cabe en una unica GPU de gama media para inferencia o ajuste ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 852.985.920 parametros, en precision completa (fp32) serian unos 3,4 GB de pesos, en bf16/fp16 unos 1,7 GB y en cuantizacion de 8 bits aproximadamente 0,85 GB. Son calculos derivados del numero de parametros, no datos publicados.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPU de consumo, aunque no se documenta hardware probado.
- Cabe en GPU de consumo: si, por tamano de pesos; no se especifican modelos concretos ni requisitos de `custom_code`.
- Opciones de despliegue: `transformers` con `trust_remote_code` (el repositorio incluye `custom_code`); vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: 1,7 GB para el repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zils-ai/z3-lite-weekly (2026-w51) | 852.985.920 | no disponible | model soup, feature-extraction | Apache-2.0 | Hugging Face, 82 descargas |
| joamCriff123/zils-lite-l1125a | no disponible | no disponible | ingrediente del soup | permisiva (Apache-2.0, MIT o BSD) | Hugging Face |
| joamCriff123/zils-lite-l1123q | no disponible | no disponible | ingrediente del soup | permisiva (Apache-2.0, MIT o BSD) | Hugging Face |

No se dispone de datos de rendimiento ni de contexto de los ingredientes, por lo que la comparativa se limita a trazabilidad y licencia. Alternativas externas de la misma categoria (modelos de ~850 M para extraccion de caracteristicas): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento de producto: la model card indica explicitamente que el entrenamiento de clientes y el servicio permanecen sobre el modelo liberado, no sobre este soup.
- Etiqueta semanal con pesos reutilizados: la semana 2026-w51 emplea los mismos pesos que el soup de 2026-w49, por lo que no aporta una actualizacion real de capacidades.
- Requiere codigo personalizado (`custom_code`) y una arquitectura `qwen3_5`; la carga con `transformers` implica `trust_remote_code`, con el riesgo de ejecucion de codigo que conlleva.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingue.
- Longitud de contexto no documentada: no apta para tareas que dependan de ventanas largas sin verificacion previa.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Uso comercial: la licencia del repositorio es Apache-2.0, pero cada ingrediente mantiene su propia licencia permisiva; conviene revisar los repositorios de origen antes de un uso comercial.
- Adopcion muy baja (82 descargas, 0 likes) y creada en diciembre de 2026: ecosistema y soporte limitados.
- Temperatura calibrada sobre un conjunto privado y sellado no publico: la calibracion puede no transferir a otros dominios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zils-ai/z3-lite-weekly
- Ingrediente 1: https://huggingface.co/joamCriff123/zils-lite-l1125a/tree/c1fbdb0d84486356bf6094749d17c06255b5ef71
- Ingrediente 2: https://huggingface.co/joamCriff123/zils-lite-l1123q/tree/ee390fb1ac176ed3f8594e1174d7d839dddc20ad
- Repositorio del pool semanal (etiquetas por semana, `main` es la ultima): https://huggingface.co/zils-ai/z3-lite-weekly
