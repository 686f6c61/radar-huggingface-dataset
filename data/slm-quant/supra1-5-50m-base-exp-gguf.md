# SLM-Quant/Supra1.5-50M-Base-exp-GGUF

## Resumen
Supra1.5-50M-Base-exp-GGUF es la versión cuantizada en formato GGUF del modelo Supra1.5-50M-Base-exp, un modelo de lenguaje base desarrollado por SupraLabs con 51.786.240 parámetros de pesos completos (aproximadamente 50M). Esta ficha corresponde al repositorio SLM-Quant, que genera cuantizaciones en GGUF para facilitar la inferencia local con llama.cpp y otros motores compatibles.

El modelo está orientado a escenarios de recursos muy limitados, ya que su tamaño reducido permite ejecutarlo en CPU o en GPUs de gama baja. El repositorio ofrece tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0) que ocupan entre 35,71 MB y 53,60 MB, con la licencia Apache 2.0 del modelo base.

La relevancia actual radica en la expansión de modelos pequeños (sub-100M) para tareas básicas de generación de texto en entornos con restricciones de hardware, como aplicaciones embebidas o prototipado rápido.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 51.786.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
No se ha proporcionado información sobre la arquitectura del modelo base (tipo de transformer, número de capas, dimensión de embeddings, mecanismo de atención) ni sobre el proceso de entrenamiento: número de tokens, composición del dataset, uso de RLHF/DPO o técnicas de alineación.

La única información técnica disponible corresponde al proceso de cuantización: se ha utilizado el pre-tokenizer `gpt-2` de llama.cpp mediante una copia parcheada del conversor. El autor indica que los IDs de tokens coincidieron con los de Hugging Face en las entradas de prueba, pero advierte que esto no es una prueba universal para cualquier input posible.

## Capacidades
- Generación de texto básica: modelo base (no instruido) entrenado para completar secuencias.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso
- Prototipado de pipelines de generación de texto en CPU: con ~35 MB en Q4_K_M, el modelo puede cargarse en entornos de desarrollo sin GPU para pruebas de integración con llama.cpp.
- Aplicaciones embebidas o de borde: su tamaño reducido permite desplegarlo en dispositivos con poca memoria (Raspberry Pi, microcontroladores con Linux), gestionando tareas de generación corta.
- Completado de texto en editores o autocompletado de línea: como modelo base, puede usarse para experimentos de completado autoregresivo en contextos muy específicos.
- Investigación sobre cuantización: el repositorio sirve como caso de estudio para evaluar la degradación de calidad de un modelo de 50M bajo Q4_K_M, Q5_K_M y Q8_0.
- Filtrado o etiquetado ligero de texto: clasificación generativa rudimentaria en entornos con throughput alto y presupuesto de cómputo mínimo.
- Pruebas de infraestructura: validar servidores compatibles con endpoints GGUF (llama.cpp server, Ollama personalizado) antes de escalar a modelos mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB; Q4_K_M ≈ 36 MB de pesos, Q5_K_M ≈ 39 MB, Q8_0 ≈ 54 MB. Con overhead de KV cache, el consumo total se mantiene por debajo de 100-200 MB para contextos cortos.
- GPU recomendadas: cualquier GPU con ≥1 GB de VRAM es suficiente (GTX 1050, RTX 3050, RTX 4090, A100, H100). También es viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en GPUs integradas.
- Opciones de despliegue: llama.cpp, Ollama, servidores GGUF compatibles con endpoints; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Supra1.5-50M-Base-exp-GGUF | 51,7M | no disponible | Apache 2.0 | GGUF |
| SupraLabs/Supra1.5-50M-Base-exp (original) | 51,7M | no disponible | Apache 2.0 | no disponible |
| GPT-2 small | 124M | 1024 | MIT | safetensors, GGUF |
| TinyStories-33M | 33M | no disponible | no disponible | safetensors, GGUF |

No hay datos de rendimiento comparativo disponible; la comparación se limita a parámetros, licencia y disponibilidad de formatos.

## Limitaciones y advertencias
- Es un modelo base, no ajustado para instrucciones: no debe esperarse comportamiento de chat ni seguimiento de instrucciones.
- Riesgo de alucinación elevado por su tamaño reducido (50M) y ausencia de datos de entrenamiento públicos.
- Idiomas soportados no declarados; el uso multilingüe no está garantizado.
- La tokenización se realizó con un conversor parcheado y pre-tokenizer `gpt-2`; el autor advierte que la coincidencia de IDs solo se verificó en entradas de prueba, no de forma exhaustiva.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de copyright y la atribución a SupraLabs.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no existe evidencia comunitaria de calidad o estabilidad.
- No se proporciona información sobre la longitud de contexto efectiva, lo que impide garantizar el comportamiento en secuencias largas.

## Enlaces
- Hugging Face (repositorio GGUF): https://huggingface.co/SLM-Quant/Supra1.5-50M-Base-exp-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra1.5-50M-Base-exp
