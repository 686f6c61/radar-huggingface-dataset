# paolimo/Qwen3-0.6B-reasons-GGUF

## Resumen

Qwen3-0.6B-reasons-GGUF es un ajuste fino completo del modelo Qwen3-0.6B de Alibaba, publicado por el usuario paolimo. El modelo no es un asistente conversacional general, sino un clasificador de texto muy especializado: recibe la razón escrita por un jugador para elegir una seta en el videojuego educativo *Undergrowth* (curso E-Health del Politecnico di Milano) y la asigna a una de seis etiquetas predefinidas (`soilread`, `scrollread`, `rootchecked`, `itwasbig`, `iwastold`, `unclear`). El objetivo pedagógico es evaluar la calidad del juicio del jugador sobre información sanitaria.

El modelo parte de la arquitectura Qwen3 con 596.049.920 parámetros y se ha fine-tuneado sobre 2.818 razones sintéticas en inglés e italiano, generadas por un modelo mayor. Se distribuye únicamente en formato GGUF con cuantización Q4_K_M (tamaño del repositorio: 0,4 GB) y licencia Apache-2.0, heredada del modelo base. La evaluación reportada por el autor es muy alta: 98,5% sobre un conjunto de 65 casos y 100% sobre 50 casos de validación, frente al 61,5% y 56% del Qwen3-0.6B sin ajustar.

Su relevancia es acotada pero clara: demuestra que un modelo de menos de 600 millones de parámetros, cuantizado a 4 bits y con una gramática GBNF que restringe la salida, puede sustituir a un modelo mayor en una tarea de clasificación cerrada con contexto de juego, con un coste de inferencia mínimo y ejecutable en CPU o GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B), ajuste fino completo para clasificacion |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del Qwen3-0.6B base) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repositorio) |
| Idiomas soportados | Ingles e italiano |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 0,4 GB); pesos originales en safetensors solo en el modelo base |
| Tamano del repositorio | 0,4 GB |
| Pipeline declarado | text-classification |
| Etiquetas de salida | 6 (`soilread`, `scrollread`, `rootchecked`, `itwasbig`, `iwastold`, `unclear`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 del checkpoint base Qwen/Qwen3-0.6B, un transformer decoder-only denso de aproximadamente 596 millones de parámetros. Sobre esa base se realizó un ajuste fino completo (no LoRA ni adaptadores) orientado a una tarea de clasificación de una sola etiqueta, formulada como generación restringida: el prompt del juego más una gramática GBNF que solo permite emitir una de las seis etiquetas válidas. Esta restricción gramatical es clave para que un modelo de este tamaño produzca salidas deterministas y parseables.

Los datos de entrenamiento son 2.818 razones de jugador sintéticas, redactadas por un modelo abierto de mayor tamaño, en inglés e italiano. El entrenamiento se ejecutó durante 2 épocas, con batch de 16 y learning rate 2e-5, sobre una GPU T4. Posteriormente los pesos se convirtieron con `convert_hf_to_gguf.py` de llama.cpp y se cuantizaron a Q4_K_M. La model card no detalla la composición exacta del dataset (balance entre etiquetas, proporción inglés/italiano) ni si hubo etapas de RLHF o DPO, algo esperable en un ajuste supervisado de clasificación.

## Capacidades

- Clasificación de texto cerrada: asigna una razón de jugador a una de las seis etiquetas del juego.
- Salida de una sola etiqueta, no texto libre; está diseñado exclusivamente para el prompt de clasificación de *Undergrowth*.
- Funciona con decodificación restringida mediante gramática GBNF, lo que garantiza que la salida pertenezca al conjunto de etiquetas.
- Multilingüe limitado: inglés e italiano, los dos idiomas del dataset de entrenamiento.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- No está pensado como modelo conversacional general pese a la etiqueta `conversational` del repositorio.

## Casos de uso

- Clasificación de respuestas en *Undergrowth*: integrado en el bucle del juego, recibe la razón escrita por el jugador y devuelve la etiqueta que el sistema usa para evaluar su criterio sobre información sanitaria.
- Evaluación educativa automatizada: permite puntuar respuestas abiertas de estudiantes en cursos de E-Health sin intervención manual, con la gramática GBNF garantizando etiquetas válidas.
- Despliegue en local o en el navegador: al ocupar 0,4 GB en Q4_K_M, puede ejecutarse con llama.cpp u Ollama en equipos sin GPU dedicada, lo que facilita su uso en aulas o entornos con recursos limitados.
- Prototipado de clasificadores de texto especializados: sirve como plantilla para adaptar un modelo pequeño a un conjunto cerrado de etiquetas con datos sintéticos y decodificación restringida.
- Filtrado de texto en pipelines de datos: puede etiquetar razones o justificaciones breves en inglés o italiano dentro de un flujo mayor de procesamiento.
- Investigación sobre ajuste fino de modelos pequeños: caso reproducible de fine-tuning completo de un modelo de 0,6B con evaluación documentada frente al base, útil para estudiar el efecto del ajuste en tareas cerradas.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Casos | Qwen3-0.6B-reasons (Q4_K_M) | Qwen3-0.6B base |
|---|---|---|---|
| Conjunto de compuerta (gating set) | 65 | 98,5% | 61,5% |
| Conjunto de validacion reservado | 50 | 100% | 56% |

Las evaluaciones se realizaron con el prompt del juego y una gramática GBNF que restringe la salida a las etiquetas ofrecidas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en Q4_K_M (repositorio de 0,4 GB más overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se hizo en una T4, lo que da una referencia de que la inferencia es trivial en ese hardware.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con soporte de gramáticas GBNF), Ollama y otros runtimes compatibles con GGUF. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia en CPU y muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-0.6B-reasons (este) | 596 M | No disponible | 98,5% / 100% (gating / held-out) | Apache-2.0 | GGUF Q4_K_M |
| Qwen3-0.6B (base) | 596 M | No disponible | 61,5% / 56% | Apache-2.0 | Safetensors y GGUF |
| Otros clasificadores especializados de 0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa más relevante es contra el modelo base, que pierde entre 37 y 44 puntos porcentuales en la tarea sin el ajuste fino ni la gramática. No se dispone de datos de benchmarks frente a otros modelos de clasificación de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo de propósito único: solo responde con una de las seis etiquetas del juego; fuera de ese prompt su comportamiento no está garantizado.
- Entrenado sobre datos sintéticos generados por un modelo mayor, lo que puede introducir sesgos de estilo o de distribución respecto a razones escritas por jugadores reales.
- Evaluación con conjuntos pequeños (65 y 50 casos); las cifras de 98,5% y 100% tienen alta varianza e intervalos de confianza amplios.
- Solo cubre inglés e italiano; no se ha validado en castellano ni en otros idiomas.
- Riesgo de alucinación bajo en la tarea cerrada gracias a la gramática GBNF, pero la salida depende de que la gramática esté correctamente configurada en el runtime.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo base Qwen3-0.6B impone sus propios términos; conviene revisar la licencia del checkpoint original antes de un despliegue comercial.
- No se documentan sesgos específicos ni evaluaciones de robustez; el autor no publica análisis de errores por etiqueta.
- El repositorio tiene 180 descargas y 0 likes, por lo que la validación por parte de la comunidad es prácticamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paolimo/Qwen3-0.6B-reasons-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Herramienta de conversión y cuantización (llama.cpp): https://github.com/ggerganov/llama.cpp
- Documentación de gramáticas GBNF en llama.cpp: https://github.com/ggerganov/llama.cpp/blob/master/grammars/README.md
