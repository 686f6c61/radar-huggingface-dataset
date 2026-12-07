# Xylolabs/clairic-flash-MLX-4bit

## Resumen

clairic-flash-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Cloudflare/clairic-flash, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base pertenece a la familia qwen3_5 segun las etiquetas del repositorio, cuenta con 8.953.803.264 parametros totales y esta orientado a generacion de texto y conversacion. La cuantizacion reduce el peso del repositorio a 5,2 GB, lo que permite ejecutar el modelo en equipos con memoria unificada desde 16 GB.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de casi 9.000 millones de parametros en hardware de consumo de Apple, con una ventana de contexto declarada de 32K tokens en todas las configuraciones de memoria listadas por el autor. El proceso de cuantizacion emplea calibracion Hessian OBS con precision mixta (4, 6 y 8 bits en capas afines, grupo de 64, normas, escalas y sesgos en BF16), y el autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16.

La licencia es Apache 2.0, lo que facilita su uso comercial. No obstante, la informacion disponible sobre el modelo base es limitada: no se detallan idiomas soportados, composicion del dataset de entrenamiento ni resultados de benchmarks estandar, por lo que muchas de las filas de esta ficha quedan marcadas como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, segun etiquetas del repo); detalles no disponibles |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4 bits con mezcla 4/6/8 bits (afinidad por capa), grupo 64, normas/escalas/sesgos en BF16; existe variante 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clairic-flash se etiqueta como perteneciente a la familia qwen3_5, lo que sugiere una arquitectura transformer derivada de la linea Qwen 3.5, aunque la informacion proporcionada no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. Tampoco se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La contribucion tecnica de esta publicacion es la cuantizacion: Xylolabs aplica calibracion Hessian OBS con precision mixta (4 bits en la mayoria de pesos, 6 y 8 bits en capas seleccionadas), grupo de cuantizacion de tamano 64 y mantenimiento de normas, escalas y sesgos en BF16. El autor reporta una divergencia KL media de 0,028139 frente a la referencia BF16 en WikiText-2 (acuerdo top-1 del 92,67%) y de 0,029051 en prosa reservada (acuerdo top-1 del 92,46%), lo que indica una degradacion moderada respecto al modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation) y la etiqueta conversational.
- Razonamiento y generacion de codigo: capacidades esperables por la familia qwen3_5, aunque no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion local en Apple Silicon mediante MLX, con contexto de 32K tokens.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en equipos con 16 GB de memoria unificada, lo que lo hace adecuado para prototipos y uso personal sin depender de la nube.
- Generacion de texto en aplicaciones de escritorio para macOS: al ejecutarse con MLX sobre Apple Silicon, se integra en apps nativas que requieran inferencia local con baja dependencia de red.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir o extraer informacion de contratos, articulos o transcripciones de varias decenas de paginas en una sola pasada.
- Prototipado rapido de pipelines de NLP: la licencia Apache 2.0 y el formato MLX facilitan experimentar con generacion de texto en entornos de investigacion sin coste de licencia.
- Evaluacion comparativa de cuantizaciones: sirve como referencia practica para medir el impacto de la cuantizacion 4 bits frente a la variante 8 bits del mismo autor en tareas reales.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, lo que encaja en escenarios con requisitos de confidencialidad.
- Educacion y demos interactivas: un modelo de 9.000 millones de parametros ejecutable en un MacBook Air permite demostraciones en vivo sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Solo se reportan metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Metrica | WikiText-2 | Prosa reservada |
|---|---:|---:|
| Divergencia KL media | 0,028139 | 0,029051 |
| Acuerdo top-1 | 92,67% | 92,46% |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 5,14 GB de pesos en 4 bits; con contexto de 32K se recomienda al menos 16 GB de memoria unificada.
- Equipos compatibles segun el autor: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 o 256 GB de memoria unificada.
- Cabe en GPU de consumo: si, en Apple Silicon desde 16 GB; no se documenta soporte para GPU NVIDIA en esta publicacion (formato MLX).
- Opciones de despliegue: mlx_lm (comando `mlx_lm.generate`), ecosistema MLX para Apple Silicon. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---:|---|---|---|---|
| Xylolabs/clairic-flash-MLX-4bit | 8.953.803.264 | 32K | 4 bits mixta (4/6/8) | apache-2.0 | Apple Silicon (MLX) |
| Xylolabs/clairic-flash-MLX-8bit | no disponible | 32K (segun autor) | 8 bits | apache-2.0 | Apple Silicon (MLX) |
| Cloudflare/clairic-flash (base) | no disponible en la informacion | no disponible | BF16 | apache-2.0 (segun repo derivado) | Generico |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: el acuerdo top-1 del 92,46-92,67% frente a BF16 implica que aproximadamente 7-8 de cada 100 predicciones de token difieren del modelo original.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue es incierto y debe validarse antes de usarlo en produccion.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento del modelo base.
- El formato MLX limita el despliegue a Apple Silicon; no es portable directamente a GPU NVIDIA o entornos de servidor tradicionales sin conversion.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Cloudflare/clairic-flash antes de un uso comercial a gran escala.
- El repositorio tiene muy pocas descargas (78) y ningun like, lo que sugiere poca validacion comunitaria.
- La fecha de creacion (2026-12-03) y la referencia al commit `36ad68b9` del modelo base no se pueden contrastar con la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-MLX-4bit
- Variante 8 bits del mismo autor: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
