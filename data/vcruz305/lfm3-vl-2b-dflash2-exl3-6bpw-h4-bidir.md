# vcruz305/LFM3-VL-2B-DFlash2-EXL3-6bpw-h4-bidir

## Resumen

LFM3-VL-2B-DFlash2-EXL3-6bpw-h4-bidir es una cuantizacion en formato EXL3 (ExLlamaV3) a 6 bits por peso (6bpw) del modelo borrador (draft model) LiquidAI/LFM3-VL-2B-DFlash2, publicado por el usuario vcruz305. El modelo subyacente pertenece a la familia LFM3-VL de LiquidAI, un modelo multimodal de vision y lenguaje de aproximadamente 2.000 millones de parametros, y la variante DFlash2 esta disenada como modelo borrador para decodificacion especulativa sobre el modelo base LiquidAI/LFM3-VL-2B.

El artefacto publicado pesa 0,5 GB y contiene 240.825.600 parametros en los pesos almacenados, lo que refleja la compresion propia de la cuantizacion EXL3 a 6bpw y la naturaleza reducida de un modelo borrador. La nomenclatura "h4-bidir" indica una configuracion de cabezas y atencion bidireccional propia de este tipo de draft models para decodificacion especulativa.

Su relevancia es acotada pero tecnica: permite acelerar la inferencia del modelo LFM3-VL-2B en GPUs de consumo mediante decodificacion especulativa con ExLlamaV3, reduciendo la huella de memoria del borrador a unos pocos cientos de megabytes. El acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face, y la licencia LFM1.0 impone restricciones adicionales de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo borrador DFlash2 para decodificacion especulativa sobre LFM3-VL-2B); detalles internos no disponibles |
| Parametros totales | 240.825.600 (pesos almacenados en la cuantizacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 6 bits por peso (6bpw), variante h4-bidir |
| Idiomas soportados | no disponible |
| Licencia | LFM1.0 (licencia "other" en el Hub) |
| Formato de pesos | safetensors, libreria exllamav3 (EXL3) |
| Modelo base | LiquidAI/LFM3-VL-2B-DFlash2 y LiquidAI/LFM3-VL-2B |
| Tamano del repositorio | 0,5 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion, no un entrenamiento nuevo. Se parte del modelo borrador LiquidAI/LFM3-VL-2B-DFlash2, que forma parte de la familia LFM3-VL de LiquidAI: modelos multimodales de vision y lenguaje de escala 2B. La variante DFlash2 actua como draft model en un esquema de decodificacion especulativa, donde un modelo pequeno propone varios tokens candidatos y el modelo base LFM3-VL-2B los verifica en paralelo, reduciendo el numero de pasos de decodificacion.

La cuantizacion emplea EXL3 (ExLlamaV3) a 6 bits por peso con la variante h4-bidir, que segun la nomenclatura del repositorio combina una configuracion de cabezas "h4" con atencion bidireccional. Los detalles concretos de la arquitectura interna del borrador (numero de capas, dimensiones, mecanismo de atencion exacto) y los datos de entrenamiento del modelo original no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre LFM3-VL-2B.
- Verificacion acelerada de secuencias en pipelines ExLlamaV3.
- Capacidades multimodales heredadas del modelo base LFM3-VL-2B (vision y lenguaje), aunque el borrador en si esta orientado a la propuesta de tokens.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Aceleracion de inferencia local de LFM3-VL-2B: usar este borrador EXL3 junto con el modelo base en ExLlamaV3 para aplicar decodificacion especulativa y reducir la latencia de generacion en GPUs de consumo, aprovechando que el borrador ocupa solo 0,5 GB.
- Despliegue en equipos con VRAM limitada: al comprimir el borrador a 6bpw, se libera memoria para el modelo base y la cache KV en GPUs de 8-12 GB, permitiendo servir el modelo multimodal en estaciones de trabajo modestas.
- Prototipado de pipelines de vision y lenguaje: integrar el par borrador + base en aplicaciones de descripcion de imagenes o respuesta visual donde la latencia interactiva sea critica.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio sirve como referencia para investigar el impacto de la cuantizacion EXL3 en la tasa de aceptacion de tokens del borrador.
- Servicio de inferencia con ExLlamaV3: desplegar el modelo en un servidor con la libreria exllamav3 para atender peticiones de generacion multimodal con throughput mejorado.
- Experimentacion con configuraciones h4-bidir: comparar el rendimiento de esta variante frente a otras cuantizaciones del mismo borrador en terminos de velocidad y calidad de propuesta de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,5 GB en disco y en torno a 0,6-0,8 GB en VRAM segun overhead de ExLlamaV3; el modelo base LFM3-VL-2B requiere memoria adicional (no disponible en la informacion proporcionada).
- GPU recomendadas: cualquier GPU compatible con ExLlamaV3; por el tamano reducido, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, siempre que se sume la memoria del modelo base.
- Cabe en GPU de consumo: si, el borrador por si solo ocupa menos de 1 GB; el conjunto borrador + base depende de la cuantizacion del base.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del formato EXL3); otras opciones como vLLM, llama.cpp u Ollama no estan confirmadas para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Acceso |
|---|---|---|---|---|---|
| LFM3-VL-2B-DFlash2-EXL3-6bpw-h4-bidir (este) | 240,8 M (pesos almacenados) | no disponible | EXL3 / safetensors | LFM1.0 | Restringido |
| LiquidAI/LFM3-VL-2B-DFlash2 | no disponible | no disponible | safetensors | LFM1.0 | no disponible |
| LiquidAI/LFM3-VL-2B | ~2B (modelo base) | no disponible | safetensors | LFM1.0 | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo borrador para decodificacion especulativa: no esta pensado para usarse como modelo generativo autonomo sin el modelo base.
- La cuantizacion a 6bpw puede reducir la tasa de aceptacion de tokens del borrador frente a la version en precision completa, afectando a la ganancia real de velocidad.
- Licencia LFM1.0: revisar las condiciones de uso comercial y las restricciones asociadas antes de desplegar en produccion.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar el repositorio.
- Idiomas soportados y longitud de contexto no disponibles; no asumir capacidades multilingues sin verificar el modelo base.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; dependen del modelo base y del esquema de verificacion.
- Compatibilidad limitada: el formato EXL3 requiere ExLlamaV3, lo que restringe las opciones de despliegue frente a GGUF o safetensors estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vcruz305/LFM3-VL-2B-DFlash2-EXL3-6bpw-h4-bidir
- Modelo base (borrador): https://huggingface.co/LiquidAI/LFM3-VL-2B-DFlash2
- Modelo base (principal): https://huggingface.co/LiquidAI/LFM3-VL-2B
- Libreria ExLlamaV3: no disponible en la informacion proporcionada.
