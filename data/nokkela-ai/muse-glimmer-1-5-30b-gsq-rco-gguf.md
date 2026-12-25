# nokkela-ai/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF es un conjunto de cuantizaciones GGUF no uniformes del modelo multimodal denso Muse-Glimmer-1.5-30B, publicadas por nokkela-ai como copia independiente (fork) del repositorio original de ISTA-DASLab (Institute of Science and Technology Austria). El modelo base es un transformer causal denso de unos 29,6B de parametros con un codificador de percepcion de aproximadamente 1,8B de parametros para entrada de imagen y video, con una ventana de contexto que supera el millon de tokens.

La particularidad de esta publicacion es que no aplica una cuantizacion uniforme a todos los tensores, sino que asigna un tipo de cuantizacion distinto a cada una de las 313 matrices de proyeccion del modelo de lenguaje, repartiendo la precision segun la sensibilidad por tensor bajo una restriccion de tamano total. El resultado son cuatro builds estandar GGUF (IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S) que ocupan entre 10,99 GB y 13,44 GB en disco, lo que permite ejecutar un modelo de 30B con capacidades visuales en GPU de consumo.

Es relevante ahora porque demuestra que la cuantizacion escalar por debajo de 3 bits por peso puede acercarse a la cuantizacion vectorial manteniendo compatibilidad con el ecosistema GGUF y llama.cpp, y porque incluye artefactos adicionales (proyector de vision y borrador de decodificacion especulativa) necesarios para un despliegue multimodal completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con atencion alternada (3 capas de ventana deslizante de 2048 con RoPE + 1 capa de atencion global sin codificacion posicional), atencion con compuertas (gated attention), SwiGLU, mas codificador de percepcion para imagen y video |
| Parametros totales | 27.854.794.240 (metadatos del Hub); 29,6B descritos en la model card (26,51B en pesos del LM segun el calculo de bpw); ~1,8B en el codificador de percepcion |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Mas de 1M tokens |
| Tipos de cuantizacion | GGUF no uniforme mixta por tensor: IQ2_XS (2,50 bpw), IQ2_S (2,75 bpw), IQ3_XXS (3,00 bpw), IQ3_S (3,24 bpw); embedding de tokens en BF16; proyector de vision en BF16 o Q8_0; borrador DFlash-2 en Q4_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivos separados mmproj y dflash |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 52 capas que repite un patron de tres capas de atencion de ventana deslizante (ventana de 2048, RoPE) seguidas de una capa de atencion global sin codificacion posicional. Cada capa emplea atencion con compuertas con 32 cabezas de consulta y 2 cabezas de clave-valor, y una red feed-forward SwiGLU de anchura 19.968. El codificador de percepcion, de unos 1,8B de parametros, procesa imagen y video. La ventana de contexto supera 1M de tokens. No se proporcionan en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

Sobre esa base, esta publicacion aplica dos metodos desarrollados en DASLab (ISTA): GSQ (Gumbel-Softmax Quantization), una cuantizacion escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion de Gumbel-Softmax; y RCO (Riemannian Constrained Optimization), que asigna uno de K tipos de cuantizacion a cada uno de N tensores bajo un presupuesto de tamano total, reformulando la restriccion como una variedad riemanniana suave en el espacio de logits para optimizar directamente sobre la perdida de la tarea sin ajuste de hiperparametros especificos de la restriccion. La busqueda asigna un tipo a cada una de las 313 matrices de proyeccion del LM (query, gate y output de atencion; las tres proyecciones del feed-forward por capa; y la cabeza de salida). El embedding de tokens se mantiene en BF16 y, en llama.cpp, reside en memoria del sistema, por lo que no consume VRAM. Se incluye un borrador DFlash-2 para decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno con etiquetas think, segun los tags `conversational` y `endpoints_compatible`.
- Comprension de imagen y video (pipeline `image-text-to-text`) mediante el codificador de percepcion de ~1,8B de parametros y los proyectores `mmproj`.
- Razonamiento matemático y de sentido comun evaluado en los graficos de la model card (grafico comparativo base frente a cuantizados GSQ-RCO sobre AIME25, GPQA-Diamond y LiveCodeBench v6); los valores numericos no estan disponibles en el texto proporcionado.
- Programacion competitiva y generacion de codigo (referencia a LiveCodeBench v6 en la model card).
- Contexto extenso superior a 1M de tokens, util para documentos y conversaciones largas.
- Decodificacion especulativa mediante el borrador DFlash-2 para acelerar la inferencia.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en un unico prompt: con mas de 1M de tokens de contexto se pueden introducir manuales, expedientes o bases de codigo completas sin recuperacion por fragmentos, usando la build IQ3_S (13,4 GB en disco) para preservar mayor precision.
- Inspeccion visual de documentos en produccion: el pipeline `image-text-to-text` permite extraer datos de facturas, formularios escaneados o capturas de pantalla; el proyector `Q8_0` (2,06 GB) reduce el consumo frente al BF16 (3,85 GB) con un coste de precision menor.
- Extraccion de informacion de video: el codificador de percepcion acepta video, adecuado para resenar clips, generar transcripciones estructuradas o etiquetar contenido en lotes.
- Asistente de codigo y resolucion de problemas tecnicos: la evaluacion sobre LiveCodeBench v6 indica soporte para generacion de codigo y razonamiento sobre problemas competitivos; el modelo puede integrarse en un editor local o en un pipeline de CI/CD con llama.cpp.
- Despliegue en estacion de trabajo con una sola GPU consumer: las builds de 2,50 a 3,00 bits (8,30-9,94 GB en GPU segun la tabla del autor) caben en tarjetas de 12 GB o 16 GB junto con el proyector de vision y el borrador especulativo.
- Inferencia local con privacidad de datos: al ejecutarse completamente en local con llama.cpp, es apto para entornos donde el contenido no puede salir a APIs externas, como datos medicos o legales internos.
- Evaluacion comparativa de metodos de cuantizacion: util para investigadores que quieran reproducir GSQ y RCO frente a cuantizaciones uniformes y analizar el impacto en AIME25, GPQA-Diamond y LiveCodeBench v6 en la misma familia de modelos.
- Aceleracion con decodificacion especulativa: combinando el modelo principal con `dflash-Muse-Glimmer-1.5-30B-Q4_K.gguf` (1,88 GB) se reduce la latencia en generaciones largas dentro de llama.cpp.

