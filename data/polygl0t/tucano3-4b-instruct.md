# Polygl0t/Tucano3-4B-Instruct

## Resumen

Tucano3-4B-Instruct es un modelo de lenguaje de tipo decoder-only Transformer de 3.765.198.336 parámetros, desarrollado por Polygl0t (Universidad de Bonn), especializado en portugués y orientado a conversación e instrucciones. Se construye a partir de Tucano3-4B-Base mediante ajuste supervisado (SFT) sobre aproximadamente 3,8 millones de conversaciones y posterior optimización de preferencias con APO sobre unas 340.000 parejas.

Su rasgo diferencial es un tokenizador diseñado específicamente para portugués, con un vocabulario de 51.440 tokens, que reduce el número de tokens necesarios frente a tokenizadores genéricos en texto portugués. Soportado sobre la arquitectura `Qwen3ForCausalLM`, ofrece una ventana de contexto de 32.768 tokens con escalado RoPE lineal (factor 4, `rope_theta` = 1.000.000) y se distribuye bajo licencia Apache 2.0 con pesos en BF16, además de variantes FP8 y GGUF.

Es relevante ahora porque cubre un hueco concreto: modelos instructivos de tamaño medio (4B) con calidad nativa en portugués y contexto largo, desplegables en GPUs de consumo, con registros de entrenamiento abiertos y formatos compatibles con vLLM y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer (`Qwen3ForCausalLM`), atención completa en todas las capas, GQA (32 cabezas query, 8 KV, head dim 128) |
| Parametros totales | 3.765.198.336 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (RoPE lineal, factor 4, `rope_theta` = 1.000.000) |
| Tipos de cuantizacion | BF16 (original), FP8 (variante), GGUF BF16 / Q8_0 / Q4_K_M |
| Idiomas soportados | Portugués (principal), inglés, código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (variantes) |
| Capas / hidden size / MLP size | 36 / 2.560 / 9.728 |
| Vocabulario | 51.440 tokens (tokenizador Tucano), embeddings de entrada/salida atados |
| Plantilla de chat | ChatML (`<\|im_start\|>role` ... `<\|im_end\|>`) |
| Precisión de entrenamiento | BF16 con matmuls TF32 |
| Versiones probadas | `transformers>=5.14.0`, `vllm>=0.28.0` |

## Arquitectura y entrenamiento

El modelo emplea un Transformer decoder-only denso con 36 capas, dimensión oculta de 2.560 y tamaño de MLP de 9.728. La atención usa Grouped Query Attention con 32 cabezas de consulta y 8 de clave/valor (dimensión de cabeza 128), con atención completa en todas las capas. El vocabulario de 51.440 tokens corresponde al tokenizador Tucano, optimizado para portugués y con embeddings de entrada y salida atados.

El entrenamiento parte de Tucano3-4B-Base (entrenado en BF16 con precisión mixta y matmuls TF32) y aplica dos fases: SFT sobre aproximadamente 3,8 millones de conversaciones del dataset `Polygl0t/gigaverbo-v3-sft`, seguido de optimización de preferencias con APO sobre unas 340.000 parejas de `Polygl0t/gigaverbo-v3-preferences`. El autor publica especificaciones y registros por paso de entrenamiento y validación en la carpeta `logs/` del repositorio. No es un modelo de razonamiento: no genera trazas de razonamiento ni etiquetas think.

## Capacidades

- Generación de texto en portugués e inglés con calidad instructiva.
- Seguimiento de instrucciones y conversación multi-turno con plantilla ChatML.
- Tokenización eficiente en portugués gracias al tokenizador Tucano.
- Contexto largo de hasta 32.768 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Generación de código (el autor declara soporte de código como idioma).
- No dispone de modo de razonamiento explícito ni genera trazas de pensamiento.
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.

## Casos de uso

