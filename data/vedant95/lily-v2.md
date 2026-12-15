# vedant95/lily-v2

## Resumen

Lily v2 (Champion Net) es una red neuronal de ajedrez de 3,16 millones de parámetros desarrollada por vedant95 como red por defecto del motor de ajedrez LiNN. Se trata de un transformer con dimensión 192 y 8 capas, con sesgo de atención geométrico y una cabeza de política bilineal sobre los 4.096 movimientos from-to posibles del tablero. Resuelve entre el 80,4 % y el 80,6 % de los 10.000 puzzles de DeepMind en modo sin búsqueda, y alcanza el 97,4 % con búsqueda en Modo C.

El modelo es relevante porque demuestra que una red transformer compacta puede alcanzar un rendimiento competitivo en ajedrez sin búsqueda (searchless chess), lo que reduce drásticamente el coste computacional frente a motores tradicionales basados en alpha-beta y tablas de transposición. Se distribuye bajo licencia MIT y está pensada para integrarse directamente en el motor LiNN escrito en Rust.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con sesgo de atención geométrico y cabeza de política bilineal |
| Parametros totales | 3,16 M (dim 192 × 8 capas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de la model card) |
| Licencia | MIT |
| Formato de pesos | binario propio PAWN2 (`lily_v2.bin`) |

## Arquitectura y entrenamiento

Lily v2 es un transformer de 8 capas con dimensión de modelo 192 que incorpora un sesgo de atención geométrico, es decir, una codificación de la estructura espacial del tablero en el mecanismo de atención. La cabeza de política es bilineal y cubre las 4.096 combinaciones from-to de movimientos legales posibles. El modelo está diseñado para funcionar en modo searchless (sin búsqueda) y combinarse opcionalmente con búsqueda MCTS en Modo C.

No se dispone de información sobre el número de tokens o posiciones de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Los pesos se distribuyen en formato binario PAWN2, cargados por el motor LiNN en la ruta `nets/lily_v2.bin`, con suma SHA-256 verificable.

## Capacidades

- Evaluación de posiciones de ajedrez y selección de movimientos mediante política bilineal sobre 4.096 movimientos from-to.
- Resolución de puzzles de ajedrez en modo searchless (80,4 %–80,6 % sobre los 10.000 puzzles de DeepMind).
- Búsqueda con MCTS en Modo C, alcanzando el 97,4 % de resolución de puzzles.
- Integración con el motor LiNN mediante protocolo UCI.
- Selección configurable de red mediante la opción UCI `Net`, la variable de entorno `LINN_NET` o el argumento `--net=`.
- No soporta generación de texto, visión, audio, tool calling ni capacidades multilingües: es un modelo específico de ajedrez.

## Casos de uso

- Motor de ajedrez UCI: Lily v2 se carga por defecto en el binario UCI de LiNN y responde a comandos estándar de interfaz, lo que permite usarlo en cualquier GUI de ajedrez compatible con UCI.
- Análisis de posiciones sin búsqueda: al resolver el 80 % de puzzles sin búsqueda, resulta adecuado para evaluaciones rápidas de posición con coste computacional mínimo.
- Resolución de puzzles de táctica: con Modo C (MCTS) alcanza el 97,4 % en los puzzles de DeepMind, útil para entrenamiento táctico automatizado.
- Benchmarking de motores de ajedrez: al ser una red de referencia con métricas publicadas, sirve como línea base para comparar candidatos en partidas de Modo C.
- Investigación en searchless chess: su arquitectura compacta (3,16 M de parámetros) facilita experimentos sobre transformers aplicados a juegos de tablero.
- Integración en pipelines de análisis: el formato binario PAWN2 y la verificación SHA-256 permiten distribuirlo en entornos de producción con control de integridad.
- Desarrollo de motores derivados: al ser MIT, puede reutilizarse como red inicial en motores propios escritos en Rust o integrados vía UCI.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| DeepMind puzzles (10.000), searchless | 80,4 %–80,6 % |
| DeepMind puzzles (10.000), Modo C (MCTS) | 97,4 % |

No se han publicado resultados de benchmarks adicionales (Elo, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 3,16 M de parámetros el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU moderna (incluidas integradas) es suficiente.
- Cabe en GPU consumer: sí, por el tamaño reducido del modelo.
- Opciones de despliegue: binario UCI de LiNN (Rust, `cargo build --release --bin uci`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (redes de ajedrez searchless).

## Limitaciones y advertencias

- Modelo específico de ajedrez: no es un modelo de lenguaje general y no puede usarse para generación de texto ni otras tareas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el modo searchless puede producir movimientos subóptimos en posiciones fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: la model card etiqueta el idioma como inglés, aunque el modelo opera sobre representaciones de tablero, no sobre texto.
- Restricciones de licencia: MIT, permite uso comercial con atribución.
- Caveats para producción: los pesos usan un formato binario propio (PAWN2) que requiere el motor LiNN; no hay soporte documentado para otros runtimes. La verificación de integridad debe hacerse con la suma SHA-256 publicada.

## Enlaces

- Hugging Face: https://huggingface.co/vedant95/lily-v2
- Repositorio LiNN: https://github.com/Vedant9500/LiNN
