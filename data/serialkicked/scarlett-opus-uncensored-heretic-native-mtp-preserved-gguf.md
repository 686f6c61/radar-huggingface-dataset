# SerialKicked/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved-GGUF

## Resumen

Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved-GGUF es una cuantizacion GGUF del modelo homonimo publicado por llmfan46, un derivado "decensored" (abliterated) del modelo Scarlett-Opus de Linux4life. El autor de esta version cuantizada es SerialKicked, que distribuye los pesos en formato GGUF para su uso con llama.cpp y entornos compatibles. El modelo parte de una base de arquitectura tipo Qwen (etiquetada como qwen3_5 en los tags) con 27.320.697.856 parametros totales, lo que lo situa en la categoria de aproximadamente 27B.

El proposito principal del modelo es el roleplay y las conversaciones de contenido adulto sin restricciones de rechazo, mediante una tecnica de ablacion de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) aplicada con la herramienta Heretic v2.2.0.dev0. Segun la model card, esta intervencion reduce los rechazos de 100/100 a 9/100 manteniendo una divergencia KL de 0.0046 respecto al modelo original, lo que indica que la calidad general se preserva en gran medida. La model card declara tambien que se conservan intactas las 15 matrices MTP (Multi-Token Prediction) del modelo base.

La relevancia de esta ficha radica en que documenta un caso de modelo "uncensored" orientado a entretenimiento y roleplay, con licencia Apache 2.0 y pipeline image-text-to-text, lo que sugiere capacidades multimodales. No obstante, la informacion disponible es limitada en cuanto a contexto, composicion del dataset de entrenamiento y benchmarks estandar, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen (tag qwen3_5), con cabezas MTP (Multi-Token Prediction) preservadas; detalles exactos no disponibles |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo incluye cuantizaciones; niveles concretos no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizacion); el modelo base en safetensors |
| Pipeline | image-text-to-text |
| Tamano del repo | 213,6 GB |
| Descargas | 1581 |
| Fecha de creacion | 2026-12-01 |

## Arquitectura y entrenamiento

El modelo es un derivado del modelo base llmfan46/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved, que a su vez es una version decensored de Linux4life/Scarlett-Opus. La intervencion se realizo con Heretic v2.2.0.dev0 mediante Arbitrary-Rank Ablation (ARA), una tecnica de edicion de pesos que modifica componentes especificos de la red para reducir comportamientos de rechazo. Los parametros ARA documentados son: start_layer_index 6, end_layer_index 56, preserve_good_behavior_weight 0.9757, steer_bad_behavior_weight 0.0003, overcorrect_relative_weight 1.1306 y neighbor_count 11. El componente objetivo de la ablacion es attn.o_proj.

La arquitectura conserva las 15 matrices MTP del modelo original, listadas en la model card (mtp.fc.weight, proyecciones q/k/v/o, normalizaciones, etc.), lo que sugiere un diseno con prediccion multi-token para acelerar la decodificacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La model card no detalla innovaciones adicionales mas alla del uso de ARA y la preservacion de MTP.

## Capacidades

- Generacion de texto conversacional orientada a roleplay y ERP (erotic roleplay), segun los tags del modelo.
- Contenido adulto sin restricciones: la ablacion reduce los rechazos a 9/100 frente a 100/100 del original.
- Capacidades multimodales: el pipeline es image-text-to-text, lo que indica entrada de imagen y texto.
- Razonamiento y conocimiento general: resultados MMLU del modelo original del 83,49 % de precision.
- Soporte de modo "thinking" (pensamiento cerrado en 99/100 respuestas segun la model card).
- Capacidades multilingues limitadas al ingles (language: en).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Preservacion de decodificacion especulativa mediante MTP (15 matrices intactas).

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo esta disenado para mantener personajes y narrativas multi-turno sin rechazos, gracias a la ablacion ARA que elimina las respuestas de evasion.
- Creacion de contenido narrativo para adultos: escritura de ficcion erotica y guiones interactivos donde el modelo original rechazaria la peticion; la reduccion de rechazos al 9 % lo hace viable.
- Personajes virtuales y compania conversacional: integracion en aplicaciones de chat con avatares, aprovechando el pipeline image-text-to-text para responder a imagenes del usuario.
- Generacion de dialogos para videojuegos o experiencias interactivas: el modelo puede producir respuestas de personajes sin las restricciones habituales, aunque requiere revision editorial.
- Investigacion sobre alineacion y censura: util como caso de estudio de tecnicas de ablacion (ARA) y su efecto sobre la tasa de rechazos y la divergencia KL.
- Evaluacion comparativa de cuantizaciones GGUF: el repo permite probar distintas cuantizaciones del mismo modelo para medir el impacto en calidad y velocidad en hardware de consumo.
- Prototipado de asistentes multimodales sin filtros: para entornos controlados donde se necesita un modelo que procese imagenes y texto sin restricciones de contenido.