## Benchmarks y rendimiento

La model card incluye un grafico comparativo (`assets/plots/Muse-Glimmer-1.5-30B-benchmarks_bars.png`) entre el modelo base y las cuantizaciones GSQ-RCO sobre AIME25, GPQA-Diamond y LiveCodeBench v6, pero los valores numericos concretos no estan disponibles en el texto proporcionado.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos del LM segun la tabla del autor con `-ngl 99`: 8,30 GB (IQ2_XS), 9,12 GB (IQ2_S), 9,94 GB (IQ3_XXS) y 10,75 GB (IQ3_S).
- El embedding de tokens (2,69 GB) se mantiene en BF16 en memoria del sistema en llama.cpp y no consume VRAM.
- Proyector de vision adicional: 2,06 GB en Q8_0 o 3,85 GB en BF16.
- Borrador de decodificacion especulativa adicional: 1,88 GB (DFlash-2, Q4_K).
- Conjunto total en GPU con vision en Q8_0 y borrador: aproximadamente 12,2-14,7 GB segun la build, mas el espacio de caché KV para el contexto elegido.
- Cabe en GPU consumer con 16 GB (por ejemplo RTX 4080/4090 o Radeon de gamma equivalente) usando las builds pequeñas y el proyector Q8_0; las builds IQ3_XXS e IQ3_S quedan justas con vision y borrador en 12 GB.
- En tarjetas de 24 GB (RTX 3090, RTX 4090) queda margen para contexto largo, proyector BF16 y borrador, o para descargar capas parcialmente en CPU con `-ngl`.
- GPU de datacenter (A100, H100): sobradas para estas cuantizaciones; su interes principal es ejecutar un modelo de 30B con cuantizacion de 2-3 bits, no por requisitos de VRAM.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y LM Studio (compatibles con GGUF), y servidores compatibles con la API de OpenAI segun el tag `endpoints_compatible`. vLLM y TGI no figuran como soportados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF (esta ficha) | ~27,9B en metadatos Hub (LM de 26,51B en el calculo de bpw) + ~1,8B de percepcion | >1M tokens | GGUF mixta por tensor, 2,50-3,24 bpw | Apache 2.0 | Hugging Face (fork de nokkela-ai y original de ISTA-DASLab) |
| Muse-Glimmer-1.5-30B (base, meta-models) | 29,6B segun la model card | >1M tokens | Pesos de precision completa (no detallada) | no disponible en la informacion | Hugging Face |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF (original) | Igual cifra | >1M tokens | Las mismas cuatro builds | Apache 2.0 | Hugging Face |
| Otros modelos de 30B cuantizados en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de modelos comparables de otros desarrolladores para esta comparativa.

## Limitaciones y advertencias

- Las cuantizaciones de 2,50 a 3,24 bits por peso introducen perdida de precision frente al modelo base; incluso con GSQ-RCO, el comportamiento en tareas de razonamiento y codigo puede degradarse mas aun con prompts largos o ejecuciones autonomas de varios pasos.
- El contexto declarado supera 1M de tokens, pero la quality efectiva con ventanas tan grandes no esta documentada en la informacion disponible; en cuantizaciones de bajo bit las capas de atencion global (una de cada cuatro) concentran la mayor sensibilidad y pueden verse afectadas.
- El tamaño de la caché KV para contextos de cientos de miles de tokens puede superar la VRAM disponible en GPU consumer aunque los pesos quepan; habra que recurrir a offload a RAM del sistema o a contextos reducidos.
- No se especifican los idiomas soportados en la informacion disponible; probablemente el rendimiento sea inferior en lenguas distintas del ingles.
- Riesgo de alucinacion en tareas factuales y de lectura de documentos visuales: los proyectores cuantizados (`Q8_0`) pueden perder calidad en OCR o en detalles pequenos de imagen.
- La etiqueta de modelo base apunta a `meta-models/Muse-Glimmer-1.5-30B` como origen y a `ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF` como repositorio del que se copia; esta publicacion es un fork independiente de nokkela-ai, no el repositorio de referencia de DASLab, por lo que conviene verificar los hashes frente al original.
- La licencia Apache 2.0 permite uso comercial, pero la licencia del modelo base no se detalla en la informacion proporcionada; comprobar la condicion del modelo original antes de distribuirlo en produccion.
- Los pesos completos (58,3 GB de tamano del repositorio) incluyen varias builds y artefactos auxiliares; descargar unicamente el archivo necesario.
- El reprodimiento con metodos GSQ y RCO depende de versiones recientes de llama.cpp que soporten las builds IQ2/IQ3 referenciadas y decodificacion especulativa con borradores DFlash-2.

## Enlaces

- https://huggingface.co/nokkela-ai/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF (esta publicacion)
- https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF (repositorio original)
- https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (modelo base)
- https://arxiv.org/abs/2604.18556 (articulo de GSQ)
- https://arxiv.org/abs/2605.00649 (articulo de RCO)
- https://github.com/IST-DASLab (organizacion DASLab)
- https://github.com/IST-DASLab/GSQ (codigo de GSQ)
- https://github.com/IST-DASLab/RCO (codigo de RCO)
