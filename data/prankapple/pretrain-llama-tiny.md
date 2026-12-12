# Prankapple/Pretrain-Llama-Tiny

## Resumen

Pretrain-Llama-Tiny es un modelo de lenguaje causal de arquitectura estilo Llama, desarrollado por el usuario Prankapple, que sirve como demostracion de la libreria de codigo abierto Pretrain, orientada al preentrenamiento y ajuste fino de redes neuronales en Python. Con tan solo 3.000.384 parametros reales (segun los pesos en safetensors), se trata de un modelo de escala experimental disenado para validar el pipeline de entrenamiento de dicha libreria, no para tareas de produccion.

El modelo ha sido preentrenado desde cero sobre el dataset TinyStories de Ronen Eldan, un corpus de cuentos cortos y simples concebido especificamente para entrenar y evaluar modelos de lenguaje de muy pequeno tamano. Utiliza un tokenizador BPE con un vocabulario de 4.096 tokens y una longitud de secuencia de 256 tokens, lo que refleja su naturaleza didactica y su enfasis en la simplicidad.

Su relevancia es fundamentalmente educativa y de investigacion: permite reproducir un entrenamiento completo de un modelo causal desde cero con recursos minimos, experimentar con tokenizacion BPE y servir como banco de pruebas para la propia libreria Pretrain. No esta pensado para razonamiento complejo, generacion fiable ni uso en produccion, tal y como advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal estilo Llama |
| Parametros totales | 3.000.384 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (entrenado sobre TinyStories, predominantemente en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de estilo Llama, implementada en PyTorch y exportada al formato de Hugging Face mediante el comando `pretrain export-hf`. Emplea un tokenizador BPE con vocabulario de 4.096 tokens y fue configurado con aproximadamente 3 millones de parametros. La longitud de secuencia de entrenamiento es de 256 tokens.

El entrenamiento se realizo sobre el dataset TinyStories con una configuracion de 1.500 pasos, batch size de 32, un maximo de 20 millones de tokens y la libreria Pretrain como framework. No se menciona el uso de RLHF, DPO ni ninguna fase de ajuste por instrucciones; se trata de un preentrenamiento puro. La propia model card advierte que los valores de configuracion describen el setup solicitado y que el recuento real de parametros y los pasos completados deben verificarse a partir del modelo guardado.

## Capacidades

- Generacion de texto autoregresiva basica: continuacion de prompts cortos, especialmente en el dominio de cuentos infantiles simples.
- Modelado de lenguaje causal para experimentos de preentrenamiento y evaluacion de perplexidad.
- Tokenizacion BPE con vocabulario de 4.096 tokens, util para estudiar el efecto del tokenizador en modelos pequenos.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidades multilingues no documentadas; el entrenamiento se limita a TinyStories, de contenido predominantemente en ingles.
- No incluye modo thinking, vision ni audio.
- No esta ajustado por instrucciones (no instruction-tuned).

## Casos de uso

- Docencia y formacion: sirve para ilustrar de forma practica como se entrena un modelo de lenguaje causal desde cero, con un coste computacional minimo y un pipeline reproducible.
- Pruebas de la libreria Pretrain: permite validar el flujo completo de `pretrain_text`, el guardado de checkpoints y la exportacion a Hugging Face.
- Experimentos de tokenizacion: al usar BPE con 4.096 tokens, es adecuado para estudiar como afecta el tamano del vocabulario al rendimiento en corpus pequenos.
- Investigacion sobre modelos pequenos: util como linea base en estudios sobre escalado, capacidad de memorizacion y coherencia en modelos de pocos millones de parametros.
- Generacion de cuentos sinteticos simples: puede producir continuaciones de historias cortas dentro del dominio TinyStories, siempre con supervision humana y expectativas limitadas.
- Pruebas de integracion con transformers y text-generation-inference: al ser compatible con la pipeline de Hugging Face, sirve para validar despliegues y endpoints en entornos de prueba con recursos minimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32), dado el tamano de 3 millones de parametros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona tambien en CPU sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (segun tags del repo), y la propia CLI de Pretrain (`pretrain generate`). No se han publicado pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, la latencia sera muy baja incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pretrain-Llama-Tiny | 3,0 M | 256 | Apache-2.0 | Hugging Face |
| Modelos TinyStories de referencia (paper de Eldan y Li) | 1 M - 33 M | variable | no disponible | no disponible como pesos publicos unicos |
| Modelos Llama pequenos (p. ej. Llama 3.2 1B) | 1.000 M aprox. | 128 K aprox. | licencia Llama | Hugging Face |

La comparativa con modelos de la misma categoria es limitada: Pretrain-Llama-Tiny se situa en la franja de los modelos TinyStories, pero no existen pesos publicos estandarizados de esa familia con los que contrastar directamente. Frente a modelos Llama de escala real, la diferencia de parametros es de tres ordenes de magnitud, por lo que no son comparables en capacidad.

## Limitaciones y advertencias

- Modelo experimental de muy pequeno tamano: conocimiento linguistico limitado y sin capacidad de razonamiento complejo.
- Las salidas pueden ser repetitivas o incoherentes, segun advierte el propio autor.
- No esta ajustado por instrucciones, por lo que no responde bien a comandos ni a formatos conversacionales.
- No debe usarse en aplicaciones de produccion.
- Sesgos conocidos: no documentados; al entrenarse sobre TinyStories, hereda las caracteristicas y posibles sesgos del corpus.
- Riesgo de alucinacion: alto en cualquier tarea fuera del dominio de cuentos simples; el modelo no tiene conocimiento factual fiable.
- Limitacion de contexto: 256 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Restricciones de licencia: el modelo es Apache-2.0, pero el dataset TinyStories tiene sus propios terminos que deben revisarse antes de redistribuir datos derivados.
- Idiomas: no se documenta soporte multilingue; el uso esperado es en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Prankapple/Pretrain-Llama-Tiny
- Documentacion de Pretrain: https://pretrain-lib.github.io/pretrain/documentation
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- PyTorch: https://pytorch.org/
- Hugging Face: https://huggingface.co/
