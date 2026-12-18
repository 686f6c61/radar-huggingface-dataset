# Xylolabs/OmniEVIE-4B-Tenstorrent-Tensix

## Resumen

OmniEVIE-4B-Tenstorrent-Tensix es una redistribución cuantizada del modelo multimodal de recuperación OmniEVIE-4B de Tencent, publicada por Xylolabs y orientada a hardware Tenstorrent Tensix. El paquete incluye el modelo completo: torre de visión, proyección de recuperación, query gate, procesador y tokenizador, con los pesos fuente fijados al commit `5a23e3fef7af4c5938bb181eb5c6fbc7bf17e7b2` del checkpoint original.

La modificación principal es la cuantización de 248 matrices lineales del codificador de texto a BFP8 (bloques de 16, formato `bfloat8_b`) mediante el método `tensix-bfp-gptq`, mientras que embeddings, normas, parámetros conv1d/SSM, torre de visión y query gate permanecen en BF16/FP32. El pipeline es `feature-extraction` y el modelo está pensado para tareas de recuperación multimodal (texto-imagen), no para generación de texto libre.

Es relevante ahora porque permite desplegar un modelo de recuperación multimodal de 4B en aceleradores Tensix con una pérdida de precisión medida y acotada, y porque el autor publica métricas de fidelidad frente al BF16 original (KL en WikiText-2 y Recall@1 en CIRR) junto con el conjunto de evaluación, lo que facilita la validación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre de visión, proyección de recuperación, query gate y componentes conv1d/SSM en el codificador de texto |
| Parametros totales | ~4B (según el nombre del modelo base; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`, bloques de 16) en 248 matrices lineales de texto; BF16/FP32 en embeddings, normas, conv1d/SSM, torre de visión y query gate |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (se incluyen LICENSE.txt y NOTICE del proyecto original) |
| Formato de pesos | safetensors (carpeta `bfp8/`), librería `omnievie` |

## Arquitectura y entrenamiento

El modelo base OmniEVIE-4B de Tencent es un modelo multimodal de recuperación que combina un codificador de texto (con componentes conv1d y SSM, según la model card) y una torre de visión, más una proyección de recuperación y un query gate que se cargan por separado. Esta redistribución no reentrena el modelo: aplica cuantización post-entrenamiento con GPTQ adaptado a bloques BFP8 de 16 elementos (`tensix-bfp-gptq`) sobre las matrices lineales del codificador de texto, y mantiene el resto de componentes en BF16/FP32 para preservar la calidad de la torre de visión y del gate.

La evaluación de fidelidad se realizó mediante emulación en host CUDA, evaluando representaciones BF16 de los pesos en la rejilla BFP. Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Recuperación multimodal texto-imagen: el pipeline es `feature-extraction`, orientado a generar representaciones para búsqueda y ranking.
- Extracción de características de texto e imagen mediante el codificador y la torre de visión.
- Query gate para modular la consulta en el pipeline de recuperación.
- Procesador y tokenizador incluidos en el paquete.
- No se documentan capacidades de generación de texto, tool calling, agentes, matemáticas o razonamiento multi-paso.
- No se documenta soporte multilingüe ni modo de razonamiento.

## Casos de uso

- Búsqueda visual en catálogos de producto: usar el codificador de imagen y el de texto para indexar imágenes y recuperar las más relevantes ante consultas en lenguaje natural, aprovechando la proyección de recuperación incluida.
- Recuperación en bases de datos de imágenes médicas o científicas: generar embeddings de imagen y texto y aplicar ranking por similitud, con la ventaja de que el modelo cabe en un acelerador Tensix cuantizado.
- Moderación y deduplicación de contenido visual: calcular embeddings de imágenes para detectar duplicados o contenido similar a gran escala sin depender de un modelo generativo.
- Sistemas de recomendación visual: combinar la consulta del usuario con el query gate para reordenar candidatos de imagen en un pipeline de dos etapas (recuperación y reranking).
- Evaluación de fidelidad de cuantización en producción: el paquete incluye `accuracy.csv`, `cirr-subset.json` y `BENCHMARKS.md`, útiles para reproducir la comparación BFP8 frente a BF16 antes de desplegar.
- Prototipado en hardware Tenstorrent: validar el flujo de carga con la librería `omnievie` y el query gate en entornos Tensix antes de pasar a producción.
- Integración en pipelines de búsqueda multimodal con FlashAttention 2 en CUDA, usando el mismo folder para encoder y gate según el ejemplo de la model card.

## Benchmarks y rendimiento

| Checkpoint | WikiText-2 KL vs BF16 | WikiText-2 top-1 agreement | CIRR Recall@1 | IC 95% emparejado vs BF16 |
|---|---:|---:|---:|---:|
| Tencent BF16 | 0.000000 | 100.000% | 198/256 (77.34%) | Referencia |
| Xylolabs BFP8 | 0.060509 | 95.187% | 198/256 (77.34%) | [-1.53, +1.53] pp |

CIRR se evalúa sobre un subconjunto fijo de 256 consultas con 2.197 imágenes candidatas (1.000 por consulta). Las puntuaciones se obtuvieron con emulación en host CUDA evaluando representaciones BF16 de los pesos en la rejilla BFP. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 9,1 GB, lo que da una cota superior del espacio en disco para los pesos.
- GPU recomendadas: la model card indica uso con CUDA y FlashAttention 2 para cargar la carpeta `bfp8/`; no se especifican modelos concretos de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole, Wormhole según las marcas citadas), con cuantización BFP8 de bloques de 16.
- Opciones de despliegue: librería `omnievie` (con `OmniEVIE.from_pretrained` y `QueryGate.from_pretrained`), CUDA con FlashAttention 2. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| OmniEVIE-4B-Tenstorrent-Tensix (este) | ~4B | No disponible | safetensors, BFP8 en 248 matrices de texto | Apache-2.0 | Cuantizado para Tensix, pipeline feature-extraction |
| tencent/OmniEVIE-4B (base) | ~4B | No disponible | safetensors, BF16 | Apache-2.0 | Modelo original de Tencent, referencia de precisión |
| Alternativas de recuperación multimodal de ~4B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La cuantización BFP8 introduce una divergencia medible frente a BF16: KL de 0,060509 en WikiText-2 y 95,187% de acuerdo top-1; el Recall@1 en CIRR se mantiene idéntico en el subconjunto evaluado, pero el intervalo de confianza de ±1,53 pp no descarta diferencias pequeñas.
- El pipeline es `feature-extraction`: no es un modelo generativo y no debe usarse para chat, razonamiento o generación de código.
- No se documentan idiomas soportados ni longitud de contexto; no asumir cobertura multilingüe.
- Los benchmarks publicados se limitan a WikiText-2 y un subconjunto de CIRR; no hay evaluación en otros dominios de recuperación.
- La licencia Apache-2.0 permite uso comercial, pero deben conservarse LICENSE.txt y NOTICE del proyecto original.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de recuperación, el riesgo principal es el ranking incorrecto de candidatos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/OmniEVIE-4B-Tenstorrent-Tensix
- Checkpoint base de Tencent: https://huggingface.co/tencent/OmniEVIE-4B/tree/5a23e3fef7af4c5938bb181eb5c6fbc7bf17e7b2
- Código de inferencia de Tencent: https://github.com/Tencent/OmniEVIE/tree/af998169e5c5edd50ab1f2b6aa21d2c47e21654a
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks (en el repo): BENCHMARKS.md
- Resultados CSV (en el repo): accuracy.csv
- Subconjunto CIRR (en el repo): cirr-subset.json
- Licencia (en el repo): LICENSE.txt
- Avisos (en el repo): NOTICE
