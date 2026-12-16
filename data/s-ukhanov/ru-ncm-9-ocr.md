# S-ukhanov/RU-NCM-9-OCR

## Resumen
RU-NCM-9-OCR es una adaptación independiente de Next-Concept Modeling (NCM) al reconocimiento óptico de caracteres (OCR) de texto impreso ruso en páginas de una sola columna, desarrollada por S-ukhanov y hotkote. No es una réplica de los pesos oficiales del artículo ni una adaptación completa del modelo base: reutiliza únicamente las 12 primeras capas del codificador visual de LightOnOCR-3-4B (en BF16) y descarta el decodificador lingüístico de 4B, sustituyéndolo por cabezales propios entrenados desde cero.

El modelo ofrece dos modos de lectura con un mismo codificador visual: `direct`, un transformador que predice caracteres en un único paso, y `ncm`, una generación jerárquica de códigos residuales discretos en nueve niveles (4, 6, 10, 14, 20, 26, 32, 40 y 48 posiciones) reconstruidos mediante un VQ-VAE entrenado específicamente para ruso. El repositorio ocupa 0,4 GB y se distribuye con un runner propio en PyTorch, Triton y CUDA Graphs, no como pipeline estándar de Transformers.

Su relevancia radica en que demuestra que una arquitectura de generación jerárquica puede igualar en velocidad a un baseline directo en OCR ruso: en una A100 SXM4 de 80 GB, `direct` procesa 7,81 páginas/s y `ncm` 7,51 páginas/s, frente a 4,66 de LightOnOCR-3-0.8B y 1,90 de LightOnOCR-3-4B. Es un proyecto de investigación con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual (12 de 24 bloques de LightOnOCR-3-4B, BF16) + cabezales propios: transformador `direct` o generador NCM de 9 niveles con VQ-VAE |
| Parametros totales | no disponible (repo de 0,4 GB; el decodificador de 4B del modelo base no se incluye) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; fragmentación heurística en trozos de hasta 48 caracteres; entrada de imagen hasta 2048 x 2048 con `--dense`; tamaño 1024 x 96 reservado para una línea preparada |
| Tipos de cuantizacion | BF16 (no se documentan otras) |
| Idiomas soportados | ruso (ru), texto impreso en cirílico |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`vision.safetensors`, `heads.safetensors`) |

## Arquitectura y entrenamiento
La arquitectura combina un codificador visual congelado y dos cabezales alternativos. `vision.safetensors` contiene las 12 primeras capas de los 24 bloques del codificador visual de LightOnOCR-3-4B en BF16; el módulo de fusión está presente en el archivo pero no se invoca. `heads.safetensors` incluye un localizador de centros de caracteres, dos ramas entrenadas que reciben las mismas características y un códec. En el modo `ncm`, el modelo genera códigos discretos residuales en nueve niveles (4, 6, 10, 14, 20, 26, 32, 40 y 48 posiciones), calculando las posiciones de un mismo nivel en paralelo, y un VQ-VAE reconstruye los caracteres; el códec ruso y el generador se entrenaron desde cero, no a partir de pesos de XSum. En el modo `direct`, un transformador separado predice caracteres en un solo paso, sin VQ-VAE ni NCM, y funciona como arquitectura de control.

El entrenamiento utilizó 24.576 líneas renderizadas y, en la fase de ajuste fino, 24.576 fragmentos adicionales procedentes de 358 páginas de entrenamiento. La información disponible sobre la composición del dataset (fuentes sintéticas y textos judiciales abiertos re-renderizados) está truncada en la model card, por lo que no se detallan proporciones ni si hubo RLHF o DPO. Ambos modos comparten la misma segmentación heurística en fragmentos de hasta 48 caracteres. La inferencia se ejecuta con un runner propio (PyTorch, Triton y CUDA Graphs) que solapa la preparación en CPU de las siguientes imágenes con el procesamiento en GPU.

