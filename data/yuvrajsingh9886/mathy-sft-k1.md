# YuvrajSingh9886/mathy-sft-k1

## Resumen

Mathy SFT k1 es un ajuste fino completo (*full fine-tuning*) del modelo SmolLM2-360M-Instruct de HuggingFaceTB, publicado por el usuario YuvrajSingh9886 bajo licencia Apache 2.0. El modelo está orientado a tareas matemáticas, según indican las etiquetas de la model card (`mathy`, `gsm8k`, `sft`), y se ha entrenado con un único ejemplo de demostración en los prompts de entrenamiento (*train-k=1*), una configuración experimental de ajuste supervisado sobre un modelo base pequeño.

Con 361,8 millones de parámetros y un repositorio de 4,3 GB (que incluye pesos en formato safetensors y artefactos del entrenador), se trata de un modelo compacto pensado para experimentación en razonamiento matemático de nivel escolar (GSM8K) y para ejecutarse en hardware muy modesto. Su relevancia es limitada fuera del contexto de investigación: no hay descargas ni valoraciones registradas, y la model card es mínima, sin detalles sobre datos de entrenamiento, hiperparámetros ni evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la del modelo base SmolLM2-360M-Instruct es de 8.192 tokens, no confirmada en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-360M-Instruct, un transformer decoder-only de la familia SmolLM2 de HuggingFaceTB. El ajuste realizado es un *full fine-tuning* (actualización de todos los parámetros) sobre el modelo instruct, según indican las etiquetas `full-ft` y `base_model:finetune:HuggingFaceTB/SmolLM2-360M-Instruct`.

La model card indica que el entrenamiento se realizó con un solo ejemplo de demostración en los prompts (*train-k=1*) y que el repositorio contiene únicamente el directorio `final/` del entrenador. No se especifican el número de tokens de entrenamiento, la composición del dataset (más allá de la referencia a GSM8K en las etiquetas), ni si se emplearon técnicas de RLHF, DPO o decodificación especulativa. Tampoco se documentan innovaciones técnicas adicionales.

## Capacidades

- Generación de texto en inglés (idioma del modelo base; no confirmado en la model card).
- Razonamiento matemático de nivel escolar, orientado a problemas tipo GSM8K según las etiquetas del repositorio.
- Ajuste supervisado sobre instrucciones (hereda el formato instruct de SmolLM2-360M-Instruct).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación académica en ajuste fino matemático: el modelo sirve como punto de partida para estudiar el efecto de configuraciones de SFT con pocos ejemplos (*k=1*) sobre modelos pequeños, comparando con el modelo base sin ajustar.
- Evaluación de razonamiento aritmético en entornos educativos: puede emplearse para generar soluciones paso a paso a problemas de matemáticas de primaria y secundaria, siempre con validación humana.
- Prototipado de asistentes matemáticos en dispositivos de bajos recursos: sus 361 millones de parámetros permiten ejecutarlo en CPU o en GPU de gama de entrada para demos locales.
- Generación de datasets sintéticos de problemas matemáticos: el modelo puede producir variaciones de enunciados y soluciones para aumentar corpus de entrenamiento, filtradas posteriormente por verificación simbólica.
- Investigación sobre calibración y alucinación en modelos pequeños: útil para medir la fiabilidad de respuestas matemáticas en modelos de menos de 1.000 millones de parámetros.
- Pruebas de pipelines de despliegue ligero (llama.cpp, Ollama, Transformers): sirve para validar infraestructura de inferencia con un modelo pequeño antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp16 (361,8 M de parámetros); alrededor de 0,4 GB en cuantización de 8 bits y 0,2 GB en 4 bits (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) y en placas integradas con suficiente memoria RAM.
- Opciones de despliegue: Transformers (PyTorch), llama.cpp, Ollama y TGI (previo a la conversión a GGUF si se requiere).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mathy SFT k1 (este modelo) | 361,8 M | no disponible | Apache 2.0 | Ajuste completo sobre SmolLM2-360M-Instruct con SFT matemático; sin benchmarks publicados |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens (según documentación del modelo base) | Apache 2.0 | Modelo base sin ajuste matemático específico; ampliamente evaluado por HuggingFaceTB |
| SmolLM2-1.7B-Instruct | 1.700 M | 8.192 tokens (según documentación del modelo base) | Apache 2.0 | Más capacidad y benchmarks publicados, a cambio de mayor coste de cómputo |
| Qwen2.5-Math-1.5B | 1.500 M | 32.768 tokens (según documentación del modelo) | Apache 2.0 | Especializado en matemáticas con evaluación pública en GSM8K y MATH |

## Limitaciones y advertencias

- No se han publicado evaluaciones ni benchmarks; el rendimiento real en GSM8K u otras tareas matemáticas es desconocido.
- La model card es mínima: no detalla datos de entrenamiento, hiperparámetros, tokenizador ni longitud de contexto efectiva tras el ajuste.
- Riesgo de alucinación elevado por el tamaño reducido del modelo (361,8 M de parámetros) y por la falta de verificación documentada de sus salidas matemáticas.
- Sesgos conocidos: no disponibles; al derivar de SmolLM2-360M-Instruct, hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Limitaciones de idioma: no se confirma soporte multilingüe; el modelo base está entrenado principalmente en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base SmolLM2-360M-Instruct.
- El repositorio (4,3 GB) incluye artefactos del entrenador además de los pesos; conviene verificar qué archivos son necesarios para la inferencia.
- Al estar entrenado con un único ejemplo por prompt (*k=1*), el ajuste puede no generalizar bien fuera de la distribución del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-sft-k1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
