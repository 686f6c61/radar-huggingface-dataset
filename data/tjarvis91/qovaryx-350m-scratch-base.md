# tjarvis91/qovaryx-350m-scratch-base

## Resumen

Qovaryx 350M scratch base es un artefacto de investigación publicado por el autor tjarvis91 (J.E. Herizon LLC, que opera como JE Horizon) bajo el identificador `tjarvis91/qovaryx-350m-scratch-base`. No es un modelo entrenado: se trata de un sustrato con pesos inicializados aleatoriamente (`random-init`) que requiere entrenamiento antes de poder realizar cualquier tarea útil de lenguaje o clasificación. El autor lo declara explícitamente en la model card: `n = 0` evaluaciones de tarea, sin intervalo de confianza aplicable porque los pesos no han sido entrenados.

El repositorio define una arquitectura de transformer causal (`QovaryxForCausalLM`) con 1024 dimensiones de anchura, 24 capas de decodificador, 16 cabezas de atención, anchura de feed-forward de 2816 y un vocabulario de 20.242 tokens. La longitud máxima de secuencia configurada es de 2.048 tokens. El tamaño de 350M que aparece en el nombre es una etiqueta de familia, no un resultado de benchmark ni una medición de capacidad.

Su relevancia es acotada y de naturaleza distinta a la de un modelo listo para producción: sirve como esqueleto reproducible para experimentos de preentrenamiento desde cero, como base para estudiar el comportamiento de una configuración concreta de transformer pequeño y como punto de partida para quien quiera entrenar especialistas derivados. El autor separa este artefacto de otros productos comerciales homónimos (un rebalanceador de carteras ETF determinista, no de IA) y de las releases de especialistas Q-* entrenados, que son checkpoints distintos con sus propias dependencias y límites de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`QovaryxForCausalLM`), implementación custom con `trust_remote_code` |
| Parametros totales | Etiqueta de familia "350M"; recuento exacto no disponible en la información proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (máximo configurado) |
| Tipos de cuantizacion | No disponible (el repositorio solo incluye `pytorch_model.bin` en precisión original) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `pytorch_model.bin` (PyTorch); no se incluyen safetensors ni GGUF |

Parámetros de configuración adicionales publicados en `config.json`: anchura 1024, 24 capas de decodificador, 16 cabezas de atención, anchura de feed-forward 2816, vocabulario de 20.242 tokens.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only definido en código propio (`configuration_qovaryx.py`, `modeling_qovaryx.py`, `_qovaryx_decoder.py`). Los valores de configuración publicados describen la configuración suministrada, no un rendimiento medido: el autor advierte que no certifican throughput de entrenamiento, compatibilidad de hardware ni capacidad del modelo. Los mecanismos opcionales de la arquitectura requieren código, configuración y entrenamiento compatibles, y su mera presencia no establece rendimiento aprendido.

No hay entrenamiento. El repositorio contiene pesos inicializados aleatoriamente y el autor lo declara como sustrato de investigación sin entrenar. No se especifican número de tokens de entrenamiento, composición del dataset, ni fases de RLHF, DPO o ajuste supervisado, porque no ha habido ninguna. El repositorio incluye un `train_quickstart.py` como referencia de entrenamiento, pero no se documentan resultados de dicho script ni curvas de pérdida. Tampoco se certifica ningún ajuste de memoria GPU ni soporte universal en CPU.

## Capacidades

- Generación de texto: ninguna en el estado actual; los pesos aleatorios no producen salida lingüísticamente significativa sin entrenamiento previo.
- Razonamiento, código y matemáticas: no disponibles sin entrenamiento.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no aplica; el campo de idioma declara únicamente inglés como objetivo, sin evidencia de competencia.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Uso como base de preentrenamiento: es su única función declarada, junto con la de servir de sustrato reproducible para experimentos.

## Casos de uso

