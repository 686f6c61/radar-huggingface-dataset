# Outlier-Ai/Outlier-Lite-7B-MLX-4bit

## Resumen

Outlier-Lite-7B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen2.5-7B-Instruct, publicada por Outlier-Ai y empaquetada en formato MLX para su ejecucion nativa en Apple Silicon (chips M1, M2, M3 y M4). El modelo base es un transformer decoder-only denso de 7.615.616.512 parametros entrenado por Alibaba Qwen, orientado a chat, instrucciones, generacion de codigo y uso de herramientas. Esta version concreta reduce el peso a aproximadamente 8,6 GB de repositorio mediante cuantizacion de 4 bits, lo que permite inferencia local y offline en equipos Mac sin GPU dedicada.

La relevancia de esta ficha es doble. Por un lado, documenta una via practica para ejecutar un modelo de 7B con contexto largo en hardware de consumo Apple mediante el framework MLX. Por otro lado, la propia model card advierte de que se trata de un artefacto de investigacion obsoleto ("superseded"), anterior a la linea Outlier v1.8, que no se distribuye en la aplicacion Outlier y que se conserva unicamente por reproducibilidad. El autor recomienda acudir a sus tiers actuales (Nano 4B, Core 27B, Vision 35B-A3B) para uso en produccion.

Conviene subrayar que el modelo no introduce arquitectura propia: es una conversion de pesos de Qwen2.5-7B-Instruct. Todas las capacidades tecnicas (contexto de 32.768 tokens en el modelo original, soporte multilingue de 29 idiomas, function calling) provienen del modelo base, mientras que las etiquetas "awq" y "4bit" del repositorio describen el proceso de compresion aplicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2), cuantizado a 4 bits en formato MLX |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B-Instruct; no confirmada de forma explicita en la model card de esta conversion) |
| Tipos de cuantizacion | 4 bits (MLX); el repositorio incluye la etiqueta "awq" junto a "4bit" |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 declarados en el repositorio; Qwen2.5 soporta 29 en el modelo original) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only denso con atencion causal estandar, RoPE y las mejoras introducidas en la familia Qwen2 (QKV bias, normalizacion RMSNorm, activacion SwiGLU). No emplea mezcla de expertos ni atencion lineal: es un denso clasico de 7B. El entrenamiento original de Qwen2.5-7B-Instruct incluyo preentrenamiento sobre un corpus de aproximadamente 18 billones de tokens (dato del modelo base, no verificado en esta model card) y un pipeline posterior de ajuste supervisado y optimizacion por preferencias (DPO) para alineamiento conversacional.

Esta publicacion concreta no aporta entrenamiento nuevo: es una conversion de pesos a 4 bits para MLX. La model card menciona que el artefacto puede contener "adaptadores, overlays o variantes de cuantizacion experimentales que no llegaron al producto final", por lo que las afirmaciones tecnicas de revisiones anteriores de la tarjeta deben considerarse provisionales. No se documentan en la informacion disponible ni el numero de tokens de calibracion, ni la composicion del dataset de cuantizacion, ni si se aplico AWQ real o solo se etiqueto como tal.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat/instruct.
- Razonamiento general y respuesta a preguntas de conocimiento.
- Generacion y explicacion de codigo en multiples lenguajes.
- Matematicas de nivel medio y resolucion de problemas paso a paso.
- Function calling y tool use (capacidad heredada de Qwen2.5-7B-Instruct).
- Soporte multilingue en 15 idiomas declarados (incluido el castellano).
- Ejecucion 100% local y offline en Apple Silicon mediante MLX y Metal.
- Capacidad de resumen y reescritura de documentos largos gracias al contexto extendido del modelo base.
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente de escritorio privado en Mac: ejecucion local con MLX sobre chips M1-M4 para conversaciones sin enviar datos a la nube, adecuado para entornos con requisitos de confidencialidad.
- Prototipado rapido de aplicaciones de chat: al ocupar unos 8,6 GB y cargar en memoria unificada, permite iterar en un portatil Apple sin infraestructura GPU.
- Procesamiento de documentos de longitud media: con contexto de hasta 32.768 tokens (segun el modelo base) puede resumir contratos, informes o transcripciones en una sola pasada.
- Generacion de codigo en local: util para autocompletado y explicacion de fragmentos en editores, sin dependencia de API externa.
- Automatizacion con function calling: integrable en scripts y agentes ligeros que invocan herramientas locales (ficheros, shell, APIs internas) mediante el soporte de tool use de Qwen2.5.
- Traduccion y asistencia multilingue: cubre 15 idiomas declarados, suficiente para soporte interno en equipos internacionales.
- Base para experimentos de cuantizacion: sirve como referencia para comparar calidad 4-bit frente a 8-bit o FP16 en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las cifras de revisiones anteriores eran de experimentos internos y no de tests de release, por lo que no se reproducen aqui.

## Requisitos de hardware

- VRAM/memoria unificada estimada: en torno a 8-9 GB para los pesos en 4 bits, mas overhead de contexto y KV cache; se recomienda un minimo de 16 GB de memoria unificada.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4) mediante Metal y MLX. No esta pensado para CUDA.
- Cabe en Mac consumer: si, en equipos con 16 GB o mas de memoria unificada; en modelos de 8 GB es inviable.
- Opciones de despliegue: framework MLX (mlx-lm), aplicacion Outlier para Mac (aunque esta version no se distribuye en ella) y scripts propios con la libreria mlx. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI por el formato de pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Lite-7B-MLX-4bit | 7,6B | 32.768 (modelo base) | MLX 4-bit | Apache 2.0 | Hugging Face (artefacto obsoleto) |
| Qwen2.5-7B-Instruct (original) | 7,6B | 32.768 | safetensors FP16/BF16 | Apache 2.0 | Hugging Face, ampliamente soportado |
| Outlier-Lite-9B-MLX-4bit | no disponible | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face (tier actual del autor) |
| Outlier-Nano-4B-MLX-4bit | no disponible | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face (tier de entrada actual) |

## Limitaciones y advertencias

- Artefacto obsoleto: el propio autor lo marca como "superseded" y no recomendado para produccion; se conserva solo por reproducibilidad.
- No se distribuye en la aplicacion Outlier; el producto actual usa otros tiers.
- Posibles adaptadores u overlays experimentales no validados en el producto final.
- La etiqueta "awq" no esta confirmada tecnicamente en la model card; la cuantizacion real puede diferir.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion a 4 bits.
- Sesgos heredados de los datos de entrenamiento de Qwen2.5, no auditados en esta conversion.
- Limitado a hardware Apple Silicon; no ejecutable en CUDA ni en CPU x86 con las herramientas habituales.
- Idiomas declarados reducidos a 15 frente a los 29 del modelo original; la calidad en idiomas minoritarios puede degradarse.
- Licencia Apache 2.0 permite uso comercial, pero el estado obsoleto desaconseja su despliegue en produccion.
- Sin benchmarks publicados que respalden la calidad tras la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Lite-7B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Tier actual Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Tier actual Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Tier actual Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Tier actual Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Tier multimodal Vision 35B-A3B: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B MLX: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B MLX: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Sitio del autor: https://outlier.host/
- Framework MLX: https://github.com/ml-explore/mlx
- Nota: los resultados de busqueda web sobre "outlier.ai" corresponden a una red de anotacion de datos sin relacion con Outlier-Ai, por lo que no se incluyen como enlaces del modelo.