- Atención al cliente en portugués: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, lo que permite mantener el historial completo de una sesión y consultar documentación adjunta sin truncar.
- Asistentes de soporte técnico en portugués: la tokenización específica reduce el coste por token en texto portugués, lo que abarata el despliegue de asistentes con alto volumen de consultas.
- Resumen y análisis de documentos largos en portugués: informes, contratos o artículos de hasta 32.768 tokens pueden procesarse en una sola pasada sin técnicas de chunking.
- Generación asistida de código en proyectos con documentación en portugués: el modelo combina soporte de inglés, portugués y código, útil para equipos que trabajan con comentarios y especificaciones en portugués.
- Educación y tutoría en portugués: generación de explicaciones, ejercicios y correcciones en un modelo de 4B desplegable en hardware modesto.
- Prototipado y experimentación en investigación: los registros de entrenamiento abiertos y la licencia Apache 2.0 facilitan la reproducibilidad y el ajuste fino posterior.
- Despliegue en entornos con GPUs de consumo: las variantes GGUF Q4_K_M y Q8_0 permiten ejecutar el modelo en equipos con 8-16 GB de VRAM mediante llama.cpp.

## Benchmarks y rendimiento

Resultados en BF16 sobre nueve benchmarks en portugués, con la misma configuración de evaluación para toda la familia Tucano3 instruct. Puntuaciones en porcentaje; el promedio es la media simple de los nueve benchmarks.

| Benchmark | Tucano3-0.5B | Tucano3-1.5B | Tucano3-4B-Instruct | Tucano3-35B-A3B |
|---|---|---|---|---|
| BlueX | 44,51 | 51,60 | 65,92 | 76,36 |
| ENEM | 54,30 | 67,18 | no disponible | no disponible |

El resto de benchmarks de la tabla original no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 7,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 10-12 GB para inferencia con contexto moderado.
- VRAM estimada en FP8: alrededor de 4 GB de pesos, apto para GPUs con soporte nativo de FP8 (por ejemplo, H100, L40S, RTX 4090 con kernels compatibles).
- VRAM estimada en GGUF Q4_K_M: aproximadamente 2,5-3 GB de pesos, ejecutable en GPUs de consumo de 6-8 GB.
- GPUs recomendadas: A100, H100 o L40S para producción; RTX 4090 para desarrollo y despliegue en FP8 o BF16.
- Compatibilidad con GPU de consumo: sí, en RTX 3090/4090 con BF16 o FP8, y en GPUs de 8 GB o menos con cuantizaciones GGUF.
- Opciones de despliegue: vLLM (>=0.28.0, también compatible con text-generation-inference y endpoints compatibles), llama.cpp y aplicaciones compatibles con GGUF, Transformers (>=5.14.0).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tucano3-4B-Instruct | 3,77B | 32.768 | pt, en, código | Apache 2.0 | HF (BF16, FP8, GGUF) |
| Tucano3-1.5B-Instruct | 1,5B (aprox.) | no disponible | pt, en | Apache 2.0 | HF |
| Tucano3-35B-A3B | 35B totales (MoE) | no disponible | pt, en | Apache 2.0 | HF |

Dentro de la propia familia Tucano3, el modelo de 4B se sitúa entre el de 1,5B y el MoE de 35B-A3B: en BlueX obtiene 65,92 frente a 51,60 del 1,5B y 76,36 del 35B-A3B, y en ENEM 67,18 frente a 54,30 del 1,5B (el dato del 35B-A3B no está disponible). No se dispone de comparativas con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de razonamiento: no genera trazas de pensamiento ni etiquetas think, por lo que puede ser menos adecuado para tareas que requieran razonamiento explícito paso a paso.
- Riesgo de alucinación inherente a modelos de 4B; conviene validar salidas en aplicaciones críticas.
- El soporte multilingüe se limita a portugués e inglés (y código); el rendimiento en otros idiomas no está documentado.
- La ventana de contexto es de 32.768 tokens; superar ese límite requiere truncado o técnicas externas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el autor no documenta garantías ni soporte.
- El modelo se ha evaluado principalmente en benchmarks en portugués; el rendimiento en inglés no está cuantificado en la información disponible.
- No se documentan capacidades de tool calling, agentes ni visión, lo que limita su uso en pipelines que dependan de estas funciones.
- La fecha de creación del repositorio (2026-12-09) y el número de descargas y likes (0) indican que el modelo es muy reciente y con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Polygl0t/Tucano3-4B-Instruct
- Modelo base: https://huggingface.co/Polygl0t/Tucano3-4B-Base
- Variante FP8: https://huggingface.co/Polygl0t/Tucano3-4B-Instruct-FP8
- Variante GGUF: https://huggingface.co/Polygl0t/Tucano3-4B-Instruct-GGUF
- Dataset SFT: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-sft
- Dataset de preferencias: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-preferences
- Artículo de referencia (arXiv): https://arxiv.org/abs/2603.03543
