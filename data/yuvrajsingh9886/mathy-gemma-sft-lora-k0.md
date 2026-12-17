# YuvrajSingh9886/mathy-gemma-sft-lora-k0

## Resumen

Mathy SFT LoRA (train-k=0) es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario YuvrajSingh9886 sobre el modelo base HuggingFaceTB/SmolLM2-360M-Instruct. Su propósito declarado es el razonamiento matemático elemental, evaluado específicamente sobre el conjunto de test de GSM8K con tres semillas y en modo de evaluación k=0. El repositorio contiene únicamente el estado final del entrenamiento (`final/`), sin checkpoints intermedios.

Se trata de un artefacto experimental de bajo perfil (0 descargas, 0 likes en el momento de la consulta) orientado a explorar el ajuste de un modelo de 360 millones de parámetros con LoRA para tareas aritméticas de cadena de pensamiento. La relevancia práctica es limitada: sirve como referencia reproducible de un pipeline SFT sobre SmolLM2-360M-Instruct, no como un modelo listo para producción.

La información disponible es mínima: la model card no detalla hiperparámetros, composición del dataset, rangos LoRA ni resultados numéricos de la evaluación. Todo dato no presente en la información proporcionada se marca explícitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) con adaptador LoRA |
| Parametros totales | 360M en el modelo base; rango y parámetros del adaptador LoRA: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la del modelo base SmolLM2-360M-Instruct no se detalla aquí) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (la model card no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (según tags del repositorio) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante SFT sobre HuggingFaceTB/SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros. El sufijo "k0" hace referencia al modo de evaluación con k=0, y la model card indica que la evaluación se realizó sobre el test de GSM8K con tres semillas en ese ajuste. No se especifican el rango LoRA, el alpha, la tasa de aprendizaje, el número de pasos ni la composición exacta del dataset de entrenamiento; los artefactos del dataset se referencian en `YuvrajSingh9886/Mathy/sft/lora-k0/`, pero su contenido no está detallado en la información disponible.

No hay evidencia en la información proporcionada de RLHF, DPO ni de innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El entrenamiento se limita al ajuste supervisado sobre el modelo base, con un único checkpoint final (`final/`).

## Capacidades

- Generación de texto y razonamiento aritmético elemental orientado a problemas de tipo GSM8K.
- Resolución de problemas matemáticos de varios pasos mediante cadenas de razonamiento (el formato exacto de salida no está documentado).
- Hereda las capacidades conversacionales básicas de SmolLM2-360M-Instruct al ser un adaptador sobre él.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible; el entrenamiento declarado se centra en matemáticas.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación reproducible de SFT con LoRA sobre modelos pequeños: el repositorio permite reproducir el protocolo de evaluación en GSM8K con tres semillas y k=0, útil para investigar la varianza de resultados en modelos de 360M.
- Prototipado educativo de razonamiento matemático: sirve para demostrar cómo un ajuste LoRA sobre SmolLM2-360M-Instruct modifica el comportamiento aritmético de un modelo base pequeño en entornos de laboratorio o docencia.
- Baseline en experimentos de ablación: al ser un checkpoint único sin intermedios, puede usarse como punto de comparación frente a otros ajustes (distintos k, datasets o rangos LoRA) en estudios de escalado de datos matemáticos.
- Inferencia en hardware muy limitado: al partir de un modelo de 360M, es viable ejecutarlo en CPU o GPUs de gama baja para pruebas de concepto de generación matemática, siempre que se acepte su fiabilidad limitada.
- Generación de datos sintéticos de cadena de pensamiento a pequeña escala: puede emplearse para producir borradores de soluciones aritméticas que luego se filtran manualmente en pipelines de destilación.
- Investigación sobre alucinación en modelos pequeños: su tamaño y dominio acotado lo hacen adecuado para estudiar patrones de error aritmético y calibrar mecanismos de verificación.

## Benchmarks y rendimiento

La model card menciona una evaluación en GSM8K test con tres semillas y eval-k=0, pero no publica los valores numéricos obtenidos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 360M parámetros; en FP16 ocuparía aproximadamente 0,7 GB de pesos, y en cuantización de 8 bits o 4 bits, menos de 0,5 GB. Los valores exactos para el adaptador no están disponibles.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada para el modelo base; también es viable en CPU.
- Cabe en GPU consumer: sí, con holgura, en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: al ser un adaptador LoRA sobre SmolLM2-360M-Instruct, puede cargarse con la librería `transformers` (PEFT) y, tras fusionar el adaptador, convertirse a GGUF para llama.cpp u Ollama. vLLM y TGI son compatibles con el modelo base, aunque la información disponible no documenta configuraciones específicas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mathy SFT LoRA (train-k=0) | 360M (base) + LoRA | No disponible | SFT matemático sobre SmolLM2-360M-Instruct | Apache-2.0 | Hugging Face (0 descargas) |
| SmolLM2-360M-Instruct | 360M | No disponible en esta ficha | Modelo instructivo generalista | Apache-2.0 | Hugging Face (modelo base) |
| SmolLM2-1.7B-Instruct | 1.7B | No disponible en esta ficha | Modelo instructivo generalista de mayor tamaño | Apache-2.0 | Hugging Face |
| Qwen2.5-Math-1.5B-Instruct | 1.5B | No disponible en esta ficha | Especializado en matemáticas | No disponible en esta ficha | Hugging Face |

La comparación es cualitativa: no hay resultados de benchmarks publicados para el adaptador que permitan contrastar rendimiento numérico frente a estas alternativas.

## Limitaciones y advertencias

- Tamaño muy reducido (360M): la capacidad de razonamiento matemático complejo es inherentemente limitada, incluso tras el ajuste SFT.
- Riesgo de alucinación elevado en cálculos aritméticos y problemas de varios pasos, típico de modelos de esta escala.
- La model card no documenta el dataset de entrenamiento, los hiperparámetros LoRA ni los resultados numéricos de la evaluación, lo que impide verificar el rendimiento real.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar también las condiciones del modelo base SmolLM2-360M-Instruct (también Apache-2.0 según la información disponible).
- No se declaran idiomas soportados; no hay garantía de comportamiento multilingüe.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- El checkpoint es único (`final/`), sin intermedios, lo que dificulta el análisis de la curva de entrenamiento.
- No apto para producción sin una evaluación propia exhaustiva en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-lora-k0
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset referenciado en la model card: `YuvrajSingh9886/Mathy/sft/lora-k0/` (ruta mencionada, sin URL directa en la información proporcionada)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
