# Thi2011/HPKIA-Qwen2.5-3B-p2

## Resumen

HPKIA-Qwen2.5-3B-p2 es una compresión del modelo Qwen2.5-3B-Instruct de Alibaba publicada por el usuario Thi2011 bajo el motor de compresión HPKIA v2.0. No es un modelo entrenado desde cero, sino un "cartucho" binario (fichero `.hpkia`) que contiene los pesos del Qwen2.5-3B-Instruct original comprimidos mediante una combinación de transformada de Hadamard rápida (FWHT128), cuantización vectorial residual asimétrica (RVQ) y un runtime Triton consciente del hardware. El objetivo es reducir el espacio en disco y la huella de memoria del modelo para que pueda ejecutarse en GPUs de consumo con poca VRAM.

El modelo base, Qwen2.5-3B-Instruct, es un transformer decoder-only denso de aproximadamente 3.090 millones de parámetros, con una ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 mediante RoPE scaling) y entrenado por Alibaba para instrucciones multilingües. Sobre esa base, HPKIA aplica un perfil de compresión denominado `p2`, que combina FP8 en las capas de atención con RVQ (G=4, L=2) en las capas feed-forward, y RVQ con L=3 en el bloque 0 y la capa de salida.

La relevancia de esta ficha es doble: por un lado, documenta un experimento de compresión agresiva con licencia derivada restrictiva (qwen-research); por otro, sirve como referencia práctica de un formato de pesos alternativo (`.hpkia`) que requiere un runtime propio y no es compatible con las herramientas estándar del ecosistema (llama.cpp, vLLM, transformers). El autor reporta velocidades de decodificación de 46 a 61 tok/s en una RTX 5060 de 8 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parámetros totales | ~3.090 millones (heredados del modelo base) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos en el modelo base; el cartucho reporta `max_seq=8192` en las pruebas del autor |
| Tipos de cuantización | Perfil `p2`: FP8 en atención, RVQ asimétrico G=4 L=2 en FFN, RVQ L=3 en bloque 0 y capa de salida |
| Idiomas soportados | no disponible en la información del cartucho; el modelo base Qwen2.5 declara soporte multilingüe (más de 29 idiomas) |
| Licencia | qwen-research (motor HPKIA bajo Apache-2.0; pesos base sujetos a la licencia upstream) |
| Formato de pesos | `.hpkia` v2.0 (binario puro, sin pickle, mmap-ready); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El cartucho HPKIA no incluye entrenamiento adicional: es una recompresión del Qwen2.5-3B-Instruct original. La arquitectura subyacente es un transformer decoder-only de Qwen2, con atención de múltiples cabezas con RoPE, normalización RMSNorm y activación SwiGLU en las capas feed-forward. El modelo base fue entrenado por Alibaba con un corpus multilingüe de aproximadamente 18 billones de tokens y posteriormente ajustado con instrucciones y optimización de preferencias (DPO) para alineamiento conversacional.

La innovación técnica del cartucho está en el pipeline de compresión HPKIA v2.0: (1) transformada de Hadamard rápida de tamaño 128 (FWHT128) para rotar los pesos y facilitar una cuantización más uniforme; (2) cuantización vectorial residual asimétrica (RVQ) que descompone los pesos en varias etapas de codebooks, con parámetros G=4 (número de grupos) y L=2 (niveles residuales) en las capas FFN, y L=3 en el bloque 0 y la capa de salida; (3) FP8 para las proyecciones de atención; y (4) un runtime Triton que gestiona la precarga por chunks (Chunk512) y el caché KV en BF16 o FP8. El resultado es un fichero de 1.862,77 MB que se carga con `mmap` y se ejecuta mediante `python -m engine.v2_triton`.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste de instrucciones de Qwen2.5-3B-Instruct.
- Razonamiento paso a paso en matemáticas y álgebra elemental (el autor reporta resolución correcta de un problema de motos y carros y detección de premisa falsa).
- Generación de código en Python (el autor cita una función `agrupar_anagramas` funcional).
- Salida estructurada en JSON puro, útil para integraciones programáticas.
- Capacidades multilingües del modelo base (el cartucho no declara idiomas propios; se asume la cobertura del Qwen2.5 original).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think en el cartucho.

## Casos de uso

