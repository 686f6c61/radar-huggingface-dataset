# PaytrizzResearch/Arl-1

## Resumen

Arl-1 es una familia de motores de ajedrez neuronales basados en arquitectura Chessformer, desarrollada desde cero por PayTrizz Research (fundada por Syahril Haryono). No se trata de un modelo de lenguaje: es una red de política y valor (policy-value network) entrenada específicamente para jugar al ajedrez, sin componentes ResNet ni CNN en su arquitectura. Se distribuye en tres variantes de tamaño creciente: Arl-1 Mini, Arl-1 Base y Arl-1 Pro, siendo la variante Pro la de mayor rendimiento con 25,78 millones de parámetros.

El modelo resuelve el problema de la evaluación de posiciones y selección de jugadas en ajedrez mediante una representación del tablero como 64 tokens de casilla, procesados por un transformer con atención geométrica compacta. Combinado con búsqueda MCTS (Monte Carlo Tree Search) implementada en Rust con hasta 1200 simulaciones, Arl-1 Pro alcanza según el autor un Elo medio de 2938 frente a Stockfish 19 en un torneo de prueba con 10 aperturas equilibradas.

Su relevancia actual radica en ser un ejemplo de motor de ajedrez entrenado íntegramente desde cero con licencia Apache 2.0 (uso comercial permitido con atribución), y en la publicación de 350 partidas PGN de benchmark, el código fuente en Rust del sistema MCTS y un bot activo en Lichess con rating Blitz oficial de 2378. El repositorio de pesos ocupa 0,2 GB y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Chessformer (transformer de 64 tokens de casilla, Pre-RMSNorm, QK-Norm, SwiGLU, sesgo posicional relativo 2D 15x15, SmolGen/GAB, cabezales de politica, valor WDL y movimientos restantes) |
| Parametros totales | 25,78 M en Arl-1 Pro; no disponible para Base y Mini |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica: 64 tokens de casilla fijos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de ajedrez, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (atribucion a PayTrizz Research requerida via NOTICE) |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

Arl-1 emplea una arquitectura Chessformer de 64 tokens de casilla, uno por escaque, con normalizacion Pre-RMSNorm, QK-Norm y FFN con activacion SwiGLU. La codificacion espacial combina un sesgo posicional relativo 2D de 15x15 con un mecanismo compacto SmolGen o sesgo de atencion geometrico (GAB). El cabezal de politica usa atencion origen-destino sobre 1858 movimientos canonicos mas 66 promociones adicionales, y se acompaña de un cabezal de valor WDL que preserva la representacion de casillas y un cabezal de movimientos restantes (MLH). Destaca la ausencia total de bloques ResNet o CNN, lo que la diferencia de arquitecturas como las de Lc0 clasico.

En cuanto al entrenamiento, el autor indica que el modelo se ha entrenado desde cero (from-scratch), pero no se especifican en la informacion disponible el numero de tokens, volumen del dataset, composicion, ni si se emplearon tecnicas de RLHF, DPO o self-play de refuerzo. La documentacion menciona una descripcion estilo Lc0 BT4 e ICLR 2026, pero sin detallar la metodologia completa. El sistema de busqueda que acompana al modelo es un MCTS con PUCT implementado en Rust (y una version Python), con configuraciones de 400 simulaciones en Python y 1200 simulaciones en Rust, lo que explica las diferencias de Elo entre modos de busqueda.

## Capacidades

- Generacion de movimiento de ajedrez y evaluacion de posiciones mediante red de politica y valor (policy-value network).
- Juego sin busqueda (0-search, evaluacion directa de la politica) y con busqueda MCTS (400 simulaciones en Python, 1200 en Rust).
- Soporte de cabezal WDL (victoria/derrota/tablas) y prediccion de movimientos restantes (MLH).
- Representacion canonica de 1858 movimientos mas 66 promociones, cubriendo todas las jugadas legales de ajedrez.
- Integracion con Lichess BOT en partidas Blitz (3+2) sin libro de aperturas ni tablas de finales Syzygy.
- Ejecucion en Rust para busqueda de alto rendimiento y en Python para prototipado.
- No dispone de capacidades linguisticas, vision, tool calling ni agentes multi-turno; no es un modelo de lenguaje general.

