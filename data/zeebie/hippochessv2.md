# zeebie/HiPPOChessV2

## Resumen

HiPPOChessV2 es un modelo de ajedrez de aproximadamente 42,4 millones de parámetros desarrollado por el usuario zeebie. Se trata de un modelo híbrido de espacio de estados (SSM, concretamente Mamba-2) combinado con atención RoPE, que opera a nivel de bytes (byte-level) y juega al ajedrez de extremo a extremo a partir de secuencias brutas de movimientos en notación UCI. El modelo incorpora una cabeza de evaluación WDL (Win/Draw/Loss), una cabeza auxiliar de estado del tablero de 64 casillas y aprende cuándo rendirse mediante tokens específicos (`RW`/`RB`).

La relevancia de este modelo radica en su enfoque arquitectónico poco habitual: en lugar de usar transformers puros, emplea un backbone SSM con bucles (looped hybrid) y decodificación incremental byte a byte. Además, se distribuye como un paquete autónomo en PyTorch puro que no requiere dependencias como `mamba-ssm`, `causal-conv1d`, `triton` ni `numpy`, funcionando en CPU, Apple Silicon (MPS) y GPU CUDA. El checkpoint publicado corresponde a la etapa 2 de un entrenamiento de 4 etapas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida SSM (Mamba-2) + atencion RoPE, con bucles (looped hybrid), SwiGLU MLP por capa |
| Parametros totales | ~42,4 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bf16 y parametros 1D/SSM/norm en fp32) |
| Idiomas soportados | No disponible (modelo especifico de ajedrez, tokenizacion byte-level ASCII) |
| Licencia | apache-2.0 |
| Formato de pesos | `.pt` (PyTorch, `weights_only=True`), ~81 MB |

## Arquitectura y entrenamiento

El modelo utiliza una tokenización a nivel de byte sobre secuencias ASCII puras con el formato `\n<WhiteEloBucket> <BlackEloBucket> <Speed>|<uci_move_1> <uci_move_2> ... <RW|RB|DW|DB>`. El backbone tiene `d_model=768` y `n_layer=6`, con la siguiente disposición: capa 0 como Mamba-2, un bloque repetido `[Mamba2, RoPE-Attn, Mamba2, RoPE-Attn]` ejecutado en bucle (con `loop_emb` aprendido y reinyección de preludio), y capa 5 como Mamba-2. Cada capa incorpora un MLP SwiGLU. Las cabezas de salida son tres: una cabeza de lenguaje de bytes (256), una cabeza de evaluación neural WDL `(Loss, Draw, Win)` y una cabeza auxiliar de estado del tablero de 64 casillas.

El modelo se decodifica byte a byte de forma incremental (`IncLM`) y combina la evaluación neural con búsqueda minimax con lookahead (`tree`, con WDL y mezcla de quiescence search para capturas y promociones) y rendición híbrida byte+WDL. El checkpoint publicado corresponde a la etapa 2 de un entrenamiento de 4 etapas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es el uso de un SSM híbrido con bucles y decodificación incremental byte-level, junto con la reinyección de preludio entre bucles.

## Capacidades

- Juego de ajedrez de extremo a extremo a partir de movimientos en notación UCI y SAN.
- Evaluación de posiciones mediante cabeza WDL neural integrada.
- Búsqueda con lookahead (modos `tree`, `puct` y `none`) y quiescence search para capturas y promociones.
- Rendición aprendida mediante tokens `RW`/`RB` (rendirse con blancas/negras).
- Decodificación incremental byte a byte con caché de estado SSM.
- Interfaz de usuario web integrada (GUI en navegador), modo CLI de terminal y modo motor UCI.
- Soporte de búsqueda PUCT con número de simulaciones configurable.
- Capacidad de operar en CPU, Apple Silicon (MPS) y CUDA (usando `mamba-ssm` si está instalado).
- No dispone de capacidades multilingües, de visión, audio ni de tool calling genérico; su dominio es exclusivamente el ajedrez.

## Casos de uso

