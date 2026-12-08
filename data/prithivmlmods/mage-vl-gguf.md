# prithivMLmods/Mage-VL-GGUF

## Resumen

Mage-VL es un modelo fundacional multimodal de 4.411 millones de parámetros (aproximadamente 4,4B) publicado por Microsoft en julio de 2026 y distribuido con licencia Apache 2.0. Combina el codificador visual Mage-ViT, entrenado desde cero sobre unos 100 millones de fotogramas de imagen y vídeo sin etiquetar, con un backbone lingüístico Qwen3-4B-Instruct-2507 conectado mediante un proyector MLP de dos capas. Su rasgo diferencial es que opera directamente sobre representaciones de códec de vídeo (H.264/HEVC tradicional o DCVC-RT neuronal) en lugar de muestrear fotogramas densos de forma uniforme.

La innovación central es la selección de parches guiada por códec: conserva todos los parches de los fotogramas ancla (I) y solo los parches de los fotogramas predichos (P) que resultan salientes por movimiento, lo que reduce los tokens visuales en más del 75 % y ofrece hasta 3,5× de aceleración en tiempo de reloj. El checkpoint unificado cubre comprensión offline de imagen y vídeo, además de un modo de streaming con una puerta de cognición ligera (System 1) que monitoriza ventanas de códec y activa comentario (System 2) solo ante eventos relevantes.

Esta ficha documenta la versión cuantizada en GGUF publicada por prithivMLmods, que permite ejecutar el modelo con llama.cpp en hardware de consumo. Es relevante ahora porque traslada comprensión de vídeo en streaming a un rango de 4B parámetros con licencia permisiva y formatos listos para despliegue local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: codificador visual Mage-ViT (parches 16×16) + proyector MLP de 2 capas + backbone Qwen3-4B-Instruct-2507 |
| Parámetros totales | 4.411.424.256 (4,4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, Q3_K_L, Q3_K_M, Q4_K_M, Q4_K_S, Q5_K_M, Q5_K_S, Q6_K, Q8_0; proyector multimodal en BF16 y Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base microsoft/Mage-VL) |

## Arquitectura y entrenamiento

Mage-VL es un modelo multimodal de arquitectura transformer que empareja un codificador visual propio, Mage-ViT, con el modelo de lenguaje Qwen3-4B-Instruct-2507. Mage-ViT fue entrenado íntegramente desde cero sobre aproximadamente 100 millones de fotogramas de imagen y vídeo sin etiquetar, con parches de 16×16, y se conecta al backbone lingüístico mediante un proyector MLP de dos capas. El entrenamiento sigue un currículo de cinco etapas que produce un checkpoint unificado capaz de cubrir tanto comprensión offline de imagen y vídeo como despliegue en streaming.

La innovación técnica principal es el procesamiento nativo de códec: en lugar de muestrear fotogramas de forma uniforme, el modelo consume representaciones H.264/HEVC o DCVC-RT, retiene todos los parches de los fotogramas I y solo los parches de los fotogramas P con saliencia de movimiento. Esto recorta más del 75 % de los tokens visuales y aporta hasta 3,5× de aceleración en tiempo de reloj. El modo streaming incorpora una puerta de cognición System 1 (`streammind_gate.safetensors`) que vigila ventanas de códec deslizantes y dispara comentario System 2 solo cuando detecta eventos merecedores de respuesta. No se detalla en la información disponible el volumen exacto de tokens de texto ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Comprensión de imagen y texto (pipeline image-text-to-text).
- Comprensión de vídeo offline sobre representaciones de códec H.264/HEVC y DCVC-RT.
- Comprensión de vídeo en streaming con activación selectiva de comentario mediante la puerta System 1.
- Razonamiento espacial y temporal sobre secuencias visuales (evaluado en VSI-Bench y OVO-Bench).
- Generación de texto conversacional heredada del backbone Qwen3-4B-Instruct-2507.
- Capacidad multimodal de vídeo con selección de parches guiada por movimiento.
- Soporte de despliegue en llama.cpp (llama-cli, llama-cpp) y en SGLang para streaming.
- Idiomas: únicamente inglés.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Monitorización de vídeo en directo: la puerta System 1 procesa ventanas de códec y activa comentario solo ante eventos relevantes, lo que permite vigilancia de cámaras de seguridad con coste computacional reducido gracias al recorte del 75 % de tokens visuales.
- Análisis de retransmisiones deportivas: el modelo identifica momentos destacados sobre flujos H.264 y genera descripciones, aprovechando la selección de parches por saliencia de movimiento.
- Accesibilidad audiovisual: generación automática de descripciones de escenas y subtitulado contextual para vídeo pregrabado, ejecutable en local con cuantización Q4_K_M de 2,72 GB.
- Moderación de contenido en plataformas de vídeo: análisis de fotogramas clave con contexto temporal para detectar escenas problemáticas sin procesar todos los fotogramas.
- Asistencia a la conducción y robótica: comprensión espacial (VSI-Bench 64,3) y temporal para interpretar secuencias de cámara en tiempo real con latencia reducida.
- Investigación en vídeo multimodal: banco de pruebas reproducible en hardware de consumo para estudiar selección de parches guiada por códec y arquitecturas de streaming.
- Transcripción visual de documentos y capturas: uso del pipeline image-text-to-text para extraer información de imágenes fijas con el proyector multimodal en Q8_0 (354 MB).

