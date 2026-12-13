# vedant95/lily-v4-flash

## Resumen

Lily v4 Flash (también denominado LiNN PAWN2) es una red neuronal de política y valor para ajedrez, desarrollada por el usuario vedant95 para su motor LiNN. No es un modelo de lenguaje: es un evaluador de posiciones de ajedrez de tamano reducido, disenado para ejecutarse en un único núcleo de CPU con la máxima velocidad posible. Cuenta con aproximadamente 743.000 parámetros (742.795 exactos) empaquetados en un archivo INT8 de 939 KB, lo que lo convierte en el miembro de la familia Lily optimizado para velocidad.

El modelo se integra en el motor LiNN (implementado en Rust) y opera en el denominado Modo C, una búsqueda PUCT/MCTS con retropropagación recursiva al estilo KataGo. Su función es doble: estimar la política (distribución de movimientos candidatos) y el valor (evaluación de la posición) para guiar la búsqueda del motor. Es relevante para quienes necesitan un motor de ajedrez ligero, de código abierto y con licencia MIT que pueda desplegarse en hardware modesto sin renunciar a una fuerza táctica razonable.

La arquitectura PAWN2 emplea un tronco transformer de dimensión 96 con 7 bloques y 6 cabezas de atención, complementado con sesgo de atención por grafo (GAB-16) y cabezas de valor desacopladas. El modelo está entrenado exclusivamente para ajedrez y solo declara soporte de inglés en sus metadatos, aunque su naturaleza no lingüística hace que el idioma sea irrelevante en la práctica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PAWN2 (transformer con sesgo de atención por grafo, GAB-16) |
| Parametros totales | 742.795 (692.736 almacenados en int8, 50.059 en fp32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluación por tablero, 68 tokens por posición) |
| Tipos de cuantizacion | INT8 (cuantización simétrica por fila de las matrices de bloque); fp32 para las cabezas |
| Idiomas soportados | en (metadato; el modelo no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | Binario propio (`lily_v4_flash.bin`), cargado por el motor LiNN; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El tronco PAWN2 usa una dimensión de modelo de 96, 7 bloques y 6 cabezas de atención con dimensión de cabeza 16, más una MLP SwiGLU con factor de expansión 1,5×. Incorpora un sesgo de atención por grafo (GAB-16) con 4 tokens de razonamiento (etiquetas think), lo que da 68 tokens por tablero. Las cabezas incluyen política de dimensión 32, acción-Q de dimensión 32, cabezas de valor desacopladas (bins de factor de escala, WDL y cabeza de error), además de cabezas `pk_under` y de promoción-Q. La exportación aplica cuantización int8 simétrica por fila a las matrices de bloque mediante `training/export_v3.py --stage1 --int8`; el motor empaqueta además las capas lineales y las cabezas de política/acción como int8 VNNI en tiempo de carga.

El entrenamiento empleó 151 millones de filas efectivas: corpus públicos de ajedrez (HF-110M más chess-av-mates de 40,7 millones), conjuntos de puzzles (×6) y partidas de autojuego (×2). Los detalles completos del run, datos y parámetros de exportación están en el archivo `PROVENANCE.txt` del repositorio. No se especifica en la información disponible si hubo RLHF, DPO u otras fases de ajuste.

## Capacidades

- Evaluación de posiciones de ajedrez mediante política y valor para búsqueda PUCT/MCTS.
- Búsqueda en Modo C con retropropagación recursiva al estilo KataGo.
- Soporte de búsqueda multihilo con árbol compartido (parámetro `Threads`, de 1 a 64, por defecto 1) con ajuste virtual-mean/virtual-loss en vuelo.
- Integración vía protocolo UCI con el motor LiNN (opción `Net` y variable de entorno `LINN_NET`).
- Rutas SIMD AVX-512 VNNI y BF16 para atención, con fallback a fp32.
- Evaluación sin búsqueda (searchless) para puzzles tácticos.
- No dispone de tool calling, capacidades de agente, visión, audio ni procesamiento de lenguaje natural.

## Casos de uso

- Motores de ajedrez embebidos: el modelo cabe en 939 KB y evalúa a ~0,51 ms por evaluación en un solo núcleo, lo que permite integrarlo en dispositivos con recursos muy limitados.
- Análisis táctico rápido en un único hilo: con ~1.950 evaluaciones por segundo en batch 1, es adecuado para análisis de partidas en tiempo real sin GPU.
- Búsqueda multihilo en servidores modestos: con `Threads=4` alcanza ~7.100 evaluaciones por segundo, útil para motores de análisis en CPU.
- Resolución de puzzles de ajedrez: su precisión searchless top-1 del 74,34% sobre 10.000 puzzles permite usarlo como filtro o generador de candidatos en herramientas de entrenamiento.
- Benchmarking y comparación de motores: sirve como referencia ligera para medir la fuerza de motores en igualdad de condiciones (Elo estimado ≈2680 ± 85).
- Investigación en búsqueda MCTS aplicada a juegos: su implementación en Rust con Modo C facilita experimentar con PUCT y retropropagación recursiva.
- Despliegue en pipelines de CI para validación de motores: al ser un binario único con pesos ligeros, permite pruebas automatizadas de fuerza y regresión.

## Benchmarks y rendimiento

| Metrica | Resultado | Entorno |
|---|---|---|
| Forward pass, batch 1, un núcleo | ~0,51 ms/eval (~1.950 evals/s) | Ryzen 7 7840HS |
| Throughput con Threads=4 | ~7.100 evals/s | Ryzen 7 7840HS |
| Precisión searchless en puzzles (10k, top-1) | 74,34% | — |
| Puzzles-1000, Modo C @400 evals/movimiento | 968/1000 | — |
| Conjunto hard-misses (263), Modo C @400 | 90/263 | — |
| Fuerza vs Stockfish 19 (niveles fijos de nodos, igual reloj) | ≈2680 ± 85 Elo (equivalente blitz) | Anclado en Lily v3 ≈2770 |
| Con Threads=4, igual reloj vs v3 (nivel SF2500) | +57 ± 85 Elo (n=32) | — |

## Requisitos de hardware

- VRAM: no aplica; el modelo está disenado para CPU. El archivo de pesos ocupa 939 KB.
- GPU recomendadas: no disponibles ni necesarias; el motor es single-binary Rust para CPU.
- CPU compatible: se beneficia de AVX-512 VNNI y BF16; dispone de fallback fp32 para CPUs sin estas extensiones.
- Cabe en cualquier equipo consumer: el requisito es de CPU, no de GPU.
- Opciones de despliegue: motor LiNN (compilado con `cargo build --release --bin uci`), invocado por UCI o mediante la variable `LINN_NET`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia: ~0,51 ms por evaluación en un núcleo; throughput de ~7.100 evals/s con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fuerza / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lily v4 Flash | 742.795 | no disponible (68 tokens/tablero) | ≈2680 ± 85 Elo; 74,34% puzzles top-1 | MIT | Hugging Face (repo vedant95/lily-v4-flash) |
| Lily v3 | no disponible | no disponible | ≈2770 Elo (ancla de referencia) | MIT (presumible, misma familia) | Motor LiNN |
| Stockfish 19 | no disponible | no disponible | Niveles fijos de nodos usados como referencia | GPL | Proyecto Stockfish |

No se dispone de datos de otros motores neuronales comparables (por ejemplo, Leela Chess Zero o KataGo) en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en ajedrez; no procesa lenguaje natural pese al metadato `en`.
- El formato de pesos es binario propio y solo lo carga el motor LiNN; no es interoperable con safetensors, GGUF ni otras herramientas estándar.
- El rendimiento medido corresponde a un Ryzen 7 7840HS; en CPUs sin AVX-512 VNNI el rendimiento puede degradar por el fallback fp32.
- La fuerza estimada (≈2680 ± 85 Elo) tiene un margen de incertidumbre amplio y se ancla en Lily v3; no debe tomarse como una medición absoluta.
- El conjunto hard-misses muestra un rendimiento limitado (90/263), lo que indica dificultades en posiciones tácticas complejas.
- No se han documentado sesgos ni riesgos de alucinación en el sentido de modelos de lenguaje, pero la precisión searchless del 74,34% implica errores en aproximadamente una de cada cuatro posiciones sin búsqueda.
- La licencia MIT permite uso comercial, pero se recomienda verificar el archivo `LICENSE` y `PROVENANCE.txt` del repositorio para confirmar las condiciones de los datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/vedant95/lily-v4-flash
- Repositorio del motor LiNN: https://github.com/Vedant9500/LiNN
- Archivo de procedencia: `PROVENANCE.txt` en el repositorio de Hugging Face
- Sumas de verificación: `SHA256SUMS` en el repositorio de Hugging Face
