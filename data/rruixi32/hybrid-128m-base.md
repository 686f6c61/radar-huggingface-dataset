# rruixi32/Hybrid-128M-Base

## Resumen

Hybrid-128M-Base es un modelo de lenguaje de tipo base (sin ajuste por instrucciones) desarrollado por el usuario rruixi32, con 128,68 millones de parámetros únicos y un contexto nativo de 8.000 tokens. Su propuesta principal es una arquitectura híbrida poco convencional que combina bloques de convolución causal multiescala con profundidad recurrente (looped model) y atención global dispersa, en lugar del transformer denso estándar. El modelo está entrenado desde cero en una única GPU de consumo (RTX 5070 Ti de 16 GB en BF16) sobre un total de 2.907 millones de tokens en chino e inglés.

El objetivo del proyecto es demostrar que una topología recurrente con convoluciones causales puede igualar o superar a transformers pequeños de parámetros similares en modelado de lenguaje bilingüe, con una huella de caché KV mucho menor (28 MiB para 8K secuencias) gracias a que solo una fracción de las capas usa atención global. Es relevante para desarrolladores e investigadores interesados en arquitecturas alternativas al transformer, en eficiencia de memoria en inferencia y en modelos pequeños desplegables en hardware de consumo.

Al tratarse de un checkpoint base sin SFT ni RLHF, no está pensado para uso directo como asistente conversacional, sino como punto de partida para ajuste fino o para investigación en arquitecturas híbridas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: convolución causal multiescala (`ins`) con profundidad recurrente + atención global dispersa GQA (`voc`) |
| Parametros totales | 128.684.672 (128,68 M) |
| Parametros activos | no disponible (no es MoE; usa profundidad recurrente con K=3) |
| Longitud de contexto | 8.000 tokens (nativo, con RoPE theta=100.000) |
| Tipos de cuantizacion | no disponible (checkpoint en BF16/PyTorch) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`) y código Python (`model_hybrid_128m.py`, `generate_128m.py`) |

## Arquitectura y entrenamiento

La macro-topología del modelo es `Prelude(2 ins) → Core(4 ins + 1 voc + 10 ins + 1 voc) × K → Coda(3 ins + 1 voc)`. Los bloques `ins` son convoluciones causales multiescala con una rama principal dilatada de kernel 7 y una rama densa paralela de kernel 3 y dilatación 1, combinadas con SwiGLU FFN, LayerScale y FiLM con inicialización a cero. Los bloques `voc` son atención global dispersa con GQA en proporción 5:1 (10 cabezas de consulta, 2 de clave/valor, dimensión 64), QK-Norm y RoPE con theta 100.000. La profundidad recurrente se materializa repitiendo el bloque Core K veces; el ajuste recomendado es K=3, lo que despliega 54 capas efectivas (47 `ins` y 7 `voc`) a partir de 22 capas únicas. El módulo Coda (19,49 M de parámetros, 15,1% del total) incluye una capa `voc` global y está pensado para permitir ajuste de preferencias solo en Coda y tarjetas de estilo enchufables de unos 37 MiB.

El entrenamiento se hizo en dos fases: Stage 1 con contexto de 4K y 2.844 millones de tokens durante 2,20 épocas, con una mezcla de `en_general` 43,7%, `zh_general` 25,0%, `code` 11,1%, `zh_logic` 10,4% y `translation` 9,7%; y Stage 2 de enfriamiento para contexto largo de 8K con 62,91 millones de tokens adicionales y K=3 fijo, sumando 2.907 millones de tokens. El vocabulario es de 32K tokens bilingüe con amarre de pesos (weight tying), que representa el 16,3% de los parámetros. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Modelado de lenguaje causal y generación de texto en chino e inglés.
- Razonamiento básico y tareas de lógica elemental (`zh_logic` formó parte del corpus de entrenamiento).
- Generación de código, con un 11,1% del corpus de pretraining dedicado a código.
- Traducción entre chino e inglés, con un 9,7% del corpus dedicado a traducción.
- Recuperación de información en contexto largo: la evaluación NIAH MCQ a 8K alcanza 100% en las ventanas de 512–3500 y 80% (8/10) en la ventana de 7500.
- Eficiencia de memoria en contexto largo: 28 MiB de caché KV pura de atención para una secuencia de 8K con batch 1 en BF16.
- No se menciona soporte de tool calling, function calling, agentes ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Punto de partida para ajuste fino supervisado (SFT): al ser un base checkpoint con licencia MIT, se puede adaptar a dominios concretos (atención al cliente, documentación técnica) partiendo de un modelo bilingüe con contexto de 8K y sin restricciones comerciales.
- Investigación en arquitecturas alternativas al transformer: permite reproducir y comparar la topología recurrente con convoluciones causales frente a transformers densos de tamaño similar, usando el código público del repositorio GitHub.
- Despliegue en hardware de consumo: con 128,68 M de parámetros y 28 MiB de caché KV para 8K, cabe en GPUs de gama media y en portátiles, útil para prototipos de generación de texto local en chino o inglés.
- Procesamiento de documentos largos en chino e inglés: su contexto nativo de 8K y la señal de recuperación NIAH permiten tareas de resumen o extracción sobre documentos de varias páginas, siempre que se acepte el límite de conocimiento de un modelo de 128 M.
- Traducción automática ligera: el 9,7% del corpus de entrenamiento es de traducción zh-en, lo que lo hace adecuado como base para un sistema de traducción de bajo coste tras un ajuste fino específico.
- Generación de código asistida en entornos con recursos limitados: el 11,1% del corpus es código, por lo que puede servir como base para autocompletado o generación de fragmentos simples tras SFT, aunque su tamaño limita la complejidad de los programas que puede producir.
- Banco de pruebas para técnicas de eficiencia: la estructura Coda con tarjetas de estilo de ~37 MiB y el ajuste K configurable permiten experimentar con intercambio en caliente de adaptadores y con el compromiso entre profundidad efectiva y coste de inferencia.

## Benchmarks y rendimiento

| Evaluacion | Hybrid-128M-Base (S2 8K) | Referencia (MiniMind2 104M) |
|---|---:|---:|
| OOD-48 bilingüe, BPB (menor es mejor) | 1,4677 | 1,8881 |
| OOD-48 chino, BPC (menor es mejor) | 4,7498 | 5,3261 |
| ARC-Easy completo (2.376 preguntas, raw / norm) | 39,98% / 34,13% | 26,43% / 25,80% |
| CMMLU completo (11.582 preguntas, S1 norm) | 28,48% | no disponible |
| 8K NIAH MCQ (ventanas 512–3500 / 7500) | 100% / 80% (8/10) | no disponible |
| Caché KV pura de atención 8K (B=1, BF16) | 28 MiB (7 capas `voc`) | no disponible |

Los datos proceden de la model card del autor y se midieron en una RTX 5070 Ti en BF16 con K=3. No se han publicado resultados independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 128,68 M de parámetros en BF16 los pesos ocupan aproximadamente 257 MB, más unos 28 MiB de caché KV para 8K, por lo que el modelo cabe holgadamente en 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor lo entrenó en una RTX 5070 Ti de 16 GB, pero para inferencia bastan tarjetas de gama media como RTX 3060, RTX 4060 o incluso integradas con suficiente memoria.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna; también es viable en CPU para pruebas.
- Opciones de despliegue: el repositorio proporciona scripts PyTorch propios (`generate_128m.py`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible, y al no haber pesos GGUF el despliegue estándar requiere ejecutar el código Python del autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hybrid-128M-Base | 128,68 M | 8K | OOD-48 BPB 1,4677; ARC-Easy raw 39,98% | MIT | Hugging Face y GitHub |
| MiniMind2 104M | 104 M | no disponible | OOD-48 BPB 1,8881; ARC-Easy raw 26,43% | no disponible | no disponible |
| Otros transformers densos de ~130 M | ~130 M | no disponible | no disponible | no disponible | no disponible |

La única comparación directa publicada por el autor es frente a MiniMind2 104M, sobre el que Hybrid-128M-Base obtiene mejores valores en BPB bilingüe, BPC en chino y ARC-Easy. No se dispone de datos de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Es un checkpoint base sin SFT ni RLHF: no sigue instrucciones de forma fiable y no debe usarse tal cual como asistente conversacional.
- Con 128,68 M de parámetros y 2.907 millones de tokens de entrenamiento, el conocimiento del mundo de cola larga, la aritmética de varios pasos y el razonamiento complejo tienen un techo claro.
- El soporte multilingüe se limita a chino e inglés; no hay datos de otros idiomas.
- La evaluación NIAH a 8K baja al 80% en la ventana de 7500, lo que indica degradación de la recuperación en el extremo del contexto.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo se distribuye como pesos PyTorch (`best.pt`) sin cuantizaciones GGUF ni integración en motores de inferencia estándar, lo que añade trabajo de integración en producción.
- No se han publicado evaluaciones independientes ni de sesgos; los únicos números disponibles son los del autor.
- La arquitectura recurrente con K configurable implica que el comportamiento en inferencia depende de K; usar un valor distinto de K=3 puede degradar el rendimiento respecto a lo reportado.

## Enlaces

- Hugging Face: https://huggingface.co/rruixi32/Hybrid-128M-Base
- Repositorio GitHub con código, ablaciones y documentación técnica: https://github.com/rruixi/CNN-LLM
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
