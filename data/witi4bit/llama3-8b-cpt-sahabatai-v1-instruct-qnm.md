# WiTi4Bit/llama3-8b-cpt-sahabatai-v1-instruct-qnm

## Resumen

`WiTi4Bit/llama3-8b-cpt-sahabatai-v1-instruct-qnm` es una cuantizacion de 4 bits en formato QNM (desarrollado por WiTiAI) del modelo Sahabat-AI/llama3-8b-cpt-sahabatai-v1-instruct, un Llama 3 8B afinado para indonesio, javanes, sondanes e ingles. El objetivo del autor es habilitar inferencia exclusivamente en CPU, sin GPU, reduciendo el peso del modelo hasta un repositorio de 4,7 GB frente a los aproximadamente 16 GB en fp16 del modelo base.

El modelo hereda la arquitectura transformer decoder-only de Llama 3 8B, con 8.000 millones de parametros y una ventana de contexto de 8.192 tokens. La cuantizacion QNM es una tecnica propia del autor orientada a CPU-only, por lo que no es compatible con los formatos estandar GGUF o AWQ y requiere el runtime especifico publicado en GitHub.

Su relevancia practica radica en la combinacion de dos factores: por un lado, cubre idiomas regionales de Indonesia (javanes y sondanes) poco representados en modelos abiertos; por otro, ofrece una via de despliegue en hardware sin GPU, util para entornos con restricciones de aceleracion o para prototipado local en equipos modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3 8B) |
| Parametros totales | 8.000 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | QNM 4-bit (formato propietario WiTiAI) |
| Idiomas soportados | Indonesio (id), javanes (jv), sondanes (su), ingles (en) |
| Licencia | Llama 3 (Llama 3 Community License) |
| Formato de pesos | QNM (runtime propio); no disponible en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Llama 3 8B, un transformer decoder-only denso con 8.000 millones de parametros y 8.192 tokens de contexto. Sobre esa base, Sahabat-AI aplico continued pre-training (CPT) e instruccion tuning para reforzar el rendimiento en indonesio, javanes y sondanes, manteniendo capacidades en ingles. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La capa especifica de este repositorio es la cuantizacion QNM de 4 bits desarrollada por WiTi4Bit, disenada para ejecucion CPU-only. No se documentan en la informacion disponible detalles tecnicos del esquema de cuantizacion (granularidad, calibracion, operadores de dequantizacion) ni si emplea tecnicas como decodificacion especulativa o atencion lineal. La inferencia debe realizarse con el runtime oficial del autor, ya que el formato QNM no es consumible por vLLM, llama.cpp ni Ollama.

## Capacidades

- Generacion de texto en indonesio, javanes, sondanes e ingles.
- Conversacion multi-turno con ventana de contexto de 8.192 tokens.
- Razonamiento y respuesta a instrucciones heredados del ajuste instruct del modelo base.
- Generacion de codigo y matematicas basicas (capacidades heredadas de Llama 3 8B).
- Ejecucion en CPU sin GPU mediante el runtime QNM.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Atencion al cliente en indonesio y lenguas regionales: el modelo puede gestionar conversaciones multi-turno con 8.192 tokens de contexto, adecuado para consultas de soporte en mercados donde javanes o sondanes son la lengua cotidiana.
- Despliegue en entornos sin GPU: gracias a la cuantizacion QNM de 4 bits y al runtime CPU-only, puede ejecutarse en servidores o portatiles sin acelerador, util para prototipos y demos offline.
- Traduccion y asistencia linguistica entre indonesio, javanes, sondanes e ingles: el ajuste CPT del modelo base mejora el manejo de estas lenguas frente a Llama 3 estandar.
- Generacion de contenido localizado: redaccion de textos, correos y materiales en indonesio o lenguas regionales con un consumo de memoria reducido (4,7 GB de pesos).
- Procesamiento de documentos en lote en CPU: al no requerir GPU, puede integrarse en pipelines batch en hardware commodity para tareas de resumen o extraccion en indonesio.
- Educacion y prototipado academico: permite a investigadores sin acceso a GPUs evaluar un modelo multilingue indonesio y comparar el impacto de la cuantizacion QNM frente al modelo base en fp16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para inferencia CPU-only. El repositorio ocupa 4,7 GB, lo que da una cota aproximada del peso en memoria de los pesos cuantizados a 4 bits.
- GPU recomendadas: no aplica (runtime especifico para CPU). No se documenta compatibilidad con CUDA.
- Cabida en GPU consumer: no procede; el formato QNM no es compatible con runtimes GPU estandar.
- Opciones de despliegue: exclusivamente el runtime oficial en GitHub (`WiTi4Bit/runtime-llama3-8b-cpt-sahabatai-v1-instruct-qnm`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| WiTi4Bit/llama3-8b-cpt-sahabatai-v1-instruct-qnm | 8B | 8.192 | id, jv, su, en | Llama 3 | QNM 4-bit, runtime CPU propio |
| Sahabat-AI/llama3-8b-cpt-sahabatai-v1-instruct | 8B | 8.192 | id, jv, su, en | Llama 3 | safetensors, GPU/CPU estandar |
| Llama 3 8B Instruct (Meta) | 8B | 8.192 | multilingue (sin foco en jv/su) | Llama 3 | safetensors, GGUF, amplio soporte |
| Modelos indonesios 7-8B (p. ej. variantes Merak/SEA-LION) | ~7-8B | variable | id, en | variable | safetensors, GGUF |

La diferencia clave frente al modelo base es el formato y el objetivo de despliegue (CPU-only frente a GPU estandar); frente a Llama 3 8B Instruct, el ajuste CPT de Sahabat-AI aporta cobertura especifica de javanes y sondanes.

## Limitaciones y advertencias

- El formato QNM es propietario y solo funciona con el runtime del autor; no es portable a ecosistemas estandar (llama.cpp, vLLM, Ollama, TGI).
- La cuantizacion a 4 bits introduce perdida de calidad frente al modelo base en fp16; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- Riesgo de alucinacion inherente a los modelos de 8B, especialmente en tareas de conocimiento factual y en lenguas regionales con menos datos.
- La licencia Llama 3 impone restricciones de uso comercial (politica de uso aceptable de Meta y requisitos de atribucion); conviene revisar los terminos antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- No se documentan capacidades de tool calling, agentes ni vision; no asumir su disponibilidad.
- El soporte de javanes y sondanes depende del ajuste del modelo base y no esta cuantificado con benchmarks publicos en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WiTi4Bit/llama3-8b-cpt-sahabatai-v1-instruct-qnm
- Modelo base: https://huggingface.co/Sahabat-AI/llama3-8b-cpt-sahabatai-v1-instruct
- Runtime CPU (GitHub): https://github.com/WiTi4Bit/runtime-llama3-8b-cpt-sahabatai-v1-instruct-qnm
