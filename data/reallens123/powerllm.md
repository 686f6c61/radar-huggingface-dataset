# RealLens123/PowerLLM

## Resumen

PowerLLM es un experimento educativo de código abierto, desarrollado por RealLens123, que implementa desde cero un transformer causal decoder-only en PyTorch junto con un tokenizador de bytes UTF-8, un bucle mínimo de entrenamiento por predicción del siguiente token y soporte opcional para publicar checkpoints en Hugging Face Hub. No es un modelo preentrenado capaz de mantener conversaciones: el repositorio contiene código de modelo y una fixture de prueba de 339 bytes, explícitamente descrita como smoke test sin ninguna afirmación de rendimiento ni de inteligencia.

Su relevancia es pedagógica: permite estudiar de forma reproducible la mecánica de atención de producto escalar escalada, el guardado y carga de checkpoints, el entrenamiento con límite de tiempo real y los perfiles de configuración de eficiencia. El autor advierte que no se han ejecutado entrenamientos largos ni trabajos en GPU en la nube, y que solo cuatro tests automáticos han pasado en el entorno de desarrollo actual.

No hay pesos validados publicados, ni datos de arquitectura definitivos (capas, cabezas o ancho son parámetros de línea de comandos), ni información sobre idiomas o cuantización más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only en PyTorch con atención de producto escalar escalada |
| Parametros totales | No disponible (depende de los argumentos de entrenamiento; el smoke test usa layers=1, heads=2, width=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma fija; block-size configurable por CLI (32 en el smoke test, 128 en el ejemplo de dos horas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles; el tokenizador de bytes UTF-8 puede codificar texto multilingüe, pero la calidad depende del entrenamiento |
| Licencia | Apache-2.0 (código fuente original; la licencia de datasets y checkpoints debe revisarse por separado) |
| Formato de pesos | Checkpoints propios de PyTorch; carga/guardado round-trip y subida opcional a Hugging Face Hub (formato concreto no disponible) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only independiente, escrito en PyTorch, con atención de producto escalar escalada. El tokenizador es de bytes UTF-8, lo que permite codificar cualquier texto sin vocabulario externo, a costa de una eficiencia inferior a BPE o SentencePiece; el propio autor lo señala como una mejora futura. No se especifican capas, cabezas, ancho ni número de tokens de entrenamiento porque todos son parámetros de línea de comandos.

El entrenamiento se realiza con un bucle mínimo de siguiente token y con un script de entrenamiento con límite de tiempo real (`train_timed`) que guarda checkpoints, estado del optimizador y métricas cada cinco minutos y al apagarse, con soporte de reanudación. No hay RLHF, DPO ni ajuste por instrucciones. Los perfiles de eficiencia `max-token-saver-stack` y `max-token-saver-local-free` son configuraciones, no mecanismos que superen límites de cómputo. Según el autor, no se ha ejecutado ningún entrenamiento de dos horas ni ningún trabajo en GPU en la nube, y el corpus incluido de 339 bytes está rechazado por defecto en ejecuciones largas.

## Capacidades

- Generación de texto a nivel de byte mediante el bucle de chat local (`python -m powerllm.chat`), con un máximo de tokens nuevos configurable.
- Entrenamiento reproducible desde cero con corpus UTF-8 propio, incluido un modo con límite de tiempo real y checkpoints periódicos.
- Guardado, carga y reanudación de checkpoints con estado del optimizador y métricas.
- Subida opcional de checkpoints a Hugging Face Hub, privada por defecto y solo mediante llamada explícita.
- Tokenización de bytes UTF-8, potencialmente multilingüe en codificación.
- Perfiles de configuración de eficiencia (`max-token-saver-stack`, `max-token-saver-local-free`).
- Suite de tests automatizados: cuatro tests superados en el entorno de desarrollo actual.
- Sin ajuste por instrucciones, sin uso de herramientas, sin agentes, sin razonamiento multietápico, sin visión ni audio y sin modo de pensamiento.

## Casos de uso

- Docencia y aprendizaje de transformers: el repositorio permite leer una implementación completa de atención de producto escalar escalada, tokenizador de bytes y bucle de entrenamiento en un único paquete PyTorch instalable, adecuado para asignaturas de aprendizaje profundo.
- Pruebas de integración de pipelines de entrenamiento: el modo smoke test (`--steps 10 --batch-size 2 --block-size 32 --layers 1 --heads 2 --width 32`) permite verificar en CPU que la instalación, el entrenamiento, el guardado y la carga de checkpoints funcionan antes de lanzar trabajos mayores.
- Experimentos controlados de tokenización: al usar bytes UTF-8, sirve para comparar cualitativamente el coste y la calidad de un tokenizador de bytes frente a BPE o SentencePiece en corpus pequeños y con licencia explícita.
- Prototipado de reanudación y tolerancia a fallos: el entrenador con límite de tiempo real y checkpoint cada 300 segundos es un ejemplo funcional de persistencia de estado del optimizador y métricas que se puede estudiar o adaptar.
- Publicación privada de artefactos de investigación: el helper opcional sube checkpoints a Hugging Face Hub con repositorio privado por defecto, útil para compartir resultados preliminares con un equipo sin exponerlos públicamente.
- Validación de infraestructura local-first: el modelo no requiere API de pago, de modo que puede ejecutarse en portátiles o máquinas sin GPU para verificar flujos de instalación y dependencias (`pip install -e ".[test,hub]"`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor afirma explícitamente que no se hace ninguna afirmación de benchmark ni de inteligencia, y que el corpus incluido es solo una fixture de smoking test.

## Requisitos de hardware

- No hay pesos preentrenados publicados, únicamente el ejemplo de smoke test con arquitectura mínima (1 capa, 2 cabezas, ancho 32, block-size 32); no se dispone de estimaciones de VRAM.
- El ejemplo de entrenamiento de dos horas propone `--batch-size 8 --block-size 128 --layers 4 --heads 4 --width 128`, pero no se han ejecutado esos entrenamientos según el autor.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no especificada; el acceso a GPU es opcional y no está garantizado que sea gratuito.
- Despliegue: scripts propios (`python -m powerllm.train`, `python -m powerllm.train_timed`, `python -m powerllm.chat`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entorno mínimo: Python 3.10 o superior y PyTorch.

## Comparativa con modelos similares

No disponible: la model card no referencia modelos comparables y el repositorio es un experimento educativo sin pesos entrenados, por lo que no existe una base homogénea de comparación en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No se incluyen pesos preentrenados validados en el repositorio; el código no es un asistente capaz.
- El corpus incluido tiene 339 bytes y es solo una prueba de humo; no produce respuestas con sentido.
- La tokenización por bytes es simple pero ineficiente frente a BPE o SentencePiece.
- No hay ajuste por instrucciones, recuperación aumentada, uso de herramientas, ajuste de seguridad ni suite de benchmarks.
- Cualquier pretensión de resultados o de rendimiento superiores al smoke test no está respaldada por el autor.
- El coste de cómputo en la nube puede implicar gastos; las GPU no son gratuitas de forma garantizada.
- La licencia Apache-2.0 cubre el código fuente original; la licencia de los datasets y de los checkpoints debe revisarse de forma independiente.
- Los archivos comprimidos mencionados, `minimind-master.zip` (código educativo Apache-2.0) y `colab-mcp-main.zip` (puente MCP a una sesión de Colab, también Apache-2.0), no se han incorporado al código de PowerLLM y el puente de Colab no es un entrenador ni una fuente de cómputo gratuito ilimitado.
- No se han ejecutado entrenamientos largos ni trabajos en la nube; solo constan cuatro tests automáticos superados en el entorno de desarrollo.
- Riesgo de sesgos y de alucinación: no evaluable, dado que no hay modelo entrenado ni datos de entrenamiento documentados.

## Enlaces

- Hugging Face: https://huggingface.co/RealLens123/PowerLLM
- Instalación mínima indicada: `python -m pip install -e ".[test,hub]"` (requiere Python 3.10+ y PyTorch)
- Documentación interna citada: `training/TWO_HOUR_RUN.md`, `training/TRAINING_STATUS.md`, `LICENSE`, `THIRD_PARTY_NOTICES.md`
- No se han encontrado en la búsqueda otros enlaces relevantes (papers, blogs, repos o demos).
