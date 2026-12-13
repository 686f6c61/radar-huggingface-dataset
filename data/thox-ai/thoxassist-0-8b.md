# Thox-ai/ThoxAssist-0.8B

## Resumen

ThoxAssist-0.8B es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-0.8B desarrollado por THOX.ai para su programa de dispositivos de borde (edge). Se presenta como un asistente on-device orientado a enrutamiento de herramientas (tool routing) y conversacion dentro del ecosistema THOX, que abarca dispositivos como ThoxAir, ThoxMini, ThoxClip, ThoxUltra y ThoxKey. El modelo se publica en dos formatos: pesos en safetensors y una cuantizacion GGUF Q4_K_M de 529 MB, pensada para ejecutarse en hosts con al menos 1 GB de RAM.

El modelo declara 873 millones de parametros en la model card, aunque los metadatos del Hub registran 752.393.024 parametros de pesos completos. Esta discrepancia no se aclara en la documentacion publicada. La arquitectura subyacente es la de Qwen3.5 (etiquetada como `qwen3_5_text` en el Hub), por lo que hereda las caracteristicas tecnicas del modelo base de Alibaba.

La relevancia de este modelo reside en su enfoque local-first y su licencia Apache-2.0, que permite uso comercial sin restricciones adicionales. Sin embargo, el propio autor lo marca explicitamente como **experimental**: no se ha publicado registro de entrenamiento, benchmark medido ni validacion on-device para esta build, lo que limita seriamente su uso en produccion sin una evaluacion previa por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 873M segun model card; 752.393.024 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos completos en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, Modelfile de Ollama |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen3.5-0.8B, un transformer denso de la familia Qwen3.5. La model card no detalla la arquitectura interna mas alla del tag `qwen3_5_text`, por lo que no se especifican innovaciones como atencion lineal, decodificacion especulativa ni mecanismos hibridos. El ajuste fino se realizo mediante SFT (supervised fine-tuning) sobre corpus de chat y de uso de agentes/herramientas de THOX, segun los tags del repositorio.

No se publica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card indica explicitamente que "no training beyond what this card describes is claimed for this repository" y que no hay registro de entrenamiento publicado. El repositorio incluye `chat_template.jinja`, `tokenizer.json`, `config.json` y `generation_config.json`, lo que sugiere una integracion estandar con pipelines de Hugging Face y llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a asistencia on-device.
- Enrutamiento de herramientas (tool routing) y uso de funciones, segun el corpus de entrenamiento declarado.
- Soporte de agentes y razonamiento multi-paso (declarado en el corpus de SFT, sin validacion publicada).
- Ejecucion local en dispositivos de borde mediante GGUF Q4_K_M.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues limitadas: solo ingles declarado; el autor advierte que la calidad en otros idiomas es inferior.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- **Asistente conversacional en dispositivos THOX**: el modelo esta disenado para ejecutarse en ThoxAir (4 GB), ThoxMini (12 GB), ThoxClip (12 GB) y ThoxUltra (16 GB) con el GGUF Q4_K_M de 0,49 GB, encajando en los presupuestos de memoria de cada dispositivo (2 GB, 7 GB, 7 GB y 10 GB respectivamente, tras ThoxOS).
- **Enrutamiento de herramientas en local**: el corpus de SFT incluye datos de agent/tool-use, por lo que puede usarse para decidir que funcion invocar en un flujo de automatizacion domestica u ofimatica, siempre con un paso de confirmacion humana.
- **Prototipado rapido de asistentes edge**: con 529 MB en Q4_K_M y ejecucion via `llama-cli` u Ollama, sirve para validar flujos de asistente en hardware de bajo consumo antes de escalar a modelos mayores.
- **Integracion en ThoxKey (host-run)**: al ejecutarse en el ordenador anfitrion con 4 GB+ de RAM, puede emplearse como asistente de escritorio ligero sin depender de la nube.
- **Clasificacion y extraccion de intenciones**: para tareas de etiquetado simple o extraccion de entidades en ingles dentro de pipelines locales, donde el coste de un modelo mayor no se justifica.
- **Demostraciones y educacion**: su tamano reducido y licencia Apache-2.0 lo hacen adecuado para ensenar tecnicas de fine-tuning y despliegue edge, no para decisiones criticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No THOX GATE49 result or benchmark is published for this model. Treat it as experimental."

## Requisitos de hardware

- **VRAM/RAM estimada**: el GGUF Q4_K_M ocupa 529 MB; se recomienda un host con al menos 1 GB de RAM para inferencia. Los pesos completos en safetensors ocupan 1,5 GB.
- **GPU recomendadas**: no se especifican; el modelo esta pensado para CPU y dispositivos de borde. Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) con holgura, aunque no se documenta rendimiento en GPU.
- **Consumer GPU**: si, cabe en cualquier GPU consumer moderna e incluso en dispositivos sin GPU dedicada.
- **Opciones de despliegue**: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/Thox-ai/ThoxAssist-0.8B:Q4_K_M`), y potencialmente vLLM/TGI con los pesos safetensors (no documentado). Se requiere una build de llama.cpp/Ollama con soporte para esta arquitectura.
- **Latencia y throughput**: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxAssist-0.8B | 873M (card) / 752M (Hub) | no disponible | Apache-2.0 | Hugging Face (safetensors + GGUF) | Experimental, sin benchmarks |
| Qwen3.5-0.8B (base) | ~0.8B | no disponible | Apache-2.0 | Hugging Face | Modelo base del fine-tune |
| no disponible | — | — | — | — | No se dispone de datos de benchmarks para comparar rendimiento |

No se han publicado resultados de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- **Build no validada**: el autor declara que el comportamiento on-device no se ha medido; hay que verificar las salidas antes de confiar en ellas.
- **Riesgo de alucinacion**: los modelos pequenos cometen errores factuales y pueden producir salidas seguras pero incorrectas.
- **Sesgos**: el comportamiento y los sesgos reflejan los datos de entrenamiento, mayoritariamente en ingles; la calidad en otros idiomas es inferior.
- **Cuantizacion**: Q4_K_M intercambia precision por tamano; puede degradar la calidad respecto a los pesos completos.
- **Licencia**: Apache-2.0 permite uso comercial, pero la licencia y el NOTICE del modelo base deben conservarse.
- **Fuera de alcance**: decisiones sanitarias, legales o de seguridad sin supervision humana; control no atendido de dispositivos fisicos sin paso de confirmacion.
- **Discrepancia de parametros**: la card declara 873M y el Hub 752M; conviene verificar antes de dimensionar recursos.

## Enlaces

- [Hugging Face: Thox-ai/ThoxAssist-0.8B](https://huggingface.co/Thox-ai/ThoxAssist-0.8B)
- [Modelo base: Qwen/Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- [Whitepapers y datasets de THOX](https://huggingface.co/datasets/Thox-ai/thox-whitepapers)
- [Catalogo de modelos THOX](https://www.thox.ai/models)
- [Sitio oficial de THOX](https://www.thox.ai)
