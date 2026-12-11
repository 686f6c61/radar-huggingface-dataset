# ProprietaryLegal/Volta-sPLIt-DeepSeek-V4.1-Flash-1017-8xV100-GGUF

## Resumen

Volta-sPLIt-DeepSeek-V4.1-Flash-1017-8xV100-GGUF es un repositorio de servicio (serving kit), no un modelo de pesos. Lo publica PLI Labs, el brazo de investigación abierta de Proprietary Legal Intelligence, y su función es documentar y empaquetar un perfil de despliegue optimizado del modelo DeepSeek-V4.1-Flash-1017 sobre ocho GPU NVIDIA V100-SXM2 de 2018 (arquitectura Volta, sm70). El repositorio no contiene pesos: el modelo servido es byte-idéntico a ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF, con configuración, tokenizador y drafter DSpark de deepseek-ai/DeepSeek-V4.1-Flash-1017.

El interés técnico reside en que demuestra que un modelo MoE de gran tamaño puede servirse a velocidades útiles en hardware Volta antiguo, sin necesidad de A100/H100. El despliegue usa paralelismo de pipeline 2 por tensor 4 (PP2 x TP4), cuantización GGUF mixta (expertos en IQ2_XXS, Engram en IQ4_NL) y decodificación especulativa con el drafter DSpark. Las cifras medidas son de 215 tok/s en código, 203 tok/s en JSON estructurado, 118 tok/s en texto legal y 85-110 tok/s en prosa y chat, con lectura de prompt de hasta 2.200 tok/s a 128K de contexto.

