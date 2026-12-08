# Xylolabs/Llama-3.1-8B-GGUF

## Resumen

Llama-3.1-8B-GGUF es una cuantización en formato GGUF del modelo base meta-llama/Llama-3.1-8B, publicada por Xylolabs. El modelo original es un transformer decoder-only denso de 8.030.261.312 parámetros desarrollado por Meta, diseñado para generación de texto y como base para ajuste fino. Esta versión concreta empaqueta los pesos en un único fichero Q4_K_M de 4,921 GB, pensado para ejecutarse con llama.cpp y sus derivados.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 8B con contexto declarado de hasta 128K tokens en hardware de consumo, incluyendo una RTX 4090 de 24 GB, manteniendo una divergencia KL frente a BF16 de 0,029846 en WikiText-2 y un top-1 del 92,162%. El autor publica métricas de degradación por cuantización, algo poco habitual en repositorios GGUF de terceros.

Se trata de una cuantización, no de un modelo nuevo: no incorpora ajuste por instrucciones, RLHF ni cambios arquitectónicos respecto al checkpoint original de Meta. Los idiomas declarados en la model card son inglés y coreano, aunque el modelo base de Llama 3.1 fue entrenado de forma multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens (declarado en la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q4_K_M (único fichero publicado) |
| Idiomas soportados | en, ko (según model card) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B, un transformer decoder-only denso con atención por cabezas agrupadas (GQA) y tokenizador BPE de 128K entradas, tal como lo publicó Meta. Esta ficha no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de alineación (SFT, RLHF o DPO) del modelo original; esa información corresponde a la model card de meta-llama/Llama-3.1-8B y no se incluye aquí.

La contribución de Xylolabs es exclusivamente el proceso de conversión a GGUF y la cuantización a Q4_K_M, ejecutable con la build de llama.cpp enlazada en la model card. El autor documenta la fidelidad de la cuantización frente a BF16 mediante divergencia KL y precisión top-1 sobre WikiText-2 y un conjunto held-out, y publica gráficas comparativas de KL medio y top-1 frente al tamaño de fichero. No se declara ninguna innovación arquitectónica propia.

## Capacidades

- Generación de texto autoregresiva a partir de un prefijo (modelo base, no ajustado a instrucciones).
- Continuación de texto libre mediante `llama-completion` con `-no-cnv`, el flujo documentado por el autor.
- Razonamiento y conocimiento general heredados del checkpoint Llama 3.1 8B.
- Capacidad multilingüe del modelo base, con inglés y coreano declarados explícitamente en la model card.
- Base para ajuste fino o para tareas de extracción y clasificación mediante prompting.
- No incluye modo thinking, visión, audio ni tool calling nativo documentado en esta ficha.

## Casos de uso

- Generación de texto en local sin GPU dedicada: el fichero Q4_K_M de 4,9 GB cabe en equipos con 8-16 GB de RAM o VRAM, lo que permite prototipar continuaciones de texto en portátiles convencionales con llama.cpp.
- Completado de documentos y plantillas: al ser un modelo base, encaja en tareas de continuación de prefijos largos (informes, código, documentación) donde no se requiere seguir instrucciones conversacionales.
- Procesamiento de documentos largos: con contexto declarado de 128K tokens en GPUs de 24 GB o más, permite resumir o analizar contratos y expedientes extensos en una sola pasada.
- Base para ajuste fino ligero: al estar cuantizado en GGUF, sirve para evaluar calidad antes de invertir en un fine-tuning sobre los pesos originales en safetensors.
- Despliegue en estaciones de trabajo Apple Silicon: la model card contempla Mac Studio con memoria unificada de 128 GB o más, útil para inferencia local en entornos de desarrollo sin servidores GPU.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten usar este fichero como referencia al medir el impacto de otras cuantizaciones sobre el mismo modelo base.
- Generación de texto en coreano e inglés: para pipelines bilingües que aprovechen los idiomas declarados, con la cautela de que el modelo base no está alineado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano del fichero | 4,921 GB |
| WikiText-2 KL (vs BF16) | 0,029846 |
| WikiText-2 top-1 | 92,162% |
| Held-out KL (vs BF16) | 0,026917 |
| Held-out top-1 | 91,716% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores miden fidelidad de la cuantización, no capacidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para el fichero Q4_K_M, más la memoria de la caché KV, que crece con el contexto.
- GPU recomendadas según la model card: RTX 4090 o RTX 3090 (24 GB) para contexto de 64K; RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) para 128K.
- Cabe en GPU de consumo: sí, una RTX 4090 o 3090 ejecuta el fichero con 64K de contexto según el autor.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 GB y 512 GB) figuran como compatibles con 128K.
- Opciones de despliegue: llama.cpp (build enlazada o superior); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face. No se documentan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-GGUF (esta ficha) | 8,03B | 128K | GGUF Q4_K_M | Llama 3.1 Community | Métricas KL publicadas frente a BF16 |
| meta-llama/Llama-3.1-8B | 8,03B | 128K | safetensors BF16 | Llama 3.1 Community | Checkpoint original de Meta, referencia de calidad |
| Otras cuantizaciones GGUF de Llama 3.1 8B | 8,03B | 128K | GGUF (varios) | Llama 3.1 Community | No disponibles en la información proporcionada |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Es un modelo base, no ajustado a instrucciones: no sigue instrucciones de forma fiable y requiere prompting de continuación.
- Riesgo de alucinación inherente al checkpoint Llama 3.1 8B; la cuantización Q4_K_M añade una degradación medible (KL de 0,029846 en WikiText-2) que puede afectar a tareas sensibles a la precisión.
- Idiomas declarados limitados a inglés y coreano en la model card, pese al entrenamiento multilingüe del modelo base; el rendimiento en castellano no está documentado.
- La licencia Llama 3.1 Community impone restricciones de uso comercial, obligaciones de atribución ("Built with Llama") y sujeción a la Acceptable Use Policy incluida en el repositorio.
- Solo se publica un fichero Q4_K_M; no hay variantes Q5, Q8 ni FP16 en este repositorio para comparar compromisos de calidad y tamaño.
- El contexto de 128K depende del hardware y de la configuración de la caché KV en llama.cpp; la model card no detalla la configuración exacta empleada.
- Repositorio con 876 descargas y 0 likes en el momento de la consulta: menor validación comunitaria que las cuantizaciones de referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Build de llama.cpp referenciada: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Benchmarks del autor: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF/blob/main/LICENSE
- Politica de uso aceptable: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF/blob/main/USE_POLICY.md
