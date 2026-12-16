# tatsuki-washimi/Qwen4-35B-A3B-ja-clean-Basalt

## Resumen

Qwen4-35B-A3B-ja-clean-Basalt es una conversión independiente a formato Basalt (con cuantización NVFP4) del modelo Qwen4-35B-A3B, un transformer de arquitectura MoE (Mixture of Experts) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La conversión la firma el usuario tatsuki-washimi a partir de la adaptación al japonés de SkillBridge (satost112/Qwen4-35B-A3B-ja-clean) y del drafter de decodificación especulativa DFlash 2 de RadixArk.

El paquete se distribuye como un único fichero `.basalt` de 34.384.266.381 bytes (unos 34,4 GB) pensado para el runtime Basalt v0.7.3, con expertos enrutados en NVFP4 sin calibración ni GPTQ, capas densas y head en int8 y filas PLE leídas de almacenamiento durante la generación. La relevancia de esta ficha radica en que documenta un caso real de despliegue de un MoE de 35B en una GPU de consumo (RTX 5060 Ti de 16 GB) con contexto de hasta 131.072 tokens, además de mostrar una evaluación local comparativa frente al paquete NVFP4 de referencia.

La model card indica que solo se ha evaluado la inferencia de texto, aunque el checkpoint incluye componentes de visión y MTP (multi-token prediction) que se leen del checkpoint sin evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con drafter DFlash 2 embebido para decodificación especulativa; componente de visión y MTP presentes en el checkpoint |
| Parametros totales | 35B (según el nombre del modelo; no se detalla el desglose) |
| Parametros activos | 3B (según el nombre del modelo; no se detalla el desglose) |
| Longitud de contexto | 131.072 tokens (techo configurado en la evaluación local) |
| Tipos de cuantizacion | NVFP4 para expertos enrutados; int8 para capas densas y head (`--dense-i8 only --head-i8`); `iq4_nl` para filas PLE; FP8 para una etapa intermedia (`--hc-fp8`) |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache-2.0 (pesos); ver LICENSE, NOTICE y LICENSE-DFlash2 para atribución |
| Formato de pesos | Basalt (fichero único v2, 34.384.266.381 bytes, SHA-256 `c4b311a034d41b2551c5758de7964f6488671ed0a6ed42fda69186dd2447a141`) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B del equipo Qwen, un transformer con mezcla de expertos enrutados. Sobre él, SkillBridge aplicó una adaptación al japonés (Qwen4-35B-A3B-ja-clean) que modificó 17 tensores en las seis últimas capas y en el language model head. La conversión a Basalt no añade entrenamiento adicional: es un proceso puramente de conversión y empaquetado ejecutado con el conversor de Basalt (fork `tatsuki-washimi/basalt`, rama `ja-clean-nvfp4`) en tres pasadas que tardaron 32 min 2,82 s antes de la finalización de cabeceras.

La cuantización NVFP4 de los expertos enrutados se realizó sin calibración ni GPTQ. El paquete embebe el drafter DFlash 2 de RadixArk para decodificación especulativa; la lista de candidatos MTP tiene 24.000 entradas frente a las 106.056 del paquete de referencia (`jesdga/Qwen4-35B-A3B-Basalt`). La etapa de cabeceras preserva todos los payloads y hace el fichero legible por Basalt v0.7.3. Se verificaron los 20 hashes de sección del fichero. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en japonés e inglés, con especial atención a la calidad del japonés (la adaptación `ja-clean` reduce respuestas con caracteres simplificados chinos, hangul, cirílico o fragmentos latinos en minúscula tras texto japonés).
- Razonamiento de alto esfuerzo (`high reasoning effort` en la configuración de evaluación).
- Generación de código: HumanEval+ pass@1 de 92,1% (151/164) en la evaluación local.
- Tool calling / function calling: BFCL v4 subset con 89,4% (447/500) en prompts de Python simple, múltiple, paralelo, paralelo múltiple e irrelevancia.
- Decodificación especulativa mediante el drafter DFlash 2 embebido, con lista de candidatos MTP de 24.000 entradas.
- Contexto largo de hasta 131.072 tokens con caché KV en int8.
- Componentes de visión y MTP presentes en el checkpoint, aunque no evaluados (solo se evaluó inferencia de texto).
- Capacidades multilingües limitadas a japonés e inglés según los metadatos del modelo.