La relevancia actual es doble: por un lado, ofrece una vía económica para servir modelos de razonamiento y generación de código de gran contexto en infraestructura V100 ya amortizada; por otro, publica un kit reproducible (parches de motor, perfil de servicio, conjunto de switches de producción y arnés A/B) que cualquier equipo puede auditar y replicar. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (DeepSeek-V4.1-Flash-1017), con drafter especulativo DSpark |
| Parametros totales | no disponible (el nombre indica 1017; no se detalla en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 524K por petición (según badge de la model card); mediciones hasta 256K |
| Tipos de cuantizacion | GGUF mixta: expertos IQ2_XXS, Engram IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (los pesos viven en el repo base ISTA-DASLab, no en este) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de la familia DeepSeek-V4.1-Flash, identificado como 1017. El repositorio Volta-sPLIt no entrena ni afina el modelo: toma el checkpoint GGUF cuantizado de ISTA-DASLab y lo sirve con un perfil de motor parcheado. La cuantización es mixta: los expertos MoE usan IQ2_XXS (2 bits con escalado por bloques) y el módulo Engram usa IQ4_NL (4 bits no lineal), una combinación que reduce el peso en memoria lo suficiente para repartirlo en ocho V100 de 32 GB.

La innovación técnica destacable es el uso de decodificación especulativa con el drafter DSpark de DeepSeek, que acelera la generación al proponer tokens que el modelo grande verifica en paralelo. El despliegue combina PP2 (dos etapas de pipeline) con TP4 (cuatro vías de tensor), repartiendo el modelo por las ocho GPU. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en prosa, chat multi-turno y redacción de documentos legales.
- Generación de código de alta velocidad (hasta 215 tok/s en las mediciones).
- Generación de salida estructurada JSON (hasta 207 tok/s), adecuada para pipelines de extracción y validación.
- Modo de razonamiento (thinking) activable, con esfuerzo de razonamiento configurable (medido a esfuerzo 50).
- Contexto largo de hasta 524K tokens por petición, con lectura de prompt de hasta 2.200 tok/s a 128K.
- Decodificación especulativa integrada mediante el drafter DSpark.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en producción: con 215 tok/s en código y soporte de contexto de hasta 524K, el modelo puede autocompletar funciones, generar tests y refactorizar módulos dentro de un IDE o un pipeline de CI/CD, leyendo repositorios completos en una sola petición.
- Extracción y validación de datos estructurados: la velocidad de 203 tok/s en JSON permite procesar lotes de documentos y emitir registros validables contra un esquema, útil en ingestión de contratos, facturas o expedientes.
- Análisis de contratos y due diligence legal: con 118 tok/s en texto legal y contexto de cientos de miles de tokens, se pueden cargar contratos completos y corpus normativos para resumir cláusulas, detectar riesgos y comparar versiones.
- Asistentes de chat para atención al cliente: la ventana de contexto larga permite mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta, a 80-110 tok/s.
- Procesamiento de corpus largos en lote: la lectura de prompt de 2.200 tok/s a 128K hace viable clasificar, resumir o etiquetar documentos de gran tamaño en modo batch, aunque el primer token tarde unos 59 s.
- Razonamiento multi-paso con modo thinking: para tareas que requieren planificación (análisis de casos, generación de código complejo), el modo thinking a esfuerzo 50 mantiene velocidades de 125-180 tok/s en código y JSON.
- Reutilización de infraestructura V100 existente: equipos con clústeres Volta amortizados pueden desplegar un modelo de gran contexto sin migrar a A100/H100, usando el kit de servicio publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los datos publicados son mediciones de throughput y latencia del despliegue, reproducidas a continuación.

| Prompt | Primer token | Lectura de prompt | Código | JSON | Legal | Prosa | Chat |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1K | 1,22 s | 820-948 tok/s | 215,0 | 202,5 | 117,6 | 89,2 | 95,1 |
| 8K | 6,94 s | 1.178-1.188 tok/s | 207,9 | 209,0 | 109,1 | 92,2 | 108,2 |
| 32K | 17,2 s | 1.894-1.913 tok/s | 200,5 | 206,6 | 116,5 | 90,1 | 106,9 |
| 128K | 59,2 s | 2.198-2.220 tok/s | 182,8 | 196,5 | 110,9 | 91,1 | 95,8 |
| 256K | 118,7 s | 2.197-2.222 tok/s | 160,0 | 179,7 | 103,1 | 84,1 | 80,5 |

Con thinking activado (esfuerzo 50), la decodificación baja a 106-178 tok/s en código y JSON y se mantiene en rangos similares en el resto de categorías. Las mediciones se hicieron con decodificación greedy, 1.024 tokens de salida y una media de dos ejecuciones por celda; la diferencia máxima entre ejecuciones fue de 2,7 tok/s.

## Requisitos de hardware

- GPU: 8x NVIDIA V100-SXM2 de 32 GB (arquitectura Volta, sm70), repartidas con PP2 x TP4.
- VRAM total: 256 GB agregados en las ocho V100; la cuantización mixta IQ2_XXS/IQ4_NL es lo que permite encajar el modelo en ese presupuesto.
- No cabe en GPU de consumo: un modelo de esta escala con 524K de contexto no se puede ejecutar en RTX 4090 (24 GB) ni en configuraciones de una sola GPU de consumo.
- Opciones de despliegue: motor vLLM parcheado (el repositorio incluye parches de motor, perfil de servicio y switches de producción); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia: primer token de 1,2 s a 1K y 59 s a 128K; 119 s a 256K. Lectura de prompt de hasta 2.200 tok/s.
- Throughput: 215 tok/s en código, 203 en JSON, 118 en legal, 85-110 en prosa y chat, con una petición a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Volta-sPLIt DeepSeek-V4.1-Flash-1017 (este kit) | no disponible (MoE) | 524K | 215 tok/s código, 203 JSON | Apache 2.0 | Pesos en ISTA-DASLab; kit en este repo |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | mismos pesos | mismo | no disponible | Apache 2.0 | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (original) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a identidad de pesos, licencia y disponibilidad. La diferencia real de este repositorio es el perfil de servicio sobre V100, no el modelo en sí.

## Limitaciones y advertencias

- El repositorio no contiene pesos: hay que descargar el checkpoint de ISTA-DASLab y el tokenizador/configuración de deepseek-ai por separado; sin esos artefactos el kit no sirve.
- Las mediciones son de una sola petición concurrente; no se publican cifras de throughput agregado con batching, por lo que el rendimiento en producción multi-usuario es incierto.
- El primer token a 128K tarda 59 s y a 256K, 119 s: inadecuado para interacción en tiempo real con prompts muy largos.
- La cuantización IQ2_XXS en expertos puede degradar la calidad frente al modelo en precisión completa; no se publican evaluaciones de calidad que cuantifiquen esa pérdida.
- No se detallan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas en la información disponible.
- El hardware objetivo es Volta (sm70), arquitectura de 2018; los parches de motor son específicos de esa plataforma y pueden no trasladarse a otras generaciones.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del checkpoint base y del drafter DSpark antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ProprietaryLegal/Volta-sPLIt-DeepSeek-V4.1-Flash-1017-8xV100-GGUF
- GitHub del proyecto: https://github.com/ProprietaryLegal/Volta-sPLIt-DeepSeek-V4.1-Flash-1017-8xV100-SXM2-PP2xTP4
- Pesos base (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo original (deepseek-ai): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
