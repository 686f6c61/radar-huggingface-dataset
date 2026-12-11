# SiliconSpecies/Swift-1.5-4bit-MLX-Splash

## Resumen

Swift-1.5-4bit-MLX-Splash es un paquete de pesos cuantizados a 4 bits del modelo Swift-1.5-Qwen3.8-27B, publicado por SiliconSpecies y empaquetado para Splash, el motor de inferencia de Inco AI para Apple silicon. No se trata de un modelo entrenado desde cero, sino de una conversión: toma la cuantización 4-bit de UkisAI (ukisai/Swift-1.5-4bit-MLX, affine de 4 bits con grupo 64) y la reempaqueta sin alterar los valores en el formato nativo de Splash. El modelo base es un ajuste fino de Qwen3.8-27B realizado por UkisAI, con 64 capas y aproximadamente 27.000 millones de parámetros.

La relevancia de este paquete es de infraestructura más que de modelado: permite ejecutar un modelo de 27B en 17,4 GB de pesos sobre Apple silicon con decodificación especulativa DFlash 2 y torre de visión, mediante una API compatible con OpenAI servida localmente. Incluye un borrador especulativo (draft) y una torre de visión copiados byte a byte del paquete oficial Qwen3.8-27B de Inco AI, no cuantizados.

La licencia es propietaria (swift-open-license-1.0, etiquetada como "other" en Hugging Face), lo que condiciona su uso comercial. El paquete está marcado como ruta legacy: las versiones futuras de Splash cargarán directamente checkpoints MLX 4-bit y GGUF, haciendo innecesario este reempaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (64 capas), basado en Qwen3.8-27B; incluye torre de visión y borrador especulativo DFlash 2 |
| Parametros totales | ~27.000 millones (modelo base Qwen3.8-27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 100K según el flag `--max-context 100K` de `splash serve`; valor nativo del modelo base no disponible |
| Tipos de cuantizacion | 4-bit uniforme, affine, grupo 64 (target); draft y visión sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (etiquetada como "other") |
| Formato de pesos | Splash (repack de MLX 4-bit); no carga en Transformers, MLX ni llama.cpp |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 64 capas derivado de Qwen3.8-27B, ajustado finamente por UkisAI como Swift-1.5. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos no están disponibles. La torre de visión es idéntica a la de Qwen3.8-27B (333 de 333 tensores iguales), lo que indica que el ajuste fino de Swift-1.5 no la modificó.

La innovación técnica del paquete es la integración en Splash: decodificación especulativa con el borrador DFlash 2 (copia byte a byte de incoai/Qwen3.8-27B-DFlash2), pesos target en 4-bit affine con grupo 64, y un tokenizador sin modificar salvo una línea de la plantilla de chat parcheada igual que en el paquete oficial. Según el autor, el repack produce los mismos pesos que la cuantización MLX original, por lo que se espera la misma salida y velocidad.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con modo de razonamiento configurable (reasoning effort) que consume tokens dentro de `max_tokens`.
- Capacidades de visión gracias a la torre de visión incluida, heredada de Qwen3.8-27B.
- Soporte de tool calling y function calling a través de la API compatible con OpenAI.
- Integración con agentes de código: `splash claude`, `splash codex`, `splash opencode` y `splash hermes`.
- Decodificación especulativa DFlash 2 para acelerar la generación en Apple silicon.
- Servidor web integrado con interfaz de chat en el navegador y API en `http://127.0.0.1:8000/v1`.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código local: el modelo se conecta a agentes como Claude Code, Codex u OpenCode mediante `splash claude` y similares, permitiendo autocompletado y refactorización sin enviar código a la nube, con 17,4 GB de pesos en disco.
- Chat privado en estación de trabajo Apple silicon: `splash serve` levanta un servidor local con interfaz web y API compatible con OpenAI, adecuado para prototipado de aplicaciones sin coste de API externa.
- Procesamiento de documentos con imágenes: la torre de visión permite tareas de comprensión de capturas, diagramas o documentos escaneados en local.
- Automatización de razonamiento multi-paso: tareas de aritmética encadenada, problemas verbales y lógica, donde el conjunto de evaluación del autor (95 tareas con respuesta verificable) se resuelve al 100 % en 4 bits.
- Integración en pipelines de desarrollo: cualquier cliente OpenAI puede apuntar a `http://127.0.0.1:8000/v1`, lo que facilita sustituir un proveedor remoto por inferencia local en scripts y herramientas internas.
- Evaluación de cuantizaciones: investigadores pueden comparar la fidelidad de este paquete 4-bit frente al BF16 midiendo divergencia KL y perplejidad con el protocolo documentado.

## Benchmarks y rendimiento

| Configuración | Precisión | Puntuación (95 tareas) |
|---|---|---|
| Este paquete (Swift-1.5) | 4-bit uniforme | 95/95 |
| Swift-Qwen3.8-27B-Splash (Swift-1.0) | 4-bit uniforme | 95/95 |
| Qwen3.8-27B-Splash (modelo base) | 4-bit uniforme | 95/95 |

| Métrica de fidelidad | Web neutra | Wikitext-2 |
|---|---|---|
| Divergencia KL vs BF16 | 0,031 | 0,060 |
| KL p99 | no disponible (truncado en la model card) | no disponible (truncado en la model card) |
| Acuerdo top-1 | no disponible (truncado) | no disponible (truncado) |
| Perplejidad | no disponible (truncado) | no disponible (truncado) |

El autor advierte que el conjunto de 95 tareas está saturado y no permite ordenar los modelos ni detectar regresiones pequeñas; la medición de fidelidad KL es la que sí puede hacerlo. En 61 prompts compartidos, Swift-1.5 y Swift-1.0 son idénticos a nivel de palabra en 59 casos (prefijo común medio de 0,973).

## Requisitos de hardware

- Apple silicon exclusivamente: el paquete no carga en Transformers, MLX ni llama.cpp.
- Tamaño en disco: 17,4 GB de pesos (repositorio de 32,5 GB).
- Memoria: `splash serve` admite `--max-memory 28G`; se recomienda al menos esa cifra para contexto largo.
- Cabe en equipos Apple silicon con 32 GB o más de memoria unificada; en configuraciones de 16 GB no hay margen suficiente según el tamaño de pesos y el contexto.
- Despliegue: Splash vía Homebrew (`brew install incoai/tap/splash`), o el runtime Splash de LM Studio (Bionic 1.1.5 o posterior).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-4bit-MLX-Splash | ~27B | hasta 100K (flag) | 4-bit Splash | swift-open-license-1.0 | Solo Splash / Apple silicon |
| ukisai/Swift-1.5-4bit-MLX | ~27B | no disponible | 4-bit MLX affine grupo 64 | no disponible | MLX |
| incoai/Qwen3.8-27B-Splash | ~27B | no disponible | 4-bit Splash | no disponible | Splash / Apple silicon |
| ukisai/Swift-1.5-Qwen3.8-27B-GGUF | ~27B | no disponible | GGUF (varias) | no disponible | llama.cpp y afines |

## Limitaciones y advertencias

- Licencia propietaria swift-open-license-1.0: es necesario revisar el archivo LICENSE antes de cualquier uso comercial; no es una licencia open source estándar.
- El paquete es una ruta legacy: las próximas versiones de Splash cargarán MLX 4-bit y GGUF directamente, por lo que este repositorio quedará obsoleto.
- Dependencia total de Apple silicon y del motor Splash; no hay portabilidad a CUDA ni a otros runtimes.
- La evaluación de calidad está saturada (95/95 en las tres configuraciones) y no demuestra paridad con el modelo BF16; solo la medición KL ofrece señal.
- Riesgo de alucinación no cuantificado en la información disponible; el conjunto de evaluación no lo mide.
- Idiomas soportados no documentados, lo que impide garantizar cobertura multilingüe.
- La API es greedy si no se envían parámetros de muestreo; es necesario pasar temperatura, top_p y top_k explícitamente.
- El modo de razonamiento consume tokens de `max_tokens`; hay que reservar margen para evitar respuestas truncadas.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- [Hugging Face: SiliconSpecies/Swift-1.5-4bit-MLX-Splash](https://huggingface.co/SiliconSpecies/Swift-1.5-4bit-MLX-Splash)
- [Modelo base: ukisai/Swift-1.5-Qwen3.8-27b](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b)
- [Cuantización MLX original: ukisai/Swift-1.5-4bit-MLX](https://huggingface.co/ukisai/Swift-1.5-4bit-MLX)
- [Cuantizaciones GGUF: ukisai/Swift-1.5-Qwen3.8-27B-GGUF](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GGUF)
- [Borrador DFlash 2: incoai/Qwen3.8-27B-DFlash2](https://huggingface.co/incoai/Qwen3.8-27B-DFlash2)
- [Paquete oficial base: incoai/Qwen3.8-27B-Splash](https://huggingface.co/incoai/Qwen3.8-27B-Splash)
- [Protocolo de fidelidad: agentionai/Qwen3.8-27B-AP-GGUF](https://huggingface.co/agentionai/Qwen3.8-27B-AP-GGUF)
- [Repositorio de Splash](https://github.com/incoai/splash)
- [PR #133 de Splash](https://github.com/incoai/splash/pull/133)
- [PR #134 de Splash](https://github.com/incoai/splash/pull/134)