## Capacidades
- Reconocimiento de texto impreso ruso en cirílico sobre páginas de una sola columna, con salida de texto plano y saltos de línea.
- Dos modos de decodificación: `direct` (predicción en un paso) y `ncm` (generación jerárquica de 9 niveles con VQ-VAE).
- Procesamiento por lotes de 1 a 8 imágenes por llamada mediante `predict_many`.
- Reducción automática de escaneos grandes a 2048 x 2048 manteniendo proporciones con la opción `--dense`.
- Entrada en PNG o JPEG; para PDF es necesario pre-renderizar las páginas como imágenes.
- Funcionamiento local sin servicios externos.
- No soporta escritura manuscrita.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de OCR, no un LLM conversacional).
- No dispone de modo de pensamiento ni capacidades de visión general, audio o vídeo más allá del OCR.

## Casos de uso
- Digitalización de expedientes judiciales rusos: el modelo se entrenó parcialmente con páginas renderizadas de textos judiciales abiertos, por lo que es adecuado para convertir escaneos de resoluciones y sentencias en texto plano indexable, siempre con verificación humana de importes, fechas y nombres.
- Procesamiento por lotes de archivos documentales: con `predict_many` y lotes de hasta 8 imágenes se alcanzan 10,45 páginas/s en modo `ncm` y 10,87 en `direct` sobre A100, lo que permite digerir volúmenes grandes de escaneos en pipelines nocturnos.
- Extracción de texto para motores de búsqueda y RAG: la salida en texto plano con saltos de línea se puede trocear y vectorizar directamente para construir índices de búsqueda sobre corpus rusos impresos.
- Investigación sobre Next-Concept Modeling: el modo `ncm` permite reproducir y experimentar con generación jerárquica de códigos residuales en una tarea de visión-lenguaje acotada, comparando directamente contra el baseline `direct` con el mismo codificador visual.
- Evaluación comparativa de motores OCR: el repositorio incluye scripts y datos de throughput (`throughput.csv`) que permiten replicar la comparación frente a LightOnOCR-3-0.8B y LightOnOCR-3-4B en hardware propio.
- Digitalización de publicaciones y formularios de una columna: páginas de boletines, actas o impresos de estructura simple pueden procesarse localmente sin depender de APIs externas, con la advertencia de revisar campos críticos.
- Pruebas de integración en entornos con GPU NVIDIA: el runner con CUDA Graphs sirve como base para medir latencia y throughput en despliegues propios antes de adoptar un motor de producción.

## Benchmarks y rendimiento
Los únicos datos publicados son de throughput en una NVIDIA A100 SXM4 de 80 GB sobre 96 imágenes (48 páginas sintéticas y 48 páginas re-renderizadas a partir de textos judiciales abiertos), sin agrupación de páginas salvo donde se indica:

| Modelo / modo | Páginas/s | Relación vs LightOnOCR-3-0.8B | Relación vs LightOnOCR-3-4B |
|---|---:|---:|---:|
| RU-NCM-9, modo `ncm`, 1 página | 7,51 | 1,61x | 3,96x |
| RU-NCM-9, modo `direct`, 1 página | 7,81 | 1,68x | 4,12x |
| RU-NCM-9, modo `ncm`, lotes de 8 | 10,45 | 2,24x | 5,51x |
| RU-NCM-9, modo `direct`, lotes de 8 | 10,87 | 2,34x | 5,73x |
| LightOnOCR-3-0.8B (vLLM 0.30.0, hasta 32 peticiones concurrentes) | 4,66 | 1,00x | no aplica |
| LightOnOCR-3-4B (vLLM 0.30.0, hasta 32 peticiones concurrentes) | 1,90 | no aplica | 1,00x |

