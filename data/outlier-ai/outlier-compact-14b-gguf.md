# Outlier-Ai/Outlier-Compact-14B-GGUF

## Resumen

Outlier-Compact-14B-GGUF es una cuantizacion en formato GGUF del modelo Qwen2.5-14B-Instruct, publicada por Outlier-Ai para su uso en inferencia local con llama.cpp, Ollama, LM Studio y Jan. El modelo base es un transformer denso de 14.770.033.664 parametros (aproximadamente 14,8 mil millones), desarrollado originalmente por Alibaba Qwen, con licencia Apache 2.0 y soporte para 15 idiomas.

El problema que resuelve es llevar un modelo de 14B a hardware de consumo (CPU y GPU de gama media) mediante cuantizacion de 4, 5 y 8 bits, manteniendo capacidades de generacion de texto, conversacion, function calling y razonamiento multilingue. Es relevante para desarrolladores que necesitan ejecutar un LLM de calidad media-alta de forma offline, sin depender de APIs en la nube.

Sin embargo, la propia model card del autor indica que este repositorio es un artefacto de investigacion obsoleto ("superseded"), no recomendado para produccion, y que ha sido sustituido por la linea v1.8 de Outlier (Nano 4B, Lite 9B, Quick 26B, Core 27B). El repositorio se conserva por reproducibilidad e interes historico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-14B-Instruct) |
| Parametros totales | 14.770.033.664 (aprox. 14,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | 4-bit, 5-bit, 8-bit (GGUF) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 19,5 GB |
| Modelo base | Qwen/Qwen2.5-14B-Instruct |
| Cuantizado por | Outlier-Ai |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen2.5-14B-Instruct, un transformer denso de la familia Qwen2.5 de Alibaba. Al tratarse de una cuantizacion y no de un modelo entrenado desde cero por Outlier-Ai, la arquitectura, los datos de entrenamiento y las innovaciones tecnicas corresponden al modelo base original; la model card de este repositorio no documenta detalles de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La model card advierte que este fue un artefacto de investigacion o preview y que "puede contener adaptadores experimentales, overlays o variantes de cuantizacion que no llegaron al producto final", por lo que cualquier afirmacion tecnica de revisiones anteriores de la card debe considerarse provisional. No se documentan innovaciones tecnicas propias de Outlier-Ai en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct/chat.
- Razonamiento y conocimiento general (heredados del modelo base Qwen2.5-14B-Instruct).
- Soporte de function calling / tool calling (etiqueta `function-calling` en los metadatos).
- Capacidades multilingues en 15 idiomas: ingles, chino, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, arabe, vietnamita, tailandes, neerlandes y polaco.
- Ejecucion local y offline en Windows, Linux y macOS (etiquetas `offline`, `on-device`, `cpu`, `edge-ai`).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Asistente de chat local offline: el modelo puede gestionar conversaciones multi-turno en el escritorio del usuario sin conexion a internet, usando llama.cpp, Ollama o LM Studio, lo que resulta adecuado para escenarios de privacidad donde no se quieren enviar datos a la nube.
- Generacion de codigo asistida en el IDE: al soportar function calling y estar disponible en GGUF, puede integrarse en herramientas locales de autocompletado o agentes de codigo que invocan funciones del entorno.
- Automatizacion de tareas con tool calling: en un pipeline local, el modelo puede decidir que funcion invocar (consulta a base de datos, llamada a API interna) y formatear la respuesta, aprovechando la etiqueta `function-calling`.
- Procesamiento multilingue de documentos: con soporte para 15 idiomas, puede resumir, traducir o clasificar textos en espanol, chino, arabe o tailandes en un entorno on-premise.
- Prototipado e investigacion reproducible: al ser un artefacto de investigacion preservado, sirve para reproducir experimentos de cuantizacion 4/5/8 bits y comparar calidad frente al modelo base.
- Atencion al cliente en entornos air-gapped: en organizaciones con requisitos de aislamiento de red, el modelo puede desplegarse en CPU o GPU de gama media para responder consultas frecuentes sin salida a internet.
- Educacion y demostraciones: por su tamano manejable en cuantizacion 4-bit, es util para ensenar conceptos de LLM local en portatiles o equipos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los numeros de sus experimentos internos no corresponden a tests de release, y no incluye tablas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia orientativa por tamano del modelo base (14,8B) y cuantizacion GGUF, los pesos en 4-bit rondarian los 8-9 GB, en 5-bit unos 10-11 GB y en 8-bit unos 15-16 GB, mas overhead de contexto KV cache (estimacion, no dato del autor).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPU consumer de 12-16 GB (por ejemplo RTX 3060 12GB, RTX 4070 Ti, RTX 4080) en cuantizacion 4-bit, y en GPU de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: si, previsiblemente en cuantizacion 4-bit y 5-bit en GPU de 12 GB o mas; en 8-bit requeriria 16 GB o mas. No confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan (todas citadas en las etiquetas del repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Outlier-Compact-14B-GGUF | 14,8B | no disponible | Apache 2.0 | GGUF | Cuantizacion de Qwen2.5-14B-Instruct, obsoleto segun el autor |
| Qwen2.5-14B-Instruct | 14,8B | no disponible en la informacion | Apache 2.0 | safetensors | Modelo base original, sin cuantizar |
| Outlier Lite 9B (MLX-4bit) | 9B (aprox.) | no disponible | no disponible | MLX 4-bit | Tier actual gratuito de Outlier para Mac |
| Outlier Quick 26B (MLX-4bit) | 26B (aprox.) | no disponible | no disponible | MLX 4-bit | Tier Pro actual de Outlier para Mac |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo obsoleto: la model card lo declara explicitamente "superseded" y no recomendado para produccion; se conserva solo por reproducibilidad e interes historico.
- Artefacto de investigacion: puede contener adaptadores, overlays o variantes de cuantizacion experimentales que no llegaron al producto final.
- Riesgo de alucinacion: inherente a los LLM del tipo instruct; no se documentan mitigaciones especificas en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada; dependen del modelo base Qwen2.5-14B-Instruct.
- Limitaciones de contexto e idioma: la longitud de contexto no se documenta en esta ficha; el soporte multilingue cubre 15 idiomas, pero no se detalla el rendimiento por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card remite a los terminos de licencia originales del modelo base; conviene verificar la licencia de Qwen2.5-14B-Instruct antes de uso comercial.
- Caveat de produccion: al ser un checkpoint de investigacion sin benchmarks de release, no debe usarse como base para decisiones de despliegue sin validacion propia.
- La model card incluye contenido promocional de la app Outlier (precios, enlaces con parametros UTM); ese contenido no debe interpretarse como especificacion tecnica del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Compact-14B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Outlier Nano 4B (MLX-4bit): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B (MLX-4bit): https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B (MLX-4bit): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B (MLX-4bit): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B (MLX-4bit): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio del autor: https://outlier.host/
- Resultados de busqueda web no relacionados con el modelo (red de expertos y juego de palabras "Outlier"): https://outlier.ai/ , https://app.outlier.ai/login , https://playoutlier.com/
