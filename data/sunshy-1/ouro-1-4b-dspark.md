# sunshy-1/Ouro-1.4B-DSpark

## Resumen

Ouro-1.4B-DSpark es un modelo borrador (draft model) entrenado para decodificación especulativa sobre el modelo objetivo ByteDance/Ouro-1.4B, un transformer con arquitectura recurrente en bucle (looped transformer). Lo publica el usuario sunshy-1 en Hugging Face como parte del proyecto LoopedSpec-Bench, asociado al trabajo *The Generalist Edge: Revisiting Speculative Decoding for Looped Transformers*.

El modelo resuelve un problema concreto de eficiencia en inferencia: acelerar la generación del modelo objetivo prediciendo varios tokens en paralelo y adaptando dinámicamente el número de posiciones a verificar. No es un modelo de propósito general, sino un componente auxiliar que debe combinarse con Ouro-1.4B en un pipeline de decodificación especulativa.

Su relevancia es experimental y de investigación: los transformers en bucle tienen particularidades (reutilización de capas en múltiples iteraciones) que hacen que las técnicas estándar de speculative decoding no funcionen igual que en transformers convencionales, y este borrador está diseñado específicamente para ese caso. El repositorio ocupa 0,6 GB y los metadatos del Hub reportan 303.066.625 parámetros en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador para decodificación especulativa, asociado a un target looped transformer (Ouro-1.4B) |
| Parametros totales | 303.066.625 (según metadatos del Hub) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, sin variantes GGUF u otras) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

Se trata de un draft model paralelo: en lugar de predecir un único token por paso, produce varios tokens simultáneamente y el sistema decide cuántas posiciones verificar contra el modelo objetivo en cada iteración. Está entrenado específicamente para el modelo ByteDance/Ouro-1.4B, que emplea looped transformers (capas reutilizadas en varias iteraciones de cómputo), una arquitectura en la que la decodificación especulativa requiere adaptaciones respecto al planteamiento clásico.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica la arquitectura interna del borrador (número de capas, dimensiones, mecanismo de predicción paralela) más allá de las etiquetas del repositorio: speculative-decoding, looped-transformers, dspark y pytorch. El marco experimental completo se describe en el proyecto LoopedSpec-Bench.

## Capacidades

- Predicción paralela de múltiples tokens como borrador para decodificación especulativa sobre Ouro-1.4B.
- Adaptación dinámica del número de posiciones a verificar en cada paso.
- Integración con inferencia en lotes continuos (continuous batching), según la evaluación descrita en la model card.
- Generación de texto únicamente en el contexto del pipeline de decodificación especulativa con el modelo objetivo.
- Soporte de tool calling, agentes, visión o audio: no disponible; el modelo no está orientado a esas funciones.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Aceleración de inferencia de Ouro-1.4B: combinar este borrador con el modelo objetivo para reducir la latencia de generación en tareas de razonamiento, como la evaluación en GSM8K que propone la model card.
- Investigación en decodificación especulativa: banco de pruebas para medir speedup y longitud media de aceptación (mean acceptance length) en transformers en bucle dentro de LoopedSpec-Bench.
- Evaluación comparativa de métodos de speculative decoding: el repositorio permite ejecutar el mismo conjunto de prompts con distintos métodos (por ejemplo DSpark) mediante `code/run.sh --models ouro14 --tasks GSM8K --methods DSpark`.
- Servicio en producción con continuous batching: la propia evaluación del proyecto reporta speedup tanto para peticiones individuales como para lotes continuos, lo que permite estimar el beneficio en servidores con múltiples usuarios concurrentes.
- Reproducción de experimentos académicos: los dos ficheros necesarios (`config.json` y `model.safetensors`) permiten reconstruir el pipeline de evaluación descrito en el repositorio de código.
- Estudio de arquitecturas looped: analizar cómo se comporta el borrador cuando el modelo objetivo reutiliza capas en varias iteraciones, un escenario poco cubierto por los borradores convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card indica únicamente que la evaluación reporta speedup y mean acceptance length para peticiones individuales y continuous batching, sin incluir cifras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El borrador tiene 303 millones de parámetros (repo de 0,6 GB en safetensors), por lo que en precisión completa ocupa del orden de 1 GB; a esto hay que sumar la memoria del modelo objetivo Ouro-1.4B.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la documentación, aunque por el tamaño del borrador (0,6 GB) es plausible que quepa en GPU de consumo junto con el modelo objetivo; no hay datos verificados.
- Opciones de despliegue: el flujo documentado usa PyTorch y los scripts de LoopedSpec-Bench (`code/run.sh`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que el benchmark mide speedup y mean acceptance length.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (borradores de decodificación especulativa para looped transformers) con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; hay que consultar el repositorio del autor antes de usarlo en producción.
- Modelo auxiliar: no funciona de forma autónoma; requiere Ouro-1.4B como modelo objetivo y el código de LoopedSpec-Bench para la decodificación especulativa.
- Idiomas y contexto: sin datos declarados, por lo que no se puede asumir soporte multilingüe ni una ventana de contexto concreta.
- Repositorio recién creado (25 de diciembre de 2026) y sin descargas ni valoraciones: no hay evidencia de uso en producción ni de validación por terceros.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de las tareas de evaluación (GSM8K) descritas.
- El beneficio real depende del ratio de aceptación del borrador frente al objetivo; si la aceptación es baja, la decodificación especulativa puede no aportar speedup.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sunshy-1/Ouro-1.4B-DSpark
- Modelo objetivo Ouro-1.4B: https://huggingface.co/ByteDance/Ouro-1.4B/tree/574fa66cb8bf5abdc979642d01cf2b79b16bfab1
- Colección LoopedSpec-Bench: https://huggingface.co/collections/sunshy-1/loopedspec-bench
- Código del proyecto: https://github.com/sunshy-1/LoopedSpec-Bench
- Instrucciones de requisitos: https://github.com/sunshy-1/LoopedSpec-Bench#requirement
- Instrucciones de evaluación: https://github.com/sunshy-1/LoopedSpec-Bench#evaluation