- Experimentos de preentrenamiento desde cero: el repositorio ofrece una configuración de transformer pequeño (1024 de anchura, 24 capas) con script de referencia `train_quickstart.py`, útil para estudiar dinámicas de entrenamiento en un entorno controlado y de bajo coste.
- Investigación sobre inicialización y estabilidad: al partir de pesos aleatorios, permite medir cómo evoluciona la pérdida y qué hiperparámetros estabilizan el entrenamiento en esta configuración concreta.
- Base para especialistas derivados: el autor menciona releases Q-* entrenadas como checkpoints separados; este repositorio puede servir como punto de partida documentado para reproducir o comparar esos entrenamientos, aunque el autor aclara que no hay evidencia de que un especialista concreto derive exactamente de estos pesos.
- Docencia y divulgación: útil para explicar la diferencia entre un checkpoint entrenado y un sustrato aleatorio, y para ilustrar el flujo de carga con `trust_remote_code` en Transformers.
- Pruebas de infraestructura de entrenamiento: sirve para validar pipelines de datos, tokenizador y bucles de entrenamiento antes de escalar a modelos mayores, dado su tamaño reducido y su licencia permisiva.
- Estudio de tokenizadores: el vocabulario de 20.242 tokens y el tokenizador incluido permiten analizar decisiones de tokenización en inglés sobre un corpus propio sin depender de pesos preentrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` del autor declara un array de resultados vacío (`"results": []`) y la model card afirma explícitamente que no se reclama ningún resultado de rendimiento de tarea para estos pesos aleatorios. Los resultados de especialistas entrenados por separado no pueden atribuirse a este checkpoint sin entrenar.

## Requisitos de hardware

- VRAM estimada para inferencia: no certificada por el autor. Como referencia orientativa, un modelo de ~350M parámetros en fp32 ocupa del orden de 1,4 GB solo en pesos; en fp16, unos 0,7 GB. Son cálculos aritméticos, no mediciones del repositorio.
- GPU recomendadas: no disponibles; el autor no certifica ningún ajuste de memoria GPU concreto.
- Compatibilidad con GPU de consumo: no certificada. Por tamaño, un modelo de esta escala cabría en GPUs de consumo con suficiente VRAM, pero el repositorio no lo verifica y la inferencia no está habilitada (`inference: false`).
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la única interfaz documentada. No se proporcionan pesos GGUF, por lo que llama.cpp u Ollama no son viables sin conversión previa. No hay evidencia de soporte en vLLM o TGI.
- Latencia y throughput: no disponibles; no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qovaryx-350m-scratch-base | Etiqueta 350M (recuento exacto no disponible) | 2.048 | Pesos aleatorios, sin entrenar | Apache-2.0 | Hugging Face, `pytorch_model.bin` |
| Alternativas de ~350M entrenadas (p. ej., familias tipo GPT-2 small o SmolLM) | ~124M–360M | 1.024–2.048 | Entrenadas y evaluadas | Variable (MIT, Apache-2.0, etc.) | Hugging Face, safetensors/GGUF |

La comparación directa con modelos entrenados de tamaño similar no es significativa en términos de capacidad: este repositorio no compite en rendimiento porque no ha sido entrenado. La comparación relevante es de infraestructura y licencia: Apache-2.0 y pesos en `pytorch_model.bin` con código custom, frente a alternativas entrenadas que suelen distribuir safetensors y, en muchos casos, cuantizaciones GGUF listas para usar. No se dispone de datos de benchmarks de este repositorio para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no puede realizar ninguna tarea útil de lenguaje o clasificación sin entrenamiento previo. Cualquier uso en producción sin entrenar produce salida sin sentido.
- Sin evaluaciones: `n = 0` evaluaciones de tarea; no hay intervalo de confianza ni métrica alguna que respalde capacidad.
- Código custom: requiere `trust_remote_code=True`; el autor recomienda revisar el código Python del repositorio antes de habilitarlo. Es una superficie de riesgo de seguridad y mantenimiento.
- Formato de pesos: solo `pytorch_model.bin`, sin safetensors ni GGUF; esto complica el despliegue en stacks que exigen esos formatos y añade pasos de conversión.
- Idioma: declarado únicamente en inglés; no hay evidencia de competencia multilingüe.
- Contexto limitado: 2.048 tokens, insuficiente para muchas aplicaciones de contexto largo.
- Ambigüedad de nombre: el autor advierte que "Qovaryx 3.1.22.0" en Microsoft Store es un producto distinto (rebalanceador ETF determinista, no de IA) y que la clasificación no equivale a señal de trading; los clasificadores entrenados sobre esta arquitectura no establecen una ventaja inversora sin cumplir el listón de preparación declarado por el autor.
- Linaje no verificado: un repositorio scratch-base no es evidencia de que un especialista Q-* concreto se haya entrenado a partir de estos pesos exactos.
- Licencia: Apache-2.0 permite uso comercial, pero el autor recomienda revisar por separado el código suministrado y cualquier dato o dependencia de terceros usados en el entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base
- Registro de superficies y autoridad del proyecto: https://jehorizon.com/status/
- Producto Qovaryx ETF rebalancer: https://jehorizon.com/qovaryx/
- Metodología del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Listón de preparación para trading: https://jehorizon.com/research/trading-readiness-bar/
- Notas públicas de investigación (GitHub): https://github.com/thron-j/qovaryx-ai-research
- Información de la empresa: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
