# pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-8bit

## Resumen

Qwen3.5-9B-DeltaSoftmax-MLX-8bit es una variante experimental del modelo Qwen3.5-9B de Qwen (Alibaba), adaptada por el investigador Ping Guo (pgg3) para ejecutarse en Apple Silicon mediante MLX. La modificacion principal es la sustitucion del mecanismo de atencion estandar por Delta-Softmax Attention, una tecnica descrita en el paper arXiv:2612.20844 que combina borrado selectivo de claves (key-selective erasure) con un cache paginado de memoria constante.

El modelo mantiene el backbone de Qwen3.5-9B cuantizado en 8 bits afines (group_size=64), mientras que preserva en FP32 los 120 tensores `erase_kernel` responsables del mecanismo de borrado. Segun la model card, el runtime Metal personalizado mantiene un consumo de cache de 0.0 B/token en todo el rango de 4K a 262K tokens, lo que elimina el crecimiento lineal de memoria asociado a la atencion estandar.

Es relevante porque propone una via practica para contextos largos sin el coste de memoria habitual de KV cache, con un peso total de 8.99 GiB que cabe en Macs de 24 GB o mas. Es un artefacto de investigacion (0 descargas, 0 likes en el momento de la consulta) orientado a reproducir resultados del paper, no a despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Delta-Softmax Attention (mecanismo de borrado selectivo de claves sobre Qwen3.5-9B) |
| Parametros totales | No disponible (el recuento no esta verificado; el repo pesa 9.7 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 262K tokens (rango evaluado 4K-262K) |
| Tipos de cuantizacion | 8-bit affine (group_size=64), 8.59 bpw; tensores `erase_kernel` en FP32; existe build MLX 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y sustituye la atencion softmax estandar por Delta-Softmax Attention. Segun la model card y el paper citado (arXiv:2612.20844), el mecanismo se basa en un "thresholded cosine spherical-cap erasure" que permite borrar selectivamente claves persistentes con decaimiento cero, manteniendo hechos relevantes en memoria mientras se descartan claves obsoletas. La implementacion incluye un shader Metal SIMDgroup personalizado (`mx.fast.metal_kernel`) y un `DeltaSoftmaxPagedCache` que, segun el autor, sostiene 0.0 B/token de cache entre 4K y 262K tokens.

La cuantizacion es mixta: el backbone Qwen3.5-9B se cuantiza en 8 bits afines con `group_size=64` (8.59 bits por peso), pero los 120 tensores `erase_kernel` se conservan en FP32 para preservar la precision del mecanismo de borrado. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; el modelo hereda el entrenamiento del Qwen3.5-9B base y solo modifica la atencion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`).
- Razonamiento y generacion de codigo heredados del backbone Qwen3.5-9B.
- Contexto largo de hasta 262K tokens con memoria de cache constante (0.0 B/token segun el autor).
- Recuperacion de hechos persistentes a largo plazo mediante el mecanismo de borrado selectivo de claves.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo thinking, vision o audio no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en local: el modelo puede procesar hasta 262K tokens con cache de memoria constante, lo que permite resumir o consultar contratos, informes o libros completos en un Mac de 24 GB sin que el consumo de KV cache crezca con la longitud.
- Reproduccion de investigacion sobre atencion: investigadores que quieran validar los resultados del paper arXiv:2612.20844 pueden ejecutar el modelo con `mlx-lm` y comparar el comportamiento de Delta-Softmax frente a softmax estandar en tareas de recall a largo plazo.
- Asistente de codigo en Apple Silicon: al heredar el backbone Qwen3.5-9B, puede usarse para autocompletado y explicacion de codigo en entornos locales de desarrollo en macOS, aprovechando la cuantizacion 8-bit para caber en memoria unificada.
- Chat multi-turno con historial largo: conversaciones donde el usuario necesita referirse a turnos muy anteriores (soporte tecnico, tutoria) se benefician del mecanismo de erasure que preserva hechos persistentes con decaimiento cero.
- Procesamiento de logs o trazas de sistema: analisis de ficheros de log de cientos de miles de tokens en una sola pasada, sin truncar, gracias al contexto de 262K.
- Evaluacion comparativa de cuantizaciones: el autor publica builds 4-bit y 8-bit, lo que permite medir el impacto de la precision en el mecanismo de erasure en un mismo hardware.
- Prototipado de agentes con memoria a largo plazo: el cache paginado con borrado selectivo sirve como banco de pruebas para disenos de memoria persistente en agentes conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de memoria (0.0 B/token de cache entre 4K y 262K tokens) y de tamano (8.99 GiB de pesos, 8.59 bpw), sin tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8.99 GiB de pesos en 8-bit; la model card indica que esta pensado para Macs de 24 GB o mas.
- GPU recomendadas: Apple Silicon (M-series) con Metal; no esta disenado para CUDA.
- Cabe en GPU consumer: si, en Macs Apple Silicon de 24 GB o superiores (memoria unificada). No aplica a GPUs NVIDIA consumer porque el runtime es MLX/Metal.
- Opciones de despliegue: `mlx-lm` (rama `feat/delta-softmax-qwen35` del fork de pgg3, instalable via `pip install "git+https://github.com/pgg3/mlx-lm.git@feat/delta-softmax-qwen35"`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-DeltaSoftmax-MLX-8bit (este) | No disponible (repo 9.7 GB) | 262K | 8-bit MLX (8.59 bpw) | Apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-9B (base) | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |
| pgg3/Qwen3.5-9B-DeltaSoftmax (FP32) | No disponible | 262K | FP32 (modulo 130 MB) | Apache-2.0 | Hugging Face |
| pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-4bit | No disponible | 262K | 4-bit MLX | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo proyecto porque no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.
- La rama de `mlx-lm` necesaria para cargarlo no esta fusionada en PyPI; hay que instalar desde un fork, lo que anade riesgo de mantenimiento.
- Dependencia exclusiva de Apple Silicon y Metal: no es portable a CUDA ni a CPU convencional sin reimplementar el shader y el cache paginado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al heredar el backbone Qwen3.5-9B, comparte los riesgos del modelo base, pero no se documentan evaluaciones especificas.
- Limitaciones de contexto o idioma: el contexto maximo documentado es 262K, pero no se detalla el comportamiento mas alla ni la cobertura linguistica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y el paper pueden imponer condiciones adicionales no detalladas en la informacion disponible.
- Caveats para produccion: la cuantizacion mixta preserva los tensores `erase_kernel` en FP32, pero no se documenta el impacto de la cuantizacion 8-bit del backbone en la calidad de recuperacion a largo plazo; el rendimiento del mecanismo de erasure en dominios fuera del evaluado en el paper no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modulo FP32 DeltaSoftmax: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax
- Build MLX 4-bit: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-4bit
- Paper: https://arxiv.org/abs/2612.20844
- Pagina de proyecto interactiva: https://papers.guo-ping.com/delta-softmax/
- Repositorio GitHub: https://github.com/pgg3/delta-softmax
- Fork de mlx-lm con soporte Delta-Softmax: https://github.com/pgg3/mlx-lm/tree/feat/delta-softmax-qwen35
