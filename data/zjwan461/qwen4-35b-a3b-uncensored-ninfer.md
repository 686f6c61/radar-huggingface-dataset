# zjwan461/Qwen4-35B-A3B-Uncensored-NInfer

## Resumen

Qwen4-35B-A3B-Uncensored-NInfer es un artefacto de inferencia publicado por el usuario zjwan461 que empaqueta el modelo Qwen4-35B-A3B Uncensored de AtomicChat en el contenedor propietario `.ninfer` (formato v3) del motor NInfer. No es un modelo entrenado desde cero: el repositorio solo reescribe el contenedor a partir de los pesos GGUF de la release no censurada (`AD-IQ4_XS`) y de sus componentes auxiliares (tabla n-gram/PLE en Q8_0, cabeza MTP y torre de visión BF16). El modelo subyacente es un transformer híbrido de la familia Flash-Next con 40 capas, dimensión oculta 2048 y arquitectura MoE de 256 expertos enrutados con top-8 y anchura 512.

La relevancia de esta ficha es doble: por un lado documenta un modelo multimodal (image-text-to-text) con decodificación especulativa MTP y atención híbrida; por otro, advierte de que el artefacto solo es legible por NInfer y no por transformers, vLLM, sglang ni llama.cpp, lo que limita drásticamente su portabilidad. El repositorio ocupa 45,25 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4ExpForCausalLM` (familia Flash-Next), transformer híbrido MoE con atención GDN/QSA, hyper-connections y cabeza MTP |
| Parametros totales | 35B (denominación del modelo); no se detalla el desglose exacto en la información disponible |
| Parametros activos | 3B (denominación A3B); 256 expertos enrutados, top-8, anchura 512, anchura compartida 512 |
| Longitud de contexto | Hasta 262.144 tokens configurados en `ninfer-serve` (`--max-context 262144`); validado con KV int8 de 32.768 tokens en RTX 4080 SUPER |
| Tipos de cuantizacion | IQ4_XS (expertos), Q4_K (down), Q8_0/Q5_K (proyecciones), BF16 (router y torre de visión), Q8_0 (tabla PLE) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.ninfer` v3 (un único archivo de 45.246.764.800 B); no compatible con GGUF, safetensors ni otros formatos en tiempo de ejecución |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 40 capas con dimensión oculta 2048, 16 cabezas de atención y 2 cabezas KV. Incorpora mecanismos de atención GDN (16x128 y 32x128), QSA con indexador 4x128 y presupuesto 2048, hyper-connections de 4 flujos con low-rank 256, y un bloque MTP adicional (bloque 41) para decodificación especulativa. La torre de visión tiene 27 capas de dimensión 1152, patch 16 y merge 2 (`qwen3vl_merger`) en BF16. La tabla PLE n-gram contiene 160.003.584 filas x 128 en Q8_0.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La release base de AtomicChat es una versión "uncensored" obtenida mediante abliteration, según las etiquetas del repositorio. La conversión a `.ninfer` se realizó con la receta `qwen3_8_flash_next_gguf` y validó 19 campos de cabecera; el artefacto sustituye la tabla PLE Q4_1 de la release original por la tabla Q8_0 del mismo modelo no censurado, porque el motor NInfer no soporta Q4_1.

## Capacidades

- Generación de texto autoregresiva con decodificación especulativa MTP (hasta 7 borradores por ronda).
- Comprensión de imágenes (image-text-to-text) mediante torre de visión de 27 capas; validado con imágenes de círculo rojo y texto "QWEN 42".
- Razonamiento y generación de código: no se documentan evaluaciones específicas en la información disponible.
- Soporte multilingüe: no disponible.
- Tool calling / function calling: no documentado en la información disponible.
- Modo de razonamiento extendido (etiquetas think): no documentado.
- Contexto largo: configurable hasta 262.144 tokens, con KV en int8 y gestión automática de capacidad.

## Casos de uso

- Inferencia multimodal en local con GPU de consumo: el artefacto cabe en una RTX 4080 SUPER (32 GB) con pesos en 21,9 GiB y KV int8 de 32.768 tokens, lo que permite desplegar un modelo de 35B MoE con visión en un equipo de escritorio.
- Procesamiento de documentos con imágenes: la combinación de contexto largo (hasta 262.144 tokens) y torre de visión permite extraer texto de capturas, diagramas o formularios en un único pase.
- Generación de texto de alta velocidad en producción: con MTP por defecto se midieron 221,1 tok/s en RTX 4080 SUPER y 189,0 tok/s en H20 MIG, adecuado para servicios interactivos de baja latencia.
- Asistentes conversacionales multi-turno: el contexto de 262.144 tokens y la concurrencia de 2 peticiones (`--max-concurrency 2`) permiten mantener historiales largos sin truncar.
- Investigación sobre modelos no censurados: la variante abliterated permite estudiar el comportamiento del modelo sin filtros de seguridad, útil en evaluación de sesgos y alineamiento.
- Experimentación con decodificación especulativa: la cabeza MTP integrada y los parámetros `--draft-tokens`, `--draft-min-p` y `--adaptive-mtp` permiten medir tasas de aceptación (49,3 % con 3 borradores, 63,2 % con 2) y ajustar el compromiso latencia/throughput.
- Prototipado de pipelines de visión-lenguaje en Windows con CUDA: el repositorio `ninfer-windows` ofrece builds sm86/sm89/sm120a para GPUs NVIDIA consumer y de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de inferencia del propio autor:

