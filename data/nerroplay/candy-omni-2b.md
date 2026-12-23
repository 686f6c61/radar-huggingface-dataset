# nerroplay/Candy-Omni-2B

## Resumen

Candy Omni 2B es un checkpoint experimental publicado por el usuario nerroplay en Hugging Face, obtenido mediante un ajuste fino completo (full fine-tune, sin LoRA) del modelo multimodal LiquidAI/LFM3-Omni-2B en su revision `481be81f08f3a8f6bec402b3f413a8f07fa9f660`. El ajuste entrena 2.166.928.384 parametros a lo largo de 5.664 pasos acumulados distribuidos en tres etapas, e incluye datos de audio en la tercera etapa (entre ellos el dataset `snorbyte/indic-text-audio-sample`, con licencia CC BY 4.0).

El modelo conserva la arquitectura multimodal del base (`lfm3_omni`), con tokenizador de audio y configuracion multimodal includas en el checkpoint nativo, y anade variantes GGUF para inferencia en lenguaje que requieren el proyector multimodal Q8_0 correspondiente. Soporta los idiomas ingles, hindi y marati, y se distribuye bajo la licencia LFM Open License v1.0.

Es relevante como objeto de evaluacion tecnica porque el propio autor lo describe como candidato de investigacion: algunas comprobaciones de razonamiento multilingue fallaron, la inteligibilidad de las formas de onda de voz generadas no esta validada y no se han medido RAM movil, velocidad, ejecucion de herramientas ni calidad en uso real. El repositorio es almacenamiento de pesos, no una API de inferencia desplegada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | multimodal tipo `lfm3_omni` (checkpoint nativo con tokenizador de audio y configuracion multimodal; el modelo base es LiquidAI/LFM3-Omni-2B) |
| Parametros totales | 2.166.928.384 parametros entrenables (alcance del recuento sin verificar por parte del autor) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (dos variantes de lenguaje; requieren proyector multimodal Q8_0) y safetensors (checkpoint nativo) |
| Idiomas soportados | ingles (en), hindi (hi), marati (mr) |
| Licencia | LFM Open License v1.0 (`lfm-open-v1.0`, etiquetada como `other`) |
| Formato de pesos | safetensors y GGUF |

Datos adicionales del repositorio: tamano de 6,3 GB, etiquetas `safetensors`, `gguf`, `lfm3_omni`, `multimodal`, `full-finetune`, `custom_code`, `endpoints_compatible`, `conversational`, `region:us`. Fecha de creacion y actualizacion: 2026-12-23. Pipeline: no disponible. Descargas y likes en el momento de la consulta: 0 y 0.

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-Omni-2B, un modelo multimodal de aproximadamente 2.000 millones de parametros con capacidad de procesar audio y texto. El ajuste realizado por nerroplay es un full fine-tune de todos los pesos (2.166.928.384 parametros entrenables, sin LoRA) sobre la revision `481be81f08f3a8f6bec402b3f413a8f07fa9f660` del modelo base, con 5.664 pasos de actualizacion acumulados repartidos en tres etapas.

La tercera etapa incorpora datos de voz y texto en idiomas indicos, concretamente el dataset `snorbyte/indic-text-audio-sample` (CC BY 4.0, con atribucion a sus contribuyentes). Los datos de entrenamiento no se redistribuyen en el repositorio. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO. El checkpoint nativo incluye el tokenizador de audio y la configuracion multimodal; las dos variantes GGUF de lenguaje necesitan el proyector multimodal Q8_0 correspondiente, disponible en el directorio `gguf/` del repositorio.

## Capacidades

- Generacion de texto conversacional en formato instructivo (`conversational`), en ingles, hindi y marati.
- Procesamiento multimodal con entrada de audio mediante tokenizador y proyector multimodal propios.
- Generacion de formas de onda de voz: el autor indica que se generaron, aunque la inteligibilidad no esta validada.
- Razonamiento multilingue: presente de forma parcial; el autor reconoce que algunas comprobaciones fallaron.
- Compatibilidad con endpoints (`endpoints_compatible`), orientada a despliegue como modelo de chat conversacional.
- Soporte de ejecucion de herramientas (tool execution): no establecido segun la model card.
- Capacidades de agente y razonamiento multi-paso: no establecidas; el autor recomienda anadir capas de RAG y agentes en la aplicacion.
- Vision: no disponible (solo se documenta audio y texto).

## Casos de uso

