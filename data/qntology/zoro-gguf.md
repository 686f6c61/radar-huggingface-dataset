# Qntology/zoro-gguf

## Resumen
Qntology/zoro-gguf es un conjunto de cuantizaciones GGUF del modelo base trillionlabs/Zoro, un LLM de 4B parámetros (4.132.422.656 pesos según safetensors) construido sobre la arquitectura Qwen3_5ForCausalLM (etiqueta qwen3_5_text). Lo desarrolla el usuario Qntology y su interés principal reside en que Zoro no es un transformer denso convencional: combina 24 capas Gated DeltaNet con 8 capas de atención completa (32 capas totales) y emplea block-diffusion con decodificación especulativa propia, lo que lo sitúa en la familia de modelos híbridos SSM/atención con generación por bloques.

El repositorio ofrece tres variantes GGUF principales exportadas directamente desde los pesos BF16 originales: una cuantización uniforme Q8_0 de referencia, una pirámide mixta denominada zoro-safe que protege las capas críticas en Q8_0 y cuantiza solo 40 tensores intermedios en Q6K, y una variante Q4_K compacta. Además incluye un experimento agresivo de cuantización extrema (zoro-bonsai, con sidecar BF16) y niveles opcionales NVFP8/NVFP4 para hardware NVIDIA Ada, Hopper y Blackwell.

