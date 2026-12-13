# tjarvis91/qovaryx-350m-scratch-base

## Resumen

Qovaryx 350M scratch base es un checkpoint de investigación publicado por Thomas D. Jarvis (JE Horizon LLC) bajo el identificador `tjarvis91/qovaryx-350m-scratch-base`. Se trata de un sustrato de pesos inicializados aleatoriamente, es decir, **no entrenado**: el propio autor indica de forma explícita que se requiere entrenamiento antes de que el artefacto pueda realizar cualquier tarea útil de lenguaje o clasificación. No es, por tanto, un modelo listo para inferencia, sino una base arquitectónica y un tokenizador pensados para experimentación en preentrenamiento desde cero.

La arquitectura es un transformer decoder-only de 24 capas, anchura 1024, 16 cabezas de atención, anchura de feed-forward 2816 y vocabulario de 20.242 tokens, con una longitud máxima de secuencia configurada de 2.048 tokens. El nombre "350M" es una etiqueta de familia y no un resultado de benchmark. El repositorio incluye `pytorch_model.bin`, el tokenizador y wrappers personalizados de Transformers (`_qovaryx_decoder.py`, `configuration_qovaryx.py`, `modeling_qovaryx.py`), además de un `train_quickstart.py` como referencia de entrenamiento.