- Motor de ajedrez en GUI de escritorio: el modelo se registra como motor UCI mediante `python hippo_play.py --uci` en CuteChess, Arena, En Croissant o PyChess, ofreciendo opciones configurables de profundidad, anchura, ramificación y modo de búsqueda.
- Análisis de posiciones con evaluación WDL: la cabeza WDL integrada permite mostrar barras de evaluación en tiempo real en la GUI web, útil para estudiar posiciones y comparar líneas.
- Entrenamiento y experimentación en investigación de SSM: al ser un modelo Mamba-2 híbrido con bucles y decodificación byte-level, sirve como banco de pruebas para estudiar arquitecturas SSM en tareas de razonamiento secuencial acotado como el ajedrez.
- Aplicaciones educativas de ajedrez: el modo CLI con comandos `hint`, `eval`, `undo`, `moves` y `pgn` permite a jugadores noveles practicar con sugerencias y evaluación de posiciones.
- Integración en pipelines de análisis de partidas: el soporte de PGN y la evaluación WDL facilitan el procesamiento automatizado de partidas para extraer momentos críticos o errores.
- Despliegue ligero en entornos sin GPU: al no requerir `mamba-ssm`, `triton` ni `numpy`, el modelo puede ejecutarse en CPU o Apple Silicon para demostraciones, pruebas o prototipos sin infraestructura especializada.
- Investigación sobre rendición y gestión de recursos en juegos: el mecanismo aprendido de rendición (`RW`/`RB`) es un caso de estudio para modelos que deciden cuándo abandonar una tarea.

## Benchmarks y rendimiento

El autor publica resultados de fuerza verificada (`v2_distill`, `loops=2`) frente a Stockfish 19 con `UCI_LimitStrength`, `0.1s/move` y 4 plies de apertura aleatorizados compartidos:

| Modo de busqueda | 1320 / 1500 / 1700 / 1900 / 2100 | Elo MLE (IC 95%) |
|---|---|---|
| Red neuronal cruda (`--search none`) | 50,0% / 42,5% / 15,0% / — / — | 1386 [1284, 1483] |
| PUCT por lotes (`--search puct --sims 128`) | — / — / 46,9% / 53,1% / 21,9% | 1820 [1708, 1928] |
| Tree lookahead (`--search tree`, por defecto) | — / — / 68,8% / 59,4% / 37,5% | 1944 [1836, 2054] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un modelo especializado en ajedrez.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa ~81 MB (bf16 + fp32 en parámetros 1D/SSM/norm), por lo que la huella de memoria es muy reducida; no se dispone de cifras exactas de VRAM en inferencia con búsqueda.
- GPU recomendadas: funciona en CUDA (usando `mamba-ssm` si está instalado), Apple Silicon (MPS) y CPU. No se especifican modelos concretos de GPU (A100, H100, RTX 4090, etc.) en la información disponible.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del modelo (~42,4M parámetros y ~81 MB de pesos).
- Opciones de despliegue: paquete PyTorch autónomo (`hippo_play.py`) con GUI web integrada, modo CLI (`--cli`) y modo motor UCI (`--uci`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de la misma categoría (motores de ajedrez neuronales o SSM aplicados al ajedrez). Se indica "no disponible".

## Limitaciones y advertencias

- El checkpoint publicado corresponde a la etapa 2 de un entrenamiento de 4 etapas, por lo que no representa el modelo final ni su máximo rendimiento potencial.
- Es un modelo especializado exclusivamente en ajedrez; no es un modelo de lenguaje general y no soporta tareas fuera de ese dominio.
- La tokenización es byte-level ASCII, por lo que no maneja idiomas naturales ni texto fuera del formato de secuencia de ajedrez esperado.
- Riesgo de alucinación en el sentido de movimientos ilegales o evaluaciones erróneas fuera de la distribución de entrenamiento; el autor mitiga esto con búsqueda y quiescence search, pero no se documentan tasas de error.
- No se especifican sesgos conocidos ni limitaciones de contexto en la información disponible.
- La licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- Para producción conviene validar el comportamiento del motor en condiciones de tiempo y hardware reales, ya que no se publican latencias ni throughput.
- El uso de `mamba-ssm` en CUDA es opcional; sin él, el rendimiento puede diferir del reportado en los benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/zeebie/HiPPOChessV2
- Archivo de pesos: https://huggingface.co/zeebie/HiPPOChessV2/blob/main/hippo_chess_v2.pt
- Script de juego: https://huggingface.co/zeebie/HiPPOChessV2/blob/main/hippo_play.py
- Requisitos: https://huggingface.co/zeebie/HiPPOChessV2/blob/main/requirements.txt
