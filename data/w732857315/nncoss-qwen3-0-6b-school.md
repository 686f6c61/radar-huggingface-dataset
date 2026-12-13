# w732857315/nncoss-Qwen3-0.6B-school

## Resumen

nncoss-Qwen3-0.6B-school es un ajuste fino (fine-tuning) del modelo Qwen3-0.6B de Alibaba, desarrollado por el usuario w732857315 como parte del proyecto nncoss. Se trata de un experimento controlado de aprendizaje por rechazo (rejection sampling) y RFT sobre un banco de preguntas de primaria y secundaria (K-12) de elaboración propia. El resultado es un modelo especializado en resolver problemas escolares con un protocolo de herramientas concreto, no un modelo de propósito general.

El modelo parte de la arquitectura transformer densa de Qwen3-0.6B, con 751,6 millones de parámetros totales según los pesos safetensors publicados, y se distribuye en dos formatos: un checkpoint estándar en f32 (3,0 GB) compatible con transformers y un paquete cuantizado Q4 propietario (330 MB) para el motor nncoss, que funciona tanto en nativo como en WASM. La licencia es Apache-2.0, heredada del modelo base.

Su relevancia es acotada pero interesante para investigación: demuestra una mejora medible en la precisión de respuestas escolares dentro de un protocolo de herramientas concreto (del 55,0% al 76,5% en la condición "sin pensamiento + herramientas"), a costa de una degradación de 11 a 13 puntos en preguntas de conocimiento tipo test. Es, por tanto, un caso de estudio sobre especialización estrecha y sus compromisos, no una alternativa a modelos generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajustado con LoRA y fusionado |
| Parametros totales | 751.632.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | f32 (safetensors) y Q4 propietario en formato .nncoss (GPTQ calibrado y destilado) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (f32) y .nncoss (Q4, un solo archivo con decodificador y tokenizer.json) |

## Arquitectura y entrenamiento

El modelo es un transformer denso Qwen3-0.6B sobre el que se aplicó un ajuste fino LoRA con rango 16, alpha 32, tasa de aprendizaje 1e-4 y una época. El entrenamiento se basa en aprendizaje por rechazo: se generaron trayectorias con el modelo base bajo cuatro condiciones (con y sin modo de pensamiento, con y sin herramientas), se recogieron 849 registros de tarea y se retuvieron 575 trayectorias que pasaron la validación por respuesta o por test. A las trayectorias sin herramientas se les añadió contexto de herramientas y se filtraron por longitud total no superior a 2.600 tokens, resultando en 891 ejemplos efectivos de entrenamiento.

Tras fusionar el LoRA, se realizó una calibración GPTQ y una destilación de 300 pasos para producir el paquete Q4. El banco de preguntas original consta de 1.161 preguntas de entrenamiento y 427 de reserva (held-out), y solo las de entrenamiento se usaron para muestrear trayectorias. No se documenta en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset más allá de este banco K-12 de autoría propia.

## Capacidades

- Generación de texto y razonamiento en el dominio de preguntas escolares (K-12) en chino e inglés.
- Resolución de problemas con protocolo de herramientas (tool calling) bajo las condiciones definidas en el experimento.
- Modo de pensamiento (thinking) y modo sin pensamiento, ambos contemplados en el entrenamiento (etiquetas think heredadas de Qwen3).
- Seguimiento de instrucciones y formato de respuesta dentro del banco de preguntas de autoría propia.
- Capacidades multilingües limitadas a chino e inglés.
- No se documentan capacidades de visión, audio, agentes multi-paso generales ni function calling fuera del protocolo experimental.

## Casos de uso

