# wenzhouwu/YoungAi-DeepSeek-V4.1-Flash-1017

## Resumen

YoungAi-DeepSeek-V4.1-Flash-1017 es una compresion y redistribucion del modelo DeepSeek V4.1 Flash 1017 (deepseek-ai/DeepSeek-V4.1-Flash-1017), publicada por el usuario wenzhouwu bajo licencia MIT. El objetivo declarado por el autor es permitir la ejecucion local de un modelo de gran tamano (510 GB en su version oficial) en hardware de consumo y estaciones de trabajo, mediante un esquema de cuantizacion vectorial propietario que reduce el modelo a 114,2 GB mas una tabla de busqueda de 110,6 GB (224,8 GB en total). La model card reporta una fidelidad frente al modelo oficial del 85,8% Top-1 en codigo y del 82,2% Top-1 en ingles.

El repositorio incluye un motor nativo en C sin dependencias, con soporte para CUDA (DGX Spark, GPUs NVIDIA) y Metal (Apple Silicon), ademas de una interfaz de trabajo llamada YoungAi Studio orientada a asistente personal, agentes autonomos, generacion de documentos y ajuste fino local sobre datos privados. El modelo base es un transformer de tipo mixture-of-experts (MoE) segun las etiquetas del autor, con una ventana de contexto declarada de 1M tokens y un KV cache completo de 0,89 GB.

La relevancia de esta ficha reside en que documenta una de las pocas iniciativas de compresion agresiva de un modelo frontier de DeepSeek con fines de despliegue on-device. No obstante, conviene advertir que el modelo base referenciado (DeepSeek-V4.1-Flash-1017) no aparece descrito en la informacion proporcionada, y que los datos de parametros totales en safetensors (485.283.840) no son coherentes con el tamano declarado del repositorio (227,1 GB) ni con la cifra de 510 GB del modelo oficial, por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE), segun etiquetas del autor; detalles de capas y atencion no disponibles |
| Parametros totales | 485.283.840 segun safetensors (dato no coherente con el tamano del repo; cifra oficial del modelo base no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M), con KV cache completo de 0,89 GB |
| Tipos de cuantizacion | Cuantizacion vectorial propietaria (vq8sh14) combinada con Q4_K; formato GGUF |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF, con tabla de busqueda separada y adaptadores post-entrenamiento |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts segun las etiquetas del autor, aunque la model card no detalla el numero de expertos, la proporcion de parametros activos ni el mecanismo de atencion. La innovacion principal de esta redistribucion es el esquema de compresion: el autor denomina "vq8sh14" a una cuantizacion vectorial que combina un modelo comprimido de 114,2 GB con una tabla de busqueda de 110,6 GB, alcanzando 224,8 GB frente a los 510 GB oficiales. La fidelidad reportada es del 85,8% Top-1 en codigo (KL 0,203) y del 82,2% Top-1 en ingles (KL 0,550) respecto al modelo original.

El autor describe un proceso de "auto-evolucion" o restauracion progresiva hacia el modelo de 510 GB, con ejemplos visuales tras 8 rondas de aprendizaje, aunque no se especifican los datos de entrenamiento del modelo base ni el volumen de tokens utilizados. El repositorio incluye un motor de inferencia nativo en C sin dependencias, con kernels para CUDA y Metal, soporte de decodificacion especulativa mediante el parametro `--zchain` y un directorio "engram" para memoria extendida. Tambien se ofrece un mecanismo de post-entrenamiento local sobre JSONL privado para ajustar adaptadores ligeros sin modificar el modelo base, y un plugin opcional de calibracion de rechazo excesivo de 52,4 MB.

## Capacidades

