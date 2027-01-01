# SLM-Records/fromziro__ZeroS-Pico-v1.0

## Resumen
ZeroS-Pico-v1.0 es un modelo de lenguaje muy pequeño (SLM) de 67.736 parámetros, desarrollado por FromZero (autor Paul Courneya) y publicado en el Hub bajo la organización SLM-Records. Su propuesta es experimental y extrema: demostrar que se puede entrenar un modelo de lenguaje desde cero, íntegramente en CPU, sobre 600 millones de tokens y con una arquitectura personalizada inspirada en Needle2. No está pensado como un asistente de propósito general, sino como una pieza de investigación sobre arquitecturas compactas y eficiencia paramétrica.

El modelo utiliza un tokenizador a nivel de byte con solo cuatro tokens especiales (bos, eos, pad y unk), lo que da lugar a un vocabulario de 260 entradas. La arquitectura combina memoria Engram, capas FFN de Hadamard sin parámetros con intervalos SwiGLU y una topología de ocho flujos gestionada mediante mHC. La ventana de contexto es de apenas 96 posiciones y el entrenamiento se limitó al inglés.

Su relevancia radica en ser una referencia de bajo coste computacional: ocupa un repositorio de 0,0 GB, se puede ejecutar en prácticamente cualquier dispositivo y sirve para estudiar configuraciones poco convencionales (Hadamard, Engram, mHC) sin necesidad de GPUs. Existe ya una versión posterior, fromziro/ZeroS-Pico-v1.1, indicada en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer personalizada inspirada en Needle2, con memoria Engram, FFN de Hadamard sin parámetros con intervalos SwiGLU y topología de 8 flujos con mHC |
| Parámetros totales | 67.736 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 96 tokens (max_position_embeddings) |
| Tipos de cuantización | No disponible (pesos de 67K parámetros; no se publican cuantizaciones precalculadas) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con código personalizado (custom_code) y tokenizador personalizado |

## Arquitectura y entrenamiento
ZeroS-Pico-v1.0 no es un transformer estándar. Sobre una pila de 9 capas, 7 son capas de Hadamard sin parámetros y 2 son capas SwiGLU, con un hidden size de 32 y un intermediate size de 64. La atención usa 4 cabezas y 2 cabezas KV, con 8 dimensiones por cabeza, sin gating por cabeza y sin XSA. Además, incorpora memoria Engram con 196 entradas y órdenes (4, 8), y una topología de 8 flujos gestionada mediante mHC. El tokenizador es byte-level con 4 tokens especiales (bos, eos, pad, unk), por lo que el vocabulario queda en 260 entradas.

El entrenamiento se realizó íntegramente en CPU sobre 600 millones de tokens de una mezcla diversa: FineWeb-Edu (36,0%), DCLM Baseline 1.0 (22,9%), FinePhrase (13,4%), MGA FineWeb-Edu (10,3%), Tiny Strange Textbooks (8,2%), OpenMathInstruct-2 (7,6%) y NPset-2 Python-Edu (1,6%). No se documenta el uso de RLHF, DPO ni ninguna fase de alineamiento posterior al preentrenamiento.

## Capacidades
- Generación de texto en inglés a nivel de byte, con secuencias muy cortas (hasta 96 posiciones).
- Continuación de texto y tareas de predicción tipo completado, medidas en benchmarks de conocimiento (ARC, HellaSwag) y sentido común físico (PIQA).
- Aritmética básica y razonamiento matemático elemental, evaluado con ArithMark-3.0.
- Exposición parcial a contenido educativo y código Python mediante los datasets de entrenamiento (OpenMathInstruct-2 y NPset-2 Python-Edu).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés; el tokenizador byte-level puede representar otros alfabetos, pero no hay entrenamiento declarado en otros idiomas.