- Investigación sobre aprendizaje por rechazo: el modelo sirve como referencia reproducible para estudiar cómo el rejection sampling y el RFT afectan a la precisión en dominios estrechos, con datos y trayectorias publicados en el dataset complementario.
- Evaluación de motores de inferencia ligeros: el paquete Q4 .nncoss permite probar el motor nncoss en nativo y en WASM (wasmtime) con un modelo de 330 MB, útil para validar despliegues en entornos con recursos muy limitados.
- Despliegue en el navegador: al compilar el motor a wasm32-unknown-unknown con simd128, el modelo puede ejecutarse en un host WASM, lo que resulta adecuado para demos educativas o prototipos sin backend.
- Tutoría escolar acotada: dentro del banco de preguntas de primaria y secundaria y con el protocolo de herramientas del experimento, el modelo responde con una precisión medida del 76,5% en la condición sin pensamiento con herramientas.
- Estudio de compromisos (trade-offs) de especialización: útil para analizar la pérdida de conocimiento general (11-13 puntos en preguntas tipo test) al especializar un modelo pequeño, como caso práctico en informes técnicos.
- Base para experimentos de destilación y cuantización: el par f32/Q4 con calibración GPTQ y 300 pasos de destilación sirve para comparar la fidelidad de la cuantización en modelos de menos de 1.000 millones de parámetros.
- Pruebas de integración en pipelines de CI propios: aunque el autor indica que estos archivos no están en la CI de nncoss, el checkpoint safetensors puede cargarse con transformers para pruebas de regresión.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son del experimento del autor sobre su propio banco de preguntas, no sobre benchmarks estándar:

| Metrica | Base Q4 | Modelo ajustado | Diferencia |
|---|---|---|---|
| Precisión en condición "sin pensamiento + herramientas" | 55,0% | 76,5% | +21,5 puntos |
| Preguntas de conocimiento tipo test | referencia | — | -11 a -13 puntos |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El autor advierte explícitamente que los resultados solo aplican a su banco de preguntas y protocolo de herramientas, y no deben extrapolarse.

## Requisitos de hardware

- VRAM estimada: el checkpoint f32 de 3,0 GB requiere aproximadamente 3 GB solo para pesos, más overhead de activaciones y KV cache; el paquete Q4 de 330 MB reduce el requisito a menos de 1 GB en inferencia.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más para el formato Q4; para f32 se recomienda al menos 6-8 GB (RTX 3060, RTX 4060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en todas las GPU modernas con 4 GB o más usando el paquete Q4; también en CPU y en WASM.
- Opciones de despliegue: motor nncoss (CLI `nncoss chat`, `nncoss tui`, `nncoss web`), compilación a wasm32-unknown-unknown con wasmtime, y transformers para el checkpoint safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible. El motor nativo activa vectorización AVX2 y pool de hilos, y soporta Vulkan (`--gpu`); la ruta WASM usa simd128 y es bit a bit idéntica a la nativa, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nncoss-Qwen3-0.6B-school | 751,6 M | no disponible | Apache-2.0 | Hugging Face (safetensors y .nncoss) | Especializado en banco K-12 propio; 70 descargas |
| Qwen/Qwen3-0.6B (base) | ~0,6 B | no disponible en esta ficha | Apache-2.0 | Hugging Face | Modelo general del que deriva; referencia del experimento |
| Otros ajustes Qwen3-0.6B de la comunidad | ~0,6 B | variable | Apache-2.0 habitualmente | Hugging Face | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de benchmarks comparables publicados para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de experimento a pequeña escala, de un solo turno y centrado en un banco de preguntas K-12 de autoría propia; no es un sustituto de modelos generales.
- Degradación medida de 11 a 13 puntos en preguntas de conocimiento tipo test respecto al base, lo que indica pérdida de conocimiento general.
- Los resultados (55,0% a 76,5%) solo son válidos para el banco de preguntas y el protocolo de herramientas del experimento; no deben extrapolarse a otros benchmarks.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un modelo de 0,6 B, la fiabilidad factual fuera del dominio entrenado es limitada.
- Idiomas limitados a chino e inglés; no se documenta soporte de castellano.
- El paquete Q4 usa un formato propietario (.nncoss) que requiere el motor nncoss; no es directamente compatible con llama.cpp, Ollama ni vLLM.
- Los archivos publicados no están incluidos en la CI de aceptación de modelos de nncoss, por lo que no cuentan con validación automatizada del proyecto.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías y el modelo hereda las limitaciones del base Qwen3-0.6B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/w732857315/nncoss-Qwen3-0.6B-school
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/w732857315/nncoss-qwen3-0.6b-school-r1-data
- Repositorio del motor nncoss: https://github.com/732857315/nncoss
- Documentación de experimentos (referenciada en la model card): `docs/brain-experiments.md` y `docs/decisions.md` dentro del repositorio nncoss
