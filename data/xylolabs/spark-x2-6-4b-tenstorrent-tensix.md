# Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix

## Resumen

Spark-X2.6-4B-Tenstorrent-Tensix es una redistribución cuantizada del modelo base XHToken/Spark-X2.6-4B (4B parámetros, generación de texto), publicada por Xylolabs con pesos adaptados específicamente a las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo original es un transformer de 4B orientado a generación de texto en inglés y chino, y esta versión lo reempaqueta en formatos de bloque en coma flotante (bfloat8_b y bfloat4_b) compatibles con el stack tt-metal/ttnn/tt-forge.

La relevancia de esta ficha radica en que permite ejecutar un LLM de 4B sobre hardware acelerador no-GPU de Tenstorrent con un consumo medido de 63,2 W en una sola chip Blackhole p300c y una eficiencia de 1,307 J/token en decodificación. El repositorio ocupa 16,4 GB e incluye dos carpetas (bfp4 y bfp8) con distintos niveles de compresión y fidelidad respecto al BF16 original.

Se trata de un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc., distribuido bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base XHToken/Spark-X2.6-4B; detalles internos no disponibles) |
| Parámetros totales | 4B (según nombre del modelo; desglose no disponible) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se han medido decodificación con contexto d4096, pero no se especifica la ventana máxima) |
| Tipos de cuantización | Block floating point: bfloat8_b (bfp8) y bfloat4_b (bfp4) en MLP y atención; resto en bf16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, empaquetados para Tenstorrent Tensix (tt-metal/ttnn/tt-forge) |

## Arquitectura y entrenamiento

El modelo subyacente es XHToken/Spark-X2.6-4B, un transformer de 4B parámetros para generación de texto. Esta versión no aporta entrenamiento nuevo: aplica cuantización de bloque en coma flotante (block floating point, BFP) sobre las capas de MLP y atención del modelo original, manteniendo el resto de pesos en bf16. Los formatos resultantes son bfloat8_b (8 bits de bloque) y bfloat4_b (4 bits de bloque), nativos del formato tensorial de las NPU Tensix.

La cuantización se distribuye en dos carpetas separadas: `bfp8/` (4,685 GB empaquetados, KL media de 0,00091 frente a BF16) y `bfp4/` (2,798 GB empaquetados, KL media de 0,06221 frente a BF16). La métrica KL se calculó sobre 16.288 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés y chino.
- Inferencia optimizada para NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante el stack tt-metal, ttnn y tt-forge.
- Ejecución mediante `tensix-runner` con modo trazado (`--trace`), con coincidencia exacta greedy 32/32 entre modo eager y trazado según la model card.
- Cuantización selectiva de MLP y atención, manteniendo el resto en bf16 para preservar fidelidad.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Inferencia de bajo consumo en hardware Tenstorrent: el modelo se ejecuta en una sola chip Blackhole p300c con 63,2 W de consumo de placa, lo que lo hace adecuado para despliegues con restricciones térmicas o energéticas en entornos edge o de laboratorio.
- Investigación en cuantización de bloque (BFP): las dos carpetas bfp4 y bfp8, con métricas KL publicadas frente a BF16, permiten estudiar el compromiso entre tamaño, fidelidad y rendimiento en formatos nativos de Tensix.
- Evaluación de stacks tt-metal/ttnn/tt-forge: el modelo sirve como caso de prueba reproducible (con comando de descarga y ejecución documentado) para validar kernels y el runner `tensix-runner`.
- Generación de texto en inglés y chino en aplicaciones de prototipado: con 4B parámetros y soporte bilingüe, es utilizable para tareas de completado y generación en ambos idiomas.
- Benchmarking de rendimiento en NPU: la model card publica pp512 (4.096,63 tok/s), tg128 d0 (47,06 tok/s), tg128 d4096 (45,09 tok/s) y tg512 (48,33 tok/s), lo que permite comparar configuraciones de hardware y software.
- Despliegue en clústeres QuietBox 2: el caso medido en la model card (QuietBox 2, una chip Blackhole p300c) sirve como referencia para planificar despliegues en ese tipo de nodo.

