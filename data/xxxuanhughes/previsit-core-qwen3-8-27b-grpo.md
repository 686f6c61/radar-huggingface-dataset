# XXXuanHughes/PreVisit-Core-Qwen3.8-27B-GRPO

## Resumen
PreVisit-Core-Qwen3.8-27B-GRPO es una variante afinada mediante GRPO (Group Relative Policy Optimization) del modelo Qwen3.8-27B, publicada por el usuario XXXuanHughes en Hugging Face. El modelo base es un modelo denso de 27.000 millones de parametros de la familia Qwen, con arquitectura causal de lenguaje combinada con un codificador de vision (modelo nativo vision-lenguaje) y una ventana de contexto de 262.144 tokens ampliable hasta 1.000.000. El pipeline declarado es image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto.

El modelo esta disenado para tareas de codigo, trabajo profesional, investigacion y tareas agente de largo horizonte, con control flexible del modo de razonamiento (etiquetas think activables o desactivables por peticion, ajuste de `reasoning_effort` y retencion del contexto de razonamiento mediante `preserve_thinking`). La variante GRPO anade un ajuste por refuerzo sobre el modelo post-entrenado base.

Es relevante porque ofrece un modelo denso de 27B con vision nativa y contexto muy largo bajo licencia Apache 2.0, lo que facilita el despliegue comercial sin restricciones. El repositorio pesa 55,6 GB en formato safetensors y es compatible con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo causal de lenguaje denso con codificador de vision; capas hibridas Gated DeltaNet (atencion lineal) y Gated Attention |
| Parametros totales | 27B (segun model card; recuento no verificado por Hugging Face) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, ampliable hasta 1.000.000 |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |
| Dimension oculta | 5120 |
| Numero de capas | 64 |
| Disposicion de capas | 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Cabezas de atencion lineal (Gated DeltaNet) | 48 para V, 16 para QK; dimension de cabeza 128 |
| Cabezas de atencion (Gated Attention) | 24 para Q, 4 para KV; dimension de cabeza 256; RoPE dim 64 |
| FFN intermedio | 17.408 |
| Embedding / salida LM | 248.320 (con padding) |
| MTP (Multi-Token Prediction) | Entrenado con multiples pasos |

## Arquitectura y entrenamiento
El modelo combina un codificador de vision con un transformer causal de 64 capas y dimension oculta 5120. La innovacion arquitectonica principal es el uso de Gated DeltaNet (atencion lineal con 48 cabezas para V y 16 para QK) intercalado con capas de Gated Attention clasica (24 cabezas Q, 4 cabezas KV) en un patron de 3:1, lo que reduce el coste computacional para contextos muy largos. Incorpora Multi-Token Prediction (MTP) entrenado con multiples pasos, util para decodificacion especulativa y aceleracion de inferencia.

El entrenamiento se realizo en dos fases: pre-entrenamiento y post-entrenamiento. La variante especifica publicada en este repositorio aplica GRPO sobre el modelo base Qwen3.8-27B. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas adicionales como RLHF o DPO en esta variante concreta. El control de razonamiento se expone mediante los parametros `reasoning_effort` y `preserve_thinking`, y el modo de razonamiento puede desactivarse por peticion.

## Capacidades
- Generacion de texto y razonamiento en dominios de codigo, trabajo profesional e investigacion.
- Comprension nativa de imagenes y videos (diagramas STEM, documentos y videos de hasta una hora).
- Soporte de tool calling y function calling para integracion en agentes.
- Ejecucion de tareas agente de largo horizonte con planificacion autonoma y manejo de retroalimentacion del entorno.
- Modo de razonamiento flexible: activado por defecto, desactivable por peticion, con ajuste de profundidad (`reasoning_effort`) y retencion del razonamiento historico (`preserve_thinking`).
- Multilingue: no se detalla la lista de idiomas soportados.
- Compatibilidad con proveedores de despliegue: Transformers, vLLM, SGLang y TokenSpeed.
- Compatible con endpoints de Hugging Face y herramientas de desarrollo estandar.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multiturno con contexto largo gracias a sus 262.144 tokens nativos, y comprender capturas de pantalla o imagenes enviadas por el usuario.
- Generacion y revision de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revisiones automaticas, sugerencias de parches y ejecucion de tareas en terminal (Terminal Bench 2.1 en la model card).
- Agentes autonomos de largo horizonte: planificacion de tareas multi-paso con retroalimentacion del entorno, adecuado para automatizacion de flujos de trabajo en entornos de desarrollo.
- Analisis de documentos y diagramas STEM: al ser un modelo vision-lenguaje nativo, puede extraer informacion de graficos, diagramas tecnicos y documentos escaneados.
- Procesamiento de videos de larga duracion: soporta videos de hasta una hora, util para analisis de grabaciones, transcripcion resumida y extraccion de eventos.
- Asistente de investigacion: busqueda bibliografica y sintesis de documentacion tecnica con contexto extendido hasta 1M de tokens, comodo para corpus extensos.
- Analisis de datos y trabajo profesional: generacion y depuracion de hojas de calculo, guiones de analisis y reportes estructurados.
- Integracion como backend de copilotos de IDE: compatible con vLLM y SGLang para servir peticiones concurrentes con modos de razonamiento ajustables.

