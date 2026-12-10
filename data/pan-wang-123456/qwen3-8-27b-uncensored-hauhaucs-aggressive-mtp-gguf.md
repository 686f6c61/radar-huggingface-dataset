# Pan-Wang-123456/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF

## Resumen

Este repositorio es un espejo de servicio (backup) del modelo `HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF`, publicado por el usuario Pan-Wang-123456. No se trata de un desarrollo original, sino de una copia del repositorio de origen realizada el 10 de diciembre de 2026 (commit `993a5971fda8f30dd1b7eb2654792ba4415c7460`), pensada para preservar la disponibilidad de los pesos en caso de que el repositorio original sea retirado o cambie de licencia. El autor del espejo declara explícitamente que la licencia y la autoría corresponden al repositorio de origen.

El modelo subyacente se presenta como una variante "uncensored" (sin alineamiento restrictivo) y "aggressive" de una supuesta familia Qwen3.8 de 27B, distribuida en formato GGUF y con soporte declarado de MTP (multi-token prediction, por sus siglas en inglés). El nombre incluye además el sufijo "MTP", lo que sugiere decodificación especulativa mediante predicción multi-token, aunque la model card no aporta detalles técnicos sobre su implementación.

La información disponible es muy limitada: la model card únicamente documenta los ficheros incluidos y el proceso de copia, sin describir arquitectura, datos de entrenamiento, benchmarks ni idiomas. Los datos de parámetros (27.320.697.856) provienen del campo de safetensors del repositorio, no de la model card. Cualquier evaluación rigurosa del modelo requeriría acudir al repositorio de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer; no confirmado en la informacion) |
| Parametros totales | 27.320.697.856 (27,3 mil millones, segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (GGUF); BF16 para el proyector multimodal (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (IQ4_XS) y mmproj en BF16 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la documentacion proporcionada. El nombre del repositorio sugiere una base de la familia Qwen3.8 con 27,3 mil millones de parametros y soporte de MTP (multi-token prediction), una tecnica de decodificacion especulativa que permite predecir varios tokens por paso para acelerar la inferencia. La presencia de un fichero `mmproj` en BF16 indica que el modelo incorpora un proyector multimodal, lo que apunta a capacidades de vision, aunque no se detalla que codificador visual utiliza ni como se entreno.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras variantes de alineamiento. El calificativo "uncensored" sugiere que se ha reducido o eliminado el alineamiento de seguridad respecto al modelo base, pero no hay documentacion tecnica que lo confirme. El termino "aggressive" en el nombre no viene acompanado de explicacion alguna.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` del repositorio indica uso orientado a dialogo.
- Capacidades multimodales: la presencia del fichero `mmproj-Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-BF16.gguf` sugiere soporte de entrada de imagenes, aunque no se detalla su alcance.
- Decodificacion multi-token (MTP): el sufijo del nombre apunta a esta capacidad, sin confirmacion tecnica en la model card.
- Comportamiento "uncensored": se presenta como un modelo con restricciones de seguridad reducidas, sin detalle sobre el alcance de dicha reduccion.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el repositorio no declara idiomas).

## Casos de uso

- Despliegue local de un modelo conversacional de 27B en cuantizacion IQ4_XS: el fichero de 15,71 GB permite ejecutar el modelo en equipos con alrededor de 16-20 GB de VRAM o en configuraciones con offload a RAM, usando llama.cpp u Ollama.
- Experimentacion con decodificacion especulativa MTP: si la implementacion MTP funciona en el runtime elegido, puede utilizarse para medir ganancias de throughput frente a decodificacion autoregresiva estandar.
- Pruebas de entrada multimodal en local: el proyector `mmproj` en BF16 permite experimentar con entrada de imagenes en pipelines de llama.cpp con soporte multimodal, siempre que el runtime lo implemente.
- Investigacion sobre alineamiento y seguridad: al tratarse de una variante "uncensored", puede emplearse en estudios comparativos sobre el efecto del alineamiento en las respuestas, con las precauciones eticas correspondientes.
- Prototipado de asistentes conversacionales sin restricciones de contenido: util en entornos controlados de investigacion donde se necesite estudiar el comportamiento del modelo ante peticiones que un modelo alineado rechazaria.
- Preservacion y auditoria de pesos: al ser un espejo, sirve para garantizar la disponibilidad de los pesos para auditoria o replicacion de experimentos si el repositorio original desaparece.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero IQ4_XS ocupa 15,71 GB, por lo que se necesitan aproximadamente 16-18 GB de VRAM para cargarlo completo en GPU, mas el proyector multimodal (0,93 GB) si se usa vision.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB), H100 (80 GB). En GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) el modelo no cabe entero en VRAM y requeriria offload parcial a RAM.
- Cabe en GPU de consumo: si, en modelos con 24 GB o mas de VRAM; en 16 GB solo con offload parcial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF. Para el proyector multimodal se requiere un runtime con soporte mmproj (llama.cpp con `llama-mtmd-cli` o equivalentes).
- Latencia y throughput: no disponible. La decodificacion MTP podria mejorar el throughput, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP) | 27,3 mil millones | no disponible | apache-2.0 | GGUF (IQ4_XS) + mmproj BF16 | Variante uncensored con MTP y vision; espejo de backup |
| Qwen2.5-32B-Instruct | 32,5 mil millones | 131.072 tokens | apache-2.0 | safetensors, GGUF | Modelo oficial de Alibaba, alineado y con benchmarks publicos |
| Gemma 2 27B | 27 mil millones | 8.192 tokens | Gemma license | safetensors, GGUF | Modelo de Google con tamano comparable |
| Mistral Small 24B | 24 mil millones | 32.768 tokens | apache-2.0 | safetensors, GGUF | Alternativa europea de tamano similar |

La comparacion es orientativa: no hay datos de rendimiento del modelo evaluado que permitan contrastar calidad. Ademas, la denominacion "Qwen3.8" no corresponde a ninguna familia oficial publicada por Alibaba en la informacion disponible, por lo que la relacion con los modelos Qwen oficiales no esta confirmada.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: la model card solo describe el proceso de copia y los ficheros; no hay informacion sobre arquitectura, entrenamiento, contexto ni evaluacion.
- Modelo "uncensored": la reduccion de alineamiento de seguridad implica un mayor riesgo de generar contenido danino, ilegal o sesgado; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks, no puede estimarse su fiabilidad factual.
- Idiomas y contexto desconocidos: no se puede garantizar soporte de espanol ni de ventanas de contexto largas.
- Procedencia dudosa del nombre: "Qwen3.8" no coincide con ninguna version oficial conocida de Qwen; el modelo podria ser un fine-tuning no oficial o una denominacion no estandar.
- Es un espejo no oficial: el mantenimiento, las actualizaciones y el soporte dependen del repositorio de origen; el espejo podria quedar desactualizado.
- Licencia apache-2.0 declarada, pero la responsabilidad legal y de atribucion recae en el autor original; conviene verificar la licencia en el repositorio de origen antes de uso comercial.
- Sin garantias de calidad: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/Pan-Wang-123456/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF
- Repositorio de origen: https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF
- Commit de origen copiado: `993a5971fda8f30dd1b7eb2654792ba4415c7460`
