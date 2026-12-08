# niconates/Mistral-Large-4-1T-A52B

## Resumen

Mistral Large 4, apodado "Le Chonk", es el modelo mas grande y capaz desarrollado hasta la fecha por Mistral AI. Se trata de un modelo Mixture-of-Experts (MoE) nativamente multimodal con aproximadamente 1 billon de parametros totales y unos 52.000 millones activos por token, entrenado desde cero en 3.800 GPU NVIDIA Grace Blackwell en los centros de datos propios de Mistral en Europa. Unifica en un unico conjunto de pesos el seguimiento de instrucciones, el razonamiento, la generacion de codigo y los flujos de trabajo agenticos.

El modelo destaca especialmente en dominios como ciberseguridad, finanzas y derecho, y segun el autor supera a modelos frontera cerrados en visual grounding. Es nativamente fluido en mas de 160 idiomas, incluyendo todos los idiomas oficiales de la Union Europea. Incorpora una ventana de contexto de 1 millon de tokens, entrada multimodal de texto e imagen con salida de texto, y un modo de razonamiento con tres niveles de esfuerzo configurables por peticion.

La relevancia actual del modelo radica en su combinacion de escala MoE eficiente (solo ~52B activos por token), contexto extremo de 1M tokens y capacidades multimodales y agenticas en un unico checkpoint de pesos abiertos, publicado bajo la licencia Mistral Ecosystem Open-Weight License. El checkpoint incluye ademas una cabeza de decodificacion especulativa DSpark embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) granular con encoder de vision estilo Pixtral |
| Parametros totales | ~1 billon (1T) |
| Parametros activos | ~52.000 millones (49B en expertos + ~3B en embeddings y capas de salida) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | FP8 (tag del repo), NVFP4 (checkpoint separado); soporte en llama.cpp/GGUF segun tags |
| Idiomas soportados | 160+ idiomas, incluyendo todos los oficiales de la UE (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl) |
| Licencia | Mistral Ecosystem Open-Weight License (MIT modificada; uso comercial permitido, Model-as-a-Service requiere licencia aparte) |
| Formato de pesos | safetensors (repo de 1060,6 GB); NVFP4 en checkpoint separado |

## Arquitectura y entrenamiento

Mistral Large 4 es un transformer MoE granular con 128 expertos enrutados (4 activos por token) mas 1 experto compartido, lo que resulta en ~1T de parametros totales y ~52B activos por token. La entrada es multimodal: acepta texto e imagen, con un encoder de vision estilo Pixtral entrenado para manejar tamanos y relaciones de aspecto variables. La salida es exclusivamente texto. El checkpoint incorpora una cabeza de decodificacion especulativa DSpark embebida para acelerar la inferencia.

El modelo fue entrenado desde cero en 3.800 GPU NVIDIA Grace Blackwell en los centros de datos de Mistral en Europa. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO; esa informacion se remite al informe tecnico enlazado. El modelo soporta modo Instruct y modo Reasoning con esfuerzo de razonamiento configurable (`low`, `medium`, `high`, siendo `high` el valor por defecto).

## Capacidades

- Generacion de texto, razonamiento y codigo con rendimiento frontera en tareas agenticas de programacion.
- Vision: analisis de imagenes, graficos, dibujos tecnicos y documentos, con visual grounding de referencia entre pesos abiertos.
- Modo de razonamiento con tres niveles de esfuerzo (`low`, `medium`, `high`) configurables por peticion.
- Function calling nativo, salida JSON y cumplimiento estricto de esquemas JSON.
- Flujos agenticos multi-paso con uso de herramientas.
- Multilingue nativo en 160+ idiomas, incluidos todos los oficiales de la UE.
- Fuertes capacidades en ciberseguridad, finanzas y derecho, rechazando peticiones maliciosas.
- Fuerte adherencia a system prompts.
- Ventana de contexto de 1M tokens para cargas de trabajo de contexto largo.

## Casos de uso

