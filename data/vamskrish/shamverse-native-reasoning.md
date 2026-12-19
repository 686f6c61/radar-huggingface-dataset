# vamskrish/shamverse-native-reasoning

## Resumen

ShamVerse Native Reasoning es un checkpoint de investigacion de 2.812.800 parametros entrenado desde inicializacion aleatoria (from-scratch) por Vamshi Krishna Adam, investigador independiente, sobre un subconjunto filtrado de GSM8K. Se publica en Hugging Face bajo el identificador `vamskrish/shamverse-native-reasoning` y esta orientado a experimentacion academica sobre razonamiento aritmetico nativo, no a uso en produccion.

El propio autor lo describe explicitamente como un checkpoint de investigacion que "no es un endpoint ni un modelo aritmetico capaz". Los resultados medidos son muy limitados: el checkpoint final ordeno la referencia por encima de una alteracion de un digito en 64/64 pares emparejados, pero obtuvo 0/64 respuestas exactas independientes, y el ajuste supervisado alcanzo un maximo de 1/64. El modelo no declara capacidades generales de razonamiento, acceso a herramientas ni garantias de seguridad.

Su relevancia es metodologica: documenta de forma reproducible (informe tecnico, preprint en LaTeX, notebook de Kaggle, verificacion de checkpoint y scripts de restauracion del codigo fuente) un experimento de entrenamiento desde cero con evaluacion honesta de resultados negativos, lo que resulta util como referencia para investigadores que trabajan en modelos pequenos de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y dimensiones en `config.json` y en el informe tecnico; no disponibles en la informacion proporcionada) |
| Parametros totales | 2.812.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el entrenamiento se realizo sobre un subconjunto filtrado de GSM8K, en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), con libreria PyTorch |

## Arquitectura y entrenamiento

El modelo es un transformer de 2,8 millones de parametros entrenado desde inicializacion aleatoria sobre un subconjunto filtrado de GSM8K. El repositorio incluye el codigo fuente completo bajo `shamverse_llm/proprietary/reasoning/` (definicion del modelo, protocolo, entrenamiento y configuraciones `model.research.json` y `model.124m.json`) y un script `train_reasoning.py`. El informe tecnico describe hipotesis, dimensiones del modelo, procedencia de los datos, etapas de entrenamiento, evaluacion y limitaciones.

