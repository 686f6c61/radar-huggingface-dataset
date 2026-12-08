# stube123890/MindReader-7B-v3

## Resumen

MindReader-7B-v3 es un adaptador LoRA publicado por el usuario stube123890 sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. No se trata de un modelo de proposito general, sino de una herramienta especializada en interpretabilidad mecanica: actua como un "descompilador" que, a partir de los metadatos de arquitectura de un circuito neuronal y de su firma de activacion conductual (incluyendo estadisticas de patrones de atencion), genera una funcion Python ejecutable `circuit_logic(tokens: list[str]) -> dict` que reproduce el algoritmo del circuito analizado.

El modelo se entrena mediante QLoRA en 4 bits NF4 con rango 16 y alpha 32 sobre 2.171 ejemplos en formato ChatML del dataset MindReader, durante 3 epocas y 408 pasos, alcanzando una perdida final de 0,0301 partiendo de 1,34. El entrenamiento se realizo en aproximadamente 5 horas sobre 2 GPU T4.

Su relevancia reside en el nicho: automatiza la traduccion de hallazgos de interpretabilidad (circuitos, cabezas de atencion, patrones de activacion detectados con TransformerLens) a codigo Python verificable, lo que facilita la reproducibilidad y el analisis de mecanismos internos en modelos de lenguaje. La licencia es MIT y el repositorio ocupa 6,9 GB, incluyendo todos los checkpoints intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 7B en el modelo base; adaptador LoRA r=16 sobre todos los modulos de proyeccion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-Coder-7B-Instruct, no confirmada) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | no disponible (el modelo base soporta multiples idiomas, pero no se declara en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32, dropout 0,05) aplicado sobre todas las proyecciones del transformer Qwen2.5-Coder-7B-Instruct, que se mantiene congelado y cuantizado en 4 bits NF4 durante el ajuste (QLoRA). El entrenamiento uso 2.171 ejemplos en formato ChatML del dataset MindReader, con perdida calculada solo sobre la completion, 3 epocas, learning rate 1e-4 con scheduler coseno y warmup del 5%. El proceso completo consto de 408 pasos y se ejecuto en aproximadamente 5 horas sobre 2 GPU T4, con una perdida final de 0,0301.

La innovacion tecnica no esta en la arquitectura (que es la estandar de Qwen2.5) sino en la tarea: el modelo aprende a mapear descripciones estructuradas de circuitos neuronales, incluyendo estadisticas de patrones de atencion, a funciones Python ejecutables que replican el comportamiento del circuito. Se apoya en el ecosistema TransformerLens para la extraccion de las firmas de activacion que sirven como entrada.

## Capacidades

- Generacion de codigo Python a partir de descripciones estructuradas de circuitos neuronales.
- Produccion de funciones ejecutables con firma `circuit_logic(tokens: list[str]) -> dict`.
- Interpretacion de metadatos de arquitectura de circuitos y estadisticas de patrones de atencion (`attention_pattern_stats`).
- Tarea de "descompilacion" de mecanismos internos de modelos de lenguaje a logica de circuito reproducible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no declaradas en la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Reproducibilidad de hallazgos de interpretabilidad: dado un circuito identificado con TransformerLens, el modelo genera una funcion Python que reproduce su algoritmo, permitiendo a otros investigadores verificar el hallazgo sin reejecutar el analisis completo.
- Documentacion automatica de circuitos: en un pipeline de investigacion, se puede invocar el modelo para producir descripciones ejecutables de cada circuito detectado, integrandolas en un repositorio versionado.
- Educacion y divulgacion: generar implementaciones legibles del comportamiento de cabezas de atencion o subcircuitos para explicar mecanismos internos en cursos o articulos.
- Pruebas de hipotesis mecanicistas: comparar la funcion generada por el modelo con el comportamiento observado del circuito real para validar o refutar una hipotesis sobre su algoritmo.
- Automatizacion de pipelines de interpretabilidad: integrar el adaptador en herramientas que extraigan firmas de activacion y automaticamente produzcan codigo de circuito para su analisis posterior.
- Generacion de tests de circuito: usar la funcion `circuit_logic` como oraculo de referencia para construir baterias de pruebas sobre el comportamiento de subcircuitos en modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion independiente esta en curso (ARC via True Performance Network) y que aun no se reclaman puntuaciones. El unico dato de rendimiento reportado es la perdida de entrenamiento final de 0,0301 (partiendo de 1,34) tras 408 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-Coder-7B-Instruct en 4 bits ocupa aproximadamente 4-5 GB; en 8 bits, unos 8 GB; en fp16, unos 14-15 GB. El adaptador LoRA anade una cantidad marginal (r=16 sobre todas las proyecciones).
- GPU recomendadas: T4 (16 GB) suficiente en 4 bits; RTX 4090 (24 GB) para fp16; A100/H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores con cuantizacion 4-bit; en RTX 4090 en fp16.
- Opciones de despliegue: PEFT + transformers (carga del adaptador sobre el base), vLLM con soporte LoRA, llama.cpp/Ollama si se fusiona y cuantiza el adaptador, TGI con adaptadores.
- Latencia y throughput: no disponible en la informacion proporcionada. El entrenamiento se realizo en 2× T4 en unas 5 horas para 408 pasos.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada modelos comparables de la misma categoria (descompiladores de circuitos neuronales basados en LLM). Como referencia del modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MindReader-7B-v3 | 7B (base) + LoRA | no disponible | MIT | Hugging Face (adaptador) |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible en esta ficha | Apache 2.0 (modelo base) | Hugging Face |
| Alternativas de interpretabilidad mecanica | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de nicho: solo es util para la tarea de descompilacion de circuitos; no es un modelo de proposito general ni un asistente conversacional.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad fuera del conjunto de entrenamiento; la evaluacion independiente esta pendiente.
- Riesgo de alucinacion: al generar codigo Python, puede producir funciones sintacticamente validas pero que no reproduzcan fielmente el circuito real; requiere validacion contra el comportamiento observado.
- Dependencia del formato de entrada: espera metadatos de arquitectura y firmas de activacion en el formato del dataset MindReader; entradas fuera de distribucion pueden degradar la calidad.
- Sesgos: no documentados en la model card; hereda los sesgos del modelo base Qwen2.5-Coder-7B-Instruct y del dataset de entrenamiento.
- Limitaciones de contexto e idioma: no declaradas; la model card no especifica longitud de contexto efectiva ni idiomas soportados.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-Coder-7B-Instruct tiene su propia licencia (Apache 2.0) que debe respetarse al redistribuir.
- Repositorio con todos los checkpoints (15-408): el tamano de 6,9 GB incluye estados intermedios; para produccion conviene usar solo `final/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stube123890/MindReader-7B-v3
- Codigo y proyecto: https://github.com/stube123890-hue/MindReader
- Dataset: https://huggingface.co/datasets/stube123890/MindReader-10k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