## Benchmarks y rendimiento

Rendimiento medido en una chip Tenstorrent Blackhole p300c (QuietBox 2, `tensix-runner` y `tensix-kernels` del 2026-12-21, decodificación trazada de usuario único, mediana de 3 ejecuciones, coincidencia greedy exacta 32/32 eager-to-traced):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia de placa | Energía |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8/` | 1 | 4.096,63 | 47,06 | 45,09 | 48,33 | 63,2 W | 1,307 J/tok |

Métricas de fidelidad de cuantización (KL media frente a BF16 sobre 16.288 posiciones de inglés y coreano):

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL media vs BF16 |
|---|---|---:|---:|
| `bfp4/` | MLP y atención bfloat4_b; resto bf16 | 2,798 | 0,06221 |
| `bfp8/` | MLP y atención bfloat8_b; resto bf16 | 4,685 | 0,00091 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El archivo `BENCHMARKS.md` del repositorio se menciona como fuente de "todos los archivos y rivales", pero su contenido no se incluye en la información proporcionada.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, específicamente Wormhole y Blackhole.
- Tamaño empaquetado: 2,798 GB (bfp4) y 4,685 GB (bfp8); el repositorio completo ocupa 16,4 GB.
- Configuración medida: una sola chip Blackhole p300c en QuietBox 2.
- Consumo medido: 63,2 W de placa en la configuración de decodificación reportada.
- Eficiencia energética: 1,307 J/token en decodificación.
- Despliegue: mediante `tensix-runner` (repositorio XylolabsInc/tensix-runner) sobre tt-metal/ttnn/tt-forge; descarga con `hf download`.
- No se documenta soporte para GPU convencionales (A100, H100, RTX 4090), vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- VRAM estimada para inferencia: no disponible (el destino es NPU Tensix, no GPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Tenstorrent-Tensix (este) | 4B | no disponible | Apache 2.0 | Hugging Face (Xylolabs) | Cuantizado BFP para Tensix; 43 descargas, 0 likes |
| XHToken/Spark-X2.6-4B (base) | 4B | no disponible | Apache 2.0 (heredada) | Hugging Face (XHToken) | Modelo original en BF16; base de esta cuantización |
| Alternativas de 4B en formato tensix | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

No se dispone de datos de rendimiento de calidad (benchmarks) para comparar con alternativas de la misma categoría; la única comparación directa disponible es frente al propio modelo base en términos de KL de cuantización.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; el modelo base no incluye ficha de sesgos en los datos proporcionados.
- Riesgo de alucinación: no evaluado en la información disponible; se trata de un modelo de 4B parámetros sin benchmarks de calidad publicados.
- Limitaciones de idioma: solo inglés y chino; la métrica KL se calculó con texto en inglés y coreano, pero el coreano no figura como idioma soportado oficialmente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el proyecto es comunitario e independiente, sin afiliación ni patrocinio de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- Caveat de hardware: los pesos solo son utilizables en NPU Tensix (Wormhole, Blackhole) con el stack tt-metal/ttnn/tt-forge; no hay ruta documentada para GPU convencionales.
- Caveat de cuantización: la carpeta bfp4 presenta una KL media de 0,06221 frente a BF16, sustancialmente mayor que bfp8 (0,00091); en aplicaciones sensibles a la fidelidad conviene usar bfp8.
- Contexto máximo no documentado: aunque se han medido decodificaciones con contexto de 4096 tokens, no se especifica la ventana máxima soportada.
- Los resultados de rendimiento publicados corresponden a una configuración concreta (una chip Blackhole p300c, versiones específicas de tensix-runner y tensix-kernels del 2026-12-21); no son extrapolables a otras configuraciones sin verificación.
- Repositorio con baja adopción (43 descargas, 0 likes): menor validación comunitaria que modelos equivalentes más populares.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: ./BENCHMARKS.md (referenciado en la model card; contenido no incluido en la información proporcionada)
