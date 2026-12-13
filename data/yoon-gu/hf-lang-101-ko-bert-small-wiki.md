# yoon-gu/hf-lang-101-ko-bert-small-wiki

## Resumen

hf-lang-101-ko-bert-small-wiki es un modelo BERT pequeño para coreano, entrenado desde cero por el autor yoon-gu como material didáctico del libro "Hugging Face로 시작하는 언어모델" (capítulo 11, edición de modelos de decisión). No es un modelo orientado a producción: el propio autor lo describe como un modelo de práctica con rendimiento bajo, pensado para ilustrar el flujo completo de preentrenamiento de un modelo de lenguaje enmascarado (MLM) sobre datos reales.

Arquitectura BERT de 4 capas, dimensión oculta 256 y 4 cabezas de atención, con aproximadamente 11,48 millones de parámetros totales (confirmado por los pesos en safetensors) y una longitud máxima de secuencia de 128 tokens. El tokenizador se toma prestado de klue/bert-base, con un vocabulario de 32.000 tokens, lo que permite reutilizar infraestructura y vocabulario ya conocido del ecosistema coreano.

El modelo se entrenó sobre 500.000 párrafos de Wikipedia en coreano durante 2 épocas (batch 32, learning rate 5e-4) en una GPU T4 en unos 22 minutos, alcanzando una pérdida MLM de 3,02 en el conjunto de prueba de párrafos de Wikipedia. Su relevancia es exclusivamente educativa: sirve como referencia mínima reproducible para entender el preentrenamiento de un encoder coreano y el pipeline fill-mask de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, masked language modeling) |
| Parametros totales | 11.483.136 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser un modelo de 11,5 M de parametros, la cuantizacion no aporta beneficio practico) |
| Idiomas soportados | coreano (ko) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

BERT estándar de tipo encoder con 4 capas, dimensión oculta 256, 4 cabezas de atención y un máximo de 128 tokens por secuencia. El tokenizador es el de klue/bert-base (vocabulario de 32.000 tokens), reutilizado sin modificaciones. El objetivo de entrenamiento es masked language modeling (MLM) clásico, sin datos de RLHF, DPO ni ajuste instruccional; no se menciona ninguna innovación arquitectónica adicional (atención lineal, decodificación especulativa, etc.).

Los datos de entrenamiento son 500.000 párrafos procedentes de Wikipedia en coreano (dataset wikimedia/wikipedia, versión 20231101.ko). El entrenamiento se realizó durante 2 épocas con batch de 32 y learning rate 5e-4 en una GPU T4, con un tiempo total de aproximadamente 22 minutos. La pérdida MLM reportada sobre párrafos de prueba de Wikipedia es de 3,02, un valor alto que es coherente con el carácter didáctico y el reducido tamaño del modelo. El código de entrenamiento está disponible en el repositorio GitHub del autor, en el notebook decision/11_ko_bert_pretrain.

## Capacidades

- Relleno de máscaras (fill-mask): predice el token enmascarado en una frase coreana, uso principal del pipeline declarado.
- Comprensión léxica y semántica básica del coreano a nivel de frase corta (hasta 128 tokens).
- Extracción de representaciones contextuales del encoder, reutilizables para tareas posteriores (clasificación, NER) mediante fine-tuning.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Multilingüismo: únicamente coreano; no se ha entrenado ni evaluado en otros idiomas.
- No es un modelo generativo de texto libre: solo produce distribuciones sobre el vocabulario en posiciones enmascaradas.

## Casos de uso

- Docencia y talleres sobre preentrenamiento de modelos de lenguaje: el modelo sirve para reproducir de principio a fin el pipeline MLM en coreano en menos de media hora de GPU, con código público en GitHub.
- Demostración del pipeline fill-mask de transformers: permite mostrar en clase cómo cargar un modelo desde el Hub y obtener predicciones sobre una frase coreana con una sola llamada a pipeline.
- Fine-tuning de tareas de clasificación de frases cortas en coreano: al ser un encoder de 11,5 M de parámetros, se puede ajustar en CPU o en GPU de gama baja para experimentos de clasificación de textos breves (titulares, reseñas cortas).
- Prototipado de sistemas de autocompletado léxico en coreano: útil para validar la integración de un corrector o sugeridor de palabras en una aplicación didáctica, asumiendo la baja calidad de las predicciones.
- Experimentos de comparación de tokenizadores: al usar el vocabulario de klue/bert-base, permite estudiar el efecto del tokenizador sobre el rendimiento de un encoder pequeño entrenado desde cero.
- Generación de material de evaluación de modelos pequeños: sirve como línea base mínima para medir cuánto mejora un modelo coreano de mayor tamaño o con más datos en la misma tarea MLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado por el autor es la pérdida MLM sobre párrafos de prueba de Wikipedia en coreano: 3,02.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en fp32 (11,5 M de parámetros), por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: no requiere GPU; una T4 basta para entrenamiento en 22 minutos, y la inferencia funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en Raspberry Pi para inferencia puntual.
- Opciones de despliegue: transformers (pipeline fill-mask), PyTorch nativo; no se han publicado conversiones a GGUF, ONNX ni integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo, la latencia en CPU es del orden de milisegundos por frase.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hf-lang-101-ko-bert-small-wiki | 11,5 M | 128 | ko | CC BY-SA 4.0 | Hugging Face |
| klue/bert-base | 110 M aprox. | 512 | ko | no disponible en la informacion proporcionada | Hugging Face |
| bert-base-multilingual-cased | 178 M aprox. | 512 | multilingue | Apache 2.0 | Hugging Face |

La comparación con klue/bert-base es la más directa: este modelo reutiliza su tokenizador pero es aproximadamente diez veces más pequeño y con la mitad de longitud de contexto. Frente a bert-base-multilingual-cased, el modelo de yoon-gu está especializado solo en coreano y carece de cobertura multilingüe. No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo reconocido por el propio autor: es un modelo de práctica, no apto para producción.
- Pérdida MLM de 3,02, alta para estándares de modelos coreanos de mayor tamaño; las predicciones serán frecuentemente incorrectas.
- Ventana de contexto muy corta (128 tokens), insuficiente para documentos o conversaciones largas.
- Entrenado solo con párrafos de Wikipedia: sesgos y cobertura limitados al registro enciclopédico coreano.
- Riesgo alto de alucinación léxica en fill-mask: el modelo puede predecir tokens plausibles pero semánticamente incorrectos.
- Solo coreano; no se ha evaluado en otros idiomas ni en dominios distintos de Wikipedia.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y obliga a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- No hay garantías de mantenimiento ni de soporte por parte del autor; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoon-gu/hf-lang-101-ko-bert-small-wiki
- Repositorio de código y notebooks: https://github.com/yoon-gu/hf-lang-101
- Tokenizador de referencia: https://huggingface.co/klue/bert-base
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
