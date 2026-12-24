# Thox-ai/ThoxOpen-7B-Heretic

## Resumen

ThoxOpen-7B-Heretic es un modelo de lenguaje de 7.248 millones de parametros desarrollado por Thox-ai, construido como un derivado "abliterado" (con comportamiento de rechazo reducido deliberadamente) del modelo base mistralai/Mistral-7B-Instruct-v0.3. THOX aplica el metodo Heretic sobre los pesos originales de Mistral, sin reentrenar el modelo base, para obtener un asistente local-first orientado a conversacion general con minimas restricciones de negativa.

El modelo se distribuye en pesos safetensors (tres shards, 14,5 GB totales) y en builds GGUF Q5_K_M y Q4_K_M para ejecucion local con Ollama y llama.cpp. Incluye ademas un Modelfile de Ollama, un manifiesto de build y un THOX Knowledge Pack v0.1 en formato JSONL para pruebas de grounding. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia actual radica en que ocupa una categoria experimental (modelos abliterados enfocados a ejecucion local en hardware de consumo) con documentacion inusualmente detallada de reproducibilidad: hashes SHA-256 por shard, registro de conversion, version de herramienta y manifiesto de build publicados en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-Instruct-v0.3), modificado por ablation direccional |
| Parametros totales | 7.248.023.552 (7,25 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Safetensors (fp16/bf16 no especificado) y GGUF Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (3 shards) y GGUF |
| Modelo base | mistralai/Mistral-7B-Instruct-v0.3 (revision c170c708c41dac9275d15a8fff4eca08d52bab71) |
| Metodo de modificacion | Heretic (abliteration / directional ablation) |
| Tamano del repo | 24,0 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Mistral-7B-Instruct-v0.3, un transformer decoder-only de 7,25 mil millones de parametros con atencion por ventanas deslizantes y GQA, entrenado y ajustado con instrucciones por Mistral AI. THOX no entrena el modelo base: aplica un proceso de ablation direccional (metodo Heretic) sobre los pesos stock con licencia Apache 2.0 para reducir la direccion de activacion asociada a la negativa a responder.

No se proporcionan en la informacion disponible datos sobre volumen de tokens, composicion del dataset de entrenamiento ni si hubo RLHF o DPO, ya que el proceso se limita a la modificacion post-hoc de pesos. La model card documenta la reproducibilidad del build mediante hashes SHA-256 por shard safetensors, GGUF y un manifiesto con la herramienta fijada, aunque los hashes de los ficheros GGUF aparecen truncados en el contenido disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Modo de pensamiento por etiquetas think y formato de chat de Mistral (segun los tags thoxchat y conversational y la model card).
- Comportamiento de rechazo reducido (abliterated / minimal-refusal) para consultas que un modelo ajustado por seguridad rechazaria.
- Integracion con Ollama mediante Modelfile incluido (perfiles para Q5_K_M y Q4_K_M).
- Compatible con endpoints (tag endpoints_compatible).
- Uso previsto principalmente local-first.
- No se documentan capacidades de codigo especificas, vision, audio ni tool calling en la informacion proporcionada.

## Casos de uso

- Asistente personal local sin conexion: el modelo puede ejecutarse en un portatil con GPU de consumo mediante los GGUF Q4_K_M o Q5_K_M y el Modelfile de Ollama incluido en el repositorio.
- Investigacion en alineacion y seguridad: el modelo sirve como objeto de estudio para evaluar el efecto de la ablation direccional sobre el rechazo y las capacidades residuales, con registro de reproducibilidad completo (hashes y manifiesto).
- Prototipado de agentes conversacionales con baja friccion de rechazo: en entornos controlados de desarrollo donde se quiere explorar respuestas sin filtros para detectar y redirigir riesgos antes de produccion.
- Pruebas de grounding con knowledge packs: el repositorio incluye thox-knowledge-v0.1.jsonl (4,6 KB) para smoke tests de grounded behavior, util como plantilla para otros datasets pequenos.
- Evaluacion comparativa de tecnicas de abliteracion: dado que la model card detalla el pipeline y el base fijado por revision, permite replicar el experimento frente a otros metodos.
- Generacion de texto creativo en aplicaciones que requieren menos restricciones estilisticas o tematicas, siempre que se acompane de una capa de moderacion propia.
- Despliegue en entornos aislados con Ollama o llama.cpp por su formato GGUF listo para usar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica que los resultados medidos del build se rellenan en la propia card, pero en el contenido proporcionado no aparece ninguna tabla de evaluacion (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada: los pesos safetensors suman 14,5 GB (aprox. fp16) y 7.248 millones de parametros; los GGUF Q4_K_M y Q5_K_M reducen el consumo a rangos aproximados de 4-5 GB y 5-6 GB respectivamente, aunque el tamano exacto de los GGUF no esta disponible en el fragmento de card recibido.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4_K_M y Q5_K_M; NVIDIA RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 pueden ejecutar tambien versiones mas precisas.
- Cabe en GPU de consumo: si, con los builds GGUF Q4_K_M y Q5_K_M, en tarjetas tipo RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores.
- Opciones de despliegue: Ollama (Modelfile incluido), llama.cpp (compatible con GGUF) y cualquier runtime compatible con safetensors como vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- El repositorio ocupa 24,0 GB e incluye los pesos safetensors completos y los GGUF, por lo que el almacenamiento debe prever ese tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ThoxOpen-7B-Heretic | 7,25 B | No disponible | Apache 2.0 | Mistral-7B-Instruct-v0.3 abliterado con metodo Heretic |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25 B | 32.768 tokens (segun ficha oficial de Mistral) | Apache 2.0 | Modelo base; con ajuste de seguridad estandar |
| Otros modelos abliterados de Mistral-7B | Aprox. 7,25 B | Depende del autor | Apache 2.0 o similar | Comunidad amplia; detalles concretos no disponibles en la informacion proporcionada |
| Llama-3-8B-Instruct | 8,03 B | 8.192 tokens | Llama 3 Community License | Alternativa de tamano similar, licencia mas restrictiva |

La comparativa se limita a los datos disponibles; no se han proporcionado benchmarks cuantitativos para posicionar el modelo frente a alternativas.

## Limitaciones y advertencias

- Modelo sin ajuste de seguridad: el comportamiento de rechazo esta reducido deliberadamente; no debe exponerse a usuarios finales sin una capa de moderacion propia.
- Riesgo elevado de respuestas inapropiadas o peligrosas ante consultas sensibles; la model card desaconseja su uso en decisiones medicas, legales, financieras o criticas para la seguridad sin revision humana.
- Solo soporta ingles como idioma declarado, lo que limita su uso en castellano y otros idiomas.
- La ablation puede degradar capacidades generales (razonamiento, factualidad, coherencia) aunque no se publican mediciones al respecto en la informacion proporcionada.
- Riesgo de alucinacion habitual en modelos de 7B; no se documentan evaluaciones de factualidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo derivado puede heredar sesgos de Mistral-7B-Instruct-v0.3.
- La model card contiene notas de visibilidad que indican que el repositorio estuvo marcado como privado en el momento de redactar la ficha; el repositorio es publico a fecha de 2026-12-23 y no existe aun modelo publicado en el registro de Ollama.
- No hay datos publicados de benchmarks, latencia o throughput en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxOpen-7B-Heretic
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Ficha de Mistral-7B-Instruct-v0.3 (referencia externa): https://mistral.ai/news/announcing-mistral-7b/
- Ollama: https://ollama.com
