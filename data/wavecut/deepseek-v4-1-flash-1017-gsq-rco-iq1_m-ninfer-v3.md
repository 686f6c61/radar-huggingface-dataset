# WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3 es un artefacto de inferencia publicado por WaveCut (usuario independiente de Hugging Face) para NInfer-all, un fork del motor NInfer. No es un modelo entrenado por el autor: es una conversión de cuantización mixta extrema del GGUF IQ1_M de ISTA-DASLab, que a su vez deriva de DeepSeek-V4.1-Flash-1017, un modelo de mezcla de expertos de 763 mil millones de parámetros desarrollado por DeepSeek.

El interés del artefacto radica en que comprime el esqueleto de modelo de 551,9 mil millones de parámetros a una media de 1,75 bits por peso (IQ1_S, IQ1_M, IQ2_XXS e IQ2_S en los expertos enrutados), lo que permite ejecutar un modelo de escala fronteriza en una única GPU de 24 GB manteniendo los expertos en memoria de host fijada o en streaming desde disco. Incluye soporte de visión, decodificación especulativa DSpark y hasta 64 peticiones concurrentes, con un tamaño de repositorio de 125,8 GB.

Es relevante porque demuestra que la cuantización agresiva combinada con offloading heterogéneo y borradores especulativos puede hacer viable la inferencia de un MoE de 763 B en tarjetas de consumo (RTX 3090, RTX 4090, RTX 5090), aunque a costa de depender de un motor de inferencia muy concreto y no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con atención latente, hyper-connections de cuatro flujos, dos bloques Engram y torre de visión |
| Parametros totales | 763 B (esqueleto: 551,9 B; tabla Engram: 196,6 B) |
| Parametros activos | 6 expertos enrutados por token sobre 384 por bloque, más un experto compartido (no se indica el total exacto en la informacion disponible) |
| Longitud de contexto | Ventana latente de 128 posiciones más latentes comprimidas seleccionadas por indexador; longitud efectiva máxima no disponible |
| Tipos de cuantizacion | IQ1_S (55 de 80 bancos), IQ1_M (12), IQ2_XXS (11), IQ2_S (2); expertos compartidos en Q5_K; tabla Engram en IQ4_NL; borrador DSpark en STQ. Media de 1,75 bit por peso sobre el esqueleto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (NInfer v3, sin reempaquetado: los bloques ggml se conservan byte a byte) |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de 763 B parámetros organizado en 40 bloques de 384 expertos enrutados, de los que se activan 6 por token junto a un experto compartido. Usa hyper-connections de cuatro flujos y una atención latente que combina una ventana local de 128 posiciones con latentes comprimidos seleccionados por un indexador. Además incorpora dos bloques Engram que añaden filas de una tabla de n-gramas de 196,6 B parámetros, y una torre de visión que convierte cada imagen en un tramo de posiciones del prompt.

No se dispone de información sobre el corpus de entrenamiento, el número de tokens vistos, la composición del dataset ni sobre si se aplicó RLHF, DPO u otro ajuste por preferencias. Los detalles de entrenamiento del modelo original no aparecen en la información proporcionada.

La innovación del artefacto es la cuantización mixta GSQ-RCO: cada tensor conserva su tipo de cuantización ggml y el motor multiplica los bloques in situ. El archivo incluye el borrador especulativo DSpark en STQ y soporta drafting por consulta de contexto. El peso de la tabla Engram se lee desde disco (no ocupa VRAM) y se descarga por separado, verificada por digest.

## Capacidades

- Generación de texto y razonamiento en modo reasoning.
- Procesamiento de imágenes: pipeline image-text-to-text, con activación mediante el flag `--vision`.
- Llamadas a herramientas: las llamadas DSML se devuelven como tool calls en formato OpenAI.
- Salida estructurada (structured output).
- Decodificación especulativa: borradores DSpark (`--spec dspark`) y contexto-lookup drafting.
- Servicio concurrente: hasta 64 peticiones simultáneas con reutilización de prefijos de prompt.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución con expertos en memoria de host fijada o en streaming, repartiendo el cálculo entre CPU y GPU.

## Casos de uso

