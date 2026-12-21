# SadCan/Wasl-0.5B

## Resumen

Wasl-0.5B es un checkpoint fusionado (model merge) y calibrado mediante parada temprana, desarrollado por Muhammad Talal Majeed y Saad Khan (NUST SEECS) como proyecto academico de la asignatura CS-417. Se construye sobre Qwen/Qwen2.5-0.5B, al que se aplica un 75 % de preentrenamiento continuo en urdu seguido de un ajuste fino supervisado (SFT) bilingue urdu-ingles. El modelo resuelve un problema practico: adaptar un modelo base pequeno y mayoritariamente anglofono a un idioma de bajos recursos como el urdu sin perder capacidades de conversacion en ingles.

Con 494.032.768 parametros (aproximadamente 0,5B) y una arquitectura Qwen2 de tipo transformer decoder-only, Wasl-0.5B se posiciona como una opcion ligera para despliegue en dispositivos con recursos limitados. Su relevancia actual radica en que demuestra un flujo reproducible de adaptacion linguistica sobre un modelo base pequeno, publicando artefactos intermedios (checkpoint de CPT y adaptadores LoRA de investigacion) junto con el codigo y la configuracion experimental.

El modelo se distribuye en dos formatos: safetensors en BF16 para uso con Transformers en Python y un GGUF F16 de 994 MB para demos en navegador o en dispositivos. La licencia no esta especificada en la informacion disponible, lo que supone una limitacion importante para su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors), FP16 (GGUF) |
| Idiomas soportados | Urdu (ur), ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (BF16), GGUF (F16) |

## Arquitectura y entrenamiento

Wasl-0.5B hereda la arquitectura Qwen2 del modelo base Qwen/Qwen2.5-0.5B, un transformer decoder-only denso con normalizacion RMSNorm, atencion con sesgo QKV y embeddings de tokens compartidos con la cabeza de salida. El proceso de entrenamiento consta de dos fases documentadas: primero un preentrenamiento continuo (continual pre-training) con un 75 % de datos en urdu, y despues un ajuste fino supervisado bilingue urdu-ingles. El checkpoint final es el resultado de una fusion de pesos calibrada por parada temprana ("stop-calibrated merged checkpoint").

El autor publica artefactos separados para cada etapa: un checkpoint de CPT (`SadCan/Wasl-0.5B-CPT`) y adaptadores de investigacion que incluyen un LoRA entrenado en bucle (`SadCan/Wasl-0.5B-Research`). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en urdu e ingles.
- Razonamiento basico y respuesta a instrucciones en ambos idiomas, heredado del ajuste fino supervisado.
- Capacidad multilingue limitada al par urdu-ingles; no se documenta soporte para otros idiomas.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento explicito (thinking mode), vision, audio ni otras modalidades.
- Compatible con text-generation-inference y endpoints_compatible segun las etiquetas del Hub.

## Casos de uso

- Asistentes conversacionales en urdu para atencion al cliente: el modelo puede gestionar dialogos multi-turno en urdu e ingles gracias al SFT bilingue, aunque la longitud de contexto no esta documentada y conviene validarla antes de desplegar.
- Traduccion y parafraseo urdu-ingles en entornos educativos: util como componente ligero en herramientas de apoyo al aprendizaje de idiomas donde no se requiere un modelo de gran escala.
- Demos interactivas en navegador: el GGUF F16 de 994 MB permite ejecutar el modelo en el cliente mediante runtimes compatibles con GGUF, sin depender de infraestructura de servidor.
- Prototipado academico de adaptacion linguistica: el modelo sirve como referencia reproducible para investigar preentrenamiento continuo en idiomas de bajos recursos, junto con los artefactos de CPT y LoRA publicados.
- Generacion de texto en dispositivos con recursos limitados: con 0,5B parametros, cabe en GPUs de consumo y en CPU con cuantizacion, lo que facilita su integracion en aplicaciones de escritorio o moviles.
- Clasificacion y etiquetado de texto en urdu: puede usarse como base para tareas de extraccion o categorizacion tras ajuste adicional, aprovechando su familiaridad con el idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1 GB de pesos mas overhead de activaciones y cache KV, en torno a 1,5-2 GB en funcion de la longitud de contexto.
- VRAM estimada en GGUF F16: aproximadamente 1 GB de pesos, con overhead adicional segun el runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas RTX 3050, RTX 4060, RTX 4090, A100 o H100; el modelo es sobredimensionado para GPUs de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU con cuantizacion adicional.
- Opciones de despliegue: Transformers (Python), text-generation-inference, runtimes compatibles con GGUF (llama.cpp, Ollama, entre otros).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wasl-0.5B | 494M | No disponible | ur, en | No disponible | Hugging Face (safetensors, GGUF) |
| Qwen/Qwen2.5-0.5B | 494M | 32K (segun model card del base) | Multiples | Apache 2.0 (segun model card del base) | Hugging Face |
| Otros modelos urdu de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

Wasl-0.5B se diferencia de su modelo base Qwen2.5-0.5B por el preentrenamiento continuo en urdu y el SFT bilingue, a costa de una licencia no especificada y de una posible perdida de capacidades en idiomas distintos del urdu y el ingles.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Sesgos conocidos: no documentados, pero al entrenarse sobre datos en urdu e ingles puede heredar sesgos culturales y linguisticos de esas fuentes.
- Riesgo de alucinacion: propio de un modelo de 0,5B parametros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Limitaciones de contexto: la longitud de contexto no esta documentada; el modelo base Qwen2.5-0.5B soporta hasta 32K tokens, pero no se confirma que Wasl-0.5B conserve esa ventana tras el entrenamiento.
- Limitaciones de idioma: solo se documenta soporte para urdu e ingles; el rendimiento en otros idiomas puede degradarse respecto al modelo base.
- Caveat para produccion: el modelo procede de un proyecto academico con 41 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de evaluacion exhaustiva ni de uso en produccion.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/SadCan/Wasl-0.5B
- GGUF F16: https://huggingface.co/SadCan/Wasl-0.5B/blob/main/wasl-0.5b-f16.gguf
- Checkpoint de CPT: https://huggingface.co/SadCan/Wasl-0.5B-CPT
- Adaptadores de investigacion: https://huggingface.co/SadCan/Wasl-0.5B-Research
- Codigo fuente y resultados: https://github.com/TalalMajeed/wasl-0.5b
- Configuracion y salidas del experimento: https://github.com/TalalMajeed/wasl-0.5b/tree/main/experiments/wasl-v1-stop
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