## Benchmarks y rendimiento
La model card incluye una tabla comparativa de rendimiento textual frente a Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, con una fila parcialmente visible para la metrica "Terminal Bench 2.1 (Terminus)" dentro de la categoria Coding. Los valores numericos de dicha tabla no estan completos en la informacion proporcionada, por lo que no se pueden reproducir de forma fiable.

| Metrica | Qwen3.8-27B | Qwen3.6-27B | Qwen3.7-Plus | Muse Glimmer-30B | Opus4.6 Max |
|---|---|---|---|---|---|
| Terminal Bench 2.1 (Terminus) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados numericos completos de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (no verificada por Hugging Face): en FP16 aproximadamente 55-60 GB segun el tamano del repositorio (55,6 GB), coherente con un modelo denso de 27B en precision estandar.
- Cuantizacion en 8 bits: estimado en torno a 30 GB, apto para GPUs de 32 GB o superiores.
- Cuantizacion en 4 bits: estimado en torno a 16-18 GB, apto para RTX 4090 (24 GB) y GPUs de 24 GB en general.
- GPUs recomendadas: A100 80 GB, H100 80 GB, H200 y GPUs profesionales equivalentes para FP16 con contexto largo; RTX 4090 o RTX 6000 Ada para cuantizaciones de 4-8 bits.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con cuantizacion de 4 bits; en 8 bits queda al limite de 32 GB (no cabe en RTX 4090).
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (segun la model card); llama.cpp y Ollama no estan confirmados en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Referencia en model card |
|---|---|---|---|---|---|
| PreVisit-Core-Qwen3.8-27B-GRPO | 27B (denso) | 262.144 nativos, hasta 1.000.000 | Si (imagen y video) | Apache 2.0 | Este repositorio |
| Qwen3.6-27B | 27B (denso) | No disponible | No disponible | No disponible | Comparado en benchmarks de la model card |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | No disponible | Comparado en benchmarks de la model card |
| Muse Glimmer-30B | 30B (no disponible) | No disponible | No disponible | No disponible | Comparado en benchmarks de la model card |
| Opus4.6 Max | No disponible | No disponible | No disponible | No disponible | Comparado en benchmarks de la model card |

Los datos detallados de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Repositorio con 0 descargas y 0 likes: no existe validacion comunitaria del ajuste GRPO publicado.
- Recuento de parametros sin verificar por Hugging Face; el tamano exacto del ajuste GRPO no se documenta.
- No se detalla la lista de idiomas soportados mas alla de lo que declare el modelo base; conviene validar comportamiento multilingue antes de produccion.
- Riesgo de alucinacion en tareas de razonamiento abierto y generacion factual, comun en modelos de este tipo; no se aportan datos de calibracion.
- El modo de razonamiento esta activado por defecto en la model card, lo que puede incrementar el consumo de tokens y latencia si no se desactiva por peticion.
- Las tarjetas de benchmark estan incompletas en la documentacion publicada; no se pueden extraer cifras definitivas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se publica por un usuario individual y no por Qwen; conviene verificar la trazabilidad del ajuste GRPO.
- No se indica si el modelo base Qwen3.8-27B oficial existe bajo la misma licencia; el autor de este repositorio no es Qwen.
- El nombre del repositorio sugiere un ajuste orientado a "PreVisit-Core", pero no se documenta el proposito clinico ni el dataset usado en el ajuste.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/XXXuanHughes/PreVisit-Core-Qwen3.8-27B-GRPO
- Qwen Cloud (servicio gestionado citado en la model card): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
- No se han aportado enlaces adicionales a papers, blogs o repositorios.
