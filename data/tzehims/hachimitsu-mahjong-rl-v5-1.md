# tzehims/hachimitsu-mahjong-rl-v5.1

## Resumen

Hachimitsu Mahjong RL v5.1 (`hachimitsu_rl_v51`) es una política de aprendizaje por refuerzo entrenada para jugar a mahjong de Hangzhou, una variante con comodín universal (White Dragon), victoria exclusivamente por robo propio (Zimo) y multiplicadores exponenciales de puntuación. Lo desarrolla el autor independiente tzehims (TzeHimSung) como componente de su agente dual-engine Hachimitsu Mahjong v0.2.0, orientado a partidas competitivas concurrentes en la plataforma aihangma.com.

El modelo es una red neuronal de tipo actor con arquitectura Schema v3 (`HangzhouActor`) de 3.281.764 parámetros desplegados, exportada a ONNX FP32 (13,33 MB) y a checkpoint PyTorch (27,30 MB). No es un modelo de lenguaje: es un modelo de decisión para un juego de información imperfecta, con entradas tensoriales de 96 planos de características por cada uno de los 34 tipos de ficha y salidas de logits sobre acciones de descarte, kong propio y respuesta.

Su relevancia radica en que combina resolución matemática pura con RL offline (PPO con actor-crítico asimétrico y cabezas auxiliares de creencia eliminadas en inferencia), y en que se distribuye con verificación de paridad numérica entre PyTorch y ONNX Runtime, además de un artículo técnico de 22 páginas. La licencia MIT facilita su reutilización en investigación y producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de decisión `HangzhouActor` (Schema v3): convoluciones aisladas por palo (`SuitAwareConv1d`), tronco residual con 6 bloques `SuitFiLMResBlock` (d=192), 2 bloques de self-attention de 4 cabezas sobre 34 tokens de ficha, y dos cabezas de acción (descarte/kong propio y respuesta) |
| Parametros totales | 3.281.764 parámetros desplegados (se eliminan 96.504 parámetros de cabezas auxiliares de creencia solo de entrenamiento y se pliegan algebraicamente 23.040 parámetros de adaptadores residuales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrada es un tensor de `[batch, 96, 34]` por estado de juego) |
| Tipos de cuantizacion | No disponible (se distribuye en FP32; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (etiqueta `en`); el modelo no procesa texto, opera sobre características numéricas del estado de mahjong |
| Licencia | MIT |
| Formato de pesos | ONNX FP32 plegado (`rl_champion.onnx`, 13,33 MB) y checkpoint PyTorch (`rl_champion_v51.pt`, 27,30 MB), más fixture binario de paridad de 32 fotogramas |

## Arquitectura y entrenamiento

La red `HangzhouActor` procesa el estado público del juego (manos de oponentes, orden del muro e identidades de kongs ocultos de oponentes estrictamente redactados vía `PublicView()`). La entrada son 96 planos de características por cada uno de los 34 tipos de ficha. La columna vertebral combina convoluciones aisladas por palo con kernel 3 sobre los tres palos numerados (Characters 0..8, Dots 9..17, Bamboos 18..26) para evitar fugas ilegales entre palos, y convoluciones puntuales (k=1) sobre las 7 fichas de honor/comodín (27..33). El tronco residual de 6 bloques `SuitFiLMResBlock` (d=192) integra GroupNorm, convoluciones aisladas por palo, condicionamiento afín FiLM desde contexto global y un `PerSeatRiverEncoder` con pooling enmascarado de 2 capas, además de Squeeze-and-Excitation. Sobre la secuencia completa de 34 tokens de ficha se aplican 2 bloques de self-attention de 4 cabezas para razonamiento entre palos (Qidui de siete pares y topologías de espera multi-palo).

Las salidas se dividen en dos cabezas equivariantes: `tile_head` produce logits de descarte (0..33) y de kong propio (41..73), mientras que `resp_head` fusiona pooling global, embeddings de ficha de foco (robada/pendiente) y contexto para emitir los 7 logits de respuesta (34..40). Los adaptadores paralelos Schema v3 (`stem_v3`, `ctx_v3`), inicializados a cero, se pliegan sin pérdida en `stem` y `ctx_mlp[0]` mediante `fold_adapters_()` en el momento de exportación, preservando salidas FP32 exactas con cero FLOPs adicionales en inferencia.

El entrenamiento emplea aprendizaje por refuerzo offline con PPO y actor-crítico asimétrico (según las etiquetas del repositorio). La model card no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO (no aplicables en este dominio). El checkpoint PyTorch incluye `model_cfg`, `actor`, `actor_ema` y `sources`, lo que permite ajuste fino y reexportación personalizada. Se proporciona un fixture de paridad de 32 fotogramas con logits de referencia PyTorch para verificar la equivalencia numérica con ONNX Runtime (`32/32` argmax, `max_diff = 3.43e-5`).

## Capacidades

- Toma de decisiones en mahjong de Hangzhou bajo información imperfecta, con estados redactados mediante `PublicView()`.
- Selección de descarte entre 34 tipos de ficha y de kong propio entre las acciones 41..73.
- Gestión de respuestas (7 logits, acciones 34..40) ante robos y situaciones pendientes.
- Razonamiento entre palos mediante self-attention sobre los 34 tokens de ficha (necesario para Qidui y esperas multi-palo).
- Condicionamiento por contexto de río de cada asiento (`PerSeatRiverEncoder`) para adaptar la política al historial público.
- Soporte de inferencia en dos entornos: Go sin CGO con `dlopen` de ONNX Runtime y Python con `onnxruntime`.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües en el sentido habitual.

## Casos de uso

- Agente competitivo en aihangma.com: el modelo actúa como política de producción con estrategia `--strategy rl --model models/rl_champion.onnx` en salas de torneo con 10 mesas concurrentes y ventanas de respuesta de ~1 s, gracias a su tamaño reducido (13,33 MB ONNX) y a la inferencia de baja latencia en ONNX Runtime.
- Integración en el agente dual-engine Hachimitsu Mahjong v0.2.0: se combina con el motor de resolución matemática pura para cubrir tanto decisiones exactas como posiciones de información imperfecta, sin dependencias de terceros en Go.
- Investigación en RL para juegos de información imperfecta: el checkpoint PyTorch desplegado (`rl_champion_v51.pt`) permite reproducir el entrenamiento PPO con actor-crítico asimétrico, inspeccionar `actor_ema` y reexportar variantes.
- Verificación de paridad numérica en pipelines de despliegue: el fixture `rl_champion_v51_parity.bin` (32 fotogramas, `max_diff = 3.43e-5`) sirve como test de regresión al portar el modelo entre Go y Python o al actualizar versiones de ONNX Runtime.
- Evaluación de políticas en entornos simulados: al operar sobre tensores de características producidos por `internal/rlfeat`, puede conectarse a simuladores de mahjong de Hangzhou para medir win rate, puntuación esperada y comportamiento frente a oponentes congelados (`CatchPlay`).
- Despliegue en entornos con recursos limitados: el modelo FP32 de 13,33 MB cabe en CPU y en GPUs de gama baja, lo que permite ejecutar varias instancias concurrentes por máquina para torneos o pruebas A/B de políticas.
- Base para ajuste fino con datos propios: la licencia MIT y la disponibilidad del checkpoint sin plegar permiten adaptar la política a variantes de reglas o a oponentes específicos sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de win rate, puntuación media ni comparativas numéricas frente a otras políticas; únicamente documenta la verificación de paridad PyTorch/ONNX (`32/32` argmax, `max_diff = 3.43e-5`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto ONNX FP32 ocupa 13,33 MB, por lo que el consumo de memoria es mínimo y cabe holgadamente en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo, RTX 4090) o incluso CPU es suficiente. No hay indicación de que se requieran A100 o H100.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño de 13,33 MB en FP32.
- Opciones de despliegue: ONNX Runtime en Go (sin CGO, vía `dlopen`) y en Python (`onnxruntime`); el checkpoint PyTorch permite exportación personalizada. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la model card menciona ventanas de respuesta de ~1 s en partidas de 10 mesas concurrentes en aihangma.com, pero no cifras de latencia por inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas RL para mahjong de Hangzhou) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con RL sobre una variante concreta de reglas (Hangzhou Mahjong según el estándar de aihangma.com), la política puede no generalizar a otras variantes de mahjong.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la política puede tomar decisiones subóptimas en estados poco representados en el entrenamiento; no se documenta cobertura de estados.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni lenguajes naturales; la etiqueta `en` es la única declarada. La entrada está restringida a estados redactados por `PublicView()`, por lo que no puede usar información oculta de oponentes.
- Restricciones de licencia: licencia MIT, sin restricciones conocidas para uso comercial; se recomienda conservar el aviso de copyright y la atribución.
- Caveats para producción: el modelo depende de la codificación canónica `internal/rlfeat` y del contrato tensorial `[batch, 96, 34]`; cualquier cambio en la codificación de características invalida la política. La paridad numérica debe verificarse con el fixture proporcionado al cambiar de runtime. El repositorio declara un tamaño de 0.0 GB en Hugging Face, por lo que los artefactos deben descargarse y verificarse con `SHA256SUMS.txt`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tzehims/hachimitsu-mahjong-rl-v5.1
- Plataforma competitiva aihangma.com: https://www.aihangma.com
- Repositorio GitHub: https://github.com/TzeHimSung/hachimitsu-mahjong
- Artículo de investigación (PDF en GitHub): https://github.com/TzeHimSung/hachimitsu-mahjong/blob/main/paper/main.pdf
- Artículo de investigación (PDF directo): https://raw.githubusercontent.com/TzeHimSung/hachimitsu-mahjong/main/paper/main.pdf
- Fuente LaTeX del artículo: https://github.com/TzeHimSung/hachimitsu-mahjong/blob/main/paper/main.tex
- Codificador canónico `internal/rlfeat`: https://github.com/TzeHimSung/hachimitsu-mahjong/tree/main/internal/rlfeat
