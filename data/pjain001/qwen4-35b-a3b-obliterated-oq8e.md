# pjain001/Qwen4-35B-A3B-OBLITERATED-oQ8e

## Resumen

Qwen4-35B-A3B-OBLITERATED-oQ8e es una cuantizacion de 8 bits en formato oQ8e (cuantizacion afín) del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, una variante "abliterated" del Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen. El autor de esta cuantizacion es pjain001, que publica los pesos en Hugging Face bajo licencia Apache-2.0 heredada del modelo base. El modelo base pertenece a la serie Qwen4 y, por su nomenclatura, corresponde a una arquitectura MoE con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token; no obstante, la model card no desglosa estos datos de forma explicita.

El modelo resuelve el problema de ejecutar en memoria reducida un MoE de gran tamano: la cuantizacion a 8 bits reduce el peso de los pesos originales hasta unos 57 GiB repartidos en 12 shards de safetensors, lo que facilita su despliegue en GPUs de gama alta o en configuraciones multi-GPU. La variante "abliterated" implica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir los comportamientos de negativa del modelo base, algo relevante para casos de uso que exigen respuestas sin filtros excesivos, aunque con implicaciones legales y eticas que el usuario debe evaluar.

El modelo se publica el 23 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes, por lo que se trata de un artefacto reciente y poco validado por la comunidad. La informacion disponible se limita a la model card de la cuantizacion; no se han publicado detalles sobre el entrenamiento, los datos originales ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer; etiqueta `qwen4_moe` |
| Parametros totales | ~35.000 millones (segun la nomenclatura del modelo; no verificado en la model card) |
| Parametros activos | ~3.000 millones (segun la nomenclatura del modelo; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín (oQ8e), grupo 64 por defecto; `lm_head` y proyecciones de entrada `linear_attn` con grupo 128 |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (12 shards, ~57 GiB totales), con tokenizador y modulos custom (`encoding_qwen4.py`, `tokenization_qwen4.py`, `tiktoken.model`) |

## Arquitectura y entrenamiento

El modelo base es un Qwen4-35B-A3B, es decir, un transformer de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. La cuantizacion oQ8e aplica cuantizacion afín de 8 bits con tamano de grupo 64 por defecto, y grupo 128 en `lm_head` y en las proyecciones de entrada de `linear_attn`. El mapa completo por capa se encuentra en `config.json` bajo `quantization_config`.

La calibracion se realizo con imatrix sobre el dataset `oqe_code_multilingual`: se solicitaron 128 muestras (recoleccion adaptativa, hasta 1024 disponibles, 640 procesadas), con longitud de secuencia 512 y 765 entradas de imatrix. La cobertura de expertos fue del 99,96 %: 30.708 de 30.720 expertos recibieron conteos de calibracion, con 12 expertos sin conteo. El informe completo esta en `oq_imatrix_report.json`.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset original, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta en la model card el metodo concreto de "abliteration" aplicado al modelo base OBLITERATUS/Qwen4-35B-A3B-OBLITERATED.

## Capacidades

- Generacion de texto en el modelo base Qwen4-35B-A3B; las capacidades especificas de la variante cuantizada no se detallan en la model card.
- Razonamiento y codigo: la calibracion se realizo sobre un dataset llamado `oqe_code_multilingual`, lo que sugiere soporte para codigo y multilingue en el modelo base, aunque no se documenta de forma explicita.
- Capacidades multilingues: no disponibles en la model card; el nombre del dataset de calibracion sugiere multilingue, pero no hay confirmacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo "thinking": no disponible.
- Vision o audio: no disponible.
- Comportamiento "abliterated": el modelo base ha sido sometido a ablacion de direcciones de rechazo, lo que reduce las negativas del modelo; no se detalla el metodo.

## Casos de uso

- Despliegue de un MoE de ~35B en infraestructura con VRAM limitada: la cuantizacion a 8 bits reduce el peso a ~57 GiB, lo que permite cargar el modelo en configuraciones de 2-4 GPUs de 24-48 GiB o en una GPU de 80 GiB con margen para el KV cache, algo inviable con los pesos en precision completa.
- Generacion de codigo en pipelines de desarrollo: el modelo base Qwen4 esta orientado a tareas de codigo y la calibracion se hizo con un dataset de codigo multilingue, por lo que es adecuado para autocompletado, generacion de tests o refactorizacion en entornos donde se quiera evitar rechazos excesivos del modelo.
- Asistentes conversacionales sin filtros restrictivos: la variante abliterated reduce las negativas del modelo, lo que puede ser util en aplicaciones de investigacion sobre seguridad, red teaming o evaluacion de sesgos, siempre que se cumplan los requisitos legales y eticos.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye `oq_imatrix_report.json` con la cobertura de expertos y la calibracion, lo que lo convierte en un caso de estudio para comparar oQ8e frente a otras cuantizaciones de 8 bits (GPTQ, AWQ, INT8) en modelos MoE.
- Servicio de inferencia con vLLM o TGI: al ser safetensors con configuracion de transformers 5.27.0.dev0, puede servirse con frameworks que soporten Qwen4 y cuantizacion oQ8e, aunque la compatibilidad debe validarse.
- Investigacion sobre alineacion y rechazo: al ser una version abliterated de un modelo Qwen4, permite estudiar como la ablacion de direcciones afecta a la utilidad, la seguridad y la tasa de rechazo en tareas concretas.
- Fine-tuning ligero sobre el modelo cuantizado: aunque la cuantizacion de 8 bits limita el entrenamiento completo, puede servir como base para tecnicas de adaptacion (LoRA) si el framework lo soporta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos cuantizados ocupan ~57 GiB; con KV cache y overhead de runtime, se recomienda al menos 64-80 GiB de VRAM total para contexto moderado.
- GPU recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU como 2x RTX 4090 (48 GiB) o 4x RTX 3090/4090 (96 GiB) para cubrir pesos y KV cache.
- Cabe en consumer GPU: no en una sola GPU de consumo; si en configuraciones multi-GPU de 2-4 tarjetas de 24 GiB.
- Opciones de despliegue: vLLM, TGI y transformers con `trust_remote_code=True` (se requieren los modulos custom `encoding_qwen4.py` y `tokenization_qwen4.py`); la compatibilidad con llama.cpp/Ollama no esta confirmada para el formato oQ8e.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-oQ8e (este) | ~35B totales / ~3B activos (segun nomenclatura) | no disponible | Apache-2.0 | Hugging Face, safetensors oQ8e |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (base) | ~35B totales / ~3B activos | no disponible | Apache-2.0 | Hugging Face, pesos sin cuantizar |
| Qwen4-35B-A3B (original) | ~35B totales / ~3B activos | no disponible | no disponible | Hugging Face (familia Qwen) |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce perdida de precision frente a los pesos originales; el impacto en calidad no esta medido en la model card.
- El modelo base es "abliterated", lo que reduce los mecanismos de rechazo y puede aumentar la probabilidad de generar contenido inapropiado o danino; debe usarse con salvaguardas externas en produccion.
- Riesgo de alucinacion: no cuantificado; los modelos MoE de gran tamano pueden alucinar en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: no documentadas en la model card.
- Licencia Apache-2.0 heredada del modelo base; permite uso comercial, pero el usuario debe verificar que el modelo base OBLITERATUS cumple efectivamente con Apache-2.0 y que la ablacion no infringe terminos de uso del modelo Qwen4 original.
- Requiere `trust_remote_code=True` por los modulos de tokenizacion y encoding custom, lo que implica ejecutar codigo del repositorio; conviene auditar dichos archivos antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion comunitaria del artefacto.
- El recuento de parametros no esta verificado en la model card; el tamano de 35B/3B se infiere de la nomenclatura y no debe tomarse como dato confirmado.
- No se documenta compatibilidad con frameworks de inferencia habituales (vLLM, llama.cpp, Ollama) para el formato oQ8e.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/pjain001/Qwen4-35B-A3B-OBLITERATED-oQ8e
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
