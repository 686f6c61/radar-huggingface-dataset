# Xylolabs/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw

## Resumen

Xylolabs/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw es una cuantizacion de 4 bits por peso (4bpw) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Xylolabs en Hugging Face. El modelo deriva de la familia Qwen4, una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador. La variante combina dos tratamientos: un proceso de "uncensoring" o abliteration, que elimina o atenua las capas de rechazo del modelo base, y una cuantizacion STQ (Sushi) de 4 bits optimizada para Apple Silicon.

El interes practico reside en poder ejecutar un modelo MoE de 35.000 millones en hardware de consumo con memoria unificada, manteniendo un coste computacional por token equivalente a un modelo de 3.000 millones activos. El pipeline declarado es image-text-to-text, lo que indica capacidades de entrada multimodal de imagen y texto, y la etiqueta safetensors confirma el formato de pesos. El repositorio ocupa 61,0 GB y el acceso esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

La licencia declarada es Apache 2.0, heredada del modelo base. En el momento de la ficha el modelo registra 499 descargas y 2 likes, y fue creado el 6 de diciembre de 2026 con ultima actualizacion el 1 de enero de 2027. No se dispone de model card con detalles de entrenamiento, benchmarks ni idiomas soportados mas alla de las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) de tipo transformer, segun la etiqueta `qwen4_moe` |
| Parametros totales | 35.000 millones (segun identificador del modelo) |
| Parametros activos | 3.000 millones (segun identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ (Sushi) a 4 bits por peso (4bpw), etiqueta `8-bit` en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 61,0 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen4-35B-A3B, un MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. La arquitectura base es de tipo transformer con enrutamiento de expertos, segun la etiqueta `qwen4_moe`. No se dispone de informacion sobre el numero de capas, dimension de los expertos, numero de expertos por capa, atencion utilizada ni mecanismos de decodificacion especulativa.

Sobre el modelo base se han aplicado dos transformaciones. Primero, un proceso de "uncensoring" o abliteration que reduce la probabilidad de respuestas de rechazo, etiquetado como `uncensored` y `abliterated`. Segundo, una cuantizacion STQ (Sushi) a 4 bits por peso, orientada a Apple Silicon segun la etiqueta `apple-silicon`. No se dispone de informacion sobre el dataset de abliteration, el numero de tokens empleados, si hubo tecnicas de alineacion como RLHF o DPO, ni la metodologia exacta de cuantizacion. El modelo base probablemente incorpora capacidades multimodales de imagen y texto, dado el pipeline declarado image-text-to-text, pero no se dispone de detalles sobre el codificador visual ni sobre el entrenamiento multimodal.

## Capacidades

- Generacion de texto y conversacion multi-turno segun la etiqueta `conversational`.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text).
- Razonamiento y generacion de codigo: capacidad probable por la familia Qwen4, aunque no se detalla en la informacion disponible.
- Resistencia reducida a rechazos: el proceso de abliteration busca eliminar o atenuar las conductas de rechazo del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo "thinking" o razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos Apple Silicon: la cuantizacion STQ a 4bpw y la etiqueta `apple-silicon` indican que el modelo esta pensado para ejecutarse en Mac con memoria unificada, aprovechando que un MoE de 3.000 millones activos reduce la computacion por token.
- Asistentes conversacionales sin filtros de rechazo: el proceso de abliteration lo hace adecuado para aplicaciones donde se necesita que el modelo no decline peticiones por politica de seguridad, como investigacion de contenido o generacion creativa sin restricciones.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite usar el modelo para tareas de vision-lenguaje como describir imagenes, responder preguntas sobre contenido visual o extraer informacion de capturas y documentos escaneados.
- Prototipado de agentes conversacionales con contexto reducido en RAM: la arquitectura MoE activa solo 3.000 millones de parametros, lo que facilita iteraciones rapidas en portatiles con memoria limitada.
- Generacion de codigo en desarrollo local: la familia Qwen4 suele incluir buen rendimiento en codigo, y la cuantizacion permite ejecutarlo en estaciones de trabajo sin GPU dedicada de gran VRAM.
- Evaluacion de modelos abliterated en investigacion: util como referencia para estudiar el efecto de la abliteration sobre la calidad de respuesta, la coherencia y los sesgos en comparacion con el Qwen4-35B-A3B original.
- Despliegue en pipelines de procesamiento de documentos con imagenes y texto: combinacion de OCR visual y generacion de resumenes en un unico modelo multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 61,0 GB, por lo que almacenar los pesos requiere al menos esa capacidad en disco. La cuantizacion de 4bpw reduce sustancialmente el tamano frente a pesos de 16 bits del modelo base, pero no se dispone del tamano exacto cargado en memoria.
- VRAM o memoria unificada estimada para inferencia: no disponible con precision. Como referencia, un MoE de 35.000 millones a 4 bits suele requerir del orden de 18-20 GB para los pesos mas overhead de contexto y KV cache, pero esta estimacion no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponibles. La etiqueta `apple-silicon` sugiere uso en Mac con memoria unificada de al menos 32 GB, aunque no se especifica.
- Cabe en GPU de consumo: probablemente en tarjetas con 24 GB o mas (RTX 4090, RTX 3090), sujeto a confirmacion por el tamano real de los pesos.
- Opciones de despliegue: no se listan en la informacion proporcionada. El formato safetensors sugiere compatibilidad con frameworks como Transformers, vLLM o llama.cpp si se convierte, pero no se confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw | 35B totales, 3B activos | no disponible | Apache 2.0 | Gated | Cuantizacion 4bpw, abliterated, Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | Apache 2.0 (probable) | No disponible | Modelo original sin abliteration ni cuantizacion STQ |
| Otras cuantizaciones de Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | Apache 2.0 (probable) | Variable | Formato GGUF, AWQ, GPTQ, etc., sin abliteration |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que no se dispone de datos de benchmarks ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration puede degradar la calidad, la coherencia y la utilidad en tareas que requieren matices o rechazos justificados, y puede aumentar la probabilidad de respuestas inseguras o inapropiadas.
- La cuantizacion a 4 bits introduce perdida de precision frente al modelo base, con posible degradacion en razonamiento, matematicas y generacion de codigo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks en la informacion disponible.
- Idiomas soportados no declarados: no se puede garantizar el rendimiento multilingue.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo.
- Licencia Apache 2.0 declarada, pero el acceso esta restringido (gated) y condicionado a aceptar los terminos en Hugging Face.
- El proceso de uncensoring puede generar contenido no apto para todos los publicos; se recomienda evaluar su uso en produccion con politicas de moderacion adicionales.
- El repositorio ocupa 61,0 GB, lo que puede dificultar la descarga y el almacenamiento en entornos con espacio limitado.
- Alcance del recuento de parametros sin verificar: no se debe inferir el tamano real de los pesos ni la VRAM necesaria a partir del identificador del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
