# Thox-ai/ThoxIntel-27B

## Resumen

ThoxIntel-27B es un modelo de razonamiento multimodal de 27.000 millones de parametros derivado de Qwen3.6-27B, distribuido por THOX.ai como un empaquetado GGUF Q4_K_M (18,05 GB) con proyector de vision F16 emparejado. No es un modelo entrenado por THOX: los pesos proceden de un merge comunitario de siete entradas realizado con mergekit sobre fine-tunes de la linea Qwen3.6-27B atribuidos a DavidAU, Nightmedia y Armand0E. El trabajo de THOX se limita a la capa de servicio (Modelfile, plantilla ChatML propia, parametros de muestreo, tokens de parada y system prompt).

El modelo resuelve el caso de uso de inferencia local de razonamiento con vision en una sola GPU de consumo, empaquetando pesos cuantizados y proyector visual en un unico artefacto desplegable via Ollama. Su relevancia actual radica en la combinacion de ventana de contexto amplia heredada de la familia Qwen3.6, soporte image-text-to-text y etiquetas think para cadenas de razonamiento largas, todo bajo licencia Apache-2.0.

Es importante senalar que la evaluacion de THOX esta pendiente: solo consta una prueba funcional de servicio de vision superada el 2026-11-01, que no constituye un benchmark. La linea de merge incluye fine-tunes sin censura, por lo que el comportamiento de rechazo esta reducido y requiere revision antes de exponerlo a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.6-27B); multimodal image-text-to-text con proyector de vision |
| Parametros totales | 27B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector de vision en F16 |
| Idiomas soportados | en, zh, ja, es |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (build de 18,05 GB); repositorio HF solo contiene model card e imagen |
| Modelo base | Qwen/Qwen3.6-27B |
| Linaje | Merge comunitario mergekit de 7 entradas (DavidAU, Nightmedia, Armand0E) |
| Distribucion | Ollama: `ollama run thox-ai/thoxintel` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.6-27B, un transformer decoder-only con capacidad multimodal mediante un proyector de vision separado (mmproj) que se empareja por manifiesto en el build de Ollama. El modelo resultante es un merge comunitario de tipo mergekit que combina siete fine-tunes de la linea Qwen3.6-27B, varios de ellos descritos como "uncensored". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en los componentes del merge.

THOX no realizo entrenamiento, fine-tuning ni merge sobre los pesos, y tampoco aplico safety-tuning. Su aportacion tecnica es la capa de servicio: un Modelfile con plantilla ChatML propia, parametros de muestreo y tokens de parada, un system prompt especifico y el emparejamiento del proyector visual. La innovacion destacable es la integracion llave en mano de razonamiento con etiquetas think y vision en un unico GGUF Q4_K_M de 18,05 GB, pensado para inferencia local-first.

## Capacidades

- Generacion de texto y razonamiento con cadenas de pensamiento largas (long-cot) mediante etiquetas think.
- Procesamiento de imagen y texto (pipeline image-text-to-text) con proyector de vision F16 emparejado.
- Razonamiento matematico y generacion de codigo, heredados de la familia Qwen3.6.
- Capacidades multilingues en ingles, chino, japones y espanol.
- Comportamiento de rechazo reducido por la inclusion de fine-tunes sin censura en el linaje del merge.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente de razonamiento local con vision: el modelo puede analizar capturas de pantalla, diagramas o fotografias y razonar sobre ellas en una estacion de trabajo con una sola GPU, gracias al build GGUF Q4_K_M con proyector visual integrado.
- Analisis de documentos tecnicos con imagenes: interpretacion de planos, graficos o tablas escaneadas combinando OCR implicito y razonamiento en cadena, adecuado por su pipeline image-text-to-text y su contexto heredado de Qwen3.6.
- Desarrollo de prototipos de agentes en local: el modelo sirve para experimentar con flujos multi-paso y tool calling en entornos sin conectividad, desplegado via Ollama con un solo comando.
- Educacion y tutoria tecnica multilingue: atencion en ingles, chino, japones y espanol para explicaciones paso a paso de problemas de matematicas o programacion, aprovechando las etiquetas think para mostrar el razonamiento.
- Investigacion sobre merges y comportamiento sin censura: util para estudiar como la composicion del linaje afecta a las tasas de rechazo y a la calidad del razonamiento, dado que el modelo documenta su procedencia de mergekit.
- Generacion de codigo en entornos air-gapped: su formato GGUF y su tamano de 18,05 GB permiten ejecutarlo en portatiles o workstations sin GPU de datacenter, integrandose en editores locales.
- Analisis de imagenes medicas o industriales de baja criticidad como apoyo preliminar, siempre con revision humana, dado que la evaluacion formal esta pendiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion de THOX esta pendiente y que la unica prueba realizada es un sondeo funcional de servicio de vision superado el 2026-11-01, que no constituye una medicion de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18-20 GB para el build Q4_K_M de 18,05 GB mas el proyector F16 y el overhead de contexto.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100; tambien cabe en GPUs de 24 GB con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y modelos con 24 GB o mas; en GPUs de 16 GB requeriria cuantizaciones mas agresivas no publicadas.
- Opciones de despliegue: Ollama (`ollama run thox-ai/thoxintel`); llama.cpp es compatible por el formato GGUF; vLLM y TGI no estan confirmados para este build.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxIntel-27B | 27B | no disponible | Si | Apache-2.0 | Ollama, HF (solo card) |
| Qwen3.6-27B (base) | 27B | no disponible | Si | Apache-2.0 (segun base) | HF oficial |
| Merge comunitario sin configurar | 27B | no disponible | Depende del merge | Apache-2.0 | Variable |

No se dispone de datos de rendimiento comparado para establecer diferencias cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados especificamente; al ser un merge de fine-tunes comunitarios, puede heredar sesgos de los componentes.
- Riesgo de alucinacion: presente como en cualquier modelo de 27B; sin benchmarks que lo acoten.
- Limitaciones de contexto o idioma: la longitud de contexto no esta publicada; solo se garantizan en, zh, ja y es.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo no ha pasado safety-tuning y la linea incluye fine-tunes sin censura, lo que reduce el comportamiento de rechazo.
- Evaluacion pendiente: no existen benchmarks de THOX; el unico dato es una prueba funcional de vision.
- El repositorio de Hugging Face solo contiene la model card y una imagen; los pesos ejecutables se distribuyen exclusivamente via Ollama.
- THOX no entreno, ajusto ni fusiono los pesos, por lo que no controla las caracteristicas del modelo base ni del merge.
- Para produccion se recomienda evaluacion propia de seguridad y calidad antes de exponerlo a usuarios finales.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxIntel-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Ollama: `ollama run thox-ai/thoxintel`
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
