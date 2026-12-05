# Outlier-Ai/Outlier-Nano-1.7B-MLX-4bit

## Resumen

Outlier-Nano-1.7B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen3-1.7B de Alibaba, publicada por Outlier-Ai para su ejecucion local en Apple Silicon (M1, M2, M3, M4) mediante el framework MLX de Apple. El modelo base Qwen3-1.7B es un transformer denso de 1.720.574.976 parametros, orientado a generacion de texto, conversacion, instrucciones y uso de herramientas (function calling), con soporte declarado para 15 idiomas.

La relevancia de esta publicacion es limitada: la propia model card la califica como "research checkpoint" y "superseded", es decir, un artefacto de investigacion de una linea anterior del producto Outlier que ya no se recomienda como descarga de produccion. El autor indica explicitamente que no se distribuye en la aplicacion Outlier y que los numeros citados en la tarjeta proceden de experimentos internos, no de las pruebas de release. El repositorio se conserva por reproducibilidad e interes historico.

El interes practico, por tanto, reside en el modelo base Qwen3-1.7B y en el formato MLX 4-bit, que permite ejecutar un LLM de ~1,7B parametros en Macs de consumo con un peso en disco de aproximadamente 1,9 GB. No debe tratarse como un modelo recomendado para nuevos despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B); no disponible el detalle interno de capas y dimensiones en la informacion proporcionada |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (MLX 4-bit); la model card menciona la etiqueta awq, aunque no se detalla el algoritmo exacto de cuantizacion aplicado |
| Idiomas soportados | Ingles, chino, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, arabe, vietnamita, tailandes, neerlandes y polaco |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx); tamano del repo 1,9 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3-1.7B, un transformer denso de la familia Qwen3. La model card de esta publicacion no aporta detalles propios sobre la arquitectura interna (numero de capas, dimension del modelo, atencion, etc.), el volumen de tokens de entrenamiento ni la composicion del dataset; esa informacion corresponderia a la model card original de Qwen3-1.7B, que no forma parte de la informacion proporcionada.

Respecto al proceso de cuantizacion, Outlier-Ai figura como `quantized_by` y la libreria declarada es MLX, lo que implica pesos preparados para ejecutarse sobre Metal en Apple Silicon. La tarjeta advierte que el artefacto puede contener "adaptadores, overlays o variantes de cuantizacion experimentales" que no llegaron al producto final, y que cualquier afirmacion tecnica de revisiones anteriores debe considerarse provisional. No se documentan fases de RLHF, DPO ni innovaciones tecnicas propias de esta publicacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo chat/instruct.
- Razonamiento general y respuesta a instrucciones, segun los ejemplos de la model card (explicaciones divulgativas, resumenes, justificaciones).
- Soporte declarado de function calling y tool use (etiquetas de la model card: `function-calling`, `tool-use`).
- Capacidades multilingues en 15 idiomas, incluido el espanol.
- Ejecucion local y offline en Apple Silicon mediante MLX, sin dependencia de la nube.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Prototipado local en Mac: validar rapidamente flujos de chat o de instrucciones sobre un portatil Apple Silicon antes de invertir en infraestructura, aprovechando el peso de ~1,9 GB del repo.
- Experimentos de investigacion sobre cuantizacion: comparar el comportamiento de un Qwen3-1.7B en 4 bits MLX frente a otras precisiones en tareas controladas, dado el caracter de artefacto de investigacion del checkpoint.
- Asistentes de escritorio offline: integrar el modelo en una aplicacion macOS que requiera privacidad total, procesando texto sin salida a Internet.
- Generacion de texto auxiliar de bajo coste: borradores, resumenes y reformulaciones en un entorno de desarrollo o herramienta interna donde la latencia y el coste importan mas que la calidad maxima.
- Pruebas de function calling en local: ejercitar pipelines de tool use con un modelo pequeno antes de migrar a un modelo mayor del mismo linaje.
- Reproducibilidad de resultados: conservar y reejecutar experimentos historicos de la linea Outlier, que es el proposito declarado del repositorio.
- Educacion y demos: mostrar el funcionamiento de un LLM cuantizado en una charla o taller sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras mencionadas en revisiones anteriores procedian de experimentos internos y no de pruebas de release, y remite a outlier.host para benchmarks verificados del linaje actual, no de este checkpoint.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repo pesa 1,9 GB, por lo que se necesita del orden de 2 a 3 GB de memoria unificada para cargar los pesos y mantener contexto; cifra orientativa, no confirmada en la informacion proporcionada.
- GPU recomendadas: Apple Silicon exclusivamente (M1, M2, M3, M4), segun las etiquetas del modelo; no esta pensado para GPU NVIDIA ni AMD.
- Cabe en equipos de consumo: si, en cualquier Mac con chip de la serie M y memoria suficiente (8 GB en adelante es un margen razonable).
- Opciones de despliegue: libreria MLX (mlx-lm) y el ecosistema MLX Community; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato es MLX y no GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Outlier-Nano-1.7B-MLX-4bit | 1,72B | No disponible | MLX 4-bit | Apache 2.0 | Artefacto de investigacion, obsoleto segun el autor |
| Qwen/Qwen3-1.7B (base) | 1,72B | No disponible | Safetensors | Apache 2.0 | Modelo original, mantenido por Alibaba |
| Outlier-Nano-4B-MLX-4bit | No disponible | No disponible | MLX 4-bit | No disponible | Tier de entrada actual segun el autor |
| Outlier-Core-27B-MLX-4bit | No disponible | No disponible | MLX 4-bit | No disponible | Tier por defecto actual segun el autor |

La comparacion con alternativas fuera del linaje Outlier (por ejemplo, otros modelos de ~1-2B cuantizados para Apple Silicon) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como obsoleto por el propio autor: la model card lo describe como "superseded" y no recomendado para produccion.
- Artefacto de investigacion: puede contener adaptadores u overlays experimentales no validados en el producto final.
- Sin benchmarks de release: no hay cifras verificadas de rendimiento para este checkpoint concreto.
- Riesgo de alucinacion: inherente a un modelo de 1,7B parametros; no se documentan mitigaciones especificas.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; el espanol figura entre los idiomas soportados, pero no se aportan metricas de calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen3-1.7B y el estado experimental del artefacto antes de usarlo en produccion.
- Dependencia de plataforma: solo Apple Silicon con MLX; no es portable a otros aceleradores sin reconversion.
- La model card incluye promociones comerciales y enlaces con parametros de seguimiento; no constituyen documentacion tecnica del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Nano-1.7B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Tier de entrada actual (segun el autor): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Tier por defecto actual (segun el autor): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Tier multimodal actual (segun el autor): https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B MLX 4-bit (segun el autor): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B Instruct MLX 4-bit (segun el autor): https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Sitio del autor: https://outlier.host/