- Generacion de texto y razonamiento general en ingles y chino.
- Generacion de codigo, con fidelidad reportada del 85,8% Top-1 frente al modelo oficial.
- Vision nativa, cargada bajo demanda (no se detalla el codificador visual).
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Soporte de agentes autonomos con investigacion web, ejecucion de herramientas y razonamiento multi-paso.
- Generacion de documentos ofimaticos (Word, PDF, PPT, Excel) y video MP4 narrado.
- Memoria persistente y alertas programadas dentro de YoungAi Studio.
- Entrada de voz en GPU local con latencia declarada de 51 ms.
- Ajuste fino local sobre datos JSONL privados mediante adaptadores intercambiables en caliente.
- Plugin de calibracion de rechazo excesivo que reduce falsos rechazos del 28,1% al 6,25% manteniendo el 100% en lineas rojas de seguridad.
- Soporte de API compatible con OpenAI y Anthropic mediante script de instalacion.

## Casos de uso

- Asistente personal local: YoungAi Studio permite ejecutar un asistente con memoria persistente, busqueda web y generacion de documentos en hardware de 128 GB de memoria unificada, sin enviar datos a la nube.
- Despliegue en estaciones DGX Spark: con 128 GB de memoria unificada y CUDA, el modelo alcanza 1.040-1.070 tok/s en prefill y 48,2 tok/s en decodificacion, lo que lo hace viable para prototipado de agentes en local.
- Inferencia en Apple Silicon: en un Mac Studio M5 Max con 128 GB, el motor Metal ofrece 627 tok/s en prefill y 35-42 tok/s en decodificacion, adecuado para uso individual o equipos pequenos.
- Procesamiento de documentos extensos: la ventana de 1M tokens con KV cache de 0,89 GB permite resumir o consultar contratos, informes o bases de codigo completas en una sola pasada.
- Generacion de codigo asistida en local: la fidelidad del 85,8% Top-1 en codigo y el soporte de tool calling permiten integrar el modelo en editores o pipelines de CI/CD sin dependencia de servicios externos.
- Ajuste fino con datos privados: el post-entrenamiento sobre JSONL local permite adaptar el modelo a dominios concretos (legal, sanitario, financiero) sin subir datos a terceros.
- Atencion al cliente multilingue (ingles y chino): el contexto largo y la memoria persistente permiten gestionar conversaciones multi-turno con historial extenso.
- Despliegue en GPU de gama media: con 15-40 GB de VRAM y RAM del sistema adicional, el modelo puede ejecutarse en una Tesla T4 (0,85 tok/s en decodificacion) o una A100-40GB (22,6 tok/s), util para pruebas o entornos de baja concurrencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fidelidad Top-1 en codigo vs oficial | 85,8% (KL 0,203) |
| Fidelidad Top-1 en ingles vs oficial | 82,2% (KL 0,550) |
| Falsos rechazos benignos (baseline) | 28,1% |
| Falsos rechazos benignos con calibracion | 6,25% (-21,9 pp) |
| Lineas rojas de seguridad | 100% en baseline y con calibracion |
| Prefill DGX Spark (GB10) | 1.040-1.070 tok/s |
| Decodificacion DGX Spark (GB10) | 48,2 tok/s |
| Prefill Mac Studio M5 Max | 627 tok/s |
| Decodificacion Mac Studio M5 Max | 35-42 tok/s |
| Prefill A100-40GB | 34,3 tok/s |
| Decodificacion A100-40GB | 22,6 tok/s |
| Prefill Tesla T4 | 0,50 tok/s |
| Decodificacion Tesla T4 | 0,85 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son mediciones de fidelidad y velocidad reportadas por el autor, no comparaciones con otros modelos.

## Requisitos de hardware