Su relevancia es acotada y de tipo metodológico: sirve como plantilla reproducible para quienes quieran entrenar un modelo pequeño desde cero con una configuración concreta y un tokenizador propio, sin partir de pesos preentrenados de terceros. El autor separa explícitamente este artefacto del producto comercial Qovaryx 3.1.22.0 de Microsoft Store (un rebalanceador de carteras ETF determinista y no basado en IA) y advierte que los resultados de especialistas entrenados por separado no pueden atribuirse a este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`QovaryxForCausalLM`) |
| Parametros totales | Etiqueta de familia 350M (no verificable a partir de la informacion disponible; el calculo a partir de la configuracion da aproximadamente 350M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (maximo configurado) |
| Tipos de cuantizacion | No disponible (solo se distribuye `pytorch_model.bin` en precision original; no hay GGUF ni variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `pytorch_model.bin` (PyTorch); la v2 del mismo autor ofrece safetensors, esta version no |

Otros parametros de configuracion: anchura 1024, 24 capas de decoder, 16 cabezas de atencion, anchura de feed-forward 2816, vocabulario de 20.242 tokens.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar con atención multi-cabeza (16 cabezas sobre anchura 1024, es decir, dimensión por cabeza de 64) y feed-forward de 2816. El modelo se distribuye mediante wrappers personalizados de Transformers que requieren `trust_remote_code=True` para cargarse, ya que la clase `QovaryxForCausalLM` no forma parte de la librería estándar. La model card menciona "mecanismos de arquitectura opcionales" que requieren código, configuración y entrenamiento compatibles, pero no detalla cuáles son ni aporta evidencia de rendimiento aprendido.

No hay datos de entrenamiento: el checkpoint son pesos inicializados aleatoriamente, sin tokens procesados, sin RLHF, sin DPO y sin ninguna fase de ajuste. La model card declara `n = 0` evaluaciones de tarea y aclara que no aplica intervalo de confianza a pesos no entrenados. El repositorio incluye un `train_quickstart.py` como punto de partida para quien quiera ejecutar su propio preentrenamiento, pero no se documentan hiperparámetros, composición del dataset ni presupuesto de cómputo utilizados (porque no los hay).

## Capacidades

- Generación de texto: no disponible en el estado actual; los pesos aleatorios no producen lenguaje coherente.
- Razonamiento, código y matemáticas: no disponible; no hay capacidad aprendida que evaluar.
- Tool calling / function calling: no implementado.
- Soporte de agentes y razonamiento multi-paso: no implementado.
- Capacidades multilingües: no disponible; el tokenizador y la etiqueta de idioma cubren únicamente inglés.
- Capacidades especiales (modo thinking, visión, audio): ninguna.
- Uso previsto: servir como base de inicialización y como referencia de configuración para experimentos de preentrenamiento desde cero.

## Casos de uso

- Investigación en preentrenamiento desde cero: partir de esta configuración y tokenizador para reproducir experimentos de entrenamiento de un modelo de ~350M sin depender de pesos preentrenados de terceros, controlando así la procedencia de los datos.
- Estudio de tokenizadores: analizar el tokenizador de 20.242 tokens incluido y comparar su comportamiento frente a tokenizadores de referencia en corpus en inglés.
- Docencia y formación: usar el repositorio como ejemplo práctico de cómo se estructura un proyecto de preentrenamiento (config, wrappers, script de arranque) en un curso de NLP.
- Pruebas de infraestructura de entrenamiento: validar pipelines de datos, checkpoints y distributed training con un modelo pequeño antes de escalar a tamaños mayores.
- Baseline de comparación metodológica: establecer un punto de partida aleatorio frente al cual medir la ganancia real de un preentrenamiento posterior sobre el mismo corpus.
- Desarrollo de wrappers personalizados: el código `configuration_qovaryx.py` y `modeling_qovaryx.py` sirve como plantilla para integrar arquitecturas propias en el ecosistema Transformers con `trust_remote_code`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` del repositorio declara una lista de resultados vacía (`results: []`), coherente con el estado de pesos aleatorios sin entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~350M parámetros en fp32, el checkpoint ocupa aproximadamente 1,4 GB; en fp16/bf16 bajaría a unos 0,7 GB. No obstante, la inferencia no tiene sentido funcional con pesos aleatorios.
- VRAM estimada para entrenamiento: no disponible; depende del tamaño de batch, la longitud de secuencia y el esquema de paralelismo elegido. El autor no certifica ningún ajuste de memoria GPU concreto.
- GPU recomendadas: no disponible. El autor indica explícitamente que no certifica compatibilidad con hardware específico ni soporte universal en CPU.
- ¿Cabe en GPU de consumo? Por tamaño de pesos, sí cabría en tarjetas con 8 GB o más, pero el autor no lo valida.
- Opciones de despliegue: Transformers con `trust_remote_code=True`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y no existen pesos GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qovaryx 350M scratch base | ~350M (etiqueta de familia) | 2.048 | Pesos aleatorios, sin entrenar | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B | 0,49B | 32.768 | Preentrenado e instruido | Apache-2.0 | Hugging Face |
| SmolLM2-360M | 0,36B | 8.192 | Preentrenado e instruido | Apache-2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2.048 | Preentrenado | Apache-2.0 | Hugging Face |

La comparación relevante no es de rendimiento, porque Qovaryx 350M scratch base no tiene rendimiento que medir, sino de propósito: los tres modelos de la tabla son alternativas si lo que se busca es un modelo pequeño ya entrenado y utilizable en producción. Qovaryx solo tiene sentido si el objetivo es controlar el preentrenamiento desde cero.

## Limitaciones y advertencias

- Los pesos están inicializados aleatoriamente y no han sido entrenados: cualquier salida será ruido estadístico, no lenguaje.
- La model card declara `n = 0` evaluaciones de tarea; no existe ninguna evidencia de capacidad.
- El nombre "350M" es una etiqueta de familia, no un resultado de benchmark ni una medición de rendimiento.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del autor; conviene revisarlo antes de cargar el modelo.
- El formato de pesos es `pytorch_model.bin`, que no es el recomendado actualmente por seguridad y portabilidad; la v2 del mismo autor ya usa safetensors.
- Solo inglés según la etiqueta de idioma; no hay soporte multilingüe declarado.
- No hay datos publicados sobre sesgos, alucinación o comportamiento en producción, porque no hay modelo entrenado que evaluar.
- La licencia Apache-2.0 permite uso comercial del código y los pesos, pero el autor recomienda revisar por separado el código suministrado y cualquier dependencia o dato de terceros.
- El autor advierte que los resultados de los especialistas Q-* entrenados por separado no pueden atribuirse a este checkpoint, y que un clasificador entrenado sobre esta arquitectura no constituye una señal de trading ni una ventaja de inversión.
- La v2 (`qovaryx-350m-scratch-base-v2`) no es compatible a nivel de checkpoint con esta v1.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base
- Revisión archivada citada: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base/tree/f2264c9c1fa5d158707887df3a6b8a3749b80f41
- v2 del scratch base: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base-v2
- v3 experimental (1B Elastic Intelligence): https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental
- Notas de release de la familia: https://jehorizon.com/research/qovaryx-scratch-bases/
- Papers de investigación JE Horizon: https://jehorizon.com/research/
- Resúmenes y citas en GitHub: https://github.com/jarvist0254/research
- Notas públicas de investigación: https://github.com/thron-j/qovaryx-ai-research
- Colección en Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Registro de superficies y autoridad: https://jehorizon.com/status/
- Producto Qovaryx ETF rebalancer: https://jehorizon.com/qovaryx/
- Metodología del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Umbral de preparación para trading: https://jehorizon.com/research/trading-readiness-bar/
- Información de la empresa: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