## Casos de uso

- Generación de código en producción: con HumanEval+ pass@1 del 92,1% y soporte de tool calling (BFCL v4 del 89,4%), el modelo puede integrarse en pipelines de revisión de código, generación de tests o agentes de desarrollo que invocan herramientas externas.
- Asistentes de código para desarrolladores japoneses: la adaptación `ja-clean` reduce contaminación de caracteres chinos simplificados en respuestas japonesas (3/30 respuestas marcadas en la medida ajustada frente a 23/30 del paquete de referencia), lo que lo hace adecuado para documentación técnica y comentarios de código en japonés.
- Atención al cliente en japonés: el contexto de 131.072 tokens permite mantener conversaciones multi-turno largas con historial extenso y documentación de producto embebida.
- Agentes multi-paso con function calling: el BFCL v4 de 89,4% en escenarios paralelos y múltiples respalda flujos de agente que encadenan llamadas a herramientas.
- Despliegue en estaciones de trabajo con GPU de consumo: el paquete carga en 8,1 s en una RTX 5060 Ti de 16 GB con 13,4 GiB en GPU y 6,2 GiB en host, lo que permite servir el modelo localmente sin infraestructura de datacenter (204,3 tokens/s de decode y 6.808 tokens/s de prefill en NVMe).
- Procesamiento de documentos largos en japonés e inglés: el techo de 131.072 tokens con caché KV int8 permite resumir, extraer información o responder preguntas sobre contratos, manuales o informes extensos.
- Evaluación y benchmarking de cuantización NVFP4: el paquete sirve como referencia reproducible (script de conversión y hashes publicados) para comparar NVFP4 sin calibración frente a otras cuantizaciones en MoE.

## Benchmarks y rendimiento

Evaluación local con Basalt v0.7.3 en una RTX 5060 Ti de 16 GB a 180 W, 62 GiB de RAM de sistema, NVMe, techo de contexto de 131.072, KV en int8 y razonamiento de alto esfuerzo. Las cifras de referencia son resultados locales históricos en ejecuciones separadas, con colocación automática y sin temporización ABBA emparejada.

| Metrica | Reference NVFP4 | ja-clean NVFP4 |
|---|---:|---:|
| Decode, media de tres ejecuciones de 512 tokens (tokens/s) | 215,9 | 204,3 |
| Prefill, 3.269 tokens (tokens/s) | 6.615 | 6.808 |
| Respuestas en japonés marcadas, bruto (menor es mejor) | 25/30 | 12/30 |
| Respuestas en japonés marcadas, ajustado | 23/30 | 3/30 |
| HumanEval+ pass@1 | 89,0% | 92,1% (151/164) |
| BFCL v4 subset, 500 prompts | 88,6% | 89,4% (447/500) |

Datos adicionales de la evaluación: decode candidato de 215,6, 186,8 y 210,6 tokens/s para prompts de código, JSON y shell. El subset BFCL usa 100 ejemplos de cada categoría (Python simple, múltiple, paralelo, paralelo múltiple e irrelevancia). Las pruebas en japonés usaron 30 prompts con temperatura 0,7, top_p 0,95, semilla 42, límite de 4.096 tokens y `cache_prompt` desactivado. El heurístico `contam.py` marca caracteres simplificados seleccionados, hangul, cirílico y fragmentos latinos en minúscula tras texto japonés; la medida ajustada excluye 静, 黄 y 随 e ignora mm, cm o km tras 数, 百, 千 o 万 cuando no sigue una letra minúscula. Ninguna de las dos medidas estima una tasa pura de error de idioma chino, y los resultados son específicos de este conjunto pequeño.

## Requisitos de hardware

