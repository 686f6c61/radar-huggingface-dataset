# Xylolabs/Ling-3.0-flash-Sante-GGUF

## Resumen

Ling-3.0-flash-Sante-GGUF es la version cuantizada en formato GGUF de Ling-3.0-flash-Sante, un modelo MoE de 124.414.211.552 parametros totales (unos 124B) creado por inclusionAI y cuantizado por Xylolabs para su uso con llama.cpp. El modelo base es un modelo especializado en sanidad construido sobre Ling-3.0-flash, orientado a razonamiento medico, investigacion sanitaria, investigacion profunda (deep research) y flujos asistidos por herramientas, activando 5,1B de parametros por token.

El modelo es relevante porque permite ejecutar en local una arquitectura MoE de gran escala con contexto largo (hasta 256K tokens) usando cuantizaciones que van desde Q8_0 (132,36 GB) hasta IQ1_M (32,53 GB), lo que lo hace desplegable en configuraciones de memoria que van de 36 GB a 192 GB. La cuantizacion incluye calibracion imatrix y mantiene routers y normas en F32, ademas de ofrecer un archivo MTP independiente para decodificacion especulativa.

La ficha describe la build GGUF publicada por Xylolabs el 27 de diciembre de 2026 y actualizada el 30 de diciembre de 2026, con 6.058 descargas y 2 likes en el momento de la redaccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida linear: Kimi Delta Attention (KDA), gated MLA y capas MoE dispersas |
| Parametros totales | 124.414.211.552 (aprox. 124B) |
| Parametros activos | 5,1B por token |
| Longitud de contexto | Hasta 256K tokens en entrenamiento; configuracion de ejemplo con `-c 32768` |
| Tipos de cuantizacion | Q8_0, Q4_K_M, MXFP4_MOE, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XXS, IQ1_M; imatrix; routers y normas en F32; MTP Q8_0 separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp); tambien NVFP4 y MLX en 3, 4, 6 y 8 bits en repositorios separados |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE hibrida lineal que combina Kimi Delta Attention (KDA), gated MLA (Multi-head Latent Attention con compuertas) y capas MoE dispersas. Con 124B parametros totales y solo 5,1B activos por token, el coste de inferencia por token es mucho menor que el de un denso de tamano equivalente, aunque el peso en memoria sigue siendo el de los 124B en el formato elegido. La model card indica que el entrenamiento se extendio hasta 256K tokens de contexto, lo que permite analisis de documentos largos, sintesis de evidencia y flujos de investigacion multi-paso.

La build de Xylolabs es una cuantizacion del checkpoint `f74bd27bd26f` de inclusionAI/Ling-3.0-flash-Sante. Los archivos principales omiten el MTP (Multi-Token Prediction), que se ofrece como archivo independiente `mtp-Ling-3.0-flash-Sante-Q8_0.gguf` de 4,13 GB para decodificacion especulativa. Routers y normas se conservan en F32 y la cuantizacion usa imatrix. El modo de razonamiento (thinking mode, es decir, las etiquetas think) esta activado por defecto y puede desactivarse pasando `--chat-template-kwargs '{"enable_thinking": false}'`. La model card menciona que se soporta tool calling mediante frameworks de servicio compatibles, aunque no detalla si hubo RLHF o DPO en el entrenamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento complejo, con modo de razonamiento activado por defecto (etiquetas think) y opcion de desactivarlo.
- Conocimiento y razonamiento medico especializado, tareas profesionales de salud y evaluacion de seguridad sanitaria.
- Investigacion profunda (deep research), sintesis de evidencia y analisis de documentos largos gracias al contexto de hasta 256K tokens.
- Tool calling y function calling mediante frameworks de servicio compatibles.
- Flujos multi-paso asistidos por herramientas y colaboracion multi-agente segun la model card.
- Capacidades generales heredadas de Ling-3.0-flash.
- No se mencionan capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Busqueda de evidencia clinica sobre corpus largos: el contexto de hasta 256K tokens permite cargar guias o articulos extensos y pedir resumenes con citas, algo util para investigadores que necesitan sintetizar literatura sin dividir el documento en fragmentos.
- Asistente de documentacion medica para profesionales: como modelo especializado en tareas sanitarias, puede responder preguntas de conocimiento medico y redactar borradores de informes que despues revise un facultativo cualificado.
- Pipelines de deep research multi-paso: con tool calling y modo de razonamiento puede planificar consultas, llamar a herramientas externas y consolidar resultados en un informe estructurado.
- Analisis de historiales y expedientes largos (anonimizados): la ventana de 256K tokens permite procesar documentos extensos de una sola pasada para extraer cronologias, diagnosticos y medicaciones, siempre con revision humana.
- Revision de literatura cientifica automatizada: combinado con una base vectorial o herramientas de busqueda, el modelo puede clasificar estudios y generar sintesis preliminares para equipos de investigacion sanitaria.
- Despliegue local en entornos con restricciones de privacidad: la build GGUF se ejecuta con llama.cpp en servidores propios o estaciones de trabajo con 36-192 GB de memoria, evitando enviar datos sanitarios a servicios en la nube.
- Prototipos de agentes especializados en salud: con la cuantizacion IQ2/IQ3 o Q4_K_M se puede desarrollar y probar agentes en GPUs de consumo o de gama profesional antes de escalar a la version sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card publica exclusivamente metricas de fidelidad de la cuantizacion: divergencia KL media respecto al Q8_0 de Xylolabs sobre WikiText-2, chat y texto reservado, evaluadas en una NVIDIA H200 con `-ngl 99`.

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| Xylolabs Q8_0 | 132,36 GB | 0,0000 | 100,00% |
| Xylolabs Q4_K_M | 76,52 GB | 0,0132 | 96,16% |
| Xylolabs MXFP4_MOE | 68,18 GB | 0,0340 | 93,85% |
| Xylolabs IQ4_XS | 67,79 GB | 0,0167 | 95,76% |
| Xylolabs Q3_K_M | 60,80 GB | 0,0329 | 93,66% |
| Xylolabs IQ3_XXS | 51,74 GB | 0,0532 | 91,95% |
| Xylolabs IQ2_M | 45,59 GB | 0,0870 | 89,87% |
| Xylolabs IQ2_S | 42,14 GB | 0,1179 | 87,91% |
| Xylolabs IQ2_XXS | 37,14 GB | 0,1574 | 85,99% |
| Xylolabs IQ1_M | 32,53 GB | 0,2727 | 81,35% |

