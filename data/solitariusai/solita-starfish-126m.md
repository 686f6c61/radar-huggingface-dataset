# solitariusai/solita-starfish-126m

## Resumen

Solita Starfish 126M Base es un modelo de lenguaje causal en tailandés desarrollado por Solitarius AI, diseñado específicamente para completar texto plano en tailandés. Se trata de un checkpoint intermedio de preentrenamiento guardado en el paso 8.475 de 9.537 de una ejecución planificada, tras procesar 2.221.670.400 tokens del corpus ThaMix v10. El modelo no ha recibido ajuste por instrucciones ni plantilla de chat, por lo que su uso previsto es la generación de texto continuando un prompt.

Con 125.856.512 parámetros, una ventana de contexto de 1.024 tokens y un tokenizador BPE a nivel de byte de 16.384 tokens, Starfish se posiciona como un modelo pequeño de investigación, entrenable y desplegable en hardware modesto. Su relevancia radica en ser un recurso abierto (licencia Apache 2.0) para el idioma tailandés, un idioma con relativa escasez de modelos base pequeños y reproducibles, y en publicar el estado completo de entrenamiento (optimizador, estado del entrenador, RNG) para permitir la reanudación del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, pre-norm, 16 bloques, 12 cabezas de atención, anchura 768 |
| Parametros totales | 125.856.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32, 503,4 MB) |
| Idiomas soportados | Tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PyTorch), más tokenizer.json y código de inferencia propio |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal decoder-only con 16 bloques pre-norm, 12 cabezas de atención y anchura 768. La atención es causal con RoPE (rotary position embeddings) y normalización QK. El bloque feed-forward usa SwiGLU con anchura intermedia de 2.048. Los pesos de embedding de entrada y salida están atados (tied embeddings). El tokenizador es un BPE a nivel de byte de 16.384 tokens.

El preentrenamiento se realizó sobre el corpus ThaMix v10, procesando 2.221.670.400 tokens hasta el paso 8.475 de una programación de 9.537 actualizaciones (quedaban 1.062 actualizaciones). El batch global original fue de 256 secuencias de 1.024 tokens, con dos rangos, ocho secuencias por microbatch por rango y 16 pasos de acumulación de gradiente. El optimizador es AdamW con dos grupos de parámetros y recorte de gradiente a 1,0. En el paso 8.475 la pérdida de validación fue 1,9615 y la perplejidad 7,11 sobre el split de validación de la ejecución. No se aplicó RLHF, DPO ni ajuste por instrucciones. El checkpoint es intermedio y el entrenamiento quedó en pausa, no finalizado.

## Capacidades

- Generación de texto en tailandés mediante continuación de prompt (text completion), sin plantilla de chat.
- Tokenizador BPE a nivel de byte con 16.384 tokens, adecuado para texto tailandés.
- Decodificación por muestreo con temperatura y top-k (por defecto temperatura 0,8 y top-k 40) o decodificación greedy con temperatura 0.
- Uso de tokens especiales `<bos>` y `<eos>`: `complete` antepone `<bos>` y detiene la generación en `<eos>` o al alcanzar el número de tokens solicitado.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al tailandés; no se declaran otros idiomas.

## Casos de uso

- Completado de texto en tailandés para prototipos de escritura asistida: el modelo continúa un prompt en tailandés con hasta 1.024 tokens de contexto, útil para experimentar con generación de texto base antes de aplicar ajuste.
- Investigación en modelos pequeños para idiomas de bajos recursos: sirve como línea base reproducible de 126M parámetros entrenada sobre ThaMix v10, con estado de entrenamiento publicado para estudiar dinámicas de entrenamiento y reanudación.
- Reanudación y continuación de preentrenamiento: el repositorio incluye `resume.py`, `training/optimizer.pt` y `training/trainer_state.pt`, permitiendo restaurar el modelo en modo entrenamiento, los dos grupos de AdamW y el estado del entrenador para continuar desde el paso 8.476 con una nueva programación de learning rate.
- Generación de datos sintéticos en tailandés para tareas posteriores: con decodificación por muestreo (temperatura 0,8, top-k 40) se pueden producir continuaciones de texto que sirvan como material para ajuste o evaluación, asumiendo la necesidad de filtrar derivas y repeticiones.
- Evaluación de tokenizadores y pipelines de inferencia en PyTorch nativo: el modelo se carga con `model.py` y `generate.py` sin dependencias de frameworks de inferencia pesados, útil para validar entornos CPU/CUDA y comparar muestreo entre dispositivos y versiones de PyTorch.
- Despliegue en entornos con recursos limitados: con 125,8M de parámetros y pesos FP32 de 503,4 MB, cabe en CPU y en GPUs de consumo para pruebas de generación de texto en tailandés.
- Estudio de currículos y escalado de datos en tailandés: al conocer el número exacto de tokens procesados (2.221.670.400) y la pérdida/perplejidad en el paso 8.475, se puede usar como punto de referencia en experimentos de escalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento publicado es la pérdida de validación de 1,9615 y la perplejidad de 7,11 en el paso 8.475 sobre el split de validación de la ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP32 ocupan 503,4 MB; en FP32 la inferencia requiere aproximadamente 0,6-1 GB de VRAM sumando activaciones y caché KV para 1.024 tokens. No se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo está pensado para ejecutarse en CPU por defecto y admite `--device cuda`.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, GTX/RTX con 4 GB o más) y también en CPU.
- Opciones de despliegue: implementación nativa en PyTorch (`model.py`, `generate.py`) y `huggingface_hub` para descarga. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card advierte de que el muestreo puede diferir entre dispositivos y versiones de PyTorch.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada. Como referencia estructural, el modelo comparte categoría (transformer causal decoder-only de ~126M de parámetros) con otros modelos base pequeños, pero no se han encontrado en la información disponible alternativas concretas con las que comparar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint intermedio de preentrenamiento (paso 8.475 de 9.537), no un modelo finalizado; el entrenamiento quedó en pausa con 1.062 actualizaciones pendientes.
- No tiene ajuste por instrucciones ni plantilla de chat: no debe usarse como asistente conversacional sin ajuste posterior.
- La model card advierte de que la salida puede derivar del tema, repetirse o contener errores factuales.
- Ventana de contexto limitada a 1.024 tokens, lo que restringe tareas que requieran contexto largo.
- Soporte exclusivo de tailandés; no se declaran capacidades en otros idiomas.
- El corpus de entrenamiento (ThaMix v10) no se incluye en el repositorio, por lo que la reproducción exacta del entrenamiento requiere el dataset original, el sharding, el filtrado, el empaquetado y la configuración distribuida originales.
- El muestreo puede variar entre dispositivos y versiones de PyTorch, lo que afecta a la reproducibilidad de la generación.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso de la licencia; no obstante, al ser un modelo base sin ajuste, su fiabilidad en producción no está garantizada.
- Riesgo de sesgos y alucinaciones no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/solitariusai/solita-starfish-126m
- Repositorio de código e inferencia: archivos `model.py`, `generate.py`, `resume.py`, `config.json`, `tokenizer.json`, `requirements.txt` en el repositorio de Hugging Face.
- Licencia: archivo `LICENSE` (Apache 2.0) en el repositorio de Hugging Face.
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