- VRAM estimada: 13,4 GiB en GPU y 6,2 GiB en host en la configuración probada (RTX 5060 Ti de 16 GB), con uso total de GPU de 15.221–15.227 MiB durante las pruebas de velocidad.
- GPU recomendadas: RTX 5060 Ti de 16 GB (probada); cualquier GPU con al menos 16 GB de VRAM y soporte NVFP4 debería poder alojar el paquete con descarga parcial a host. Para alojar el paquete completo en GPU harían falta aproximadamente 34,4 GB de VRAM (A100 40/80 GB, H100, RTX 6000 Ada, etc.), aunque no se han publicado mediciones en esas GPUs.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti de 16 GB con 6,2 GiB en RAM del sistema; no se han probado otras tarjetas de consumo.
- Almacenamiento: se recomienda NVMe local para el fichero de 34,4 GB porque las filas PLE se leen de almacenamiento durante la generación. En SATA SSD el mismo fichero cargó en 102,5 s y midió 137,1 tokens/s de decode y 586 tokens/s de prefill.
- Opciones de despliegue: runtime Basalt v0.7.3 (único runtime documentado para este formato). No hay paquetes GGUF, safetensors ni soporte documentado en vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: carga en 8,1 s desde NVMe; decode de 204,3 tokens/s (media de tres ejecuciones de 512 tokens); prefill de 6.808 tokens/s con 3.269 tokens de entrada; decode de 215,6, 186,8 y 210,6 tokens/s para prompts de código, JSON y shell respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento local | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-clean-Basalt (este) | 35B totales / 3B activos | 131.072 | HumanEval+ 92,1%; BFCL v4 89,4%; 204,3 tok/s decode | Apache-2.0 | Paquete Basalt único (34,4 GB) |
| Qwen4-35B-A3B-Basalt (referencia NVFP4, jesdga) | 35B totales / 3B activos | 131.072 | HumanEval+ 89,0%; BFCL v4 88,6%; 215,9 tok/s decode | Apache-2.0 (según el modelo base) | Paquete Basalt NVFP4 |
| Qwen4-35B-A3B-ja-clean (satost112) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 (según el modelo base) | Pesos en BF16 (modelo base de esta conversión) |
| Qwen4-35B-A3B (Qwen team) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 (según el modelo base) | Pesos originales |

La comparativa se limita a los artefactos citados en la model card; no se dispone de datos de benchmarks de los modelos originales ni de otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de alucinación; el modelo es una conversión sin entrenamiento adicional, por lo que hereda el comportamiento del modelo base.
- Limitaciones de contexto e idioma: solo japonés e inglés según los metadatos; la evaluación en japonés se hizo con un conjunto de 30 prompts, por lo que las métricas de contaminación de caracteres no son generalizables. Se detectaron casos no capturados por el heurístico (por ejemplo, 黑洞 no fue marcado por la lista de caracteres simplificados) y falsos positivos en la medida ajustada (百nm, リードwire, 适合).
- Restricciones de licencia: Apache-2.0 en los pesos, con atribución adicional requerida por LICENSE-DFlash2 para el drafter DFlash 2 embebido; conviene revisar NOTICE y LICENSE-DFlash2 antes de uso comercial.
- Solo se evaluó inferencia de texto: los componentes de visión y MTP están presentes en el checkpoint pero no se han validado.
- El formato Basalt es propietario del runtime Basalt v0.7.3; no hay soporte documentado en otros motores de inferencia, lo que limita la portabilidad.
- El rendimiento depende del almacenamiento: las filas PLE se leen de disco durante la generación, y en SATA SSD el decode cae a 137,1 tokens/s frente a 204,3 tokens/s en NVMe.
- Las cifras de referencia son resultados locales históricos en ejecuciones separadas, sin temporización emparejada, por lo que las comparaciones de velocidad tienen margen de error.
- El paquete ocupa 34,4 GB y requiere al menos 16 GB de VRAM más RAM de sistema suficiente para el offload parcial; no se han publicado requisitos mínimos de RAM del sistema más allá de los 62 GiB usados en la prueba.

## Enlaces

- Hugging Face: https://huggingface.co/tatsuki-washimi/Qwen4-35B-A3B-ja-clean-Basalt
- Modelo base japonés: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Paquete de referencia NVFP4: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Conversor Basalt: https://github.com/jesdga95/basalt/tree/983aae9f7929d77816b7b22e1a0cff421836221e/tools/convert
- Fork de conversión: https://github.com/tatsuki-washimi/basalt/tree/ja-clean-nvfp4/tools/convert/ja-clean
