# tjarvis91/qovaryx-1b-scratch-base

## Resumen

Qovaryx 1B scratch base es un artefacto de investigación publicado por tjarvis91 (JE Horizon) en Hugging Face. No es un modelo entrenado: se trata de un sustrato de pesos inicializados aleatoriamente, pensado como base para experimentos de preentrenamiento. El autor lo etiqueta explícitamente como `random-init` y `scratch-base`, y advierte en la model card que el entrenamiento es obligatorio antes de que el artefacto pueda realizar cualquier tarea útil de lenguaje o clasificación.

La arquitectura configurada, `QovaryxForCausalLM`, es un transformer decoder-only con 2048 de anchura, 22 capas, 16 cabezas de atención, 5504 de anchura en la feed-forward y un vocabulario de 20.242 tokens. La longitud máxima de secuencia configurada es de 4096 tokens. El repositorio ocupa 2,1 GB e incluye `pytorch_model.bin`, tokenizer y código de envoltura personalizado de Transformers.

Su relevancia es limitada y muy específica: sirve como punto de partida reproducible para quien quiera experimentar con esta configuración concreta, no como modelo desplegable. El propio autor desvincula este repositorio del producto Qovaryx 3.1.22.0 de Microsoft Store, que es un rebalanceador determinista de carteras de ETF sin IA, y retira cualquier afirmación histórica sobre capacidades cognitivas o ajuste a hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | QovaryxForCausalLM (transformer decoder-only, implementación personalizada) |
| Parametros totales | no disponible (el tamaño del repo es de 2,1 GB en `pytorch_model.bin`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (máximo configurado) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en `pytorch_model.bin`) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.bin`); no se distribuye safetensors ni GGUF |

Otros parámetros de configuración publicados: anchura 2048, 22 capas decoder, 16 cabezas de atención, anchura feed-forward 5504, vocabulario 20.242.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only causal implementado mediante código personalizado (`modeling_qovaryx.py`, `configuration_qovaryx.py`, `_qovaryx_decoder.py`), que requiere `trust_remote_code=True` para cargarse. La configuración publicada describe 22 capas, 16 cabezas de atención, dimensión de modelo 2048 y feed-forward de 5504. La model card menciona la existencia de "mecanismos de arquitectura opcionales" que requerirían código, configuración y entrenamiento compatibles, pero no especifica cuáles ni confirma que estén activos.

No hay entrenamiento. Los pesos están inicializados aleatoriamente y el autor declara explícitamente `n = 0` evaluaciones de tarea. No se documentan tokens de entrenamiento, composición del dataset, ni fases de RLHF, DPO o SFT. El repositorio incluye un `train_quickstart.py` como referencia de entrenamiento, pero no se aportan resultados de dicho proceso. Cualquier resultado de especialistas Q-* entrenados por separado no es atribuible a este checkpoint.

## Capacidades

- Generación de texto: no disponible en el estado actual; los pesos aleatorios no producen lenguaje coherente.
- Razonamiento, código y matemáticas: no disponible sin entrenamiento previo.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el campo de idioma declara únicamente inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Uso como sustrato de investigación: sirve como inicialización reproducible para experimentos de preentrenamiento con la configuración publicada.

## Casos de uso

- Experimentación académica con inicialización aleatoria: el repositorio permite reproducir una configuración concreta (2048 de anchura, 22 capas, vocabulario de 20.242) para estudiar dinámicas de entrenamiento desde cero sin tener que definir la arquitectura manualmente.
- Investigación sobre tokenizers: al incluir tokenizer propio, se puede analizar su cobertura y comportamiento sobre corpus en inglés antes de lanzar un preentrenamiento.
- Pruebas de pipelines de entrenamiento: `train_quickstart.py` sirve como referencia para validar flujos de datos, checkpoints y métricas antes de escalar a un modelo real.
- Estudio de estabilidad de arquitecturas personalizadas: permite medir curvas de pérdida iniciales y detectar problemas de inicialización o de implementación en `QovaryxForCausalLM`.
- Benchmarking de infraestructura: útil para medir throughput y uso de memoria de una configuración de ~1B parámetros sin depender de pesos preentrenados.
- Docencia: como ejemplo práctico de qué es un checkpoint sin entrenar y por qué no debe confundirse con un modelo desplegable.

## Benchmarks y rendimiento

El `model-index` del autor declara una entrada para `qovaryx-1b-scratch-base` con una lista de resultados vacía. La model card confirma que no se reclama ningún resultado de rendimiento de tarea para estos pesos aleatorios.

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Cualquier evaluación de tarea | no disponible (n = 0) |

## Requisitos de hardware

- VRAM estimada para inferencia: no certificada por el autor. Como referencia orientativa, un modelo de ~1B parámetros en fp32 ocupa aproximadamente 4 GB de pesos; en fp16, unos 2 GB; en int8, alrededor de 1 GB. Estas cifras son estimaciones de orden de magnitud, no medidas publicadas.
- GPU recomendadas: no disponible; el autor no certifica ningún ajuste específico de memoria de GPU.
- Compatibilidad con GPU de consumo: no certificada. Por tamaño, un modelo de ~1B parámetros podría caber en GPUs de consumo con suficiente VRAM, pero el autor no lo confirma.
- Soporte de CPU: no certificado universalmente según la model card.
- Opciones de despliegue: carga vía `transformers` con `trust_remote_code=True`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos en GGUF ni safetensors, las rutas de despliegue habituales no están disponibles de forma directa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas por el autor. Como referencia conceptual, este artefacto se diferencia de modelos base entrenados de tamaño similar en que carece de cualquier entrenamiento:

| Modelo | Parametros | Contexto | Entrenado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qovaryx-1b-scratch-base | no disponible (~1B por etiqueta de familia) | 4096 | No (random-init) | Apache-2.0 | Hugging Face |
| Modelos base ~1B entrenados (p. ej. familias tipo Llama, Qwen, Gemma) | ~1B | variable, habitualmente 4K-32K | Sí | variable | Hugging Face y otros |
| Especialistas Q-* del mismo autor | no disponible | no disponible | Sí (checkpoints separados) | no disponible | Hugging Face |

La comparación directa de rendimiento no es posible porque este checkpoint no tiene evaluaciones.

## Limitaciones y advertencias

- Los pesos están inicializados aleatoriamente: el modelo no genera lenguaje útil ni realiza clasificación sin un entrenamiento previo completo.
- No se han publicado evaluaciones (`n = 0`); no existe intervalo de confianza aplicable a pesos sin entrenar.
- El autor retira explícitamente afirmaciones históricas sobre capacidades cognitivas de frontera, ajuste universal a hardware o calidad de backends opcionales.
- El nombre "1B" es una etiqueta de familia, no un resultado de benchmark ni una medición verificada del número de parámetros.
- El repositorio no debe confundirse con Qovaryx 3.1.22.0 de Microsoft Store, que es un producto distinto (rebalanceador de ETF determinista, sin IA).
- Los clasificadores entrenados sobre esta arquitectura no constituyen una señal de trading ni una ventaja de inversión sin cumplir el umbral de preparación declarado por el autor.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python personalizado del repositorio; conviene revisarlo antes de habilitarlo.
- Solo declara soporte de inglés; no hay evidencia de capacidades multilingües.
- La licencia Apache-2.0 cubre el código y los pesos, pero el autor recomienda revisar por separado el código de terceros y los datos de entrenamiento que se utilicen.
- No se distribuyen pesos en safetensors ni GGUF, lo que limita la integración con herramientas de inferencia habituales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base
- Registro de estado y autoridad del proyecto: https://jehorizon.com/status/
- Producto Qovaryx ETF rebalancer: https://jehorizon.com/qovaryx/
- Metodología del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Umbral de preparación para trading: https://jehorizon.com/research/trading-readiness-bar/
- Notas públicas de investigación: https://github.com/thron-j/qovaryx-ai-research
- Información de la compañía: https://jehorizon.com/llms.txt
- Discord (no soporte oficial): https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
