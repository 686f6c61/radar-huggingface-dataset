# ufyp2/VisionPsy2-850M-GGUF

## Resumen

VisionPsy2-850M-GGUF es la version cuantizada en formato GGUF de VisionPsy2-850M, un modelo de vision-lenguaje (image-text-to-text) de aproximadamente 850 millones de parametros desarrollado por Tether AI Research (Tether Data, S.A. de C.V.) y afinado a partir de Qwen/Qwen3.5-0.8B. El objetivo del modelo es ofrecer capacidades multimodales de calidad razonable en hardware de borde: portatiles, telefonos moviles y dispositivos con recursos limitados, donde un VLM de varios miles de millones de parametros no es viable.

El repositorio publica una pila completa de cuantizaciones GGUF que va desde una referencia BF16 sin cuantizar hasta formatos de 8, 5 y 4 bits, incluyendo variantes calibradas con importance matrix (imatrix). Todas las variantes del modelo de lenguaje comparten el mismo codificador visual y proyector en Q8_0 (mmproj), que debe descargarse por separado. La combinacion recomendada para la mayoria de usuarios es `VisionPsy2-850M-q4_k_m-imat.gguf` junto con `mmproj-VisionPsy2-850M-q8.gguf`, con un total de unos 578 MB en disco.

La relevancia actual del modelo radica en su reducido tamano (unos 750M parametros de LM mas unos 100M de vision), su licencia Apache 2.0 permisiva y su compatibilidad con llama.cpp y el SDK QVAC, lo que facilita el despliegue local de inferencia multimodal sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM hibrido Qwen3.5 + codificador visual y merger estilo Qwen3-VL |
| Parametros totales | ~850M (~750M LM + ~100M vision); 752.393.024 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q5_K_M, Q5_K_M con imatrix, Q4_K_M con imatrix, IQ4_XS con imatrix, IQ4_NL con imatrix, Q4_0 (legacy) |
| Idiomas soportados | Multilingue (vocabulario completo de Qwen3.5, incluye escrituras no latinas); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

VisionPsy2-850M combina un modelo de lenguaje hibrido de la familia Qwen3.5 (aproximadamente 750M de parametros) con un codificador visual y un modulo de fusion (merger) de estilo Qwen3-VL (aproximadamente 100M de parametros). El modelo base es Qwen/Qwen3.5-0.8B, sobre el que se ha realizado un ajuste fino para tareas de image-text-to-text. El repositorio GGUF es una cuantizacion del checkpoint original VisionPsy2-850M publicado en Hugging Face.

Las cuantizaciones se generaron con llama.cpp. Las variantes con sufijo `-imat` emplean calibracion mediante importance matrix (imatrix); Q8_0 no requiere imatrix y Q4_0 es el formato legacy de 4 bits sin imatrix, conservado para comparativas de latencia entre modelos. El codificador visual y el proyector se mantienen fijos en Q8_0 (unos 114 MB) en todas las variantes del LM. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto a partir de imagenes (image-text-to-text) y conversacion multimodal.
- Descripcion de imagenes, respuesta a preguntas visuales y comprension de contenido grafico.
- Razonamiento y generacion de texto en modo conversacional, con soporte de multiples turnos.
- Capacidad multilingue heredada del vocabulario de Qwen3.5, incluyendo escrituras no latinas.
- Inferencia local en hardware de borde mediante llama.cpp y el SDK QVAC.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision adicional, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia visual en dispositivos moviles: el modelo, con unos 578 MB en cuantizacion Q4_K_M-imat, puede ejecutarse en telefonos y portatiles para describir imagenes o responder preguntas sobre fotos capturadas por el usuario sin conexion a la nube.
- Accesibilidad para personas con discapacidad visual: integrado en aplicaciones de lectura de pantalla, el modelo puede transcribir y describir el contenido de imagenes en tiempo real gracias a su reducido tamano y a la inferencia local con llama.cpp.
- Clasificacion y etiquetado de imagenes en pipelines de datos: el modelo puede procesar lotes de imagenes para generar descripciones o etiquetas textuales en entornos con recursos limitados, usando la variante Q8_0 cuando la precision sea prioritaria.
- Asistentes de atencion al cliente con soporte de imagenes: el modelo puede gestionar conversaciones en las que el usuario adjunta capturas de pantalla o fotos de productos, respondiendo de forma multimodal en un despliegue local o en el borde.
- Prototipado rapido de aplicaciones multimodales: gracias a la disponibilidad de multiples cuantizaciones (desde BF16 hasta Q4_0) y a la compatibilidad con llama.cpp, los desarrolladores pueden iterar y comparar calidad frente a tamano sin cambiar de infraestructura.
- Educacion y aprendizaje en el borde: el modelo puede integrarse en aplicaciones educativas que analicen diagramas, graficos o imagenes de libros de texto y generen explicaciones en varios idiomas, aprovechando el vocabulario multilingue de Qwen3.5.
- Evaluacion comparativa de cuantizaciones: el repositorio publica deltas de precision frente a BF16 para cada formato, lo que permite a investigadores medir el impacto de la cuantizacion en tareas visuales con un arnes comun (VLMEvalKit).

## Benchmarks y rendimiento

