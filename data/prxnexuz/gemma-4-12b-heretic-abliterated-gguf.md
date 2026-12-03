# pRxNeXuz/gemma-4-12b-heretic-abliterated-GGUF

## Resumen

Gemma-4-12B-Heretic-Abliterated-GGUF es una suite de cuantizaciones GGUF del modelo `culturerevolt/gemma-4-12b-heretic-abliterated`, publicada por el usuario pRxNeXuz. El modelo base es una variante "abliterated" (decensurada) de la arquitectura `gemma-4-12b-it` de Google DeepMind, a la que se han eliminado las cadenas de rechazo categórico mediante una técnica de ablación direccional que preserva la norma de los pesos. El resultado es un modelo de 11.907.350.576 parámetros (aproximadamente 12B) orientado a generación de texto sin restricciones de contenido.

Esta publicacion no entrena un modelo nuevo, sino que distribuye seis cuantizaciones GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS e IQ3_XS) generadas con una matriz de importancia (iMatrix) personalizada. La matriz se calibro sobre unos 200 fragmentos de alta entropia (aproximadamente 100.000 tokens) combinando corpus linguisticos en ingles, cadenas estructuradas de tool calling y prosa creativa, con el objetivo de preservar el razonamiento, el formato JSON y la coherencia narrativa en niveles de compresion bajos.

