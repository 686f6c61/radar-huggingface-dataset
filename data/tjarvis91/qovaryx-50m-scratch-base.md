# tjarvis91/qovaryx-50m-scratch-base

## Resumen

Qovaryx 50M scratch base es un repositorio de investigación publicado por el usuario tjarvis91 (JE Horizon / J.E. Herizon LLC) que contiene pesos inicializados de forma aleatoria, sin entrenamiento. No es un modelo funcional: tal como advierte el propio autor, requiere entrenamiento antes de poder realizar cualquier tarea útil de lenguaje o clasificación. El repositorio sirve como sustrato arquitectónico para experimentos de preentrenamiento, no como un modelo listo para inferencia.

La arquitectura subyacente es `QovaryxForCausalLM`, un transformer decoder-only con 512 de anchura, 12 capas, 8 cabezas de atención, 1408 de anchura en la capa feed-forward y un vocabulario de 20.242 tokens. La longitud máxima de secuencia configurada es de 1.024 tokens. Con estas dimensiones, el recuento de parámetros se sitúa en el entorno de los 50 millones, coherente con la etiqueta de familia del nombre del repositorio, aunque el autor aclara explícitamente que esa cifra es una etiqueta de familia y no un resultado de benchmark.

La relevancia de este artefacto es limitada y de carácter exclusivamente investigador: proporciona una configuración y un envoltorio de código personalizado (`configuration_qovaryx.py`, `modeling_qovaryx.py`, `_qovaryx_decoder.py`) junto con un script de referencia de entrenamiento (`train_quickstart.py`). No debe confundirse con el producto comercial Qovaryx 3.1.22.0 distribuido en Microsoft Store, que es un rebalanceador determinista de carteras de ETF sin componente de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `QovaryxForCausalLM` (transformer decoder-only) |
| Parametros totales | aproximadamente 50M (etiqueta de familia; no verificado como recuento medido) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (maximo configurado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | `pytorch_model.bin` (PyTorch); no se distribuye en safetensors ni GGUF |

Otros parametros de configuracion publicados: anchura 512, 12 capas de decoder, 8 cabezas de atencion, anchura feed-forward 1408, vocabulario 20.242 tokens. Tamano del repositorio: 0,1 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clasico con atención multi-cabeza estándar, definido en el envoltorio personalizado `QovaryxForCausalLM`. El repositorio incluye los ficheros de configuración y modelado necesarios para instanciar la arquitectura mediante `AutoConfig` y `AutoModelForCausalLM` con `trust_remote_code=True`. Los pesos incluidos son de inicialización aleatoria: no han pasado por ningún proceso de preentrenamiento, ajuste supervisado, RLHF ni DPO.

No se ha publicado información sobre volumen de tokens de entrenamiento, composición del dataset ni innovaciones técnicas de decodificación, porque no existe entrenamiento asociado a este checkpoint. El autor indica que los resultados de experimentos con especialistas Q-* entrenados por separado no pueden atribuirse a estos pesos sin entrenar, y que la presencia de mecanismos arquitectónicos opcionales no establece rendimiento aprendido alguno. El script `train_quickstart.py` se ofrece como referencia para iniciar un entrenamiento propio.

## Capacidades

- Generación de texto: no disponible en el estado actual; los pesos aleatorios no producen salida coherente.
- Razonamiento, código y matemáticas: no disponible sin entrenamiento previo.
- Tool calling / function calling: no implementado.
- Soporte de agentes y razonamiento multi-paso: no implementado.
- Capacidades multilingües: no disponibles; los metadatos declaran únicamente inglés.
- Capacidades especiales (modo thinking, visión, audio): ninguna.
- Uso como sustrato de investigación: sí, permite instanciar la arquitectura y ejecutar pipelines de preentrenamiento propios sobre ella.

## Casos de uso

- Investigación en preentrenamiento desde cero: el repositorio ofrece una configuración completa y un `train_quickstart.py` para lanzar experimentos de entrenamiento sobre una arquitectura de 50M parámetros, útil para estudiar dinámicas de convergencia en modelos pequeños.
- Reproducción de arquitecturas personalizadas: los ficheros `configuration_qovaryx.py` y `modeling_qovaryx.py` permiten estudiar cómo se implementa un decoder-only con anchura 512 y 12 capas dentro del ecosistema Transformers.
- Docencia y formación: sirve como ejemplo práctico de un repositorio con `trust_remote_code` y envoltorios personalizados, adecuado para enseñar el ciclo de vida de un checkpoint de investigación.
- Base para ajuste fino experimental: un investigador puede entrenar el modelo en una tarea concreta (clasificación de texto, generación de dominio restringido) partiendo de estos pesos y comparar contra inicializaciones alternativas.
- Pruebas de infraestructura de entrenamiento: al ser un modelo de ~50M parámetros y 0,1 GB, permite validar pipelines de datos, checkpoints y distributed training en hardware modesto antes de escalar.
- Auditoría de artefactos de investigación: útil para estudiar prácticas de documentación de modelos (advertencias de pesos sin entrenar, separación entre producto comercial y checkpoint de investigación) y para evaluar riesgos de confusión en el ecosistema Hugging Face.

## Benchmarks y rendimiento

El autor declara un `model-index` sin resultados (`results: []`) y afirma explícitamente que no se reclama ningún resultado de rendimiento para estos pesos aleatorios. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor no certifica ningún ajuste de memoria GPU específico.
- GPU recomendadas: no disponibles; con ~50M parámetros el modelo es trivial en tamaño, pero al no estar entrenado no procede hablar de inferencia útil.
- GPU de consumo: por tamaño (0,1 GB de pesos en `pytorch_model.bin`), cabría en cualquier GPU de consumo e incluso en CPU, pero el autor no certifica soporte universal en CPU.
- Opciones de despliegue: el autor solo documenta la carga mediante `transformers` con `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la ausencia de formato GGUF impide su uso directo en llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Por su naturaleza (checkpoint sin entrenar de ~50M parámetros), la comparación con modelos funcionales de tamaño similar (por ejemplo, variantes pequeñas de GPT-2 o destilaciones de 50-125M) no sería significativa, ya que estos últimos han pasado por preentrenamiento y este no. Comparativa: no disponible.

## Limitaciones y advertencias

- Pesos sin entrenar: el modelo no genera texto coherente ni realiza tareas; cualquier uso en producción es inviable sin un entrenamiento previo.
- Riesgo de confusión de nombre: el autor advierte que este repositorio es independiente del producto Qovaryx 3.1.22.0 de Microsoft Store, un rebalanceador de ETF determinista sin IA. No deben confundirse.
- Sesgos conocidos: no evaluables, al no existir entrenamiento ni datos asociados.
- Riesgo de alucinación: no aplica en el estado actual; aparecerá tras el entrenamiento y dependerá de los datos usados.
- Limitaciones de contexto e idioma: contexto máximo de 1.024 tokens e idioma declarado únicamente inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor recomienda revisar por separado el código suministrado y cualquier dato o dependencia de terceros usados en el entrenamiento.
- `trust_remote_code`: la carga requiere ejecutar código Python personalizado del repositorio; debe auditarse antes de habilitarlo.
- Sin evaluación: `n = 0` evaluaciones de tarea; no hay intervalo de confianza aplicable a pesos sin entrenar.
- Clasificación frente a señal de trading: el autor advierte que los clasificadores entrenados sobre esta arquitectura no constituyen una señal de trading ni una ventaja de inversión sin cumplir su umbral predeclarado de preparación para trading.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Registro de superficie y autoridad del proyecto: https://jehorizon.com/status/
- Producto Qovaryx ETF rebalancer: https://jehorizon.com/qovaryx/
- Metodología del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Umbral de preparación para trading: https://jehorizon.com/research/trading-readiness-bar/
- Notas de investigación públicas (GitHub): https://github.com/thron-j/qovaryx-ai-research
- Información de la empresa: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
