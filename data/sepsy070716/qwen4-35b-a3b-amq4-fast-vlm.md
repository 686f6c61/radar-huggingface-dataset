# sepsy070716/Qwen4-35B-A3B-AMQ4-Fast-VLM

## Resumen

Qwen4-35B-A3B-AMQ4-Fast-VLM es una cuantización multimodal de precisión mixta (AMQ 4.0-Fast) del modelo Qwen4-35B-A3B, publicada por el usuario sepsy070716 en Hugging Face. El objetivo es ofrecer una versión que quepa en un Mac con 32 GB de memoria unificada (M4, GPU de 10 núcleos, 120 GB/s) manteniendo intacta la torre de visión completa de 27 capas. Se distribuye en formato MLX con safetensors y está pensada para Apple Silicon.

La relevancia de esta ficha reside en que combina cuantización mixta desde BF16 (evitando la doble cuantización), un mapa de precisión por módulo y un motor de decodificación especulativa predictiva (AMQ-PD) con enrutado entre MTP verdadero (k=2) y DFlash2 (M=8). El repositorio ocupa 18,9 GB, aunque el propio autor indica que el recuento de parámetros no está verificado, por lo que no se debe inferir el tamaño exacto de los pesos ni la VRAM a partir del nombre.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (VLM) con torre de visión de 27 capas; 40 capas lineales y atención completa; MLX sobre Metal |
| Parametros totales | No disponible (el recuento no está verificado; el nombre indica 35B) |
| Parametros activos | No disponible (el nombre indica A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Convertido desde BF16; 8-bit g64 Clipped-LSQ en ViT, 4-bit g64 en lineales no MoE, 4-bit en capas MoE críticas, 3-bit en capas MoE intermedias; tablas PLE N-gram en disco con 4-bit/8-bit |
| Idiomas soportados | No disponibles en la información de Hugging Face; el autor menciona calibración multilingüe (EN/KO/código/matemáticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 17,96 GB de pesos cuantizados) + `mtp/mtp_full_8bit.safetensors` (913 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE multimodal con torre de visión de 27 capas y capas MoE (40 capas lineales con atención lineal/gated y atención completa). La cuantización AMQ 4.0-Fast se aplica directamente desde BF16 mediante ajuste de escala (Clipped-LSQ) ponderado por activaciones, calibrado con texto multilingüe y tokens de visión reales. Los metadatos de visión (`patch_embed`, `pos_embed`, `merger`, `linear_fc2`) se mantienen en BF16, mientras que los bloques ViT `qkv/proj/fc1` pasan a 8-bit g64; el resto de proyecciones y capas MoE críticas usan 4-bit g64 y las capas MoE intermedias, 3-bit g64. Las tablas PLE N-gram con 20B parámetros se resuelven mediante búsqueda en disco sin consumo de RAM (0,00 GB residentes).

Sobre el mecanismo de decodificación, el repositorio integra AMQ-PD (predictive speculative engine), que combina coalescing de expertos MoE (`SwitchGLU` con umbral de 64 a 16, deduplicando el 43,9% de las ranuras M=3 y el 67,7% de las M=8) y enrutado automático entre MTP verdadero (k=2) y DFlash2 (M=8). El autor reporta que la decodificación especulativa con `MTP k=2` y las piezas de vision alcanzan hasta 39,44 tok/s en inglés y 67,70 tok/s con DFlash2 en JSON Schema sobre una M4 de 10 núcleos. Los datos de entrenamiento del modelo base no se especifican en la información disponible.

## Capacidades

- Generación de texto y multimodal (image-text-to-text) con torre de visión completa.
- Razonamiento y matemáticas (GSM8K reportado en el README).
- Generación de código (evaluación de PPL en código y en JSON Schema).
- Capacidades de OCR, lectura de gráficos, gradientes y rejillas sobre imágenes reales.
- Decodificación especulativa con MTP verdadero (k=2) y DFlash2 (M=8).
- Enrutado de dominio automático entre motores de decodificación.
- Soporte de tokens de visión nativos (8-bit en ViT, BF16 en metadatos).
- Idiomas confirmados en las pruebas: inglés y coreano; no se enumeran otros.
- Capacidad de reducir expertos específicos para acelerar el paso de atención.

## Casos de uso

- **Aplicaciones de visión en dispositivos Apple Silicon sin GPU dedicada**: ejecutar preguntas y respuestas sobre imágenes, gráficos y OCR con la torre de visión completa de 27 capas en un Mac con 32 GB de memoria unificada, donde una cuantización a 4-bit RTN degradaría la calidad visual.
- **Análisis de documentos con OCR y gráficos**: el modelo puede extraer texto y leer tablas o gráficos en imágenes, adecuado para asistencia a desarrolladores que procesan documentación técnica en Mac.
- **Generación de JSON Schema en producción**: con DFlash2 M=8 el modelo alcanza 67,70 tok/s y una precisión de aceptación del 73,39%, útil para generar respuestas estructuradas en pipelines de datos.
- **Atención al cliente automatizada multilingüe**: con soporte de inglés y coreano en las pruebas y decodificación especulativa, puede gestionar conversaciones de chat en tiempo real con menor latencia.
- **Prototipado de agentes con tool calling**: el modelo base Qwen4-35B-A3B está orientado a agentes; esta cuantización permite probar flujos de varios pasos localmente en Apple Silicon sin depender de servidores.
- **Evaluación académica y reproducibilidad**: incluye benchmarks JSON en `benchmarks/` y scripts de evaluación (`runtime/amq4/eval_qwen4_amq4_vlm.py`), útil para investigadores que comparan esquemas de cuantización multimodal.
- **Despliegue en Mac como servicio local de VLM**: permite integrar un VLM en aplicaciones de escritorio o CLI mediante la librería MLX sin requerir infraestructura en la nube.

## Benchmarks y rendimiento

Los siguientes datos provienen del README del autor, medidos en una Apple M4 con GPU de 10 núcleos y 32 GB de memoria unificada.

| Metrica | AMQ 3.0 (mixed43) | AMQ 4.0 (quality) | AMQ 4.0-Fast (este repo) |
|---|---:|---:|---:|
| Tamano checkpoint / RAM activa solo texto | 17,33 GB / 16,00 GiB | 18,23 GB / 16,39 GiB | 17,96 GB / 16,14 GiB |
| RAM activa con torre de visión 27L | No aplica (sin visión) | 16,98 GiB | 16,73 GiB |
| PPL holdout inglés | 33,84 | 13,11 | 12,00 |
| PPL holdout coreano | 24,22 | 13,48 | 12,09 |
| PPL holdout código | 1,297 | 1,279 | 1,272 |
| PPL holdout matemáticas | 1,863 | 1,796 | 1,882 |
| OpenBookQA (150) | 84,67% | 91,33% | 90,00% |
| Chat ARC-val (80) | 95,00% | 95,00% | 92,50% |
| GSM8K (30) | 96,67% | 96,67% | 90,00% |
| VLM QA en imagen real | No aplica | 17/17 | OCR 4/4, Chart 8/8, Grad 2/2, Grid 4x4 |

| Modo / tarea (decodificación) | AMQ 4.0 (quality) | AMQ 4.0-Fast |
|---|---:|---:|
| Autorregresivo estándar (M=1) | 19,26 tok/s | 30,66 tok/s |
| MTP k=2 coreano con sort>=16 | 27,22 tok/s | 36,67 tok/s |
| MTP k=2 inglés con sort>=16 | 30,05 tok/s | 39,44 tok/s |
| DFlash2 M=8 Python LRU | 36,59 tok/s | 50,13 tok/s |
| DFlash2 M=8 Python Dijkstra | 35,21 tok/s | 51,02 tok/s |
| DFlash2 M=8 JSON Schema | 52,13 tok/s | 67,70 tok/s |

No se han publicado resultados de benchmarks adicionales fuera de los reportados en el README del repositorio.

## Requisitos de hardware

- **VRAM/memoria necesaria**: según el autor, 16,14 GiB de RAM activa solo texto y 16,73 GiB con la torre de visión cargada; el repositorio ocupa 18,9 GB en disco.
- **GPU recomendadas**: Apple Silicon M4 con GPU de 10 núcleos y 32 GB de memoria unificada (hardware de las mediciones). No hay datos para A100, H100 ni RTX 4090.
- **Compatibilidad con GPU de consumo**: el modelo está empaquetado con la librería MLX, por lo que su uso previsto es Apple Silicon; no se indica compatibilidad con GPU CUDA.
- **Opciones de despliegue**: MLX (formato safetensors y scripts en `runtime/amq4/`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: entre 30,66 tok/s en autorregresivo y hasta 67,70 tok/s con DFlash2 en JSON Schema según el README.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AMQ4-Fast-VLM | No disponible (35B-A3B según el nombre) | No disponible | 30,66-67,70 tok/s en M4; OpenBookQA 90%; GSM8K 90% | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen4-35B-A3B (base, BF16) | 35B totales, 3B activos según el nombre | No disponible | No disponible | No disponible en esta ficha | No disponible |
| AMQ 4.0 (quality) | No disponible | No disponible | 19,26-52,13 tok/s | Apache 2.0 (según el repositorio) | No disponible (variante del mismo autor) |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- **Recuento de parámetros no verificado**: el autor indica explícitamente que las cifras 35B-A3B del nombre no están verificadas; no deben usarse para dimensionar memoria o hardware.
- **Alcance limitado**: el modelo está empaquetado para Apple Silicon con la librería MLX; no se documenta soporte para CUDA, vLLM, llama.cpp u otras plataformas.
- **Riesgo de alucinación**: al tratarse de una cuantización mixta con capas MoE a 3-bit, la precisión puede degradarse en dominios no calibrados; las pruebas de PPL se realizaron sobre un conjunto limitado.
- **Idiomas**: solo se documentan inglés y coreano en las pruebas; el resto de idiomas no está verificado.
- **Datos del modelo base**: no se especifican datos de entrenamiento, RLHF, contexto máximo ni sesgos conocidos.
- **Licencia**: Apache 2.0 permite uso comercial, pero no se detallan obligaciones adicionales ni términos del modelo base Qwen4.
- **Benchmarks maduros**: las evaluaciones se hicieron con muestras pequeñas (GSM8K 30, ARC-val 80, OpenBookQA 150), por lo que los porcentajes tienen alta varianza y no deben considerarse definitivos.
- **Estado del repositorio**: 0 descargas y 0 likes en el momento de la consulta; es un lanzamiento reciente y no validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sepsy070716/Qwen4-35B-A3B-AMQ4-Fast-VLM
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
