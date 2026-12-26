# Outlier-Ai/Outlier-Compact-14B-MLX-4bit

## Resumen

Outlier-Compact-14B-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo Qwen2.5-14B-Instruct, publicada por Outlier-Ai. Se trata de un checkpoint de investigacion y de caracter historico: la propia model card indica que precede a la linea v1.8 de la aplicacion Outlier, que esta superado y que no es la descarga recomendada en la actualidad. El modelo base es un transformer Qwen2.5 de 14.000 millones de parametros con soporte de tool calling, chat instructivo y 15 idiomas.

Su relevancia es fundamentalmente retrospectiva: sirve para reproducir resultados de una generacion anterior de modelos compactos distribuidos por Outlier para ejecucion local en Apple Silicon mediante MLX (Metal, unified memory), sin conexion y con pesos cuantizados a 4 bits. La model card advierte que las cifras internas proceden de experimentos propios y no de pruebas de release, y que el artefacto puede contener adaptadores, overlays o variantes de cuantizacion experimentales que no llegaron al producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5, segun tag `qwen2`; el repositorio no publica detalle de capas ni dimensiones) |
| Parametros totales | Segun el nombre y el modelo base, 14B (dato no verificado en el repositorio; el recuento de parametros no aparece en la informacion disponible) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | 15: en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX en safetensors (tamano del repo: 16,7 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen/Qwen2.5-14B-Instruct realizada por Outlier-Ai. La arquitectura corresponde a un transformer decoder-only de la familia Qwen2.5; el repositorio no aporta informacion sobre el numero de capas, dimension del modelo, atencion (GQA/MHA) ni sobre el numero de tokens de entrenamiento del modelo base. La cuantizacion en 4 bits se produce para el framework MLX, orientado a GPUs Apple Silicon con memoria unificada y Metal.

No se publican datos propios de entrenamiento, adaptadores concretos, uso de RLHF o DPO, ni innovaciones tecnicas adicionales de la cuantizacion (metodo exacto, granularidad de grupos, calibracion). La model card se limita a indicar que el artefacto proviene de una linea experimental anterior y que las afirmaciones tecnicas de revisiones anteriores deben considerarse provisionales.

## Capacidades

- Generacion de texto, chat instructivo y conversaciones multi-turno.
- Razonamiento y respuesta a preguntas generales en 15 idiomas.
- Tool calling / function calling (segun los tags `function-calling` y `tool-use`).
- Soporte de casos de uso conversacionales y de asistencia tecnica.
- Capacidad de sintesis y resumen.
- Ejemplos de widget incluidos: explicacion de modelos mixture-of-experts, razonamiento sobre privacidad para ejecucion local de LLM y comparacion entre cuantizacion de 4 y 8 bits.
- No se declara soporte de vision, audio ni modo thinking.

## Casos de uso

- Ejecucion local y sin conexion en Mac: el modelo puede cargarse con MLX en un equipo Apple Silicon para generar texto y mantener conversaciones sin salir a la nube, aprovechando los 4 bits de peso y la memoria unificada.
- Asistente de programacion ligero con tool calling: puede invocarse desde scripts de desarrollo para generar fragmentos de codigo, completar funciones o emitir llamadas a herramientas locales siguiendo la API de function calling heredada de Qwen2.5-14B-Instruct.
- Procesamiento de documentacion en local: tareas de resumen y extraccion de informacion sobre textos confidenciales que no deben enviarse a servicios externos, con seleccion de idioma entre los 15 soportados.
- Reproducibilidad de investigacion: como ejemplo historico para comparar cuantizaciones de 4 bits frente al modelo base en MLX, en estudios sobre degradacion por cuantizacion.
- Automatizacion de tareas de escritorio: integracion en flujos de macOS que lancen el modelo en local para clasificar correos, generar borradores o responder formularios mediante tool calling.
- Prototipado de chatbots multilingues: validacion rapida de prompts y cadenas conversacionales en espanol, ingles, chino, aleman, frances, portugues, japones, etc., antes de invertir en hardware o despliegue en servidor.
- Demo de aplicaciones educativas: generacion de explicaciones y preguntas de compresion en dispositivos de estudiantes con Apple Silicon, sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las cifras que aparecian en revisiones anteriores proceden de experimentos internos y no de pruebas de release, y no se incluyen en este repositorio.

## Requisitos de hardware

- VRAM/ memoria: el repositorio ocupa 16,7 GB en disco; en carga en memoria con MLX se reserva aproximadamente ese orden de magnitud, aunque el requisito exacto no esta documentado en la informacion disponible. El recuento de parametros no esta verificado.
- Plataforma: exclusivamente Apple Silicon (M1, M2, M3, M4) con Metal y el framework MLX; no es directamente ejecutable en GPUs NVIDIA sin conversion.
- Configuracion recomendada: Mac con al menos 24-32 GB de memoria unificada para 4 bits; no disponible una cifra oficial del autor.
- No cabe en GPU consumer NVIDIA con la misma pileline sin convertir los pesos a otro formato.
- Opciones de despliegue: MLX / mlx-lm en macOS; no se indican soportes oficiales de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Outlier-Compact-14B-MLX-4bit (este) | 14B (base Qwen2.5-14B-Instruct) | No disponible | MLX 4-bit safetensors | Apache-2.0 | Artefacto de investigacion superado |
| Outlier-Lite-9B-MLX-4bit | 9B | No disponible | MLX 4-bit | Apache-2.0 | Tier gratuito actual del autor |
| Outlier-Quick-26B-MLX-4bit | 26B | No disponible | MLX 4-bit | No disponible en la informacion | Tier Pro actual del autor |
| Qwen/Qwen2.5-14B-Instruct | 14B | No disponible en la informacion | Safetensors (bf16/fp16) | Apache-2.0 | Modelo base original |

El modelo base Qwen2.5-14B-Instruct es la referencia directa; la cuantizacion MLX 4-bit sacrifica precision a cambio de menor huella y ejecucion en Apple Silicon. Los tiers actuales del propio autor (Nano 4B, Lite 9B, Quick 26B, Core 27B) sustituyen a este checkpoint segun la model card.

## Limitaciones y advertencias

- Modelo superado y de investigacion: la propia model card indica que no se distribuye en la aplicacion Outlier y que no es la descarga recomendada; apto solo para reproduccion historica.
- Puede contener adaptadores, overlays o variantes de cuantizacion experimentales no probados en produccion.
- Las cifras de rendimiento de revisiones anteriores de la model card deben tratarse como provisionales; no hay benchmarks publicados en el repositorio.
- Riesgo de alucinacion y degradacion por cuantizacion 4-bit no cuantificado en la informacion disponible.
- Limitaciones de idioma: no se documenta calidad diferenciada por idioma mas alla de la lista de 15 idiomas.
- Restricciones de licencia: Apache-2.0; uso comercial permitido tecnicamente, aunque el propio autor desaconseja su uso en produccion.
- Dependencia de plataforma: requiere MLX y Apple Silicon; sensible a la version de MLX y de macOS.
- La etiqueta `awq` aparece en los tags, pero la model card no documenta una cuantizacion AWQ real; no debe asumirse compatibilidad con runtimes AWQ convencionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Compact-14B-MLX-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio del autor: https://outlier.host/