## Casos de uso

- Motores de ajedrez embebidos para aplicaciones: la red en safetensors (0,2 GB) puede cargarse en un backend Rust o Python para evaluar posiciones y proponer jugadas con MCTS, sirviendo como nucleo de un motor personal o de un análisis de posiciones integrado en un software de estudio.
- Bots de Lichess/Chess.com: Arl-1 Pro ha demostrado un rating oficial Blitz de 2378 en Lichess sin libro de aperturas ni Syzygy (34 partidas, 16W-9D-9L, 0 desconexiones), por lo que es apto para desplegar un bot de nivel experto en plataformas online.
- Análisis de partidas y detección de errores: el cabezal de valor WDL y el MLH permiten cuantificar la evaluacion de cada posicion en una partida y estimar cuantas jugadas restantes tiene una posicion ganadora, util para entrenadores o analistas que quieran reconstruir curvas de evaluacion.
- Benchmarking de investigacion en ajedrez neuronal: al publicarse 350 partidas PGN de referencia y el codigo de MCTS en Rust, el modelo sirve como linea base reproducible para investigar mejoras en arquitecturas Chessformer, mecanismos de atencion geometrica o politicas de busqueda.
- Educacion y estudio de arquitecturas transformer aplicadas a juegos: con 64 tokens de casilla y 25,78 M de parametros, Arl-1 Pro es un caso manejable para ilustrar problemas de atencion, sesgos posicionales y entrenamiento auto-supervisado en dominio de ajedrez.
- Generacion de datos de entrenamiento para modelos mas grandes: el modelo puede generar partidas o posiciones etiquetadas con evaluaciones WDL y valores MLH, aprovechables como dataset sintetico para destilacion o para entrenar modelos reducidos de ajedrez.
- Integracion en torneos entre motores: al soportar MCTS configurable (400 o 1200 simulaciones) y adaptarse a distintos niveles de Stockfish (Elo 1500/2200/3000), puede integrarse en pipelines de evaluacion automatizada de motores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (todos marcados como no verificados):

| Variante | Modo | Metrica | Valor |
|---|---|---|---|
| Arl-1 Pro | Sin busqueda (0-search) | Elo medio vs Stockfish 19 | 2009 |
| Arl-1 Pro | MCTS Python (400 sims) | Elo medio vs Stockfish 19 | 2868 |
| Arl-1 Pro | MCTS Rust (1200 sims) | Elo medio vs Stockfish 19 | 2938 |
| Arl-1 Pro | Validacion | Precision Top-1 de politica | 51,58 % |
| Arl-1 Pro | Validacion | Precision Top-3 de politica | 81,31 % |
| Arl-1 Pro | Validacion | MSE del cabezal de valor | 0,0174 |
| Arl-1 Pro | Lichess Blitz oficial (3+2) | Rating no provisional | 2378 (pico 2466) |
| Arl-1 Pro | Lichess Blitz oficial (3+2) | Percentil global Blitz | 99,1 % |
| Arl-1 Base | Sin busqueda | Elo vs Stockfish 19 | 1731 |
| Arl-1 Base | MCTS Python (400 sims) | Elo vs Stockfish 19 (referencia 2200) | 2582 |
| Arl-1 Mini | Sin busqueda | Elo vs Stockfish 19 (referencia 1500) | 1393 |
| Arl-1 Mini | MCTS Python (400 sims) | Elo vs Stockfish 19 (referencia 1500) | 1741 |

