# obito97/cheap-sft-s3-qwen4-synth-qwen35-2b-full-s42

## Resumen

`obito97/cheap-sft-s3-qwen4-synth-qwen35-2b-full-s42` es un checkpoint de ajuste fino completo (full SFT) en precisión BF16 derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario obito97 como parte del proyecto `cheap-sft` (pmahdavi/cheap-sft) y se entrenó con TRL v1.20.0 sobre datos sintéticos de destilación generados por un modelo Qwen4-35B-A3B-NVFP4. El objetivo declarado es producir un modelo pequeño (2.390.384.448 parámetros) especializado en comportamiento agéntico y conversacional, con coste de entrenamiento bajo.

El checkpoint se entrenó durante 198 pasos (3 épocas) sobre 25.231.788 tokens acumulados, con una configuración DDP de 4 GPUs y longitud de secuencia de 16K. El autor reporta una precisión del 35,71 % en un test ciego (`test_163`, k=5), que describe como paridad estadística con el modelo oficial (35,46 %) y una mejora de 4,54 puntos porcentuales frente a un LoRA r=64. Es relevante porque documenta de forma auditable el proceso de SFT completo (auditorías de integridad de pesos y de casteo a BF16) y ofrece un punto de partida reproducible para quien quiera replicar o comparar pipelines de SFT barato sobre modelos Qwen3.5 de 2B.

La información pública disponible es limitada: no hay licencia declarada, no se indican idiomas soportados, no hay datos de contexto máximo confirmados y los benchmarks se reducen a una única métrica agregada del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` (transformer causal con capas de atención lineal híbrida; campo `linear_attn` presente en los pesos) |
| Parámetros totales | 2.390.384.448 (2,39 B); 1.373.265.728 parámetros no-embedding |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento se realizó a 16K tokens |
| Tipos de cuantización | no disponible (checkpoint publicado en bfloat16; compatible con cuantización posterior vía llama.cpp/GGUF, no verificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (2 shards, 321 tensores, 4,452 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `Qwen3_5ForCausalLM` del base `Qwen/Qwen3.5-2B`. La auditoría de casteo a BF16 del autor revela la presencia de módulos `linear_attn` con parámetros `A_log` y `dt_bias` en las capas 0, 1, 2, 10, 12, 13, 14, 16, 17 y 18, lo que indica un diseño híbrido que combina atención lineal (estilo Mamba/SSM) con atención estándar en el resto de capas. El checkpoint se publica en bfloat16: de 321 tensores, 285 se castearon de fp32 a bf16 y 36 se mantuvieron en fp32 (los `A_log` y `dt_bias` de las capas de atención lineal), presumiblemente para preservar estabilidad numérica en esos parámetros.

El entrenamiento fue un full SFT (no LoRA) con TRL v1.20.0, DDP de 4 GPUs, 198 pasos globales, 3 épocas y 25.231.788 tokens acumulados, con secuencias de 16K. Los datos provienen de destilación sintética de un modelo Qwen4-35B-A3B-NVFP4 (semilla 42). El run completo duró 1.110,52 s con un throughput de 28.681,6 tok/s totales (7.170,4 tok/s por GPU), 25,25 % de MFU y 17,891 GiB de VRAM reservada por GPU. No se documentan fases de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto conversacional en formato chat (tag `conversational`).
- Comportamiento agéntico y multi-paso, según la etiqueta `agentic-sft` y el origen de los datos (destilación de un modelo mayor orientado a agentes).
- Razonamiento y seguimiento de instrucciones heredados del base Qwen3.5-2B (no verificados de forma independiente para este checkpoint).
- Capacidad multilingüe: no disponible (no se declaran idiomas).
- Tool calling / function calling: no confirmado explícitamente en la model card; la etiqueta `agentic-sft` sugiere que el dataset de SFT pudo incluir trazas de uso de herramientas, pero no hay evidencia publicada.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Visión y audio: no disponibles; el pipeline es `text-generation` y la arquitectura es de texto.

## Casos de uso

- Agentes conversacionales ligeros en producción: el modelo cabe en una GPU consumer y puede gestionar diálogos multi-turno con estado, siempre que se valide el soporte real de tool calling antes de desplegarlo en un bucle de agente.
- Generación de código asistida en IDE o CLI: un modelo de 2,39 B en BF16 (4,45 GiB) se puede servir en local con baja latencia para autocompletado y refactorización, aunque la calidad en código no está medida en los benchmarks publicados.
- Destilación y experimentación académica: sirve como referencia reproducible de un pipeline de SFT completo con auditorías de integridad de pesos, útil para comparar frente a LoRA o frente al modelo oficial con el mismo protocolo de evaluación.
- Clasificación y extracción de información estructurada: con 16K de contexto de entrenamiento, es adecuado para resumir documentos largos o extraer campos de contratos e informes en pipelines por lotes.
- Chat de soporte de bajo coste en entornos con recursos limitados: al ser un modelo denso de 2B, se puede cuantizar a 4 bits y ejecutar en una RTX 3060 o incluso en CPU con llama.cpp, aunque la cuantización no está validada por el autor.
- Evaluación comparativa de checkpoints SFT: el autor publica métricas de paridad estadística frente al modelo oficial (35,71 % vs 35,46 %), lo que permite usarlo como baseline en estudios de reproducibilidad de SFT.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| `test_163` ciego (k=5) | 35,71 % | Modelo oficial: 35,46 % |
| Media de 2 semillas FFT | 36,20 % | — |
| Mejora frente a LoRA r=64 | +4,54 pp (p<0,0001) | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. La única métrica reportada es una evaluación interna del autor (`test_163`) cuya composición y metodología no se detallan.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~4,5 GiB de pesos más KV cache; con 16K de contexto se recomienda al menos 8-12 GiB.
- VRAM estimada en cuantización 4 bits (no verificada por el autor): ~1,5-2 GiB de pesos.
- GPU recomendadas: cualquier GPU con ≥8 GiB para BF16 (RTX 3070/4060 Ti, RTX 4090); A100/H100 solo si se busca throughput alto con batching.
- Cabe en GPU consumer: sí, en RTX 3060 12 GiB, RTX 4070, RTX 4090 y superiores para BF16; en GPUs de 6-8 GiB probablemente requiera cuantización.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para serving; llama.cpp/Ollama si se generan GGUF (no publicados). El tag `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints.
- Throughput de entrenamiento reportado: 28.681,6 tok/s totales en 4 GPUs (7.170,4 tok/s por GPU) con 25,25 % de MFU. No hay datos de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `obito97/cheap-sft-s3-qwen4-synth-qwen35-2b-full-s42` | 2,39 B | no disponible (entrenado a 16K) | 35,71 % en `test_163` (autor) | no disponible | Hugging Face, 0 descargas |
| `Qwen/Qwen3.5-2B` (base) | ~2 B | no disponible | 35,46 % en `test_163` (autor) | no disponible | Hugging Face |
| LoRA r=64 sobre el mismo base | ~2 B | no disponible | 31,17 % en `test_163` (derivado del +4,54 pp) | no disponible | no disponible |