El interes practico de la publicacion reside en su orientacion al despliegue local: ofrece perfiles de cuantizacion mapeados a footprints de VRAM concretos (desde 8 GB hasta 24 GB), incluye el proyector multimodal `gemma-4-12b-it-mmproj-f16.gguf` para tareas de vision en `llama.cpp` y declara compatibilidad con endpoints. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma-4, arquitectura unificada sin encoder para vision) |
| Parametros totales | 11.907.350.576 (aproximadamente 12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 131k+ tokens segun la model card (referido al perfil IQ4_XS) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_XS (iMatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mas proyector multimodal `gemma-4-12b-it-mmproj-f16.gguf` en F16) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma-4 de Google DeepMind, descrita en la model card como una arquitectura unificada y sin encoder, que proyecta parches de imagen directamente en las capas de embedding. Sobre esa base, el autor de `culturerevolt/gemma-4-12b-heretic-abliterated` aplico un proceso de abliteracion mediante ablacion direccional que preserva la norma, apoyado en el framework Heretic de Philipp Emanuel Weidmann, para eliminar las cadenas de rechazo categórico. No se dispone de informacion sobre el volumen de tokens de entrenamiento original, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta publicacion concreta es la generacion de cuantizaciones GGUF con una matriz de importancia hibrida. La calibracion combino el corpus `text_en_large` (logica y razonamiento), cadenas de `tools_large` (estructuras JSON y tool calling) y muestras de prosa creativa, ejecutada sobre 200 fragmentos de 512 tokens con sincronizacion `-b 512 -ub 512`. Esta matriz guia a `llama-quantize` para proteger los pesos sensibles al razonamiento y comprimir con mayor agresividad los pesos de lenguaje de fondo, mitigando la degradacion tipica de las cuantizaciones estaticas en 3 y 4 bits.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles (idiomas adicionales no confirmados).
- Razonamiento general y coherencia deductiva, reforzados en la calibracion iMatrix.
- Tool calling y function calling: la matriz de calibracion incluye cadenas estructuradas para preservar JSON, corchetes y variables anidadas.
- Soporte de pipelines agénticos y razonamiento multi-paso (mencion explicita a pipelines tipo MCP y VaultForge).
- Vision multimodal: requiere cargar el proyector `gemma-4-12b-it-mmproj-f16.gguf` junto al quant de texto.
- Generacion creativa y narrativa: prosa de ficcion, interioridad de personajes y world-building.
- Ausencia de rechazos categóricos (modelo abliterated/decensurado).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Ficcion y narrativa asistida: el calibrado iMatrix prioriza la coherencia en prosa creativa, por lo que el modelo es adecuado para generacion de relatos largos, dialogos y world-building con contexto extenso (hasta 131k+ tokens en IQ4_XS).
- Pipelines agénticos con tool calling: la inclusion de `tools_large` en la matriz de calibracion protege la sintaxis JSON, lo que permite integrar el modelo en flujos de parseo de archivos y automatizacion (por ejemplo, VaultForge o cadenas MCP).
- Asistente local en estacion de trabajo: el quant Q4_K_M cabe en 16 GB de VRAM (RTX 4080, 4070 Ti Super), lo que permite desplegar un asistente conversacional privado sin dependencia de la nube.
- Despliegue en portatiles y hardware de gama media: IQ3_XS reduce el footprint a 8-12 GB, habilitando inferencia en GPUs integradas o moviles con coherencia aceptable gracias a la matriz de importancia.
- Procesamiento de imagenes en local: cargando el proyector mmproj en `llama.cpp` o frontends compatibles (LM Studio, AnythingLLM), el modelo puede realizar tareas de descripcion o analisis de imagenes junto con texto.
- Generacion de contenido sin filtros editoriales: util para investigacion sobre sesgos, red teaming y evaluacion de mecanismos de rechazo en modelos alineados.
- Prototipado de agentes de automatizacion: el soporte de tool calling y la ventana de contexto larga permiten construir agentes que mantienen estado y ejecutan acciones estructuradas en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada por cuantizacion (segun la model card):
  - Q8_0: 24 GB (RTX 3090, RTX 4090, Mac Studio).
  - Q6_K: 20-24 GB (RTX 3090 o configuracion de doble GPU).
  - Q5_K_M: 16 GB o mas (RTX 4080, 3090, 4090).
  - Q4_K_M: 16 GB (RTX 4080, 4070 Ti Super).
  - IQ4_XS: 12-16 GB (RTX 4070, 4080), con margen para contextos de hasta 131k+ y pipelines MCP.
  - IQ3_XS: 8-12 GB, GPUs integradas, portatiles y backends moviles.
- GPU recomendadas: RTX 4090 y RTX 3090 para Q8_0 y Q6_K; RTX 4080 y 4070 Ti Super para Q5_K_M y Q4_K_M; RTX 4070 y 4080 para IQ4_XS; GPUs integradas para IQ3_XS.
- Cabe en GPU de consumo: si, desde IQ3_XS (8-12 GB) hasta Q8_0 (24 GB).
- Opciones de despliegue: `llama.cpp`, `llama-server`, LM Studio, AnythingLLM y backends compatibles con GGUF. Para vision es necesario cargar el proyector `gemma-4-12b-it-mmproj-f16.gguf`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-12B-Heretic-Abliterated (esta publicacion) | aproximadamente 12B | hasta 131k+ (IQ4_XS) | Apache 2.0 | GGUF (6 quants) | Abliterated, iMatrix, vision con mmproj |
| culturerevolt/gemma-4-12b-heretic-abliterated | aproximadamente 12B | no disponible | no disponible | safetensors (modelo base) | Version sin cuantizar; mismo comportamiento decensurado |
| gemma-4-12b-it (Google DeepMind) | aproximadamente 12B | no disponible | no disponible | no disponible | Modelo original alineado con rechazos; referencia de calidad |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo decensurado: la abliteracion elimina los rechazos categóricos, por lo que puede generar contenido ofensivo, ilegal o peligroso. No es adecuado para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion: como todo LLM, puede inventar hechos; la cuantizacion en 3 bits (IQ3_XS) incrementa este riesgo pese a la matriz de importancia.
- Idiomas: la model card no declara idiomas soportados; la calibracion iMatrix se realizo sobre corpus en ingles, lo que sugiere un rendimiento inferior en castellano u otros idiomas.
- Contexto: la cifra de 131k+ tokens se menciona para el perfil IQ4_XS; no se confirma el contexto nativo del modelo base ni su comportamiento en cuantizaciones mas agresivas.
- Vision: requiere el proyector multimodal separado y un frontend que soporte el slot de Vision Adapter; sin el, el modelo solo procesa texto.
- Licencia: Apache 2.0 declarada, pero el modelo base deriva de Gemma-4 de Google, cuyos terminos de uso originales pueden imponer restricciones adicionales que conviene verificar antes de un uso comercial.
- Procedencia: el autor de la cuantizacion es un usuario individual (pRxNeXuz) sin reputacion verificable en la informacion disponible; no hay garantias de reproducibilidad del proceso iMatrix.
- Sin benchmarks: no hay evidencia cuantitativa publicada del impacto de la abliteracion ni de la cuantizacion sobre el rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pRxNeXuz/gemma-4-12b-heretic-abliterated-GGUF
- Modelo base: https://huggingface.co/culturerevolt/gemma-4-12b-heretic-abliterated
- Framework Heretic (Philipp Emanuel Weidmann): no disponible en la informacion proporcionada
- Google DeepMind Gemma: no disponible en la informacion proporcionada
- Paper de Gemma-4: no disponible en la informacion proporcionada
