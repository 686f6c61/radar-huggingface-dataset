# TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Ultra-4.60bpw

## Resumen

DeepSeek-V4.1-Flash-1214-TFQ-Ultra-4.60bpw es un checkpoint cuantizado del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por TensorFold. Se trata de una cuantización de precisión mixta (TFQ v6, formato TFP6 con enteros con signo nativos de 8 bits y transformada de Hadamard) que reduce el peso medio a 4,6000 bits por peso (bpw) manteniendo intactos todos los componentes no-MoE del modelo original (atención CSA2/SWA, indexadores dispersos, expertos compartidos en FP8, Hyper-Connections, tablas Engram, embeddings, LM head, torre de visión y drafter DSpark MTP).

El modelo base es un transformer MoE con 40 capas, 384 expertos enrutados con top-6 y 1 experto compartido en FP8, atención CSA2/SWA con indexadores dispersos, 4 flujos de Hyper-Connections y tablas Engram en las capas L01 y L14. La cuantización está pensada para despliegue en Apple Silicon (Metal 4) y CUDA, con un footprint residente en GPU de 308,9 GiB y un bitrate exacto de 4,6000 bpw en los tensores MoE enrutados.

Su relevancia radica en que permite ejecutar un modelo de escala muy grande en hardware de consumo de gama alta (M5 Ultra de 512 GiB) con una pérdida de calidad medida muy baja: KL determinista de 0,0228 y 96,34 % de Top-1 frente al checkpoint oficial en evaluación FP64 de vocabulario completo sobre 49.104 tokens retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con atención CSA2/SWA e indexadores dispersos, 4-stream Hyper-Connections, tablas Engram L01/L14, torre de visión y drafter DSpark MTP de 3 capas |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible (MoE con 384 expertos enrutados top-6 + 1 experto compartido FP8; número de parámetros activos no publicado) |
| Longitud de contexto | no disponible en la model card (la evaluación de rendimiento usa --context 32768) |
| Tipos de cuantizacion | TFQ v6 / TFP6 (zero-LUT, int8 con signo nativo, FLAG_A8_HADAMARD), 4,6000 bpw en MoE enrutado (4,6111 bpw en disco); componentes no-MoE sin cuantizar (FP8/BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (shards .tffp6 para MoE enrutado; 40/40 shards verificados con XXH64) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo base DeepSeek-V4.1-Flash-1214. La arquitectura del base combina 40 capas con 384 expertos MoE enrutados (top-6) más un experto compartido en FP8, atención CSA2/SWA con indexadores dispersos, 4 flujos de Hyper-Connections, tablas Engram en las capas L01 y L14, una torre de visión (el pipeline es image-text-to-text) y un drafter DSpark MTP de 3 capas para decodificación especulativa.

El proceso de cuantización emplea calibración LDLQ-H secuencial en dos etapas sobre 40 capas, con Hessianos por experto ponderados por w² calibrados sobre 196.608 tokens equilibrados en cuatro dominios (code, math, prose, chat), más MCKP temperado por el Jacobiano de SwiGLU con tasas entre 3,5 y 6,0 bpw (capas L00/L01/L38/L39 a 5,00 bpw y L02-L37 a 4,56 bpw). Se aplican opciones de pulido (--polish, --polish-su, --polish-sv, --scale-search, --share-su-groups, --a8). El SNR MoE por capa en las 40 capas tiene mínimo 23,49 dB, mediana 32,45 dB, media 33,22 dB y máximo 46,66 dB. Los componentes no-MoE se mantienen sin tocar respecto a la release oficial.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline image-text-to-text).
- Procesamiento de imagen y texto combinados gracias a la torre de visión del modelo base.
- Razonamiento y matemáticas (el modelo base se evalúa en dominios code, math, prose y chat; el checkpoint incluye modo sin-thinking configurable en la evaluación).
- Generación de código.
- Decodificación especulativa mediante el drafter DSpark MTP de 3 capas incluido en el checkpoint.
- Ejecución nativa en Apple Silicon (Metal 4 + NAX) y en CUDA.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones Apple Silicon de gama alta: el checkpoint está optimizado para Metal 4 y cabe en un M5 Ultra de 512 GiB con 308,9 GiB residentes, permitiendo inferencia local de un modelo MoE de gran escala sin depender de la nube.
- Asistentes conversacionales con contexto largo: la evaluación usa --context 32768 y el prefill sostiene 2.564,9 tok/s a 25k tokens, adecuado para chats multi-turno con documentos extensos.
- Generación de código en pipelines internos: el dominio code muestra KL de 0,01357 y Top-1 del 97,39 % en la configuración A16, con throughput de decodificación de 115-117 tok/s en M5 Ultra.
- Razonamiento matemático asistido: KL de 0,01644 y Top-1 del 97,84 % en math (A16), con 110,87 tok/s de decodificación en modo Turbo Warm.
- Análisis de imágenes con descripción textual: el pipeline image-text-to-text y la torre de visión intacta permiten tareas de visión-lenguaje.
- Servicio de inferencia con presupuesto de memoria ajustado: los shards Engram (model-00047/48) se streamean desde disco sin ocupar VRAM, lo que reduce el footprint en GPU a 308,9 GiB frente al tamaño total del repo de 534,8 GB.
- Evaluación comparativa de cuantizaciones: el checkpoint incluye métricas KL deterministas en FP64 que permiten auditar la pérdida de calidad frente al modelo oficial antes de adoptarlo en producción.