El autor reporta tambien una victoria de Arl-1 Pro frente a Stockfish 19 con UCI_Elo=3000 en 87 movimientos (1-0, 87. Qd7#). Los datos no han sido verificados de forma independiente.

## Requisitos de hardware

- No se especifican requisitos de VRAM en la informacion disponible. Con 25,78 M de parametros en Arl-1 Pro y pesos safetensors de unos 0,2 GB en el repositorio, el modelo cabe con holgura en cualquier GPU consumer actual (por ejemplo RTX 3060, RTX 4060, RTX 4090) en FP16 o FP32.
- El coste dominante no es la inferencia del transformer sino la busqueda MCTS: 1200 simulaciones en Rust implican 1200 evaluaciones de red por jugada, por lo que una GPU dedicada acelera significativamente el muestreo en comparacion con CPU.
- En CPU puede ejecutarse, aunque con latencias mas altas; el repositorio incluye implementaciones en Python y Rust, y la version Rust rinde mejor segun los Elo reportados (2938 vs 2868 con 400 simulaciones).
- Opciones de despliegue: carga directa con PyTorch (safeTensors) y ejecucion con el MCTS propio en Python o Rust. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. El benchmark de 34 partidas Blitz (3+2) en Lichess demuestra viabilidad en tiempo real, pero no se publican tiempos por jugada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arl-1 Pro | 25,78 M | 64 tokens de casilla | Elo 2938 vs Stockfish 19 (MCTS Rust 1200 sims) | Apache-2.0 | Hugging Face + GitHub + Lichess BOT |
| Arl-1 Base | No disponible | 64 tokens de casilla | Elo 2582 vs Stockfish 19 (MCTS Python 400 sims) | Apache-2.0 | Hugging Face + GitHub |
| Arl-1 Mini | No disponible | 64 tokens de casilla | Elo 1741 vs Stockfish 19 (MCTS Python 400 sims) | Apache-2.0 | Hugging Face + GitHub |
| Stockfish 19 | No disponible (motor clasico, no red neuronal) | No aplica | Referencia de evaluacion en los benchmarks | GPL-3.0 | Sitio oficial Stockfish |
| Lc0 | No disponible en esta informacion | 64 tokens de casilla (arquitectura BT4 estilo) | No disponible en esta informacion | GPL-3.0 (tipicamente) | GitHub Lc0 |

Solo se dispone de datos comparativos internos a la propia familia Arl-1; no se incluyen cifras de Lc0 ni de otras redes neuronales de ajedrez en la informacion proporcionada.

## Limitaciones y advertencias

- Todos los resultados de benchmark (Elo, precision de politica, MSE, rating de Lichess) estan marcados como no verificados por terceros; deben tratarse como declaraciones del autor.
- Los Elo frente a Stockfish 19 se obtuvieron en un conjunto propio de 10 aperturas equilibradas ("PayTrizz 10-Opening Balanced Suite"), no en un torneo estandar publicado, lo que limita la comparabilidad con otras metricas.
- El rating Lichess de 2378 procede de solo 34 partidas Blitz, muestra reducida que puede sobreestimar o subestimar el nivel real.
- No hay informacion publicada sobre sesgos, alucinacion o comportamiento fuera del dominio de ajedrez; el modelo no debe usarse como generador de texto ni en tareas fuera del juego.
- No se especifican datos de entrenamiento ni regimenes de refuerzo, por lo que no se puede evaluar la robustez ante posiciones atipicas, variantes o reglas no estandar.
- La licencia Apache-2.0 permite uso comercial, pero el autor requiere atribucion a PayTrizz Research (https://paytrizz.com) a traves del archivo NOTICE; hay que conservar ese aviso en produccion.
- No se documentan compatibilidad con formatos GGUF ni cuantizacion, por lo que el despliegue en dispositivos muy restringidos requeriria trabajo adicional de conversion.
- El modelo no dispone de idiomas ni capacidades conversacionales: su uso en pipelines de lenguaje natural no procede.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/PaytrizzResearch/Arl-1)
- [Codigo fuente y MCTS en Rust (GitHub)](https://github.com/Paytrizz-Research/Arl-1)
- [Model card y technical report (PayTrizz)](https://paytrizz.com/models/arl-1)
- [Informe tecnico de entrenamiento](https://paytrizz.com/research/arl-1-training-a-super-gm-chessformer-neural-engine-from-scratch-with-native-rust-mcts)
- [Bot en Lichess (BOT Paytrizz)](https://lichess.org/@/Paytrizz)
- [Organizacion PayTrizz Research](https://paytrizz.com)
- [Organizacion en Hugging Face](https://huggingface.co/PaytrizzResearch)
- [Benchmarks 350 PGN](https://github.com/Paytrizz-Research/Arl-1/tree/main/benchmarks)
