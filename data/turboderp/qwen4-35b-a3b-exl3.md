# turboderp/Qwen4-35B-A3B-exl3

## Resumen

Qwen4-35B-A3B-exl3 es una coleccion de cuantizaciones EXL3 del modelo Qwen4-35B-A3B, publicada por turboderp, el desarrollador de ExLlamaV3. No se trata de un modelo entrenado desde cero, sino de una distribucion de pesos comprimidos con el formato EXL3 propio de ExLlamaV3, pensada para ejecutar el modelo base en GPUs con memoria limitada manteniendo el mayor rendimiento posible. El modelo base lo desarrolla el equipo Qwen de Alibaba.

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, segun se deduce de la nomenclatura A3B. La pipeline declarada es image-text-to-text, lo que indica que el modelo base integra capacidades multimodales de vision y texto. El repositorio ocupa 193,2 GB e incluye siete variantes de cuantizacion entre 2,17 y 6,08 bits por peso.

La relevancia de esta publicacion radica en que permite desplegar un MoE multimodal de 35B en hardware de consumo o en GPUs de centro de datos con menos VRAM de la necesaria para los pesos en BF16. Las cuantizaciones son autoclibradas (self-calibrated) y requieren ExLlamaV3 v1.7.0 o superior. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer; modelo base multimodal image-text-to-text |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 autoclibrada en 2,17, 2,65, 3,17, 3,65, 4,17, 5,13 y 6,08 bits por peso (variantes H3, H4, H5, H6 con NG8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (requiere ExLlamaV3 v1.7.0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La pipeline image-text-to-text indica que el modelo procesa entradas conjuntas de imagen y texto, probablemente mediante un codificador visual acoplado a la torre de lenguaje. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF, DPO u otras) en la informacion proporcionada.

Esta publicacion concreta no entrena el modelo: aplica cuantizacion EXL3 con calibracion automatica. Las variantes se identifican por bits por peso y por el nivel de cabecera (H3 a H6) y granularidad de grupo (NG8). Segun la model card, el repositorio se actualizo el 7 de diciembre de 2026 con modulos MTP (multi-token prediction) revisados, lo que sugiere que el modelo base incorpora decodificacion especulativa mediante prediccion multi-token. El autor indica que publicara mas versiones, benchmarks y comparativas de cuantizacion en el futuro.

## Capacidades

- Generacion de texto y razonamiento en el modelo base, heredadas de Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), incluyendo comprension de imagenes combinada con instrucciones en lenguaje natural.
- Razonamiento multi-paso y capacidad de agente, segun las caracteristicas del modelo base.
- Soporte de tool calling y function calling, previsible en la familia Qwen4, aunque no confirmado en la informacion disponible.
- Decodificacion especulativa mediante modulos MTP actualizados en esta revision.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no confirmado en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo: las variantes de 2,17 y 2,65 bits por peso permiten cargar un MoE de 35B en tarjetas con 24 GB de VRAM, como la RTX 4090, usando ExLlamaV3. Es adecuado para prototipado local de asistentes multimodales.
- Analisis de documentos con imagenes: el modelo base acepta pares imagen-texto, por lo que puede extraer informacion de capturas, diagramas o formularios combinando vision y generacion de texto en un solo paso.
- Servicio de inferencia de alto rendimiento: con las variantes de 4,17 y 5,13 bits por peso en GPUs como la A100 o H100, el bajo numero de parametros activos (3B) reduce el coste por token y permite atender mas peticiones concurrentes que un modelo denso equivalente.
- Asistentes conversacionales multi-turno: la naturaleza MoE reduce la latencia por token, adecuada para chatbots con contexto largo, siempre que la ventana de contexto del modelo base lo permita (dato no disponible).
- Pipelines de agentes con tool calling: el modelo base puede integrarse en flujos que requieran invocar funciones externas, con la ventaja de que las cuantizaciones de mayor bits (6,08) preservan mejor la precision en tareas estructuradas.
- Investigacion en cuantizacion: las siete variantes permiten comparar la degradacion de calidad (KLD y perplejidad, segun las graficas de la model card) frente al coste de VRAM, util para estudiar el equilibrio entre compresion y fidelidad en modelos MoE multimodales.
- Evaluacion de vision en entornos con memoria limitada: investigadores que necesiten probar un modelo multimodal grande sin acceso a un cluster pueden usar la variante de 2,17 bits en una unica GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye dos graficas (KLD frente a VRAM y perplejidad frente a VRAM) para comparar las variantes de cuantizacion, pero no se proporcionan valores numericos ni resultados en MMLU, HumanEval, GSM8K u otros conjuntos.

## Requisitos de hardware

- VRAM estimada: depende de la variante. A 2,17 bits por peso, los 35B ocupan aproximadamente 9,5 GB solo en pesos; a 4,17 bits, unos 18,3 GB; a 6,08 bits, unos 26,6 GB. Hay que sumar la cache KV, los modulos MTP y el overhead de ExLlamaV3, por lo que la variante de 2,17 bits puede requerir en torno a 12-14 GB en total y la de 6,08 bits superar los 30 GB.
- GPU recomendadas: RTX 4090 (24 GB) para las variantes de 2,17 a 4,17 bits; A100 40/80 GB o H100 para las variantes de 5,13 y 6,08 bits con contexto largo.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con las cuantizaciones bajas y en tarjetas de 16 GB solo con la variante de 2,17 bits y contexto reducido.
- Opciones de despliegue: ExLlamaV3 v1.7.0 o superior es obligatorio para el formato EXL3. No es compatible con llama.cpp, Ollama, vLLM ni TGI, que no leen pesos EXL3.
- Latencia y throughput: no disponibles. El bajo numero de parametros activos (3B) sugiere una latencia por token comparable a la de un modelo denso de 3B, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-exl3 (esta ficha) | 35B | 3B | no disponible | EXL3 | Apache 2.0 | Hugging Face, requiere ExLlamaV3 |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | safetensors (presumible) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 35B | 3B | no disponible | GGUF, AWQ, GPTQ | Apache 2.0 | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria. La comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Dependencia estricta de ExLlamaV3 v1.7.0 o superior: no se puede usar con otros motores de inferencia, lo que limita la portabilidad y el despliegue en infraestructuras estandarizadas en vLLM o TGI.
- La cuantizacion introduce perdida de calidad respecto al modelo base, especialmente en las variantes de 2,17 y 2,65 bits por peso; el autor no ha publicado todavia comparativas numericas de benchmarks.
- Riesgo de alucinacion inherente al modelo base; no hay informacion sobre mitigaciones especificas en la model card.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- Longitud de contexto: no disponible; condiciona el uso en tareas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de cualquier componente visual asociado.
- El repositorio se actualizo el 7 de diciembre de 2026 con modulos MTP revisados; las versiones anteriores pueden presentar diferencias de comportamiento.
- El tamano del repositorio (193,2 GB) implica descargas largas si se clonan todas las variantes; conviene descargar solo la rama necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 2,17 bits: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/2.17bpw_h3_ng8
- Variante 2,65 bits: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/2.65bpw_h4_ng8
- Variante 3,17 bits: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/3.17bpw_h4_ng8
- Variante 3,65 bits: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/3.65bpw_h5_ng8
- Variante 4,17 bits: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/4.17bpw_h5_ng8
- Variante 5,13 bits: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/5.13bpw_h6_ng8
- Variante 6,08 bits: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/6.08bpw_h6_ng8
