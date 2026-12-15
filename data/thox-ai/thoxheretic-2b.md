# Thox-ai/ThoxHeretic-2B

## Resumen

ThoxHeretic-2B es un modelo de lenguaje de 1.881.825.088 parametros (aproximadamente 2B) desarrollado por Thox-ai (THOX.ai LLC) y publicado bajo licencia Apache-2.0. Se trata de un modelo destilado por conocimiento (knowledge distillation) a partir de un modelo profesor denominado ThoxHeretic-9B, tomando como base el modelo Qwen/Qwen3.5-2B. El objetivo es ofrecer un modelo pequeno capaz de ejecutarse en dispositivos locales (on-device), incluyendo hardware como el Allwinner A733 o dispositivos Apple via MLX, para tareas de chat y redaccion.

El modelo se distribuye en formato safetensors (transformers) y en tres cuantizaciones GGUF (Q4_0, Q4_K_M y Q8_0) pensadas para Ollama, ademas de una build MLX 4-bit para runtimes de Apple. La longitud de contexto configurada en las builds publicadas es de 4.096 tokens. El entrenamiento consistio en un LoRA fusionado de rango 64, 1 epoca y 250 pasos de optimizador, utilizando el dataset HuggingFaceH4/ultrachat_200k.

Es relevante ahora porque representa una apuesta por modelos pequenos, abiertos y ejecutables en hardware de bajo consumo, con documentacion explicita sobre memorias estimadas por dispositivo y una postura declarada de libertad creativa sin restricciones artificiales anadidas por el publicador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-2B, no se detalla variante especifica) |
| Parametros totales | 1.881.825.088 (~2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (configurado en builds Ollama) |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q8_0 (GGUF); MLX 4-bit |
| Idiomas soportados | ingles (segun metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

ThoxHeretic-2B parte del modelo base Qwen/Qwen3.5-2B y se entrena mediante destilacion de conocimiento desde el modelo profesor ThoxHeretic-9B (en cuantizacion Q4_K_M). El proceso de entrenamiento consistio en un LoRA fusionado de rango 64, con 1 epoca y 250 pasos de optimizador, sobre el dataset HuggingFaceH4/ultrachat_200k. El estudiante aprende de las respuestas y preferencias de tokens del profesor manteniendo la arquitectura base original.

La torre de vision permanece congelada durante la destilacion de texto, y el repositorio incluye un proyector de vision F16 para llama.cpp y una build MLX 4-bit. Las etiquetas de la model card indican soporte de modo thinking, que puede desactivarse en Ollama mediante el parametro `think=false`. No se proporcionan detalles adicionales sobre numero total de tokens de entrenamiento, composicion completa del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto para chat local, resumenes cortos y borradores.
- Razonamiento y matematicas basicas (con resultados de benchmark reportados frente al modelo base).
- Soporte de tool calling nativo (se reporta metrica de llamadas a herramientas nativas/exactas).
- Modo thinking configurable (etiquetas think), desactivable en Ollama.
- Capacidad multimodal parcial: incluye proyector de vision F16 para llama.cpp y build MLX 4-bit, aunque la torre de vision estuvo congelada durante la destilacion de texto.
- Ejecucion on-device en dispositivos como Allwinner A733 (ThoxAir, ThoxMini, ThoxClip) y runtimes Apple via MLX.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Chat local en dispositivos de bajo consumo: el modelo cabe en ~1,5 GB de memoria con Q4_K_M y contexto de 4K, lo que permite ejecutarlo en placas como el Allwinner A733 con 4 GB de RAM mediante Ollama.
- Redaccion y borradores de texto: adecuado para generar borradores cortos y resumenes en aplicaciones de escritorio o moviles donde no se quiere depender de la nube.
- Asistentes personales en iPhone: la build MLX 4-bit permite integracion en runtimes Apple compatibles para tareas de chat y resumen.
- Prototipado rapido de aplicaciones de chat: el endpoint local de Ollama permite integrar el modelo en aplicaciones mediante la API `/api/chat` con parametros de thinking desactivables.
- Evaluacion de destilacion de conocimiento: util como caso de estudio de destilacion LoRA r64 desde un modelo 9B a un 2B con dataset ultrachat_200k.
- Pipelines con tool calling en entornos con recursos limitados: el soporte de llamadas a herramientas permite construir agentes sencillos en hardware modesto, aunque con las limitaciones de un modelo de 2B.
- Generacion de texto en entornos sin conexion: al ser un modelo abierto y pequeno, puede desplegarse en entornos aislados sin acceso a internet.

## Benchmarks y rendimiento

La model card reporta resultados comparativos entre el modelo base y el estudiante, pero los valores numericos concretos no estan disponibles en la informacion proporcionada. Se indica que existen metricas para GSM8K, MATH L1-4, ARC-C y tool calls (nativas/exactas), y que los resultados por cuantizacion estan marcados como no disponibles ("Per-quant benchmark scores are unavailable").

| Metrica | Base | Estudiante |
|---|---|---|
| GSM8K | no disponible | no disponible |
| MATH L1-4 | no disponible | no disponible |
| ARC-C | no disponible | no disponible |
| Tool calls (nativo / exacto) | no disponible | no disponible |

## Requisitos de hardware

- Memoria estimada de ejecucion (modelo de texto + cache de 4K + margen del runtime):
  - Q4_K_M: 1.526 MiB (dispositivo ThoxAir, Allwinner A733 + XIAO ESP32-S3 Sense, 4 GB).
  - Q8_0: 2.222 MiB (dispositivos ThoxMini y ThoxClip, Allwinner A733, 12 GB).
- Tamano de archivos GGUF: Q4_0 1.20 GB, Q4_K_M 1.29 GB, Q8_0 2.01 GB.
- Cabe en GPUs de consumo: si, al tratarse de un modelo de ~2B con cuantizaciones de ~1,2-2 GB; no se especifican modelos concretos de GPU recomendados.
- Opciones de despliegue: Ollama (tags `latest`, `thoxair`, `thoxmini`, `thoxclip`, `thoxultra`), llama.cpp (con proyector de vision F16), MLX 4-bit para Apple, transformers con safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Las estimaciones de memoria excluyen el sistema operativo y cualquier proyector de vision cargado por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxHeretic-2B | ~2B | 4.096 | Apache-2.0 | Hugging Face, Ollama, MLX | Destilado de ThoxHeretic-9B sobre Qwen3.5-2B |
| Qwen/Qwen3.5-2B | ~2B | no disponible | no disponible | Hugging Face | Modelo base del que parte ThoxHeretic-2B |
| ThoxHeretic-9B | no disponible | no disponible | no disponible | no disponible | Modelo profesor usado en la destilacion |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: la propia model card advierte que el modelo puede omitir detalles, malinterpretar instrucciones y producir errores con confianza.
- Idiomas: los metadatos indican solo ingles; no hay soporte multilingue confirmado.
- Contexto limitado a 4.096 tokens en las builds publicadas, lo que restringe conversaciones largas y documentos extensos.
- Evaluacion de seguridad limitada: la evaluacion de rechazos cuenta marcadores de texto en dos conjuntos de prompts; la correccion factual y la seguridad real requieren revision separada.
- Uso comercial: la licencia Apache-2.0 permite uso comercial, pero la model card declara una postura de libertad creativa sin restricciones artificiales anadidas por el publicador, lo que traslada la responsabilidad de uso al desarrollador.
- Los benchmarks por cuantizacion no estan disponibles; solo se han hecho pruebas de humo de generacion de texto para las tres cuantizaciones.
- La torre de vision estuvo congelada durante la destilacion de texto, por lo que las capacidades visuales pueden ser limitadas y no estan evaluadas en la informacion disponible.
- Las estimaciones de memoria no incluyen sistema operativo ni proyector de vision cargado por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxHeretic-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Paper de referencia de destilacion (arxiv:1503.02531): https://arxiv.org/abs/1503.02531