Las mediciones son de throughput tras calentamiento, desde la lectura de la imagen en memoria hasta el texto final, sin HTTP ni PDF. Los motores y el paralelismo difieren entre modelos (vLLM en LightOnOCR frente a PyTorch, Triton y CUDA Graphs en RU-NCM-9), por lo que los coeficientes reflejan páginas por segundo y no la reducción de latencia de una petición individual. No se han publicado resultados de precisión (CER, WER, MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; la model card indica que la memoria mínima no está determinada. El repositorio pesa 0,4 GB en BF16, pero el runner usa CUDA Graphs y búferes propios cuyo consumo no se detalla.
- GPU recomendadas: NVIDIA A100 SXM4 de 80 GB es el único hardware verificado. Se requiere GPU NVIDIA con soporte BF16.
- Compatibilidad con GPU de consumo: no disponible; no se documenta funcionamiento en RTX 4090, RTX 3090 ni similares.
- Requisitos de software: Linux x86-64, Python 3.12, controlador con soporte CUDA 12.9 y compilador de C para Triton.
- Opciones de despliegue: runner propio incluido en el repositorio (`read.py` con las clases `OCR` y `predict_many`). No es compatible con `AutoModel.from_pretrained` ni con pipelines estándar de Transformers; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI. La model card marca `inference: false`.
- Latencia y throughput: 7,51-7,81 páginas/s con una página por llamada y 10,45-10,87 páginas/s con lotes de 8 en A100 80 GB. El primer paso incluye calentamiento y compilación.
- Concurrencia: una instancia no admite llamadas simultáneas desde varios hilos, ya que reutiliza búferes de CUDA Graphs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Throughput en A100 (páginas/s) | Licencia | Disponibilidad |
|---|---|---|---|---|
| RU-NCM-9-OCR (`direct` / `ncm`) | no disponible (repo de 0,4 GB; sin decodificador de 4B) | Fragmentos de hasta 48 caracteres; imagen hasta 2048 x 2048 | 7,81 / 7,51 (1 página); 10,87 / 10,45 (lotes de 8) | Apache 2.0 | Hugging Face, runner propio |
| LightOnOCR-3-0.8B | 0,8B | no disponible | 4,66 | no disponible en la información | Hugging Face, vLLM |
| LightOnOCR-3-4B | 4B | no disponible | 1,90 | no disponible en la información | Hugging Face, vLLM |

La comparación se limita a throughput porque no hay datos de precisión publicados para ninguno de los tres en la información disponible. RU-NCM-9-OCR es una adaptación de investigación sobre el codificador visual de LightOnOCR-3-4B, no un modelo equivalente en arquitectura.

## Limitaciones y advertencias
- Precisión no verificada: no se publican métricas de error de caracteres o palabras; la model card advierte de que el modelo puede añadir un dígito, perder una coma, confundir letras con números u omitir parte de una línea.
- Riesgo de alucinación en campos críticos: se recomienda comprobar contra la imagen importes, fechas, nombres y números; una salida sin advertencias no garantiza una lectura correcta.
- No apto para decisiones legales autónomas ni para extracción desatendida de campos críticos.
- No soporta escritura manuscrita.
- Alcance limitado a páginas de una sola columna en ruso impreso; no se documenta soporte para otras lenguas ni para maquetación compleja (tablas, multicolumna).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de LightOnOCR-3-4B y de un artículo de investigación; conviene revisar las condiciones del modelo base y del paper antes de uso comercial.
- Requisitos de despliegue restrictivos: solo Linux x86-64, CUDA 12.9, Triton y GPU NVIDIA con BF16; no se ha determinado la VRAM mínima.
- No es un pipeline de Transformers: `config.json` solo describe la parte visual y `AutoModel.from_pretrained` no debe usarse para cargar el conjunto.
- Sin soporte para concurrencia multihilo en una misma instancia.
- Proyecto de investigación con 0 descargas y 0 likes; no hay evidencia de mantenimiento ni de uso en producción.
- La información sobre el dataset de entrenamiento está truncada en la model card, por lo que la composición exacta y posibles sesgos derivados de las fuentes no se pueden evaluar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/S-ukhanov/RU-NCM-9-OCR
- Modelo base LightOnOCR-3-4B: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/lightonai/LightOnOCR-3-4B/tree/b71010f095dc3735de7ee6b9969bff8f8f50b39a
- LightOnOCR-3-0.8B: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Artículo de Next-Concept Modeling: https://arxiv.org/abs/2610.14162
- Perfil del autor principal: https://huggingface.co/S-ukhanov
- Perfil del coautor: https://huggingface.co/hotkote
