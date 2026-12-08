# Outlier-Ai/Outlier-Compact-14B-MLX-4bit

## Resumen

Outlier-Compact-14B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen/Qwen2.5-14B-Instruct, publicada por Outlier-Ai para su ejecucion en Apple Silicon (chips M1, M2, M3 y M4) mediante el framework MLX de Apple. El modelo base es un transformer denso de Qwen con 14.770.033.664 parametros y una ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 en la familia Qwen2.5-Instruct), orientado a generacion de texto, conversacion, instrucciones y uso de herramientas.

La relevancia de esta publicacion es, sin embargo, limitada: la propia model card la describe como un "research checkpoint" que no se distribuye en la aplicacion Outlier y que ha sido reemplazado ("superseded") por la linea v1.8 del producto. El autor indica explicitamente que el repositorio se conserva por reproducibilidad e interes historico, no como recomendacion de produccion. Las cifras de rendimiento que pudieran aparecer en revisiones anteriores de la tarjeta deben considerarse provisionales.

Se trata, por tanto, de un artefacto de cuantizacion util para quien quiera reproducir experimentos con Qwen2.5-14B-Instruct en 4 bits sobre Mac, pero no de un modelo entrenado desde cero ni de una propuesta con innovaciones arquitectonicas propias. La licencia Apache 2.0 del modelo base se preserva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), cuantizado a 4 bits para MLX |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen2.5-14B-Instruct (hasta 131.072 con configuracion extendida; no verificado en esta cuantizacion) |
| Tipos de cuantizacion | 4 bits (MLX); la model card menciona la etiqueta awq, sin detallar el esquema exacto de cuantizacion |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 16,7 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-14B-Instruct, un transformer decoder-only denso de la familia Qwen2.5, con atencion por cabezas agrupadas (GQA), RoPE y normalizacion RMSNorm, entrenado por Alibaba con un corpus multilingue de varios billones de tokens y posteriormente afinado por instrucciones y preferencias (SFT y optimizacion de preferencias del tipo DPO). Outlier-Ai no entrena el modelo: solo aplica cuantizacion de 4 bits y lo empaqueta en formato MLX para inferencia en Metal sobre Apple Silicon.

La model card no documenta el proceso de cuantizacion mas alla de la etiqueta "4bit" y la mencion a awq en los tags, ni aporta detalles sobre calibracion, capas excluidas o perdida de calidad medida. Tampoco describe adaptadores, overlays o variantes experimentales concretas, pese a advertir que el artefacto "puede contenerlos". No hay informacion sobre datos de entrenamiento adicionales ni sobre innovaciones tecnicas propias de esta publicacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct.
- Razonamiento y respuesta a instrucciones complejas, heredado de Qwen2.5-14B-Instruct.
- Generacion de codigo y matematicas a nivel del modelo base (sin datos especificos de esta cuantizacion).
- Soporte de function calling / tool use, segun los tags del repositorio (function-calling, tool-use).
- Capacidades multilingues en 15 idiomas, incluido el espanol.
- Ejecucion totalmente local y offline en Apple Silicon mediante MLX.
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Prototipado local en Mac: desarrollar y probar aplicaciones de chat sobre Apple Silicon sin enviar datos a la nube, aprovechando el formato MLX y el soporte Metal.
- Reproduccion de experimentos: comparar el comportamiento de Qwen2.5-14B-Instruct en 4 bits frente a otras cuantizaciones (GGUF, AWQ, 8 bits) para estudiar la perdida de calidad.
- Asistentes de codigo en escritorio: autocompletado y explicacion de fragmentos en un IDE local, con el modelo corriendo en el propio equipo.
- Procesamiento de documentos confidenciales: resumen y extraccion de informacion en entornos con requisitos de privacidad, al no requerir conexion externa.
- Evaluacion de tool calling: validar pipelines de function calling en local antes de desplegarlos en infraestructura mayor.
- Docencia e investigacion: material de laboratorio para ensenar cuantizacion e inferencia en hardware de consumo.
- Base para experimentos de ajuste fino ligero sobre MLX, partiendo de un checkpoint ya cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras de revisiones anteriores son provisionales y provienen de experimentos internos, no de pruebas de release, por lo que no se reproducen aqui.

## Requisitos de hardware

- VRAM/unified memory estimada: en torno a 9-10 GB para los pesos en 4 bits, mas overhead de contexto y cache KV; el repositorio ocupa 16,7 GB, lo que sugiere que parte de los tensores podrian no estar cuantizados o incluir ficheros adicionales.
- GPU recomendadas: no aplica GPU discreta; el modelo esta pensado para Apple Silicon con memoria unificada.
- Cabe en consumer: si, en Mac con 16 GB o mas de memoria unificada; 24-32 GB recomendables para contextos largos.
- Opciones de despliegue: MLX (mlx-lm), mlx-community tooling y la aplicacion Outlier para Mac; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion de formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Outlier-Compact-14B-MLX-4bit | 14,77 B | 32.768 (nativo) | MLX 4 bits | Apache 2.0 | Research, superseded |
| Outlier-Lite-9B-MLX-4bit | no disponible | no disponible | MLX 4 bits | no disponible | Distribuido en la app |
| Outlier-Core-27B-MLX-4bit | no disponible | no disponible | MLX 4 bits | no disponible | Distribuido, tier por defecto |
| Qwen2.5-14B-Instruct (original) | 14,77 B | 32.768 | safetensors fp16/bf16 | Apache 2.0 | Modelo base de referencia |

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo marca como no distribuido y reemplazado; no es la descarga recomendada.
- Calidad degradada por la cuantizacion a 4 bits: no se documenta la perdida medida respecto al modelo base.
- Posibles adaptadores u overlays experimentales sin documentar, segun advierte la propia model card.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en esta version.
- Contexto efectivo limitado a 32.768 tokens salvo configuracion manual; la extension a 131.072 no esta verificada en esta cuantizacion.
- Dependencia exclusiva de Apple Silicon y del framework MLX: no ejecutable en GPU NVIDIA ni en CPU convencional sin conversion.
- El soporte multilingue y de tool calling proviene del modelo base; no hay evaluacion especifica para esta cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero el estado "research" desaconseja su uso en produccion.
- Los enlaces de busqueda web encontrados corresponden a outlier.ai, una plataforma de anotacion distinta del autor del modelo; no deben tomarse como documentacion del mismo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Compact-14B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Tier actual Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Tier actual Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Tier actual Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Tier actual Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Tier multimodal Vision 35B-A3B: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B MLX: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B MLX: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Sitio del autor: https://outlier.host/
