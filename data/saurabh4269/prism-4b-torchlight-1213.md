# saurabh4269/Prism-4B-Torchlight-1213

## Resumen

Prism-4B-Torchlight-1213 es un ajuste fino (fine-tune) de Qwen3-4B-Instruct-2507 orientado a la extraccion de informacion estructurada en JSON a partir de documentos. Lo desarrolla el usuario saurabh4269 y se distribuye con licencia Apache 2.0. El modelo parte de los pesos de Qwen3-4B-Instruct-2507 (4.022.468.096 parametros segun safetensors) y anade un entrenamiento LoRA con mascara de completado (completion-only) sobre 384 documentos generados de forma programatica con sus correspondientes objetivos JSON calculados, mas una fase SFT sobre 1536 ejemplos o grupos adicionales.

La propuesta de valor es concreta: el usuario envia un documento, una pregunta y un JSON Schema, y el modelo devuelve una extraccion estructurada que respeta ese esquema. Incorpora una plantilla de chat modificada (Jinja) y conserva la ventana de contexto nativa de 262.144 tokens del modelo base, lo que permite procesar documentos largos en una sola pasada. Es relevante para pipelines de extraccion documental donde se necesita salida JSON validable y desplegable en infraestructura modesta, dado su tamano de 4B.

Se trata de un modelo muy reciente y de nicho (0 descargas, 0 likes en el momento de la ficha), con todas las etiquetas de entrenamiento sinteticas. Su utilidad practica depende de validar la calidad de extraccion sobre documentos reales antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-4B-Instruct-2507); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (limite nativo preservado) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.000 millones de parametros. Sobre esos pesos se aplico un LoRA con mascara de completado (solo se calcula la perdida sobre la respuesta, no sobre el prompt), posteriormente fusionado en los pesos finales en BF16. El entrenamiento se realizo en dos fases segun la model card: 384 documentos generados programaticamente con objetivos JSON calculados, y una fase SFT adicional sobre 1536 ejemplos o grupos. Todos los ejemplos y etiquetas de verificacion son sinteticos; no se usaron registros de practicas ni de competiciones.

La innovacion principal no esta en la arquitectura sino en el formato de interaccion: una plantilla de chat Jinja modificada que espera documento, pregunta y JSON Schema, y que ademas ofrece resumenes aritmeticos opcionales de listas de items, tramos de GST (impuesto indio sobre bienes y servicios) y saldos acumulados calculados unicamente a partir del mensaje actual del usuario. El autor recomienda decodificacion greedy y verificacion de las salidas numericas. No se documentan detalles sobre datos de RLHF/DPO ni sobre el volumen total de tokens de entrenamiento.

## Capacidades

- Extraccion de informacion estructurada: genera JSON conforme a un esquema proporcionado por el usuario a partir de un documento de entrada.
- Procesamiento de documentos largos: conserva la ventana de 262.144 tokens del modelo base, apta para contratos, informes o expedientes extensos.
- Resumenes aritmeticos opcionales: agregados de listas de items, calculo de tramos de GST y saldos acumulados sobre el mensaje actual.
- Generacion de texto conversacional heredada del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling y function calling: no documentado explicitamente para este fine-tune; disponible en el modelo base segun su model card, pero no verificado en esta variante.
- Capacidades de agente y razonamiento multi-paso: no documentadas para esta variante.
- Capacidades multilingues: no documentadas; los idiomas soportados figuran como no disponibles.
- Modo thinking: no documentado en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de facturas: enviar el PDF convertido a texto junto con un JSON Schema de campos (emisor, CIF, base imponible, IVA, total) y obtener una estructura validable; el modelo esta entrenado especificamente para esta tarea y el resumen aritmetico de tramos de impuestos encaja con el dominio fiscal indio documentado.
- Procesamiento de contratos largos: gracias a los 262.144 tokens de contexto, se puede pasar un contrato completo en una sola llamada y solicitar la extraccion de clausulas, partes y fechas segun un esquema predefinido.
- Digitalizacion de formularios y expedientes: convertir documentos administrativos heterogeneos en registros JSON normalizados para su carga en bases de datos o ERP, usando decodificacion greedy para maximizar la consistencia.
- Enriquecimiento de pipelines ETL: integrar el modelo como paso de extraccion estructurada en un flujo de datos, con validacion posterior del JSON contra el esquema y verificacion de los campos numericos.
- Conciliacion de extractos y saldos: emplear los resumenes aritmeticos de saldos acumulados para precalcular totales de listas de movimientos, revisando despues manualmente los importes criticos.
- Clasificacion y etiquetado documental a escala: desplegado con vLLM (etiqueta presente en el modelo) para procesar lotes de documentos con salida JSON, aprovechando el tamano de 4B para mantener costes de inferencia bajos.
- Prototipado rapido de asistentes de consulta documental: combinar la extraccion JSON con la capacidad conversacional heredada de Qwen3 para responder preguntas sobre un documento concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB solo para pesos, mas memoria para KV cache; con contexto largo la demanda crece de forma significativa.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4-5 GB de pesos; en 4 bits, unos 2,5-3 GB (estimaciones teoricas, no verificadas con este modelo).
- GPU recomendadas: A100 o H100 para contextos muy largos y despliegue por lotes; RTX 4090 (24 GB) o RTX 3090 para BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 12-24 GB en BF16 con contexto contenido, o en 8-16 GB con cuantizacion (no se publican pesos cuantizados, habria que generarlos).
- Opciones de despliegue: transformers, vLLM (etiqueta declarada por el autor), text-generation-inference (etiqueta declarada); llama.cpp u Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles. El autor advierte que los contextos largos pueden superar los objetivos de latencia interactiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism-4B-Torchlight-1213 | 4,02B | 262.144 | Extraccion JSON con esquema | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | 262.144 | Instruccion general | Apache 2.0 | Hugging Face, ampliamente usado |
| Otros fine-tunes de extraccion sobre Qwen3-4B | ~4B | variable | Extraccion estructurada | variable | no disponible (no identificados) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este fine-tune frente a alternativas; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintetico: los 384 documentos iniciales y los 1536 ejemplos SFT son generados programaticamente, por lo que el modelo puede no generalizar a la variabilidad de documentos reales (formatos, ruido OCR, idiomas distintos del ingles).
- Riesgo de alucinacion en campos numericos: el autor recomienda explicitamente verificar las salidas numericas y revisar el OCR y las correcciones finales.
- Decodificacion greedy recomendada: el uso de sampling puede degradar la validez del JSON frente al esquema.
- Idiomas soportados no documentados: no hay garantia de comportamiento correcto fuera del ingles.
- Sesgos conocidos: no documentados; al heredar el modelo base, puede arrastrar los sesgos de Qwen3-4B-Instruct-2507.
- Dominio fiscal especifico: los resumenes aritmeticos de GST estan orientados al regimen fiscal indio y pueden no ser utiles en otros contextos.
- Latencia en contextos largos: el propio autor advierte que contextos proximos al limite de 262.144 tokens pueden exceder objetivos interactivos.
- Madurez: modelo con 0 descargas y 0 likes, sin validacion externa conocida; no apto para produccion sin evaluacion propia.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribucion y revisar las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saurabh4269/Prism-4B-Torchlight-1213
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