- Evaluacion de investigacion en ajuste fino multimodal: usar el checkpoint como referencia reproducible de un full fine-tune de 5.664 pasos sobre LFM3-Omni-2B para comparar estrategias de entrenamiento frente a variantes con LoRA.
- Pruebas de transcripcion y sintesis de voz en idiomas indicos: aprovechar el entrenamiento de la etapa 3 con datos `indic-text-audio-sample` para experimentar con entrada de audio y salida de texto en hindi y marati, validando manualmente la inteligibilidad antes de cualquier uso.
- Pipeline multilingue de chat en ingles, hindi y marati: desplegar la variante GGUF con el proyector Q8_0 para prototipar asistentes conversacionales de baja huella de memoria en entornos de desarrollo.
- Banco de pruebas de licencias abiertas: estudiar las implicaciones de la LFM Open License v1.0 en modelos derivados de full fine-tune antes de decidir un uso comercial.
- Integracion en aplicaciones con RAG: el propio autor recomienda que la calidad real se cubra en la capa de aplicacion con RAG y agentes, de modo que el modelo actue como generador de respuestas sobre contexto recuperado.
- Investigacion sobre alineacion y evaluacion de riesgos: los fallos documentados en razonamiento multilingue y la falta de validacion de inteligibilidad lo convierten en un caso de estudio para disenar suites de evaluacion especificas.
- Prototipado de interfaces de voz: emplear las salidas de audio para probar cadenas de reproduccion y medir latencia en dispositivo, siempre tras ejecutar benchmarks propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor indica explicitamente que no debe inferirse el tamano de pesos ni la VRAM a partir del recuento de parametros. El tamano total del repositorio es de 6,3 GB e incluye checkpoint nativo, variantes GGUF, proyector multimodal e informes, por lo que no equivale al peso de una unica variante en ejecucion.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no establecido; el autor senala que la RAM movil, la velocidad y la calidad real no estan medidas.
- Opciones de despliegue: GGUF compatible con runtimes de inferencia GGUF (la model card menciona `gguf/` y el uso del proyector multimodal Q8_0); compatibilidad con vLLM, TGI u Ollama no documentada. El repositorio es almacenamiento de pesos, no una API desplegada.
- Latencia y throughput: no disponibles; se recomienda ejecutar benchmarks en dispositivo por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Candy-Omni-2B (nerroplay) | 2.166.928.384 entrenables | no disponible | audio + texto | en, hi, mr | LFM Open License v1.0 | Hugging Face, safetensors + GGUF |
| LiquidAI/LFM3-Omni-2B (base) | no disponible en la informacion | no disponible | audio + texto | no disponible | LFM Open License v1.0 | Hugging Face |
| Otros modelos omni de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa directamente comparable documentada es el propio modelo base LiquidAI/LFM3-Omni-2B, del que Candy-Omni-2B es un full fine-tune. No se dispone de datos de rendimiento de ninguno de los dos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental de investigacion: el autor advierte que algunas comprobaciones de razonamiento multilingue fallaron.
- Inteligibilidad de la voz no validada: las formas de onda de audio se generaron, pero no se ha verificado su calidad.
- Sin mediciones de produccion: RAM movil, velocidad, ejecucion de herramientas y calidad en uso real no estan establecidas.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar usos con ventanas largas.
- Idiomas: solo se declaran en, hi y mr; el rendimiento fuera de esos idiomas no esta evaluado.
- Restricciones de licencia: LFM Open License v1.0 (`other`); antes de uso comercial debe revisarse el texto de la licencia y `NOTICE.txt`. Los datos de audio de la etapa 3 proceden de `snorbyte/indic-text-audio-sample` bajo CC BY 4.0 con requisito de atribucion.
- Atribucion y redistribucion: los datos de entrenamiento no se redistribuyen; se incluye `NOTICE.txt` para trazabilidad.
- Dependencia de artefactos: las variantes GGUF requieren el proyector multimodal Q8_0 correspondiente; no funciona de forma autonoma una variante de lenguaje aislada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplicables a cualquier modelo de 2B sin evaluacion publicada.
- El repositorio no es un servicio: no ofrece API de inferencia desplegada; hay que montar la infraestructura de ejecucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nerroplay/Candy-Omni-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Dataset de audio empleado: https://huggingface.co/datasets/snorbyte/indic-text-audio-sample
- Licencia (archivo en el repositorio): https://huggingface.co/nerroplay/Candy-Omni-2B/blob/main/LICENSE
- Directorio de variantes GGUF: https://huggingface.co/nerroplay/Candy-Omni-2B/tree/main/gguf
- Directorio de informes: https://huggingface.co/nerroplay/Candy-Omni-2B/tree/main/reports
- Paper, blog, repositorio de codigo o demos: no disponible en la informacion proporcionada.
