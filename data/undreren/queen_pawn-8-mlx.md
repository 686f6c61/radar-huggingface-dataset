# undreren/queen_pawn-8-mlx

## Resumen

QUEEN (PAWN-8) en formato MLX es un modelo de lenguaje especializado en ajedrez desarrollado originalmente por el grupo QUEEN (princeton-nlp) y portado a Apple Silicon por el usuario undreren. No se trata de un transformer de texto convencional: combina un decodificador de lenguaje SmolLM3-3B afinado, un codificador de tablero derivado de Leela Chess Zero y un puente de atención cruzada que inyecta el estado del tablero en el decodificador. El resultado es un modelo de unos 3.075 millones de parametros que razona sobre posiciones de ajedrez descritas mediante FEN.

La relevancia de este port concreto es de infraestructura: permite ejecutar el checkpoint de ajedrez de mayor tamano publicado por QUEEN (aproximadamente 3.8B parametros segun la model card, aunque el recuento real de safetensors es de 3.075 millones) en equipos con chip de Apple mediante `mlx-lm` y carga de modelo personalizado con `trust_remote_code`. Es un artefacto de inferencia, sin cuantizacion, con pesos en precision nativa.

El modelo resuelve el problema de analisis de posiciones y seleccion de jugada en ajedrez mediante un contrato de cliente especifico: el cliente envia instruccion, marcador y carga FEN, y el modelo elimina la carga del texto y codifica el tablero por el canal lateral del codificador. Es, por tanto, un modelo de nicho con una API propietaria documentada en PROTOCOL.md, no un modelo conversacional de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: decodificador SmolLM3-3B + codificador LC0 BT5 + puente de atencion cruzada (16 bloques) |
| Parametros totales | 3.075.256.320 (recuento real de safetensors); ~3.8B segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_tokens de generacion: 2048) |
| Tipos de cuantizacion | ninguna (dtypes nativos: decodificador bf16, codificador y puente fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), shards de hasta 5 GiB |

## Arquitectura y entrenamiento

El modelo tiene tres componentes. El decodificador es un fine-tune de SmolLM3-3B en bf16 con 326 tensores, cabeza atada y sin RoPE en las capas 3, 7, ..., 35, con GQA de 16 cabezas de consulta y 4 de clave/valor. El codificador de tablero es la red BT5-1024x15x32h-rpe-swa-3700000 de Leela Chess Zero en fp32 con 456 tensores: procesa 112 planos de entrada por 64 casillas, pasa por 15 capas y produce 16 estados de tablero por peticion. El puente son 16 bloques de atencion cruzada con compuertas (fp32, 224 tensores) inyectados antes de las capas 0, 2, ..., 30 del decodificador; las claves y valores se calculan una vez por peticion, se congelan y se releen en cada paso de decodificacion.

La innovacion clave es el canal lateral de tablero: la posicion nunca aparece en la entrada de texto del decodificador. El cliente envia instruccion, marcador y carga FEN, y el modelo elimina la carga y codifica el tablero por el codificador y el puente. El tokenizador tiene un vocabulario de 128333 entradas, con 77 tokens de ajedrez desde el punto de vista del jugador en los ids 128256-128332. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Analisis de posiciones de ajedrez a partir de FEN, con salida de analisis en JSON.
- Seleccion de jugada con `best_move_uci` verificado por legalidad y campo `move_source`.
- Codificacion de tablero por canal lateral (112 planos de entrada, 16 estados por peticion).
- Generacion de texto de analisis con decodificador SmolLM3-3B afinado.
- Muestreo configurable con protocolo de evaluacion fijo: temperature 0.6, top_k 20, top_p 0.95, max_tokens 2048, parada en EOS (id 128012) y semillas blake2b por jugada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el modelo opera por peticion de posicion.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: contrato de cliente con marcador y FEN, cache de prefijo reconstruible desde el marcador, carga de modelo personalizado en oMLX con `trust_remote_code`.

## Casos de uso