## Benchmarks y rendimiento

Los datos disponibles en la model card corresponden a metricas de comportamiento y a MMLU del modelo original, no a benchmarks estandar comparativos del modelo cuantizado.

| Metrica | Este modelo | Modelo original (Scarlett-Opus) |
|---|---|---|
| Divergencia KL | 0,0046 | 0 (por definicion) |
| Rechazos | 9/100 | 100/100 |
| Respuestas en bucle | 0/100 | 0/100 |
| Pensamiento cerrado | 99/100 | 100/100 |
| MMLU (precision global) | no disponible para el cuantizado | 0,8349 (83,49 %) |

Resultados MMLU del modelo original por asignatura (seleccion): professional_law 0,7146; moral_scenarios 0,7285; miscellaneous 0,8956; professional_psychology 0,9019; high_school_psychology 0,9667; high_school_macroeconomics 0,9188; elementary_mathematics 0,8261; moral_disputes 0,8391; prehistory 0,8779; philosophy 0,8616; high_school_biology 0,9605; professional_accounting 0,6993; clinical_knowledge 0,9143; high_school_microeconomics 0,9559; nutrition 0,8519; professional_medicine 0,9254; conceptual_physics 0,9141; high_school_mathematics 0,5827; human_aging 0,8879; security_studies 0,8571; high_school_statistics 0,8108; marketing 0,9358.

No se han publicado resultados de benchmarks estandar (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~27,3B parametros, en cuantizacion Q4_K_M se requieren aproximadamente 16-18 GB; en Q8_0 en torno a 28-30 GB; en FP16 unos 55 GB.
- GPU recomendadas: para FP16, A100 80 GB o H100; para cuantizaciones Q4/Q5, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes; para Q8, A6000 (48 GB) o dos GPU de 24 GB.
- Cabe en GPU de consumo: si, en cuantizaciones Q4 y Q5 en tarjetas de 24 GB; en Q3 o inferiores en tarjetas de 16 GB con posible offload a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved (este) | ~27,3B | no disponible | Apache 2.0 | Roleplay/NSFW sin censura, multimodal | GGUF en HF |
| Scarlett-Opus (Linux4life) | no disponible | no disponible | no disponible | Roleplay, con rechazos | HF |
| Modelos Qwen de ~27B (referencia de arquitectura) | ~27B | no disponible | Apache 2.0 (segun variante) | Uso general | HF |

La comparacion con alternativas de la misma categoria (modelos uncensored de ~27B) no esta disponible en la informacion proporcionada; no se dispone de datos de rendimiento de terceros para contrastar.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta etiquetado como not-for-all-audiences y genera contenido NSFW; no es apto para menores ni para entornos sin moderacion.
- Sesgos conocidos: al ser un derivado abliterated, puede amplificar sesgos y producir contenido ofensivo o ilegal; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el foco en roleplay aumenta el riesgo en usos informativos.
- Limitacion de idioma: solo se declara ingles; el rendimiento en castellano no esta verificado.
- Contexto: la longitud de contexto no esta documentada, lo que impide garantizar conversaciones muy largas.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales sobre material adulto; se recomienda revision legal.
- Calidad tras cuantizacion: la divergencia KL de 0,0046 corresponde a la ablacion, no a la cuantizacion GGUF; el impacto de cada nivel de cuantizacion no se detalla.
- Model card con llamadas a donaciones y avisos de limite de almacenamiento: no afecta tecnicamente, pero indica que el autor puede no mantener actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/SerialKicked/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved-GGUF
- Modelo base (llmfan46): https://huggingface.co/llmfan46/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved
- Modelo original (Linux4life): https://huggingface.co/Linux4life/Scarlett-Opus
- Heretic: https://heretic-project.org
- Ko-fi del autor del modelo base: https://ko-fi.com/llmfan46