| Prueba | H20 MIG (78 SMs) | RTX 4080 SUPER (32 GB, sm89) |
|---|---|---|
| Carga de pesos | 20,2 GiB, motor listo en 34,5 s | 21,9 GiB (4,4 s), motor listo en 15,4 s; runtime 3,40 GiB |
| Texto, `--spec none` | "The capital of France is" → "Paris."; 189,0 tok/s | 179,9 tok/s (respuesta de 256 tokens); 147,8 tok/s (respuesta de 64 tokens) |
| MTP, `--draft-tokens 3` | 69/34 aceptados, 49,3 %, 2,48 tok/ronda | 69/34 aceptados, 49,3 %, 2,48 tok/ronda; 188,5 tok/s |
| MTP por defecto (2 borradores) | No medido | 127/201 aceptados, 63,2 %, 221,1 tok/s |
| MTP, `--draft-tokens 7 --draft-min-p 0.6 --adaptive-mtp` | No medido | 331/677 aceptados, 48,9 %, 196,0–204,7 tok/s |
| Visión, `--vision` | Círculo rojo → "Red circle."; etapa de visión 53,3 ms; 178,9 tok/s | "QWEN 42" → "QWEN 42"; 267,7 tok/s (MTP por defecto) |

Las tres respuestas de 256 tokens fueron idénticas byte a byte entre ejecuciones.

## Requisitos de hardware

- VRAM estimada: 20,2–21,9 GiB para pesos en el contenedor IQ4_XS; añadir 3,40 GiB de runtime y KV int8 (32.768 tokens en la configuración medida).
- GPU validadas: H20 MIG (78 SMs) y RTX 4080 SUPER (32 GB, sm89).
- GPUs recomendadas: cualquier NVIDIA con al menos 24–32 GB de VRAM; los builds disponibles cubren sm86, sm89, sm90 y sm120a.
- Cabe en GPU de consumo: sí, en RTX 4080 SUPER (32 GB); no se documenta en tarjetas de 24 GB.
- Opciones de despliegue: exclusivamente NInfer (`ninfer.exe` / `ninfer-serve.exe`). No es compatible con vLLM, llama.cpp, Ollama, TGI, sglang ni transformers.
- Latencia y throughput: 221,1 tok/s en RTX 4080 SUPER con MTP por defecto (respuesta de 256 tokens); 189,0 tok/s en H20 MIG sin especulación; etapa de visión de 53,3 ms.
- Configuración recomendada: `--vision --max-context 262144 --kv-capacity auto --max-concurrency 2 --kv-dtype int8 --ngram-residency ram --expert-residency device`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NInfer (este) | 35B totales / 3B activos | Hasta 262.144 tokens | Apache-2.0 | Solo motor NInfer, Windows/CUDA |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (base) | 35B totales / 3B activos | No disponible | Apache-2.0 | GGUF, compatible con llama.cpp y motores GGUF |
| Qwen/Qwen4-35B-A3B (modelo original) | 35B totales / 3B activos | No disponible | Apache-2.0 | Pesos originales, ecosistema transformers/vLLM |

La diferencia clave frente a la release GGUF base es el formato de contenedor y la sustitución de la tabla PLE Q4_1 por Q8_0; el modelo subyacente es el mismo. Frente al modelo original de Qwen, la variante de AtomicChat aplica abliteration para eliminar filtros de seguridad.

## Limitaciones y advertencias

- Portabilidad nula: el contenedor `.ninfer` solo lo lee el motor NInfer; no se puede cargar en transformers, vLLM, sglang ni llama.cpp.
- Modelo no censurado: la abliteration elimina los filtros de seguridad del modelo original, lo que incrementa el riesgo de generar contenido dañino o inapropiado en producción sin salvaguardas adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede producir contenido plausible pero incorrecto.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe sin evaluación previa.
- Contexto largo no validado al máximo: la configuración admite 262.144 tokens, pero las mediciones publicadas solo cubren 32.768 tokens de KV en RTX 4080 SUPER.
- Sin cabeza de propuesta indexada: `--lm-head-draft` no está disponible en este artefacto.
- Dependencia de un ecosistema pequeño: el motor NInfer y el repositorio `ninfer-windows` tienen mantenimiento limitado y builds específicos por arquitectura (sm86/sm89/sm90/sm120a).
- Sin datos de benchmarks estándar: no hay MMLU, HumanEval ni GSM8K publicados, lo que impide comparar objetivamente con alternativas.
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado por la variante no censurada recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zjwan461/Qwen4-35B-A3B-Uncensored-NInfer
- Modelo base GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor NInfer para Windows: https://github.com/zjwan461/ninfer-windows