- Analisis de posiciones en herramientas de ajedrez: el modelo recibe una FEN y devuelve analisis y mejor jugada verificada por legalidad, lo que permite integrarlo en un visor de partidas o un entrenador tactico.
- Motor de sugerencia de jugada en aplicaciones de escritorio para Apple Silicon: al ejecutarse en MLX sobre chip M-series, puede desplegarse localmente sin GPU dedicada, con pesos nativos de unos 9 GB en disco.
- Evaluacion automatizada de partidas y estudios: el runner independiente `inference.py` acepta FEN, semilla y limite de tokens y emite JSON con la configuracion completa de inferencia, lo que facilita la trazabilidad en pipelines de evaluacion.
- Investigacion en modelos de lenguaje aumentados con estado estructurado: el diseno de canal lateral (codificador de tablero mas puente de atencion cruzada) sirve como referencia para inyectar estado no textual en un decodificador.
- Servicio de analisis bajo API compatible con OpenAI: mediante oMLX se expone `POST /v1/completions` con el prompt lateral segun PROTOCOL.md, util para integrar el modelo en un backend existente.
- Docencia y divulgacion de ajedrez asistido por IA: la salida JSON con analisis y jugada legal permite construir interfaces que expliquen la recomendacion al usuario.
- Pruebas de portabilidad de modelos hibridos: el repo incluye manifiestos SHA-256 por tensor y una suite de humo de 25 prompts (27/27 el 2026-10-28), util para validar conversiones de PyTorch a MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de validacion reportada es la suite de humo de 25 prompts con 27/27 aciertos (2026-10-28, MacBook M4 de desarrollo), la diferencia relativa L2 del codificador frente a la referencia de PyTorch de 4.0e-06 y la conversion de planos bit-exacta.

## Requisitos de hardware

- VRAM/espacio en disco: aproximadamente 9 GB para el conjunto de pesos en precision nativa (decodificador bf16, codificador y puente fp32); no hay versiones cuantizadas publicadas.
- Memoria unificada: el port esta pensado para Apple Silicon; se verifico en un MacBook M4. No se especifica el minimo de memoria unificada, pero 9 GB de pesos mas cache de inferencia sugieren al menos 16 GB recomendables.
- GPU recomendadas: no disponibles para CUDA; el artefacto es especifico de MLX y Apple Silicon.
- Cabe en GPU de consumo: no aplica en el sentido CUDA; si cabe en equipos Apple con memoria unificada suficiente.
- Opciones de despliegue: `mlx-lm` con `trust_remote_code`, oMLX 0.7.x como modelo personalizado, y el runner independiente `inference.py`.
- Latencia y throughput: no disponibles. Restriccion relevante: oMLX sirve una peticion a la vez; el motor agrupa peticiones en vuelo y el modelo rechaza lotes B>1, haciendo fallar todas las peticiones del lote.
- Dependencias fijadas: `mlx==0.32.4`, `mlx-lm` en el commit 94cdcae13, `transformers` y `chess==1.11.2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| undreren/queen_pawn-8-mlx | 3.075 M (real) | no disponible | Ajedrez (decodificador + codificador LC0 + puente) | Apache-2.0 | Hugging Face, MLX |
| princeton-nlp/queen_pawn-8 | ~3.8B (model card) | no disponible | Ajedrez, checkpoint original | sin licencia global declarada en el release integrado | Hugging Face |
| SmolLM3-3B | 3B | no disponible en esta ficha | Lenguaje general | Apache-2.0 | Hugging Face |
| Redes LC0 BT5-1024x15x32h | no disponible | no aplica | Evaluacion de ajedrez | terminos de Lc0 | lczero.org |

La comparativa con modelos de lenguaje generales no es directa: QUEEN esta especializado en ajedrez y su contrato de entrada exige FEN por canal lateral. Frente al checkpoint original de princeton-nlp, este port anade compatibilidad con MLX y precision nativa, pero no aporta mejoras de calidad.

## Limitaciones y advertencias

- Modelo de nicho: solo procesa peticiones de ajedrez con el contrato de FEN y marcador; no es un asistente conversacional general.
- Restriccion de lotes: rechaza lotes B>1; en oMLX hay que evitar peticiones solapadas o fallaran todas las del lote.
- Sin cuantizacion: los pesos ocupan unos 9 GB en precision nativa; no hay versiones GGUF ni cuantizadas publicadas.
- Licencia: el port se publica como Apache-2.0, pero el release integrado original no declara licencia global; los componentes upstream (SmolLM3-3B Apache-2.0, redes Lc0 con sus propios terminos) aplican a sus pesos respectivos. Verificar antes de uso comercial.
- Idiomas: no disponibles en la informacion; no se puede asumir soporte multilingue.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la legalidad de la jugada se verifica en el runner, pero el texto de analisis no tiene validacion automatica reportada.
- Sesgos: no disponibles.
- Dependencias fijadas: requiere versiones concretas de `mlx` y `mlx-lm`; otras versiones pueden romper la carga del modelo personalizado.
- Cache de prefijo: cualquier cache restaurada se reconstruye desde el marcador en el siguiente prefill; hay que respetar el protocolo para no corromper el estado.

## Enlaces

- Hugging Face: https://huggingface.co/undreren/queen_pawn-8-mlx
- Modelo original: https://huggingface.co/princeton-nlp/queen_pawn-8
- Repositorio del proyecto QUEEN: https://github.com/queen-project/queen
- MLX: https://github.com/ml-explore/mlx
- oMLX: https://github.com/omlx/omlx
- SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Leela Chess Zero: https://lczero.org/
- PROTOCOL.md y release.json: incluidos en el repositorio del modelo en Hugging Face
