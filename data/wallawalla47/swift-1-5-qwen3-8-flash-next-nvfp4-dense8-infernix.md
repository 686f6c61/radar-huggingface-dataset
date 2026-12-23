# wallawalla47/Swift-1.5-Qwen3.8-Flash-Next-NVFP4-Dense8-Infernix

## Resumen
Swift-1.5-Qwen3.8-Flash-Next-NVFP4-Dense8-Infernix es un empaquetado en formato Infernix de un fine-tune de Qwen3.8-Flash-Next realizado por UkisAI, orientado a un razonamiento más eficiente en tokens. Lo distribuye el usuario wallawalla47 y está preparado para ejecutarse en una única RTX 5090 (32 GB) mediante el motor C++/CUDA Infernix, que descarga los expertos enrutados a RAM del host y lee una tabla n-gram PLE desde disco NVMe. El modelo combina arquitectura MoE con 48 capas, 512 expertos enrutados por capa (top-10), un drafter MTP y capacidad de visión.

Su relevancia radica en dos puntos: por un lado, es una muestra de cuantización NVFP4 (W4A4 en expertos, BF16 en el resto) con proyecciones densas y `lm_head` en 8 bits ("Dense8"); por otro, demuestra cómo ejecutar modelos MoE de gran tamaño en hardware de consumo mediante offloading selectivo, caché VRAM de expertos calientes y decodificación especulativa con MTP o DFlash2. La model card advierte explícitamente de que es trabajo amateur generado en gran parte con asistencia de IA y que puede contener inexactitudes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP drafter y visión; 48 capas, 512 expertos enrutados por capa (top-10) |
| Parametros totales | no disponible (24.576 expertos enrutados, 63 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos; BF16 en proyecciones densas y `lm_head` almacenadas en 8 bits (Dense8) |
| Idiomas soportados | no disponible |
| Licencia | Swift Open License 1.0 (con Qwen Community License 1.0 del modelo base) |
| Formato de pesos | `.infernix` (3 partes: 32 GB + 32 GB + 12,87 GB), más `conversion.json` |

## Arquitectura y entrenamiento
El modelo base es Qwen3.8-Flash-Next, un transformer MoE con 48 capas y 512 expertos enrutados por capa con top-10, acompañado de un drafter MTP (multi-token prediction) y soporte de visión. UkisAI realizó un fine-tune orientado a "efficient thinking": según sus mediciones en BF16 con esfuerzo `xhigh`, Swift 1.5 reduce un 55,8 % de media (63,4 % en mediana) los tokens de razonamiento en GPQA-Diamond manteniéndose a 0,2 puntos del base; en el resto de benchmarks del card las diferencias van de -3,1 puntos (IFBench) a +2,0 puntos (LiveCodeBench v6, Terminal-Bench 2.1). A esfuerzo medio y bajo el ahorro es menor y se pierden unos 2,5 puntos en GPQA-Diamond.

La conversión a Infernix mantiene los expertos bit-exactos respecto al checkpoint NVFP4 de UkisAI (mismo layout que el NVFP4 de NVIDIA, ModelOpt W4A4) y almacena las proyecciones densas BF16 y `lm_head` en 8 bits. El motor Infernix reside los 24.576 expertos (63 GiB) en RAM del host con cache en VRAM para los calientes, calcula en CPU parte de los fallos por capa y lee la tabla PLE n-gram (52 GB en FP8) desde NVMe. Requiere un volumen n-gram externo, no incluido en el repositorio. Se puede usar el drafter DFlash2 (776 MB) para decodificación especulativa, con un 8-11 % más de velocidad que el MTP propio (26 % en código muestreado).

## Capacidades
- Generación de texto y razonamiento con modo "thinking" eficiente en tokens (etiquetas think).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`).
- Generación de código y matemáticas (heredadas de Qwen3.8-Flash-Next y verificadas en LiveCodeBench v6 y Terminal-Bench 2.1 según el card de UkisAI).
- Decodificación especulativa mediante MTP integrado o drafter DFlash2 externo.
- Conversacional multi-turno (tag `conversational`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible explícitamente, aunque Terminal-Bench 2.1 sugiere evaluación en tareas agénticas.
- Idiomas: no disponible.

## Casos de uso
- Inferencia local en RTX 5090: el modelo está empaquetado específicamente para ejecutarse en una única GPU de 32 GB con offloading de expertos a RAM y tabla n-gram en NVMe, lo que permite probar un MoE de gran tamaño en hardware de consumo.
- Evaluación de cuantización NVFP4: útil para investigadores que quieran medir el impacto de W4A4 en expertos frente a BF16 en tareas de razonamiento, aprovechando la conversión bit-exacta de los expertos.
- Razonamiento con presupuesto de tokens ajustado: el fine-tune reduce los tokens de pensamiento en un 55,8 % de media en GPQA-Diamond a esfuerzo `xhigh`, adecuado para pipelines donde el coste por consulta importa.
- Asistentes multimodales de imagen a texto: el pipeline `image-text-to-text` permite describir imágenes, responder preguntas sobre capturas o extraer información de documentos visuales.
- Generación de código asistida con decodificación especulativa: combinando el drafter DFlash2 se obtiene hasta un 26 % más de velocidad en código muestreado, útil en entornos de autocompletado o generación de parches.
- Investigación sobre decodificación especulativa MTP/DFlash: el modelo sirve como banco de pruebas para comparar drafters propios frente al MTP integrado.
- Prototipado de agentes con Terminal-Bench: el modelo ha sido evaluado en Terminal-Bench 2.1 con +2,0 puntos sobre el base, lo que lo hace candidato para tareas de terminal y automatización.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks propios de esta conversión en la información disponible. El card cita mediciones de UkisAI sobre los modelos BF16 de Swift 1.5 frente a Qwen3.8-Flash-Next:

| Benchmark | Diferencia Swift 1.5 vs base (BF16, xhigh) |
|---|---|
| GPQA-Diamond | +0,2 puntos (con 55,8 % menos tokens de media) |
| IFBench | -3,1 puntos |
| LiveCodeBench v6 | +2,0 puntos |
| Terminal-Bench 2.1 | +2,0 puntos |
| GPQA-Diamond (medium/low) | -2,5 puntos |

No hay datos de rendimiento de la versión NVFP4 Dense8 en Infernix más allá de las cifras de velocidad del drafter DFlash2 (8-11 % más rápido que MTP, 26 % en código muestreado).

## Requisitos de hardware
- VRAM: el modelo está diseñado para caber en 32 GB (RTX 5090) con offloading; el repositorio pesa 76,9 GB en disco (tres partes `.infernix`).
- RAM del host: se necesitan al menos 63 GiB para residir los 24.576 expertos enrutados en RAM fijada (pinned).
- Almacenamiento: volumen PLE n-gram de 52 GB (FP8) en NVMe; alternativas de 109 GB (BF16) o 29 GB (IQ4_NL).
- GPU recomendada: RTX 5090 (Blackwell, 32 GB) es el objetivo declarado; no se mencionan otras GPU compatibles.
- Opciones de despliegue: motor Infernix (C++/CUDA) con `--ngram-volume` y, opcionalmente, `--draft-tokens auto` con DFlash2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se conoce la mejora relativa del drafter DFlash2 frente al MTP.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño repo | Licencia | Notas |
|---|---|---|---|---|
| Swift-1.5-Qwen3.8-Flash-Next-NVFP4-Dense8-Infernix (este) | `.infernix` | 76,9 GB | Swift Open License 1.0 | Fine-tune eficiente en tokens, Dense8 |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix | `.infernix` | no disponible | según base | Mismo layout, sin fine-tune Swift |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix | `.infernix` | no disponible | según base | Bit-exacto, sin Dense8 |
| Qwen3.8-Flash-Next-FP8-Infernix | `.infernix` | no disponible | según base | Bit-exacto en FP8, volumen n-gram de 109 GB |
| Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Infernix | `.infernix` | no disponible | según base | Cuantización IQ3_S, volumen de 29 GB |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento frente a modelos de otras familias (por ejemplo, Llama o DeepSeek) en la información proporcionada.

## Limitaciones y advertencias
- El propio autor advierte de que es trabajo amateur, generado en gran parte con IA, y que puede estar incompleto o contener inexactitudes.
- Requiere un volumen PLE n-gram externo (52 GB FP8 recomendado) que no está en el repositorio; sin él el modelo no funciona.
- Depende exclusivamente del motor Infernix (C++/CUDA); no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- El offloading de expertos a RAM y la lectura de la tabla n-gram desde NVMe condicionan la latencia; el rendimiento real depende del ancho de banda de RAM y del disco.
- La licencia Swift Open License 1.0 es "other" y convive con la Qwen Community License 1.0 del base; conviene revisar restricciones de uso comercial antes de producción.
- Los benchmarks citados provienen de UkisAI sobre modelos BF16, no de esta conversión NVFP4 Dense8; el impacto de la cuantización no está medido en la información disponible.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe más allá de lo que herede del base.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada, pero aplicables a cualquier modelo de lenguaje de esta familia.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Swift-1.5-Qwen3.8-Flash-Next-NVFP4-Dense8-Infernix
- Modelo base (UkisAI): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-NVFP4
- Card de evaluación de UkisAI: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-NVFP4#evaluation
- NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Volumen n-gram FP8 (52 GB): https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix/blob/main/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix.ngram
- Conversión Dense8 base: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix
- Conversión bit-exacta NVFP4: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Conversión FP8: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix
- Conversión IQ3_S: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Infernix
- Drafter DFlash2 para Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix
- Drafter DFlash2 original (Inco AI): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