El autor publica resultados medidos con VLMEvalKit bajo decodificacion greedy (temperature=0, max_tokens=2048), con una media sobre 26 benchmarks (MME Perception y MME Cognition combinados en una sola puntuacion MME). La puntuacion media de referencia en BF16 GGUF es 68,98. La tabla de deltas frente a BF16 es la siguiente:

| Variante | Formato | Imatrix | LM (MB) | Total (MB) | Delta AVG (pts) | Delta AVG (rel %) |
|---|---|---|---|---|---|---|
| `VisionPsy2-850M-bf16.gguf` | BF16 | n/a | 1517 | 1631 | 0,00 | 0,00% |
| `VisionPsy2-850M-q8_0.gguf` | Q8_0 | no | 812 | 926 | +0,02 | +0,03% |
| `VisionPsy2-850M-q5_k_m-imat.gguf` | Q5_K_M | si | 578 | 692 | -0,07 | -0,10% |
| `VisionPsy2-850M-q5_k_m.gguf` | Q5_K_M | no | 578 | 692 | -0,18 | -0,26% |
| `VisionPsy2-850M-q4_k_m-imat.gguf` | Q4_K_M | si | 464 | 578 | -0,36 | -0,52% |
| `VisionPsy2-850M-iq4_xs-imat.gguf` | IQ4_XS | si | 504 | 618 | -0,70 | -1,01% |
| `VisionPsy2-850M-iq4_nl-imat.gguf` | IQ4_NL | si | 516 | 630 | -0,84 | -1,22% |
| `VisionPsy2-850M-q4_0.gguf` | Q4_0 | no | 501 | 615 | -1,50 | -2,17% |
| `mmproj-VisionPsy2-850M-q8.gguf` | Q8_0 (vision) | n/a | 114 | — | n/a | n/a |

No se han publicado en la informacion disponible puntuaciones absolutas por benchmark individual (MMLU, HumanEval, GSM8K, etc.) ni comparativas directas con otros modelos. El autor indica que la columna HF/vLLM corresponde al mismo modelo servido con vLLM bajo ajustes greedy identicos, pero no se incluyen sus valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en BF16, 0,93 GB en Q8_0, 0,69 GB en Q5_K_M y 0,58 GB en Q4_K_M-imat (incluyendo el mmproj Q8_0 compartido de unos 114 MB).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el tamano del modelo, cualquier GPU consumer con al menos 2 GB de VRAM libre es suficiente.
- Cabe en GPU consumer: si, incluidas GPUs integradas y telefonos moviles, segun indica el autor.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), SDK QVAC (tetherto/qvac); el checkpoint original VisionPsy2-850M puede servirse con vLLM en el repositorio hermano.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor menciona que la variante Q4_0 se conserva para comparativas de latencia entre modelos, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VisionPsy2-850M-GGUF | ~850M (~750M LM + ~100M vision) | no disponible | Apache 2.0 | GGUF | Cuantizaciones multiples con imatrix; inferencia en el borde |
| VisionPsy2-850M (HF) | ~850M | no disponible | Apache 2.0 | safetensors (vLLM) | Checkpoint original sin cuantizar |
| VisionPsy2-490M-GGUF | no disponible | no disponible | no disponible | GGUF | Modelo hermano de menor tamano, publicado por el mismo autor |
| Qwen/Qwen3.5-0.8B | ~0,8B | no disponible | no disponible | no disponible | Modelo base solo de texto del que deriva VisionPsy2-850M |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.5, puede heredar sesgos del modelo base y de los datos de ajuste fino.
- Riesgo de alucinacion: presente como en cualquier VLM de este tamano; con 850M de parametros la fiabilidad en tareas de razonamiento visual complejo es limitada.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada en la informacion disponible; el soporte multilingue se anuncia pero no se detalla la lista de idiomas ni su calidad relativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar las condiciones del modelo base Qwen3.5 si se redistribuye.
- Caveats para produccion: es obligatorio descargar tanto los pesos del LM como el archivo `mmproj-VisionPsy2-850M-q8.gguf`; sin el mmproj no hay capacidad multimodal. Las variantes IQ4_XS e IQ4_NL son mas grandes y con menor puntuacion media que Q4_K_M-imat, por lo que no se recomiendan frente a esta. Q4_0 es un formato legacy sin imatrix y con mayor perdida de precision (-1,50 pts).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion comunitaria amplia del despliegue.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ufyp2/VisionPsy2-850M-GGUF
- Modelo base VisionPsy2-850M: https://huggingface.co/qvac/VisionPsy2-850M
- Repositorio GGUF del autor original: https://huggingface.co/qvac/VisionPsy2-850M-GGUF
- Modelo hermano VisionPsy2-490M-GGUF: https://huggingface.co/qvac/VisionPsy2-490M-GGUF
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Codigo y scripts: https://github.com/tether-ai-research/qvac-visionpsy2
- SDK QVAC: https://github.com/tetherto/qvac
- llama.cpp: https://github.com/ggml-org/llama.cpp
- VLMEvalKit: https://github.com/open-compass/vlmevalkit
- Pagina de modelos de Tether AI Research: https://qvac.tether.io/models