## Benchmarks y rendimiento

Evaluación de calidad determinista en FP64 de vocabulario completo sobre 49.104 tokens retenidos (48 × 1024 secuencias, 12.276 tokens por dominio):

| Perfil | KL global | Top-1 | Top-5 | PPL (Base -> TFQ6) | Delta PPL |
|---|---:|---:|---:|---:|---:|
| TFQ6 A16 (FP8 denso nativo + head BF16) | 0,022781 | 96,342 % | 99,912 % | 2,8082 -> 2,8062 | -0,073 % |
| TFQ6 A8 (FP8 denso nativo + head BF16) | 0,023178 | 96,188 % | 99,902 % | 2,8082 -> 2,8052 | -0,107 % |
| Metal 4 All-Q5 denso + head Q5 | 0,036786 | 95,151 % | 99,857 % | 2,8082 -> 2,8314 | +0,826 % |
| Metal 4 Turbo por defecto | 0,046771 | 94,563 % | 99,760 % | 2,8082 -> 2,8456 | +1,330 % |

Rendimiento en Apple M5 Ultra (80 núcleos, 512 GiB), Metal 4 nativo, contexto 32768, temperatura 0,0:

| Modo | Decode 4-dominios (tok/s) | 1-Row Verify |
|---|---:|---:|
| Turbo por defecto (warm) | 94,52 | 17,0 ms |
| Turbo por defecto (cold) | 93,25 | 17,0 ms |
| All-Q5 denso (cold) | 90,59 | 17,2 ms |
| FP8 denso nativo (cold) | 86,82 | 18,9 ms |
| Solo baseline (sin drafts) | 57,33 | 17,0 ms |

Prefill en frío (Metal 4 NAX): TTFT de 0,996 s a 1.037 tokens (1.041,5 tok/s), 1,456 s a 2.060 tokens (1.414,6 tok/s), 3,639 s a 8.216 tokens (2.257,6 tok/s), 6,609 s a 16.424 tokens (2.485,3 tok/s) y 9,781 s a 25.088 tokens (2.564,9 tok/s).

## Requisitos de hardware

- VRAM estimada: 308,9 GiB residentes en GPU (291,80 GiB de MoE enrutado .tffp6 + 17,17 GiB de componentes no-MoE y DSpark sin tocar). Los shards Engram model-00047/48 se streamean desde disco sin ocupar GPU.
- GPU recomendadas: Apple M5 Ultra de 512 GiB (plataforma de referencia con Metal 4 + NAX); no se publican requisitos para CUDA más allá de la etiqueta cuda del repo.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090, etc.) por el footprint de 308,9 GiB; requiere hardware de gama alta con memoria unificada o agregada de gran capacidad.
- Opciones de despliegue: servidor nativo TensorFold (tensorfold-dsv41) con Metal 4 + NAX y runtime Wave 16; el repo indica inference: false para el pipeline estándar de Hugging Face. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en M5 Ultra, decode de 94,52 tok/s (media ponderada de 4 dominios, Turbo warm) y TTFT de 0,996 s para ~1k tokens; prefill en frío de hasta 2.564,9 tok/s a 25k tokens.
- Tamaño del repo: 534,8 GB (40 shards verificados con XXH64).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs base) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-TFQ-Ultra-4.60bpw (este) | no disponible (MoE 384 expertos top-6) | no disponible (evaluado a 32768) | 0,0228 KL, 96,34 % Top-1 (A16) | MIT | Hugging Face, 191 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | referencia (KL 0) | no disponible | Hugging Face |
| Metal 4 All-Q5 denso + head Q5 (mismo checkpoint, otro perfil) | mismos pesos | mismo | 0,0368 KL, 95,15 % Top-1 | MIT | mismo repo |
| Metal 4 Turbo por defecto (mismo checkpoint, otro perfil) | mismos pesos | mismo | 0,0468 KL, 94,56 % Top-1 | MIT | mismo repo |

No se dispone de datos de otros modelos de la misma categoría (mismo tamaño o misma tarea) en la información proporcionada; la comparativa se limita a los perfiles de ejecución del propio checkpoint y al modelo base.

## Limitaciones y advertencias

- El recuento de parámetros del repo no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- El repo marca inference: false para el pipeline estándar de Hugging Face; la ejecución requiere el runtime específico TensorFold (tensorfold-dsv41), no herramientas estándar como vLLM o llama.cpp.
- El footprint residente de 308,9 GiB excluye los shards Engram model-00047/48, que deben streamearse desde disco; sin acceso a disco rápido el rendimiento puede degradarse.
- La evaluación de calidad se realizó sobre 49.104 tokens retenidos en cuatro dominios; no hay benchmarks públicos tipo MMLU, HumanEval o GSM8K en la información disponible.
- Los idiomas soportados no están declarados; no hay garantía documentada de cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la model card; deben evaluarse por cuenta propia antes de uso en producción.
- Licencia MIT en el checkpoint cuantizado; las condiciones de la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 no se detallan en la información proporcionada y conviene verificarlas antes de uso comercial.
- El rendimiento medido corresponde a Apple M5 Ultra con Metal 4; no hay cifras publicadas para CUDA.

## Enlaces

- Hugging Face (checkpoint cuantizado): https://huggingface.co/TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Ultra-4.60bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Licencia MIT del repo: https://huggingface.co/TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Ultra-4.60bpw/blob/main/LICENSE