## Casos de uso
- Investigación de arquitecturas compactas: servir como banco de pruebas para evaluar componentes poco convencionales (Engram, Hadamard FFN, mHC) en un modelo de 67K parámetros entrenable en CPU.
- Experimentos educativos y docencia: ilustrar cómo funciona un tokenizador byte-level con vocabulario de 260 entradas y una ventana de 96 tokens en un entorno sin GPU.
- Estudios de escalado y ablaciones: comparar configuraciones de capas Hadamard frente a SwiGLU o variantes de memoria Engram con coste computacional mínimo.
- Pruebas de infraestructura de inferencia: validar pipelines personalizados (custom_code, safetensors) y tokenizadores propios antes de llevarlos a modelos mayores.
- Generación de texto exploratoria de dominio muy restringido: completar fragmentos cortos en inglés con vocabulario byte-level en tareas de demostración, sin expectativas de calidad de producción.
- Benchmarking de métricas de conocimiento y sentido común: reproducir las evaluaciones declaradas (ARC Easy, ARC Challenge, HellaSwag, PIQA, ArithMark-3.0) en entornos de recursos limitados.

## Benchmarks y rendimiento

| Tarea | Métrica | Resultado |
|---|---|---|
| ARC Challenge | acc_norm | 22,95% |
| ARC Easy | acc_norm | 27,65% |
| HellaSwag | acc_norm | 25,94% |
| PIQA | acc_norm | 49,62% |
| ArithMark-3.0 | acc_norm | 31,50% |

No se han publicado en la información disponible resultados comparativos frente a otros modelos con la misma métrica.

## Requisitos de hardware
- VRAM estimada: prácticamente nula; con 67.736 parámetros, los pesos ocupan del orden de unos pocos cientos de kilobytes en safetensors.
- GPU recomendadas: innecesaria. El propio autor indica que el entrenamiento se hizo íntegramente en CPU; la inferencia puede ejecutarse en CPU de cualquier portátil o incluso en dispositivos embebidos.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, integradas) y también en CPU sin aceleración.
- Opciones de despliegue: el repo requiere custom_code, por lo que se debe cargar con el código remoto del Hub; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Con 96 tokens de contexto y 67K parámetros, la latencia esperada es mínima, pero no hay cifras publicadas.

## Comparativa con modelos similares
No se han identificado en la información disponible modelos comparables de la misma clase (SLM de decenas de miles de parámetros con arquitectura personalizada). Como referencia del propio proyecto, existe la versión posterior fromziro/ZeroS-Pico-v1.1, sin datos de parámetros ni benchmarks en la información proporcionada. Frente a SLM convencionales del orden de decenas o cientos de millones de parámetros, ZeroS-Pico-v1.0 se sitúa varios órdenes de magnitud por debajo en tamaño y contexto, por lo que la comparación directa de rendimiento no es significativa.

## Limitaciones y advertencias
- Tamaño extremadamente reducido (67.736 parámetros): la calidad de generación es muy baja y no es apta para producción.
- Ventana de contexto de solo 96 tokens, insuficiente para conversaciones multi-turno o documentos.
- Entrenado únicamente en inglés; no hay evidencia de competencia multilingüe.
- Riesgo muy alto de alucinación y de incoherencia textual al operar a nivel de byte con vocabulario de 260 entradas.
- Los benchmarks muestran puntuaciones bajas (PIQA 49,62%, ARC Easy 27,65%), coherentes con su escala.
- Requiere código personalizado (custom_code) y tokenizador propio, lo que complica su integración en frameworks estándar.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no ofrece garantías de calidad ni de seguridad.
- Existe una versión más reciente (fromziro/ZeroS-Pico-v1.1) que el autor señala como sucesora.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/fromziro__ZeroS-Pico-v1.0
- Model card original: https://huggingface.co/fromziro/ZeroS-Pico-v1.0
- Versión posterior: fromziro/ZeroS-Pico-v1.1 (referenciada en la model card)
- Datasets citados: HuggingFaceFW/finephrase, HuggingFaceFW/fineweb-edu, mlfoundations/dclm-baseline-1.0, nampdn-ai/tiny-strange-textbooks, ByteDance-Seed/mga-fineweb-edu, nvidia/OpenMathInstruct-2, AxiomicLabs/NPset-2-Python-Edu
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
