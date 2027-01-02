# zooai/zen-pro

## Resumen

Zen Pro es un checkpoint de 8B de parametros de la familia Zen LM, co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. La version publicada en `zooai/zen-pro` es una distribucion "Zoo Labs Foundation Edition" derivada por finetune del modelo canonico `zenlm/zen-pro`, empaquetada en 4 shards safetensors con un total de 16,38 GB de pesos. Su proposito es servir como modelo de proposito general con especializacion por system prompt en siete dominios: Pro, Finance, Legal, Medical, Multilingual, SQL y Translate.

La relevancia tecnica del empaquetado reside en que un unico repositorio de pesos atiende los siete presets de dominio sin duplicar los aproximadamente 98,3 GB que implicaria replicar pesos identicos en repositorios separados. El modelo se distribuye bajo licencia Apache 2.0, con soporte para `transformers`, text-generation-inference y endpoints compatibles, y esta etiquetado como base Qwen3 con relacion `finetune`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tags del Hub) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo no publica variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 16,38 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8,19B de parametros, etiquetado en el Hub como perteneciente a la arquitectura Qwen3. El repositorio `zooai/zen-pro` se declara como finetune del checkpoint canonico `zenlm/zen-pro`, que a su vez actua como unico repositorio de pesos para los siete presets de dominio. No se publica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon etapas de RLHF, DPO o similar.

La innovacion declarada del empaquetado es operativa mas que arquitectonica: los siete presets (Pro, Finance, Legal, Medical, Multilingual, SQL y Translate) comparten exactamente los mismos pesos y seleccionan comportamiento mediante system prompt, evitando la duplicacion de pesos. El autor cita como modelos independientes de referencia a Zen 7 (`zenlm/zen7-35b-a3b`) y Zen 6 (`zenlm/zen6`).

## Capacidades

- Generacion de texto de proposito general en el preset Pro: razonamiento, redaccion y analisis.
- Analisis de documentos financieros, terminologia financiera y lectura de filings (preset Finance).
- Extraccion de clausulas, resumen de documentos legales y organizacion de notas de cumplimiento (preset Legal).
- Sintesis de literatura biomedica y terminologia clinica (preset Medical).
- Comprension y redaccion entre idiomas preservando matices (preset Multilingual).
- Razonamiento sobre esquemas relacionales y generacion de SQL estandar de solo lectura (preset SQL).
- Traduccion de pasajes preservando tono y formato (preset Translate).
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- No se documentan en la informacion disponible capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistencia legal documental: con el preset Legal, el modelo extrae clausulas y resume contratos para revision humana previa, aprovechando su capacidad de organizar notas de cumplimiento sin emitir asesoramiento formal.
- Revision de filings y metricas financieras: con el preset Finance, se emplea para resumir divulgaciones y analizar metricas en pipelines de analisis documental, evitando recomendaciones de inversion personalizadas.
- Generacion de SQL en herramientas internas: con el preset SQL, el modelo traduce preguntas en lenguaje natural a consultas SQL de solo lectura sobre un esquema proporcionado, integrable en asistentes de BI.
- Traduccion de contenido editorial: con el preset Translate, se usa para traducir pasajes preservando tono y formato en flujos de localizacion.
- Sintesis de literatura biomedica: con el preset Medical, se resume literatura clinica para equipos de investigacion, con supervision humana y sin uso diagnostico.
- Atencion al cliente multilingue: con el preset Multilingual, el modelo responde en el idioma del usuario manteniendo matices en conversaciones multi-turno.
- Generacion de texto general y redaccion tecnica: con el preset Pro por defecto, cubre tareas de analisis y redaccion en despliegues de `transformers` o text-generation-inference.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: unos 16,4 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica se recomienda al menos 24 GB para inferencia comoda.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB de pesos; en 4 bits, aproximadamente 4-5 GB (cuantizaciones no publicadas por el autor, requeririan conversion propia).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G 24 GB para servicio en produccion; RTX 4090 24 GB es viable en BF16 con contexto moderado.
- Consumer GPU: cabe en RTX 4090 (24 GB) en BF16; en GPUs de 16 GB seria necesario cuantizar.
- Opciones de despliegue: `transformers` (soporte declarado), text-generation-inference y endpoints compatibles; llama.cpp, Ollama o vLLM no estan declarados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zooai/zen-pro | 8,19B | no disponible | Apache 2.0 | Hugging Face (finetune de zenlm/zen-pro) | 7 presets por system prompt |
| zenlm/zen-pro | 8B (canonico) | no disponible | Apache 2.0 | Hugging Face | Repositorio canonico de pesos |
| zenlm/zen7-35b-a3b | 35B (MoE, activos no disponibles) | no disponible | no disponible | Hugging Face | Modelo flagship citado por el autor |
| zenlm/zen6 | no disponible | no disponible | no disponible | Hugging Face | Modelo citado por el autor |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al tratarse de un modelo entrenado predominantemente en ingles, cabe esperar sesgo linguistico hacia el ingles.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad; en presets sensibles (Legal, Medical, Finance) el propio autor advierte de que no se debe usar como asesoramiento formal, diagnostico ni recomendacion de inversion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada; el soporte multilingue se declara de forma generica sin lista de idiomas.
- Licencia: Apache 2.0 permite uso comercial con atribucion y aviso de cambios; revisar `LICENSE` y `NOTICE` del repositorio.
- Caveats de produccion: el repositorio tiene 0 descargas y 0 likes y fue creado en la misma fecha que esta ficha, por lo que no existe validacion de la comunidad; las cuantizaciones no estan publicadas y las cifras de rendimiento no estan disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/zooai/zen-pro
- Modelo canonico: https://huggingface.co/zenlm/zen-pro
- Coleccion Zen Pro: https://huggingface.co/collections/zenlm/zen-pro-8b-language-model
- Zen 7: https://huggingface.co/zenlm/zen7-35b-a3b
- Zen 6: https://huggingface.co/zenlm/zen6
- Sitio: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red: https://zoo.network
