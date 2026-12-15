# Rin1101/Qwen3-Next-80B-A3B-Instruct-ReBF

## Resumen

Qwen3-Next-80B-A3B-Instruct-ReBF es un paquete de pesos re-codificados sin pérdida del modelo Qwen3-Next-80B-A3B-Instruct de Alibaba Qwen, publicado por el usuario Rin1101. No es un modelo nuevo ni un ajuste fino: los pesos BF16 originales (162,68 GB) se almacenan en un formato propio llamado ReBF que reduce el tamaño en disco a 120,16 GB y permite ejecutar el modelo completo con un presupuesto de memoria muy inferior al tamaño de los pesos, leyendo los expertos del MoE desde disco a medida que cada token los necesita.

La relevancia principal es técnica: demuestra que un MoE de 80B parámetros totales con 3B activos puede ejecutarse en un Mac mini de 16 GB de RAM sin cuantización, sin destilar y sin eliminar expertos, a costa de una velocidad baja (1,98 tok/s en modo exacto). Requiere un motor de ejecución propio (ReBF) que no es compatible con llama.cpp, Ollama ni mlx-lm estándar, y cuyo runtime para Apple Silicon aún no está publicado; existe una vista previa para CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen3-Next), pesos re-codificados en formato ReBF |
| Parametros totales | 80B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | 3B (según el nombre del modelo base; recuento sin verificar) |
| Longitud de contexto | 32.128 tokens probados en el paquete ReBF; contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | No es cuantización: BF16 sin pérdida re-codificado; el motor admite modo exacto y modo rápido |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors con codificación ReBF (no GGUF, no cargable con transformers ni mlx-lm estándar) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-Next-80B-A3B-Instruct, un transformer con mezcla de expertos (MoE) de 80B parámetros totales y 3B activos por token. Este repositorio no entrena ni modifica el modelo: re-codifica los pesos BF16 originales con el formato ReBF, que comprime la representación en disco (de 162,68 GB a 120,16 GB) sin descartar bits. La verificación de conformidad comprobó 75.264 matrices de expertos contra sus bytes originales.

La innovación clave es de sistema, no de entrenamiento: el motor ReBF calcula directamente sobre los pesos empaquetados y carga desde disco solo los expertos que cada token requiere (entre 24 y 189 expertos leídos por token según el presupuesto de memoria). Esto permite ejecutar el modelo completo con presupuestos de memoria de 9,5 a 50 GB, manteniendo la misma salida de texto en todos los casos (digest de tokens idéntico entre configuraciones). No se dispone de datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y matemáticas: heredados del modelo base Qwen3-Next-80B-A3B-Instruct, aunque no se detallan en la información disponible.
- Generación de código: capacidad esperable del modelo base, no documentada explícitamente en este paquete.
- Procesamiento de prompts largos: se probaron prompts de 32.128 tokens con recuperación correcta de una frase oculta en el contexto.
- Ejecución con presupuesto de memoria configurable (`--memory-gb`) y modo exacto o rápido.
- Servidor local compatible con la API de Ollama y la API de chat de OpenAI (puerto 11434).
- No dispone de visión, audio ni tool calling documentados en la información proporcionada.

## Casos de uso

- Inferencia de modelos MoE grandes en hardware con poca memoria: ejecutar el modelo completo de 80B en un Mac mini de 16 GB o en una GPU de 12 GB (RTX 5070 Ti Laptop) sin cuantizar, útil para investigación que requiere pesos BF16 exactos.
- Validación de reproducibilidad numérica: comparar salidas del motor ReBF en modo exacto contra mlx-lm estándar para verificar que la re-codificación es sin pérdida en la práctica.
- Procesamiento de documentos largos en local: con 32K tokens de contexto probados y 44 GB de presupuesto, analizar prompts extensos (por ejemplo, búsqueda de información en contratos o informes) sin salir del equipo.
- Servidor de chat compatible con OpenAI en estaciones de trabajo Apple Silicon: el servidor ReBF expone la API de chat de OpenAI en el puerto 11434, lo que permite conectar clientes existentes apuntando a esa dirección.
- Experimentación con arquitecturas de compresión sin pérdida: el paquete sirve como referencia para estudiar el compromiso entre presupuesto de memoria, expertos leídos por token y velocidad (de 24 a 189 expertos por token según el caso).
- Despliegue en entornos con almacenamiento rápido y RAM limitada: con 121 GB de disco y lectura de expertos bajo demanda, es viable en máquinas con SSD NVMe donde el modelo no cabe en memoria.
- Benchmarking de motores de inferencia: las cifras medidas (1,98 a 16,79 tok/s según máquina y presupuesto) permiten comparar el rendimiento del motor ReBF frente a alternativas cuantizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de velocidad de inferencia:

| Máquina | Presupuesto de memoria | Modo exacto | Modo rápido | Expertos leídos por token |
|---|---|---|---|---|
| Apple M6, 16 GB (Mac mini) | 9,5 GB | 1,98 tok/s | 2,38 tok/s | 189 |
| Apple M5 Pro, 64 GB | 10 GB | 5,46 tok/s | 6,77 tok/s | 180 |
| Apple M5 Pro, 64 GB | 20 GB | 7,62 tok/s | 10,16 tok/s | 88 |
| Apple M5 Pro, 64 GB | 30 GB | 9,11 tok/s | 13,12 tok/s | 52 |
| Apple M5 Pro, 64 GB | 40 GB | 10,07 tok/s | 15,27 tok/s | 35 |
| Apple M5 Pro, 64 GB | 50 GB | 10,70 tok/s | 16,79 tok/s | 24 |
| RTX 5090 (32 GB), ReBF-CUDA | no indicado | 15,6 tok/s | no indicado | no indicado |
| RTX 5070 Ti Laptop (12 GB), ReBF-CUDA | no indicado | 4,6 tok/s | no indicado | no indicado |

Medición con ocho prompts de 160 tokens, decodificación greedy, el 11 de diciembre de 2026. La salida de texto es idéntica en las seis filas de Apple Silicon (digest exacto `7c0bd4ea2bfca112`, rápido `5313327eb322484d`). Sin swap en ninguna ejecución. Prompts largos en M5 Pro: 32.128 tokens leídos en 69 s con 44 GB de presupuesto y 16.121 tokens en 86 s con 10 GB.

## Requisitos de hardware

- Disco: 121 GB de espacio libre para el paquete de pesos (120,16 GB en disco).
- Memoria: presupuesto configurable desde 9,5 GB (probado en un Mac mini de 16 GB, dejando margen para el sistema); probado hasta 50 GB en un M5 Pro de 64 GB.
- Apple Silicon: probado en Apple M6 (16 GB) y Apple M5 Pro (64 GB); requiere Python 3.11 o superior, mlx 0.32.3 y mlx-lm en un commit concreto (3c5fda5c).
- NVIDIA: vista previa ReBF-CUDA probada en RTX 5090 (32 GB) a 15,6 tok/s y RTX 5070 Ti Laptop (12 GB) a 4,6 tok/s; no es bit-idéntica al motor de Apple.
- Consumer GPU: cabe en una RTX 5070 Ti Laptop de 12 GB mediante ReBF-CUDA, con lectura de expertos desde disco.
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI; requiere el motor ReBF (servidor local con API de Ollama y de OpenAI) o ReBF-CUDA en NVIDIA.
- Latencia y throughput: de 1,98 tok/s (M6, 16 GB, modo exacto) a 16,79 tok/s (M5 Pro, 50 GB, modo rápido). La lectura de prompts largos es lenta: 32.128 tokens en 69 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Next-80B-A3B-Instruct-ReBF (este) | 80B totales / 3B activos | 32K probados | 1,98-16,79 tok/s en Apple Silicon; 4,6-15,6 tok/s en CUDA | Apache-2.0 | Paquete de pesos; runtime Apple pendiente, CUDA en vista previa |
| Qwen/Qwen3-Next-80B-A3B-Instruct (base) | 80B totales / 3B activos | No disponible en la información | No disponible | Apache-2.0 | Pesos BF16 estándar; requiere memoria para el modelo completo o cuantización |
| Qwen4-35B-A3B-ReBF (mismo autor) | 35B totales / 3B activos (según nombre) | No disponible | No disponible | No disponible | Otro paquete ReBF del mismo autor |

La comparación de rendimiento de calidad frente a alternativas no está disponible: no hay benchmarks publicados en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: es el modelo de Qwen re-codificado; cualquier sesgo o limitación del base aplica igual.
- Riesgo de alucinación: no evaluado en la información proporcionada; es una característica esperable de modelos de lenguaje de este tamaño.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- Licencia Apache-2.0, igual que el modelo original; no hay restricciones comerciales adicionales conocidas en la información proporcionada.
- El runtime para Apple Silicon no está publicado: las instrucciones del README son un registro de cómo se midieron las cifras, no un procedimiento ejecutable hoy.
- El motor ReBF-CUDA es una vista previa y no produce salidas bit-idénticas al motor de Apple.
- No es cargable con transformers, mlx-lm estándar, llama.cpp ni Ollama; un programa escrito para Ollama debe apuntar a la dirección del servidor ReBF.
- La velocidad es muy baja comparada con builds cuantizados (1,98 tok/s en un Mac mini de 16 GB); el modo rápido puede divergir del texto de mlx-lm estándar cuando dos tokens están casi empatados.
- El contexto máximo probado es de 32.128 tokens; no se probaron secuencias más largas ni prompts largos en la máquina de 16 GB.
- El recuento de parámetros del repositorio no está verificado; no se deben inferir tamaños de pesos o VRAM a partir de él.
- El paquete se creó el 12 de diciembre de 2026 en una máquina Linux alquilada con RTX 5090; el conversor ReBF no está disponible públicamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rin1101/Qwen3-Next-80B-A3B-Instruct-ReBF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Runtime CUDA (vista previa): https://huggingface.co/Rin1101/ReBF-CUDA
- Repositorio ReBF (motor y scripts de medición): https://huggingface.co/Rin1101/ReBF
- Otro paquete del mismo autor: https://huggingface.co/Rin1101/Qwen4-35B-A3B-ReBF
- Figura del repositorio: https://huggingface.co/Rin1101/Qwen3-Next-80B-A3B-Instruct-ReBF/resolve/main/figures/model-larger-than-memory.png