- Agentes de codigo en produccion: el modelo obtiene un 48% en el Artificial Analysis Coding Agent Index usando un 47% menos de tokens por tarea que el lider abierto, lo que lo hace economico para pipelines de CI/CD y agentes de refactorizacion automatizada.
- Atencion al cliente multilingue: con fluidez en 160+ idiomas y 1M de contexto, puede gestionar conversaciones multi-turno con historial extenso y documentacion adjunta en el mismo contexto.
- Analisis de documentos tecnicos y financieros: su encoder de vision estilo Pixtral procesa graficos, tablas y dibujos tecnicos, adecuado para extraccion de datos de informes y estados financieros.
- Ciberseguridad defensiva: el modelo es referencia entre pesos abiertos en tareas de seguridad y rechaza peticiones maliciosas, util para triaje de alertas, analisis de vulnerabilidades y generacion de reglas de deteccion.
- Asistencia legal: con rendimiento destacado en derecho, puede resumir contratos, comparar clausulas y responder consultas sobre normativa con contexto largo de expedientes completos.
- Automatizacion agentica con herramientas: function calling nativo y esquemas JSON estrictos permiten orquestar agentes que invocan APIs, bases de datos y servicios externos en flujos multi-paso.
- Procesamiento de contexto largo: analisis de bases de codigo completas, libros o expedientes de hasta 1M de tokens sin fragmentacion.

## Benchmarks y rendimiento

| Benchmark | Mistral Large 4 | Referencia |
|---|---|---|
| Artificial Analysis Coding Agent Index | 48% | GLM-5.3 (practicamente empatado, con 47% menos tokens por tarea) |
| Artificial Analysis Intelligence Index v5 | 26 | Maximo entre modelos abiertos occidentales; los lideres abiertos chinos puntuan mas alto en este indice agregado |

La model card remite al blog y al informe tecnico para benchmarks adicionales de ciberseguridad, finanzas y derecho. No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en safetensors ocupa 1060,6 GB; en FP8 se reduce aproximadamente a la mitad, y el checkpoint NVFP4 tiene una huella menor aun.
- GPU recomendadas: NVIDIA Grace Blackwell (entrenado en 3.800 de ellas); el checkpoint NVFP4 esta dirigido especificamente a GPU Blackwell.
- No cabe en GPU de consumo; requiere despliegue multi-GPU en nodos de centro de datos.
- Opciones de despliegue: vLLM, SGLang, transformers y llama.cpp (segun tags del repo); el checkpoint NVFP4 soporta vLLM y SGLang.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica que el checkpoint NVFP4 ofrece inferencia mas rapida con el mismo rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral Large 4 (Le Chonk) | ~1T totales / ~52B activos | 1M tokens | 48% Coding Agent Index; 26 Intelligence Index v5 | Mistral Ecosystem Open-Weight | Pesos abiertos en HF + API Mistral |
| GLM-5.3 | no disponible | no disponible | Practicamente empatado en Coding Agent Index | no disponible | Pesos abiertos |
| Modelos abiertos chinos lideres en Intelligence Index v5 | no disponible | no disponible | Puntuacion superior a ML4 en el indice agregado | no disponible | Pesos abiertos |

No se dispone de datos suficientes en la informacion proporcionada para completar una comparativa detallada de parametros, contexto y licencia de los modelos alternativos.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos; como modelo entrenado a gran escala, es previsible que herede sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en dominios especializados como derecho o finanzas.
- La licencia Mistral Ecosystem Open-Weight permite uso comercial y no comercial, pero operar un negocio de Model-as-a-Service requiere una licencia comercial separada con Mistral.
- El modelo es muy pesado (1060,6 GB en safetensors) y no es desplegable en hardware de consumo.
- Aunque soporta 160+ idiomas, la calidad puede variar entre idiomas; la model card no ofrece metricas por idioma.
- El modo de razonamiento por defecto es `high`, lo que incrementa el consumo de tokens si no se ajusta por peticion.
- La informacion sobre datos de entrenamiento (tokens, composicion, RLHF/DPO) no esta disponible en la model card y se remite al informe tecnico.

## Enlaces

- Hugging Face: https://huggingface.co/niconates/Mistral-Large-4-1T-A52B
- Blog oficial: https://mistral.ai/news/mistral-large-4-oss/
- Informe tecnico: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/assets/technical_report.pdf
- API Mistral: https://docs.mistral.ai/models/mistral-large-4-0
- Checkpoint NVFP4: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B-NVFP4
- Licencia: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/LICENSE
- Galeria de demos: https://mistralai-ml4-le-chonk-gallery.hf.space/
- Mistral Vibe (agente de codigo): https://github.com/mistralai/mistral-vibe