Las cuantizaciones por debajo de 4,5 bits por peso (marcadas con asterisco en la model card) estan pensadas para entornos con memoria limitada.

## Requisitos de hardware

- VRAM/memoria para inferencia segun el mapeo de la model card: 192 GB para Q8_0; 96-128 GB para Q4_K_M, IQ4_XS o MXFP4_MOE; 64-96 GB para Q3_K_M o IQ3_XXS; 48-64 GB para IQ2_M o IQ2_S; 36-48 GB para IQ2_XXS o IQ1_M.
- La cuantizacion Q4_K_M (76,52 GB) es la opcion equilibrada de calidad y memoria; su calidad es la mas alta por tamano despues de Q8_0, con KL media de 0,0132 y Top-1 del 96,16 %.
- No cabe en una GPU de consumo unica de 24 GB: la version mas ligera (IQ1_M, 32,53 GB) requiere al menos 36 GB de memoria combinada. Si cabe en GPUs profesionales o de datacenter con 48-192 GB (A100 80 GB, H100 80/141 GB, H200, RTX A6000, etc.) o repartiendo pesos entre varias GPU.
- Opciones de despliegue: llama.cpp con `llama-server`, usando `--jinja`, `--reasoning-format deepseek`, `-ngl 99`, `-fa on` y `-c 32768` como en el ejemplo de la model card; tambien existe una version NVFP4 para GPUs que la soporten y variantes MLX para Apple Silicon.
- Decodificacion especulativa: el archivo MTP Q8_0 independiente (4,13 GB) se carga con `-md` junto al modelo principal.
- Latencia y throughput: no disponible en la informacion proporcionada, aparte de la referencia a que las mediciones de fidelidad se hicieron en una H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.0-flash-Sante-GGUF (esta build) | 124B totales / 5,1B activos | hasta 256K | MIT | GGUF en Hugging Face |
| inclusionAI/Ling-3.0-flash-Sante | 124B totales / 5,1B activos | hasta 256K | MIT | Pesos originales en Hugging Face y ModelScope |
| Ling-3.0-flash | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria (otros MoE GGUF de ~100B) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento en tareas para comparar con otros modelos de la misma categoria; la model card solo ofrece fidelidad de cuantizacion. Se indica "no disponible" en lugar de inferir resultados.

## Limitaciones y advertencias

- Modelo de investigacion, no dispositivo medico: la model card advierte explicitamente de que las salidas pueden ser incompletas o incorrectas y no sustituyen el consejo, diagnostico o tratamiento de profesionales sanitarios.
- Cualquier uso de alto riesgo exige revision humana cualificada, verificacion independiente y cumplimiento de la normativa aplicable de privacidad, seguridad y sanidad.
- Riesgo de alucinacion inherente a modelos de lenguaje, especialmente relevante en contexto clinico; no se han publicado tasas de alucinacion.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT segun la model card y el repositorio, pero conviene revisar las notas de pornotitularidad del modelo base (inclusionAI) y el archivo NOTICE antes de uso comercial.
- El tamano del repositorio es de 619,9 GB porque agrupa todas las cuantizaciones; descargar solo los archivos de la variante deseada.
- Las cuantizaciones de 2 bits o menos (IQ2_M, IQ2_S, IQ2_XXS, IQ1_M) degradan notablemente la fidelidad (KL media de 0,087 a 0,273; Top-1 de 89,87 % a 81,35 %) y deben reservarse a entornos con memoria muy limitada.
- El ejemplo de arranque usa `--reasoning-format deepseek`, lo que implica que el formato de razonamiento sigue el estilo de etiquetas think de DeepSeek.
- Los archivos principales no incluyen el MTP: sin cargar el archivo MTP separado no se dispondra de decodificacion especulativa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante
- Checkpoint del modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante/tree/f74bd27bd26ffc71a50dd847805f8f7666ff0b43
- Organizacion inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope del modelo base: https://www.modelscope.cn/models/inclusionAI/Ling-3.0-flash-Sante
- Vercel AI Gateway: https://vercel.com/ai-gateway/models/ling-3.0-flash-sante
- Guia de ejecucion de Xylolabs: https://modelzoo.xylolabs.com/m/ling-3.0-flash-sante-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Variante NVFP4: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-NVFP4
- Variantes MLX: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-3bit , https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-4bit , https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-6bit , https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-8bit
- Ling-3.0-flash: https://huggingface.co/inclusionAI/Ling-3.0-flash