## Benchmarks y rendimiento

| Benchmark | Mage-VL | Qwen3-VL-4B |
|---|---|---|
| VideoMME | 64,0 | inferior según model card |
| Timelens-QVHighlight | 57,4 | inferior según model card |
| VSI-Bench | 64,3 | inferior según model card |
| OVO-Bench | 64,00 | inferior según model card |

La model card indica que Mage-VL supera a Qwen3-VL-4B en benchmarks de vídeo, espaciales y de streaming. No se han publicado en la información disponible los valores concretos de Qwen3-VL-4B ni resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB con Q3_K_M, 2,72 GB con Q4_K_M, 3,63 GB con Q6_K y 8,83 GB con BF16, más el proyector multimodal (354 MB en Q8_0 o 663 MB en BF16).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM para cuantizaciones Q4-Q5; RTX 3060, RTX 4060, RTX 4090 para BF16; A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, desde 4 GB de VRAM con Q3_K_M y proyector Q8_0.
- Opciones de despliegue: llama.cpp (llama-cli, llama-cpp), Transformers para inferencia offline, SGLang para streaming online.
- Latencia y throughput: la model card reporta hasta 3,5× de aceleración en tiempo de reloj frente al muestreo denso de fotogramas; no se detallan valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mage-VL | 4,4B | no disponible | Apache 2.0 | GGUF y safetensors | Codificador visual propio, streaming nativo de códec |
| Qwen3-VL-4B | ~4B | no disponible | no disponible | no disponible | Referencia de comparación en la model card; superado en benchmarks de vídeo |
| Alternativas de 4B multimodales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Modelo entrenado y evaluado únicamente en inglés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación inherente a modelos generativos; en descripciones de vídeo puede inventar eventos no presentes en los fotogramas.
- La comprensión de vídeo depende de la disponibilidad de representaciones de códec; si el flujo no está codificado en H.264/HEVC o DCVC-RT, la ventaja de eficiencia puede no aplicarse.
- La puerta System 1 puede omitir eventos relevantes si no superan su umbral de saliencia, lo que afecta a la cobertura en streaming.
- La model card no detalla sesgos demográficos ni de dominio; se recomienda evaluación propia antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base microsoft/Mage-VL y del backbone Qwen3-4B-Instruct-2507.
- No se documentan capacidades de tool calling ni de agente; no asumirlas en pipelines de producción.
- El repositorio GGUF tiene 0 descargas y 1 like en el momento de la consulta; es una conversión de terceros, no oficial de Microsoft.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/prithivMLmods/Mage-VL-GGUF
- Modelo base: https://huggingface.co/microsoft/Mage-VL
- Pesos del codificador visual: https://huggingface.co/microsoft/Mage-ViT
- Paper: https://huggingface.co/papers/arxiv:2607.24904
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