El entrenamiento se organiza en etapas, incluyendo una fase de ajuste supervisado cuyo mejor resultado fue 1/64 respuestas exactas. La evaluacion se basa en un test especifico de pares emparejados: comparar la respuesta de referencia frente a una alteracion de un digito, donde el modelo alcanzo 64/64 de acierto en la ordenacion, pero 0/64 en respuestas exactas independientes. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion detallada del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto: capacidad basica de un transformer pequeno entrenado sobre un subconjunto de GSM8K; no se documentan capacidades generales.
- Razonamiento aritmetico: el autor indica explicitamente que no es un modelo aritmetico capaz; los resultados de evaluacion son 0/64 en respuestas exactas independientes.
- Discriminacion entre respuestas correctas y alteradas: 64/64 en pares emparejados referencia vs. alteracion de un digito.
- Codigo: no disponible.
- Matematicas: limitado al subconjunto filtrado de GSM8K; sin resultados positivos medidos.
- Tool calling / function calling: no soportado; el autor indica que no hay acceso a herramientas en vivo.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Reproduccion de experimentos de entrenamiento from-scratch: el repositorio incluye notebook de Kaggle, script de entrenamiento, configuraciones y verificacion de checkpoint, lo que permite replicar el pipeline completo en un entorno de investigacion.
- Estudio de evaluacion honesta de modelos pequenos: el par de metricas (64/64 en ordenacion de pares frente a 0/64 en respuestas exactas) sirve como caso de estudio sobre por que las metricas de ranking no implican capacidad generativa.
- Docencia sobre limitaciones de modelos de lenguaje: el modelo y su informe tecnico documentan de forma transparente un resultado negativo, util como material didactico sobre expectativas y evaluacion.
- Base para experimentos de escalado: al ser un checkpoint de 2,8 millones de parametros con codigo abierto, puede servir como punto de partida para probar tecnicas de entrenamiento o arquitecturas alternativas en modelos pequenos.
- Verificacion de pipelines de publicacion en Hugging Face: el repositorio incluye `verification.json`, `benchmarks.json`, `source-map.json` y scripts de restauracion, utiles como plantilla de trazabilidad para publicaciones de investigacion.
- Referencia para preprints y reproducibilidad: el proyecto incluye manuscrito en LaTeX con estilo NeurIPS 2026, proyecto Overleaf y figuras vectoriales, util como ejemplo de empaquetado reproducible de un experimento.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes ni ninguna aplicacion que requiera respuestas fiables.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Pares emparejados (referencia vs. alteracion de un digito) | 64/64 |
| Respuestas exactas independientes (checkpoint final) | 0/64 |
| Respuestas exactas independientes (mejor ajuste supervisado) | 1/64 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K completo, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (2,8 millones de parametros en float32 ocupan aproximadamente 11 MB de pesos); el cuello de botella es el overhead del runtime de PyTorch, no el modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobradamente suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con soporte CUDA, e incluso en CPU.
- Opciones de despliegue: el repositorio esta pensado para ejecucion via PyTorch y notebooks de Kaggle/Colab; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion. Como referencia de categoria, se trata de un checkpoint de investigacion de 2,8 millones de parametros, muy por debajo de los modelos de lenguaje habituales (desde cientos de millones hasta miles de millones de parametros), y el autor no lo presenta como alternativa a ningun modelo existente.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no es un endpoint ni un modelo aritmetico capaz.
- Resultado medido de 0/64 respuestas exactas independientes y maximo de 1/64 tras ajuste supervisado; no debe usarse para tareas de razonamiento real.
- La evaluacion se limita a un subconjunto corto de GSM8K; no hay evidencia de generalizacion.
- No se declara licencia, lo que impide determinar condiciones de uso comercial; debe contactarse con el autor antes de cualquier uso.
- No se declaran idiomas soportados; el entrenamiento se realizo sobre GSM8K, en ingles.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion medido, longitud de contexto ni cuantizaciones.
- El autor indica que no se hace ninguna afirmacion de seguridad ni de acceso a herramientas en vivo.
- Al ser un checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta, no existe validacion externa de la comunidad.
- El repositorio tiene un tamano de 0.0 GB segun los metadatos del Hub, lo que sugiere que los pesos y artefactos pueden estar almacenados de forma dispersa o que el tamano reportado no refleja el contenido real; conviene verificar antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/vamskrish/shamverse-native-reasoning
- Notebook de entrenamiento en Kaggle: https://www.kaggle.com/code/vams2krish/shamverse-native-reasoning-training
- Repositorio del modelo: https://huggingface.co/vamskrish/shamverse-native-reasoning/tree/main
- Informe tecnico: https://huggingface.co/vamskrish/shamverse-native-reasoning/blob/main/TECHNICAL-REPORT.md
- Manuscrito (PDF): https://huggingface.co/vamskrish/shamverse-native-reasoning/blob/main/MANUSCRIPT.pdf
- Proyecto Overleaf (ZIP): https://huggingface.co/vamskrish/shamverse-native-reasoning/blob/main/OVERLEAF.zip
- Notebook de referencia: https://huggingface.co/vamskrish/shamverse-native-reasoning/blob/main/run-reference.ipynb
- Suplemento de codigo (ZIP): https://huggingface.co/vamskrish/shamverse-native-reasoning/blob/main/CODE.zip
- Salida de ejecucion de referencia: https://huggingface.co/vamskrish/shamverse-native-reasoning/blob/main/reference-run.json
- Registro de benchmarks: https://huggingface.co/vamskrish/shamverse-native-reasoning/blob/main/benchmarks.json
- Verificacion de checkpoint: https://huggingface.co/vamskrish/shamverse-native-reasoning/blob/main/verification.json
- Configuracion: https://huggingface.co/vamskrish/shamverse-native-reasoning/blob/main/config.json
- Pesos: https://huggingface.co/vamskrish/shamverse-native-reasoning/blob/main/model.safetensors