La comparativa se limita al ecosistema Qwen3.5-2B porque no hay datos públicos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia del modelo base `Qwen/Qwen3.5-2B`.
- Idiomas no declarados: no hay garantía de calidad multilingüe fuera del idioma predominante del dataset sintético.
- Benchmark único y opaco: la métrica `test_163` no está descrita (tamaño, dominio, métrica exacta), por lo que no es comparable con benchmarks estándar.
- Riesgo de alucinación propio de un modelo de 2B ajustado con datos sintéticos de un modelo mayor; no se han publicado evaluaciones de fidelidad.
- El dataset de destilación proviene de un modelo Qwen4-35B-A3B-NVFP4, por lo que puede heredar sesgos y errores sistemáticos de ese profesor.
- Soporte de tool calling no confirmado: la etiqueta `agentic-sft` no garantiza que el formato de llamadas a herramientas esté correctamente aprendido.
- 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.
- El checkpoint se publica en BF16 con 36 tensores en fp32; algunas herramientas de cuantización o de carga pueden requerir ajustes para manejar la mezcla de precisiones.
- No se documenta la longitud de contexto efectiva del modelo base; asumir 16K solo es válido para el régimen de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obito97/cheap-sft-s3-qwen4-synth-qwen35-2b-full-s42
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto cheap-sft: https://github.com/pmahdavi/cheap-sft
- Librería TRL: https://github.com/huggingface/trl
