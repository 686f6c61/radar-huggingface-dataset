# PGRG/Qwen3-8B-FinQA-Gp-step150

## Resumen

Qwen3-8B-FinQA-Gp-step150 es un ajuste fino (fine-tuning) de Qwen/Qwen3-8B publicado por el usuario PGRG en Hugging Face. El modelo esta especializado en tareas de preguntas y respuestas sobre documentos financieros (FinQA), un dominio que exige razonamiento numerico y extraccion de datos a partir de tablas y textos contables. La model card indica que se entrena con datos de MMOPD Finance y que la etapa documentada consta de 150 pasos con una tasa de aprendizaje de 1e-6.

El autor introduce una innovacion metodologica concreta: solo los gradientes de la posicion del prompt contribuyen a la actualizacion de Adam (alpha = 1), una variante de optimizacion que concentra el aprendizaje en la direccion que controla la respuesta. Segun la model card, con tres semillas de evaluacion y un limite de 8192 tokens de contexto, el modelo alcanza un 72.30% de precision en el dominio.

El modelo se distribuye en formato safetensors con 8.190.735.360 parametros y licencia Apache 2.0, lo que permite uso comercial. Es relevante para investigadores que trabajan en razonamiento financiero automatizado y para equipos que buscan un modelo base de ~8B parametros ajustado para QA documental, aunque la ausencia de benchmarks generales publicados limita la comparacion con alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8192 tokens en evaluacion (contexto nativo de Qwen3-8B: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en BF16) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (inferencia en BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only de 8.190.735.360 parametros parametros parametrizado en BF16 para inferencia. Sobre esta base se aplica un ajuste fino en una etapa de 150 pasos con learning rate 1e-6 y semilla 42, entrenado con datos de MMOPD Finance evaluados en FinQA. La innovacion destacada por el autor es que solo los gradientes de la posicion del prompt alimentan la actualizacion de Adam (alpha = 1), lo que restringe el aprendizaje a la direccion que determina la respuesta del modelo en lugar de actualizar todas las posiciones de la secuencia.

No se especifica en la informacion proporcionada el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta si la qwen3 base se usa en modo thinking o non-thinking durante la evaluacion; la model card unicamente reporta precision en dominio con tres semillas y un limite de 8192 tokens. Los pesos publicados estan orientados exclusivamente a inferencia y los digests SHA256 se listan en checksums.json.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento sobre documentos financieros y respuesta a preguntas tipo FinQA.
- Extraccion y razonamiento numerico sobre tablas y textos contables.
- Hereda las capacidades generales de Qwen3-8B: generacion de codigo, matematicas y razonamiento, aunque no se documentan resultados especificos.
- Soporte multilingue: no confirmado en la informacion proporcionada.
- Tool calling y function calling: no documentado en la informacion proporcionada.
- Uso en agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Compatibilidad con `transformers` mediante `AutoModelForCausalLM` y `AutoTokenizer`.

## Casos de uso

- Automatizacion de analisis financiero: procesar informes trimestrales y responder preguntas sobre cifras, ratios y variaciones interanuales, aprovechando la precision del 72.30% reportada en FinQA.
- Extraccion estructurada de datos contables: convertir tablas y notas al pie en campos JSON para pipelines de reporting interno, dada su especializacion en QA sobre documentos financieros.
- Asistentes para auditores: resaltar discrepancias entre estados financieros con una ventana de hasta 8192 tokens para documentos extensos.
- Validacion de requisitos en due diligence: el modelo puede responder preguntas sobre contratos o memorandos financieros en un flujo conversacional de varios turnos.
- Investigacion academica en razonamiento numerico: servir como baseline ajustado para comparar metodos de optimizacion (en particular el esquema de gradientes solo en la posicion del prompt con alpha = 1).
- Prototipos de copilotos financieros: integrar el modelo en aplicaciones internas con licencia Apache 2.0 para uso comercial sin restricciones de redistribucion.
- Evaluacion reproducible de metodos de fine-tuning: el repo publica checksums y una configuracion de entrenamiento concreta (150 pasos, lr 1e-6, semilla 42) util para replicar experimentos.

## Benchmarks y rendimiento

La model card solo reporta una metrica en dominio: precision de FinQA con tres semillas de evaluacion y limite de 8192 tokens, que alcanza el 72.30%. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| FinQA (in-domain accuracy) | 72.30% | Media de tres semillas de evaluacion, limite 8192 tokens |
| MMLU | No disponible | No reportado |
| HumanEval | No disponible | No reportado |
| GSM8K | No disponible | No reportado |

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 16.4 GB solo para pesos (8.190.735.360 parametros a 2 bytes), por lo que se recomienda un minimo de 20-24 GB en GPU para cache KV y overhead.
- Cuantizacion: no se publican variantes cuantizadas; el repo ocupa 17.5 GB.
- GPUs recomendadas: A100 40GB, H100 80GB o RTX 4090 24GB en BF16. En consumer GPU solo encaja comodamente con cuantizacion a 8 bits o 4 bits no incluida en el repo.
- Opciones de despliegue: carga directa con `transformers` (BF16). No se documenta compatibilidad con vLLM, llamacpp, Ollama o TGI en la informacion proporcionada; al ser pesos safetensors compatibles con transformers, deberian ser convertibles a GGUF, aunque no hay artefactos publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-FinQA-Gp-step150 | 8,19B | 8192 tokens evaluados | FinQA 72.30% | Apache 2.0 | Hugging Face, BF16 safetensors |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de QA financiero (~7-8B) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks publicados del modelo base Qwen3-8B ni de alternativas de QA financiero en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La precision reportada (72.30%) se limita al dominio FinQA y a tres semillas; no hay evidencia publicada de generalizacion a otros dominios financieros o no financieros.
- Riesgo de alucinacion en cifras y citas financieras: no se documentan mecanismos de verificacion ni calibracion.
- Ventana de contexto efectiva limitada a 8192 tokens en evaluacion; documentos mas largos requeriran recortes o segmentacion.
- Idiomas soportados no confirmados en la informacion proporcionada.
- La model card no documenta datos de entrenamiento completos (composicion, tamano, uso de RLHF/DPO), lo que dificulta evaluar sesgos.
- Orientado a inferencia: el autor indica explicitamente que los pesos son para inferencia y proporciona checksums y el paso de entrenamiento, pero no detalla reproduccion completa.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del dataset FinQA y de la fuente MMOPD Finance antes de desplegar en produccion.
- No hay artefactos cuantizados oficiales, lo que restringe el despliegue en GPUs consumer sin cuantizacion manual.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-FinQA-Gp-step150
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Checksums: presente `checksums.json` en el repositorio del modelo.
- No se encontraron otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