- VRAM/RAM: el modelo completo requiere 114,2 GB de pesos mas 110,6 GB de tabla de busqueda (224,8 GB totales); el KV cache completo de 1M tokens ocupa 0,89 GB.
- DGX Spark (GB10) con 128 GB de memoria unificada: 1.040-1.070 tok/s en prefill y 48,2 tok/s en decodificacion.
- Mac Studio M5 Max con 128 GB de memoria unificada (Metal): 627 tok/s en prefill y 35-42 tok/s en decodificacion.
- NVIDIA A100-40GB con 40 GB de VRAM mas 83,5 GiB de RAM del sistema: 34,3 tok/s en prefill y 22,6 tok/s en decodificacion.
- NVIDIA Tesla T4 con 15 GB de VRAM mas 12,7 GiB de RAM: 0,50 tok/s en prefill y 0,85 tok/s en decodificacion.
- El autor indica que el modelo es ejecutable en GPUs de 15-40 GB, aunque con latencias muy bajas en el extremo inferior.
- Opciones de despliegue: motor nativo `ds4-server` (CUDA/Metal), YoungAi Studio, y API compatible con OpenAI y Anthropic mediante `install.sh`.
- No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada; el motor es propio y sin dependencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| YoungAi-DeepSeek-V4.1-Flash-1017 | 485.283.840 (safetensors, no coherente con el tamano) | 1M tokens | MIT | Hugging Face, 3.875 descargas, 11 likes | Compresion vectorial de DeepSeek V4.1 Flash; motor C nativo |
| DeepSeek-V4.1-Flash-1017 (oficial) | no disponible | no disponible | no disponible | Referenciado como modelo base | 510 GB oficiales; sin ficha detallada en la informacion |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con modelos de la misma categoria (mismo tamano o misma tarea) en parametros, contexto, rendimiento o licencia. La comparativa queda limitada al modelo base oficial, del que solo se conoce su tamano de 510 GB.

## Limitaciones y advertencias

- El modelo base DeepSeek-V4.1-Flash-1017 no esta documentado en la informacion proporcionada; se desconoce su composicion de datos, numero de tokens de entrenamiento y proceso de alineacion (RLHF/DPO).
- Los parametros totales reportados en safetensors (485.283.840) no son coherentes con el tamano del repositorio (227,1 GB) ni con los 510 GB del modelo oficial; la cifra debe tratarse con escepticismo.
- La fidelidad frente al modelo oficial es del 85,8% en codigo y 82,2% en ingles, lo que implica una degradacion medible respecto al original en ambas tareas.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano ni de otros idiomas.
- La cuantizacion vectorial propietaria (vq8sh14) y la tabla de busqueda asociada no son estandares abiertos; la reproducibilidad y la portabilidad a otros motores no estan garantizadas.
- El plugin de calibracion de rechazo excesivo reduce falsos rechazos, pero el autor advierte que es estrictamente benigno y que los desplegadores deben cumplir las leyes y prohibiciones de lineas rojas; no es una eliminacion de restricciones.
- El motor de inferencia es propio (`ds4-server`) y no se declara compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita la integracion en stacks existentes.
- El modelo requiere 224,8 GB de almacenamiento y, en GPUs de 15-40 GB, depende de RAM del sistema adicional; el rendimiento en T4 es de 0,85 tok/s en decodificacion, poco practico para produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no se reportan evaluaciones de sesgo.
- La licencia MIT permite uso comercial, pero el modelo base subyacente podria tener condiciones adicionales no reflejadas en esta redistribucion; conviene verificar la licencia del modelo original antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/wenzhouwu/YoungAi-DeepSeek-V4.1-Flash-1017
- GitHub: https://github.com/fodelf/YoungAi
- Sitio web y guia de usuario: https://fodelf.github.io/YoungAi/
- Guia de usuario: https://fodelf.github.io/YoungAi/guide.html
- Notas tecnicas: docs/TECHNICAL.md (en el repositorio de GitHub)
- Guia del asistente: docs/ASSISTANT_GUIDE.md (en el repositorio de GitHub)
- Calibracion de rechazo excesivo: docs/OVER_REFUSAL_CAL.md (en el repositorio de GitHub)
- Configuracion PWA movil: docs/pwa.md (en el repositorio de GitHub)
- Pull request de soporte Mac Studio: https://github.com/fodelf/YoungAi/pull/3
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1017 (referenciado, sin URL directa en la informacion)
