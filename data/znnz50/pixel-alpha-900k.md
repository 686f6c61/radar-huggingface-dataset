# Znnz50/pixel-alpha-900K

## Resumen

Pixel Alpha 900K es un modelo de lenguaje autoregresivo causal de 896.575 parámetros entrenado desde cero por el autor independiente Znnz50 sobre hardware Apple Silicon (backend `mps`). Forma parte de la familia Pixel Alpha, junto con Pixel Alpha 4M, y se presenta como un ejercicio de modelado a muy pequeña escala con vocabulario BPE de 2.048 tokens y una longitud de contexto de 512 tokens. Su relevancia no reside en capacidad de producción, sino en su valor como referencia reproducible de entrenamiento completo (10.000 pasos, ~327,7M tokens) sobre hardware de consumo.

La arquitectura es un transformer denso de 2 capas, `d_model=128` y 2 cabezas de atención, con 896.571 parámetros según los metadatos del Hub (la model card indica 896.575, una discrepancia de 4 parámetros presumiblemente atribuible a embeddings o biases). Se entrenó con un schedule Warmup-Stable-Decay (WSD) y alcanzó una pérdida de validación final de 2,9424 y una perplejidad de validación de 18,96.

El modelo se distribuye en formato `safetensors` con código personalizado (`custom_code`) y la etiqueta `hybrid_lexical`, lo que sugiere una implementación no estándar que requiere revisar el código del repositorio antes de cargarlo. Está orientado exclusivamente al inglés y su licencia no está especificada. Es un modelo de investigación y experimentación, no apto para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal (decoder-only), 2 capas, `d_model=128`, 2 cabezas |
| Parametros totales | 896.571 (metadatos Hub); 896.575 según model card |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors, con `custom_code` |
| Vocabulario | 2.048 tokens (BPE) |
| Tokens de entrenamiento | ~327,7M (32.768 tokens/paso × 10.000 pasos) |
| Hardware de entrenamiento | Apple Silicon (`mps`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de pequeña escala: 2 capas, dimensión de modelo 128 y 2 cabezas de atención. El vocabulario BPE de 2.048 tokens y el contexto de 512 tokens son coherentes con un diseño de bajo coste computacional. La etiqueta `hybrid_lexical` y la presencia de `custom_code` indican que la implementación se aparta del stack estándar de Hugging Face y requiere cargar código del repositorio, por lo que conviene auditar dicho código antes de ejecutarlo.

El entrenamiento cubrió los 10.000 pasos completos del schedule WSD sobre una mezcla de `karpathy/climbmix-400b-shuffle` y `AxiomicLabs/DCLM-X`, con 32.768 tokens por paso (~327,7M tokens totales). Se usó un warmup lineal de 100 pasos, una fase estable con learning rate 1,20e-03 y un cooldown `1-sqrt` de 1.000 pasos hasta 1,20e-04. Las evaluaciones de validación se realizaron cada 250 pasos con promediado de pesos de tipo power-law (`p=8`). No se documenta RLHF, DPO ni ajuste por instrucciones; es un modelo base de preentrenamiento.

## Capacidades

- Generación de texto autoregresiva en inglés, limitada a contextos de 512 tokens.
- Modelado de lenguaje a nivel de carácter/subpalabra con vocabulario BPE de 2.048 tokens.
- Continuación de texto y modelado de secuencias cortas.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente ni razonamiento multi-paso.
- Multilingüe: no; solo inglés.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- Capacidad de instrucción: no documentada; se trata de un modelo base.

## Casos de uso

- Experimentación educativa: reproducción de un pipeline completo de entrenamiento (tokenización, schedule WSD, evaluación de perplejidad) sobre hardware Apple Silicon, útil para aprender el ciclo completo de un LM desde cero.
- Pruebas de infraestructura: servir un modelo de menos de 1M de parámetros para validar pipelines de despliegue (llama.cpp, servidores ligeros) sin coste de GPU, dado su tamaño ínfimo.
- Investigación en tokenización: estudiar el efecto de un vocabulario BPE de 2.048 tokens y contexto de 512 en la calidad del modelado, comparando con Pixel Alpha 4M.
- Generación de texto de dominio muy restringido: completar fragmentos cortos o plantillas en inglés donde la coherencia exigida sea mínima y el contexto quepa en 512 tokens.
- Benchmarking de métodos de promediado de pesos: el uso de power-law averaging (`p=8`) durante la validación permite reproducir y comparar técnicas de weight averaging en modelos pequeños.
- Docencia y demostraciones: ilustrar curvas de pérdida, perplejidad y el efecto del cooldown WSD con un modelo que se entrena en horas, no semanas.
- No es adecuado para atención al cliente, generación de código en producción, agentes ni tareas que requieran razonamiento fiable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son las curvas de pérdida y perplejidad de validación durante el entrenamiento:

| Paso | Train loss | Validation loss | Validation perplexity | Learning rate |
|---|---|---|---|---|
| 0 | — | 5,7399 | 311,03 | — |
| 250 | 3,3971 | 3,4094 | 30,25 | 1,20e-03 |
| 1.000 | 3,2894 | 3,1443 | 23,20 | 1,20e-03 |
| 2.500 | 3,1111 | 3,0415 | 20,94 | 1,20e-03 |
| 5.000 | 3,1311 | 2,9891 | 19,87 | 1,20e-03 |
| 7.500 | 2,9762 | 2,9635 | 19,37 | 1,20e-03 |
| 9.000 | 2,9851 | 2,9536 | 19,18 | 1,20e-03 |
| 9.500 | 3,0225 | 2,9482 | 19,07 | 4,36e-04 |
| 10.000 | 2,9512 | 2,9424 | 18,96 | 1,20e-04 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 (896.571 parámetros × 4 bytes ≈ 3,6 MB), más el overhead del runtime; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera; no requiere GPU dedicada. Funciona en CPU y en Apple Silicon (`mps`), el mismo backend usado para el entrenamiento.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 3060, RTX 4090, etc.) e incluso en dispositivos de gama baja.
- Opciones de despliegue: al usar `custom_code` y formato safetensors, la carga estándar con `transformers` requiere `trust_remote_code=True`; no hay evidencia de conversión a GGUF, por lo que llama.cpp u Ollama requerirían conversión manual. vLLM y TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles; por el tamaño, la latencia será despreciable en cualquier hardware moderno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pixel Alpha 900K | 896.571 | 512 | No disponible | Hugging Face | Modelo base, inglés, `custom_code` |
| Pixel Alpha 4M | ~4M (según familia) | No disponible | No disponible | Hugging Face | Mismo autor, mayor escala |
| Modelos de referencia sub-1M (p. ej. TinyStories) | ~1M–10M | Variable | Variable | Hugging Face | No se dispone de comparación directa con datos verificados |

No se dispone de datos de benchmarks comparables para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Escala muy reducida: con 896.571 parámetros y 2 capas, la coherencia del texto generado será muy limitada; no es apto para tareas de producción.
- Contexto de solo 512 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Solo inglés; sin soporte multilingüe documentado.
- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable.
- Riesgo elevado de alucinación y de generar texto incoherente o repetitivo.
- Licencia no especificada: no se puede asumir permiso para uso comercial; conviene contactar con el autor antes de cualquier uso.
- Requiere `trust_remote_code=True` por el `custom_code` y la etiqueta `hybrid_lexical`; auditar el código del repositorio antes de ejecutarlo por motivos de seguridad.
- Sesgos: no documentados; al entrenarse sobre mezclas web (ClimbMix, DCLM-X) puede heredar sesgos de esos corpus, aunque a esta escala el efecto es difícil de caracterizar.
- Discrepancia menor entre el recuento de parámetros del Hub (896.571) y la model card (896.575); sin impacto práctico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Znnz50/pixel-alpha-900K
- Pixel Alpha 4M: https://huggingface.co/Znnz50/pixel-alpha-4M
- Dataset ClimbMix: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Dataset DCLM-X: https://huggingface.co/datasets/AxiomicLabs/DCLM-X