- Asistente conversacional multimodal en estación de trabajo: con una RTX 4090 de 24 GB y los expertos en memoria de host, el modelo atiende hasta 64 conversaciones concurrentes con reutilización de prefijo, lo que reduce la latencia del prefill en sesiones repetidas.
- Análisis de documentos con imágenes: la torre de visión convierte cada imagen en posiciones del prompt, permitiendo preguntas sobre capturas, diagramas o páginas escaneadas dentro de una misma conversación.
- Agentes con tool calling: las llamadas DSML se traducen a tool calls de OpenAI, de modo que un orquestador existente puede conectar el modelo a APIs externas sin adaptadores propios.
- Extracción de datos estructurados: la salida estructurada permite generar JSON validado para pipelines de ingestión, con el modelo actuando como extractor sobre texto e imágenes.
- Prototipado de razonamiento de largo alcance en investigación: el modo reasoning y la decodificación especulativa con DSpark hacen viable la exploración de cadenas de razonamiento largas en hardware de consumo.
- Evaluación comparativa de cuantizaciones: al conservar los bloques ggml byte a byte, el artefacto sirve para medir el impacto de IQ1_S frente a IQ1_M o IQ2_XXS en la calidad de salida sobre el mismo esqueleto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una imagen comparativa de velocidad de decodificación y prefill entre NInfer y Strata sobre el mismo host con RTX 4090, sin cifras numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM: el artefacto está diseñado para ejecutarse en una única GPU de 24 GB con los expertos enrutados en memoria de host fijada o en streaming desde el archivo de 125,8 GB. La tabla Engram se lee desde disco y no ocupa VRAM.
- GPU objetivo declaradas en las etiquetas: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.
- Cabe en GPU de consumo: sí, en las tarjetas de 24 GB citadas, siempre que se acepte el offloading de expertos a CPU.
- Despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all), desde el commit `673e3e618` en adelante, o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (`cuda12.9` para Pascal y Volta). El NInfer original rechaza el archivo.
- Latencia y throughput: no disponibles en cifras; la model card solo muestra una gráfica comparativa sin valores numéricos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3 (este) | 763 B (MoE, 1,75 bit/peso) | Ventana latente de 128 más latentes indexadas | MIT | NInfer-all únicamente |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | 763 B (MoE) | no disponible | no disponible | GGUF estándar |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all | 763 B (MoE) | no disponible | MIT (según etiqueta del repo) | NInfer-all, versión posterior del 14 de diciembre de 2026 |
| DeepSeek-V4.1-Flash-1017 (original) | 763 B (MoE) | no disponible | no disponible | Pesos originales de DeepSeek |

## Limitaciones y advertencias

- Dependencia total de un motor no estándar: el NInfer original rechaza el archivo; solo funciona con el fork NInfer-all y desde un commit concreto. No hay soporte en llama.cpp, vLLM, Ollama ni TGI según la información disponible.
- Cuantización extrema: 1,75 bits por peso de media (IQ1_S en 55 de 80 bancos) implica una degradación de calidad potencialmente significativa frente a los pesos originales, no cuantificada en benchmarks.
- Descarga adicional obligatoria: la tabla Engram se descarga por separado y el modelo solo acepta la tabla cuyo digest coincide; no hay versión alternativa publicada en otro tipo de cuantización.
- Versión desactualizada: DeepSeek actualizó el modelo el 14 de diciembre de 2026; la versión 1214 es la vigente, con su propia tabla Engram.
- Rendimiento dependiente del ancho de banda de host: con expertos en RAM o en disco, la velocidad de decodificación queda limitada por PCIe y por el almacenamiento.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no hay documentación en la información proporcionada sobre evaluación de sesgos ni sobre tasas de alucinación del modelo base.
- Licencia MIT declarada en el artefacto, pero la licencia y condiciones del modelo base de DeepSeek no se detallan en la información disponible; conviene verificarlas antes de uso comercial.
- El autor solicita patrocinio para costear las GPU de desarrollo, lo que sugiere un mantenimiento dependiente de financiación externa.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Tabla Engram: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Versión 1214: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all
- Tabla Engram de la versión 1214: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit mínimo requerido: https://github.com/iamwavecut/ninfer-all/commit/673e3e6186e16d145d76ecbfd17d1097c5868a1c
- NInfer original: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
- Papers citados en las etiquetas: arXiv:2604.18556 y arXiv:2605.00649