La relevancia actual del modelo está en su enfoque de cuantización jerárquica verificada: el autor publica métricas de paridad end-to-end frente a la referencia Q8_0 (similitud coseno de hidden states de 0.999864, acuerdo top-1 del 99,02% y coincidencia exacta en generación greedy por bloques de 32 tokens), algo poco habitual en repositorios GGUF. Con 41,5 GB de tamaño total de repo y 1961 descargas, es un artefacto orientado a desarrolladores que quieran ejecutar un modelo híbrido diffusion en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas Gated DeltaNet + 8 capas de atención completa (32 capas), block-diffusion con self-speculative decoding; clase Qwen3_5ForCausalLM |
| Parametros totales | 4.132.422.656 (4B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 uniforme, pirámide mixta Q8_0/Q6K (zoro-safe), Q4_K lineal, Q2_0_G128 con sidecar BF16 (bonsai), NVFP8 y NVFP4 (GPTQ BlockHessian) |
| Idiomas soportados | no disponible (la model card menciona fluidez en EN/KO/SQL en pruebas del autor) |
| Licencia | qntology-dual-upstream-apache-2.0 (etiqueta other) |
| Formato de pesos | GGUF (427 tensores), safetensors para el sidecar BF16 |

## Arquitectura y entrenamiento
Zoro es un modelo de 4B parámetros con 32 capas que mezcla dos mecanismos de secuencia: 24 capas Gated DeltaNet (una variante de atención lineal/SSM con compuertas) y 8 capas de atención completa. Sobre esta columna vertebral, el modelo emplea un esquema de block-diffusion con decodificación especulativa propia, es decir, genera borradores por bloques (en las pruebas, bloques de 32 tokens) que luego verifica. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información no está disponible.

La innovación técnica documentada en este repositorio no está en el entrenamiento sino en la exportación y cuantización. El runtime zoro-gravity aplica una "pirámide" de precisión: las capas de borde (0..6 y 26..32), todas las proyecciones de atención y GDN, las proyecciones residuales ffn_down, los embeddings y la cabeza de salida se mantienen en Q8_0, mientras que solo los tensores ffn_gate y ffn_up de las 20 capas intermedias se cuantizan en Q6K simétrico. Las normas y parámetros SSM (ssm_alpha, ssm_beta, ssm_conv1d, ssm_dt, ssm_a) quedan en F32. El resultado es una reducción de 228,6 MB frente a Q8_0 con una degradación de NLL de +0,00119 sobre 1427 tokens. Las variantes NVFP8/NVFP4 usan GPTQ con BlockHessian Cholesky calibrado sobre prompts fuera de muestra.

## Capacidades
- Generación de texto autoregresiva por bloques (block-diffusion) con decodificación especulativa interna.
- Razonamiento y generación de código: la model card reporta fluidez en SQL en las pruebas del autor.
- Capacidades multilingües parciales: se mencionan pruebas en inglés y coreano (EN/KO), sin listado oficial de idiomas.
- Ejecución en hardware de consumo: verificado en AMD RX 6600 (gfx1032, ROCm 7.2) y en RTX 3050 Laptop (sm_86, CUDA 13.3) para pruebas de kernel y teacher-forcing.
- Soporte de niveles de precisión seleccionables en tiempo de carga mediante active.json (q8, pyramid, bonsai) y variables de entorno para NVFP8/NVFP4.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso
- Inferencia local en GPU de consumo: la variante Q4_K (2,55 GiB) y la pirámide zoro-safe (4,59 GiB) permiten desplegar un modelo de 4B en tarjetas con 6-8 GB de VRAM, útil para prototipado de asistentes sin depender de la nube.
- Investigación en modelos híbridos SSM/atención: el repositorio permite estudiar el comportamiento de Gated DeltaNet frente a atención completa comparando las variantes de cuantización con las métricas de paridad publicadas.
- Evaluación de técnicas de cuantización jerárquica: los datos de error por tensor (max_weight_rel_err 0,00783 en Q8_0 y 0,01822 en Q6K) sirven como referencia para validar pipelines de cuantización propios.
- Despliegue en estaciones AMD con ROCm: el autor verifica el runtime en RX 6600, por lo que es adecuado para entornos Linux con GPUs AMD donde otras pilas de inferencia tienen menos soporte.
- Generación de código SQL en local: la model card cita fluidez en SQL a 32,1 ms/token en la variante bonsai, lo que permite integrarlo en herramientas de consulta o generación de queries en entornos con requisitos de privacidad.
- Pruebas de decodificación especulativa por bloques: el modelo es un banco de pruebas para medir coincidencia exacta en borradores greedy de 32 tokens (128/128 en las pruebas del autor) y comparar latencias entre precisiones.
- Servicio de bajo throughput con presupuesto de VRAM ajustado: la variante NVFP4 (3,26 GB de sidecar más 1,37 GB de pesos base) está pensada para GPUs Blackwell con decodificación fused para M=1..8.

## Benchmarks y rendimiento
Los datos publicados son métricas de paridad de cuantización, no benchmarks estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la información disponible.

| Metrica | zoro-q8.gguf (Q8_0) | zoro-pyramid.gguf (zoro-safe) | Delta |
|---|---|---|---|
| Similitud coseno de hidden states (media / mín.) | 1,000000 / 1,000000 | 0,999864 / 0,999785 | max_rel_err 0,02079 |
| Teacher-forcing NLL (1427 tokens) | 0,43824 | 0,43942 | +0,00119 |
| Acuerdo top-1 siguiente token | — | 1413/1427 (99,02%) | — |
| Coincidencia exacta greedy 32 tokens | — | 128/128 (4/4 textos) | 100,0% |
| Throughput de decodificación (ROCm) | 21,12 ms/token | 22,87 ms/token | +8,3% |

| Variante bonsai (experimental) | Valor |
|---|---|
| NLL medio | 3,18110 (ΔNLL +0,17424 frente a q8) |
| Acuerdo top-1 frente a q8 | 322/421 (76,48%) |
| Throughput | 32,1 ms/token |

## Requisitos de hardware
- VRAM estimada para inferencia: Q4_K alrededor de 2,6-3 GB; pirámide zoro-safe alrededor de 4,6-5 GB; Q8_0 alrededor de 4,8-5,5 GB; NVFP8 suma 3,57 GB de sidecar a 1,37 GB de pesos base; NVFP4 suma 3,26 GB a 1,37 GB.
- GPU recomendadas: NVIDIA con sm_80+ para NVFP8/NVFP4 (Ada, Hopper, Blackwell); RTX 3050 Laptop (sm_86) verificada solo para teacher-forcing y tests de kernel, no para generación greedy por límite de VRAM de 4 GB; AMD RX 6600 (gfx1032) verificada con ROCm 7.2.
- Cabe en GPU de consumo: sí, las variantes Q4_K y zoro-safe están pensadas para tarjetas de 6-8 GB; la Q8_0 requiere al menos 6 GB libres.
- Opciones de despliegue: runtime propio Qntology/zoro-gravity (con soporte ROCm y CUDA mediante candle-rocm-vulkan); no se documenta compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: 21,12-22,87 ms/token en RX 6600 con ROCm según variante; 32,1 ms/token en bonsai. Para prefill con M>16 se usa W8A16/W4A16 con Tensor Cores cuBLAS.

## Comparativa con modelos similares
No se dispone de datos de benchmarks estándar de Zoro, por lo que la comparación se limita a características estructurales con modelos de tamaño similar. Las cifras de los comparadores son de conocimiento general y pueden variar según versión.

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zoro (trillionlabs) | 4B | no disponible | Híbrida GDN + atención, block-diffusion | qntology-dual-upstream-apache-2.0 | GGUF en este repo |
| Qwen3 4B | 4B | 32K (ampliable) | Transformer denso | Apache 2.0 | Muy amplia (GGUF, vLLM, Ollama) |
| Llama 3.2 3B | 3B | 128K | Transformer denso | Llama Community License | Amplia |
| Phi-4-mini | 3,8B | 128K | Transformer denso | MIT | Amplia |

La ventaja diferencial de Zoro es su arquitectura híbrida con generación por bloques y su ecosistema de cuantización verificado; la desventaja es la ausencia de benchmarks públicos y de soporte en pilas de inferencia estándar.

## Limitaciones y advertencias
- No hay benchmarks estándar publicados (MMLU, HumanEval, GSM8K), por lo que el rendimiento real en tareas downstream es desconocido.
- La licencia qntology-dual-upstream-apache-2.0 está marcada como "other": conviene revisar el archivo LICENSE antes de uso comercial, ya que combina condiciones del upstream y del autor de la cuantización.
- El modelo solo es ejecutable con el runtime propietario zoro-gravity; no se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI, lo que limita su integración en producción.
- La variante bonsai presenta una degradación notable (ΔNLL +0,17424 y acuerdo top-1 del 76,48% frente a Q8_0), por lo que no es adecuada para tareas sensibles a la precisión.
- En RTX 3050 de 4 GB la generación greedy se omite por presupuesto de VRAM; el modelo no cabe completo en GPUs con menos de 6 GB para las variantes de mayor precisión.
- No se detalla la composición del dataset de entrenamiento ni los idiomas oficialmente soportados; las pruebas multilingües se limitan a inglés y coreano.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de 4B, es esperable una fiabilidad limitada en razonamiento complejo.
- El repositorio tiene 0 likes y 1961 descargas, con creación en diciembre de 2026: es un artefacto reciente y con poca validación externa por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/Qntology/zoro-gguf
- Modelo base: https://huggingface.co/trillionlabs/Zoro
- Runtime y cuantizador: https://github.com/Qntology/zoro-gravity
- Aplicación de referencia: https://github.com/Qntology/blueprint-sandbox