- Despliegue en GPUs de consumo con 8 GB de VRAM: el cartucho está diseñado para caber y ejecutarse en una RTX 5060 de 8 GB, lo que permite prototipado local de asistentes conversacionales sin infraestructura de datacenter.
- Generación de código en entornos con recursos limitados: el modelo produce funciones Python correctas y salida JSON, adecuado para asistentes de programación en estaciones de trabajo modestas.
- Razonamiento matemático de nivel educativo: resolución de problemas algebraicos paso a paso, útil en herramientas de tutoría o validación de ejercicios.
- Extracción de datos estructurados: la capacidad de emitir JSON puro permite usarlo en pipelines de parseo de documentos o formularios, siempre que se valide la salida.
- Experimentación con formatos de pesos alternativos: sirve como banco de pruebas para investigadores que quieran evaluar compresión RVQ + Hadamard frente a cuantizaciones estándar (GPTQ, AWQ, GGUF).
- Detección de premisas falsas en QA: el autor reporta comportamiento correcto ante preguntas con supuestos inválidos, útil en filtros de calidad de respuestas.
- Evaluación comparativa de runtimes: al requerir el motor HPKIA, permite medir latencia y throughput de un runtime Triton propio frente a vLLM o llama.cpp en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas de velocidad y una suite cualitativa:

| Prueba | Resultado | Entorno |
|---|---|---|
| Decodificación (max_seq=8192, KV BF16) | 46,0 – 61,1 tok/s | RTX 5060 8 GB, Windows WDDM |
| Suite cualitativa CLI | Código Python limpio, álgebra paso a paso, detección de premisa falsa, JSON puro | RTX 5060 8 GB |
| Tamaño del cartucho | 1.862,77 MB | Fichero `qwen25_3b_p2.hpkia` |

## Requisitos de hardware

- VRAM estimada: el cartucho ocupa 1.862,77 MB en disco; en ejecución con caché KV en BF16 y `max_seq=8192` el autor lo ejecuta en 8 GB de VRAM, por lo que se estima un consumo de entre 4 y 7 GB según longitud de contexto.
- GPU recomendadas: RTX 5060 8 GB (validada por el autor); por capacidad, también deberían servir RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100, aunque no hay validación publicada en estas.
- Cabe en GPU de consumo: sí, al menos en RTX 5060 de 8 GB según el autor.
- Opciones de despliegue: exclusivamente el runtime HPKIA v2.0 (`python -m engine.v2_triton`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers sin conversión previa.
- Latencia y throughput: 46,0 – 61,1 tok/s en decodificación sobre RTX 5060 8 GB con Windows WDDM; no se reportan métricas de prefill ni latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HPKIA-Qwen2.5-3B-p2 | ~3,09 B | 32.768 (base); 8.192 en pruebas | `.hpkia` v2.0 | qwen-research | Hugging Face, runtime propio |
| Qwen2.5-3B-Instruct (original) | ~3,09 B | 32.768 (ampliable a 131.072) | safetensors | qwen-research | Hugging Face, transformers/vLLM |
| Llama-3.2-3B-Instruct | ~3,21 B | 131.072 | safetensors, GGUF | Llama 3.2 Community License | Hugging Face, ecosistema amplio |
| Phi-3.5-mini-instruct | ~3,8 B | 131.072 | safetensors, GGUF | MIT | Hugging Face, ecosistema amplio |

La comparativa de rendimiento frente a estas alternativas no está disponible: el autor no publica benchmarks de calidad, solo velocidad en su propio runtime.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial en determinados supuestos; es imprescindible revisar los términos upstream antes de cualquier despliegue productivo.
- Formato propietario `.hpkia`: requiere el motor HPKIA v2.0 y no funciona con las herramientas estándar del ecosistema, lo que limita la portabilidad y el soporte comunitario.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de la calidad de la compresión ni de la fidelidad respecto al modelo original.
- Riesgo de degradación por cuantización agresiva: la combinación de FP8 en atención y RVQ en FFN puede introducir pérdida de precisión no cuantificada en la model card.
- Riesgo de alucinación inherente al modelo base de 3B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Contexto efectivo limitado en las pruebas a 8.192 tokens, aunque el modelo base soporte 32.768.
- Idiomas no declarados en el cartucho: se asume la cobertura multilingüe del Qwen2.5 original, pero no hay verificación.
- Sin soporte documentado de tool calling, agentes o visión: no debe asumirse para pipelines que dependan de estas capacidades.
- Fecha de creación del repositorio (2026-12-01) posterior a la de esta ficha: conviene verificar la vigencia y el mantenimiento del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thi2011/HPKIA-Qwen2.5-3B-p2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Repositorio del motor HPKIA: https://github.com/thiag02011/HPKIA
