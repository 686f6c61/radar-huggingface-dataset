# RagingGirlAI/HexaDragon-32GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon

## Resumen

HexaDragon-32GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon es una cuantización GGUF en formato Q4_K_M del modelo huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, publicada por el usuario RagingGirlAI con el objetivo de ejecutar un modelo MoE de gran tamaño en equipos con 32 GB de memoria, especialmente portátiles con procesadores Qualcomm Snapdragon X. El modelo original es un Qwen4-35B-A3B de arquitectura MoE (35B de parámetros totales y 3B activos) sometido a un proceso de "abliteration" por huihui-ai que elimina los mecanismos de rechazo, dando lugar a un modelo sin censura y sin salvaguardas.

La publicación incluye no solo los pesos cuantizados, sino también una tabla de n-gramas de 11,5 GB para decodificación especulativa basada en MTP (multi-token prediction), un proyector de visión en Q8_0 para entrada de imágenes y un modelo borrador (draft) de 1,1 GB. Adicionalmente, el autor distribuye el "motor HexaDragon", una implementación propia que aprovecha CPU, NPU y GPU simultáneamente en Snapdragon X, con versiones para Linux (Omarchy) y Windows. La relevancia de esta ficha reside en que ilustra una tendencia creciente: la ejecución local de modelos MoE de tamaño medio-alto en hardware ARM de bajo consumo mediante cuantización agresiva, decodificación especulativa y motores de inferencia optimizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4, con MTP (multi-token prediction) |
| Parametros totales | 55.518.065.792 (metadatos del Hub; el nombre del modelo indica 35B) / no disponible con fiabilidad |
| Parametros activos | 3B (según el nombre del modelo, A3B) |
| Longitud de contexto | 32.768 tokens (valor recomendado en el comando de ejemplo con `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M (modelo principal), Q8_0 (proyector de visión), Q4_K (modelo borrador MTP) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, b13489 o superior) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35B de parámetros totales y 3B activos por token, lo que permite una inferencia con coste computacional equivalente a un modelo de 3B pese a la capacidad paramétrica de 35B. Incluye soporte de MTP (multi-token prediction) para decodificación especulativa: el autor distribuye un modelo borrador de 1,1 GB que predice los siguientes tokens y acelera la generación mediante el tipo de especulación `draft-mtp` de llama.cpp. También se incluye un proyector de visión Q8_0 que habilita la comprensión de imágenes (pipeline `image-text-to-text`).

El proceso de "abliteration" aplicado por huihui-ai modifica los pesos para eliminar las direcciones de activación asociadas al rechazo de peticiones, produciendo un modelo sin salvaguardas. La cuantización Q4_K_M se realizada con una receta denominada "RSI" (recursive self-improvement) por parte de RagingGirlAI: un agente de IA itera sobre versiones del modelo midiendo y mejorando la receta de cuantización. Sin embargo, la model card indica que este modelo concreto recibió la receta del build `RSI-80` de una versión "Chiseled" del mismo modelo, sin un ciclo de RSI propio, y que las mediciones completas se hicieron sobre aquel. No se han publicado datos detallados sobre el conjunto de entrenamiento del modelo original (número de tokens, composición del dataset) en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imágenes (entrada image-text-to-text) mediante el proyector de visión Q8_0.
- Razonamiento multi-paso y ejecución de tareas de agentes (el autor lo promociona para conectar agentes de programación como OpenCode, Claude Code o Codex).
- Decodificación especulativa con MTP para reducir la latencia de generación.
- Ejecución local en dispositivos ARM64 (Snapdragon X) con Linux o Windows, mediante llama.cpp o el motor propietario HexaDragon.
- Modo "sin censura": responde sin rechazos a peticiones que el modelo base filtraría (con las implicaciones que se detallan en limitaciones).
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- **Asistente de programación local en portátil Snapdragon**: el modelo se conecta a un agente de código (OpenCode, Codex, Claude Code) mediante llama-server y permite autocompletado, refactorización y explicación de código sin enviar datos a la nube; la ventana de 32K tokens y el MTP reducen la latencia en una máquina de 32 GB.
- **Análisis de capturas y documentos escaneados**: gracias al proyector de visión, se puede extraer texto o describir imágenes desde herramientas locales con el modelo cargado en llama.cpp, evitando servicios externos.
- **Chat conversacional bilingüe en inglés y chino** para equipos de trabajo con ambos idiomas, con contexto largo (32K) para hilos de conversación extensos.
- **Investigación en seguridad y robustez de modelos**: al ser un modelo abliterated, resulta útil para estudiar respuestas no filtradas, red-teaming y evaluación de riesgos en entornos controlados; el interés académico es precisamente su comportamiento sin salvaguardas.
- **Prototipado de agentes autónomos en hardware de bajo consumo**: el modelo puede actuar como núcleo de un agente de múltiples pasos en un dispositivo ARM64 sin GPU dedicada, usando el motor HexaDragon que distribuye el repositorio.
- **Generación de texto sin conexión en entornos air-gapped**: organizaciones con requisitos de soberanía de datos pueden desplegar llama.cpp con el GGUF en máquinas de 32 GB y evitar cualquier llamada externa.
- **Evaluación de decodificación especulativa MTP**: el repositorio incluye un draft model listo para usar, lo que permite a investigadores reproducir y medir ganancias de throughput frente a decodificación autoregresiva estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se hicieron mediciones con el build "Chiseled" (RSI-80) y que existen benchmarks del "HexaDragon engine", pero no se proporcionan cifras concretas (MMLU, HumanEval, GSM8K, throughput, latencia) en los datos disponibles.

## Requisitos de hardware

- **Memoria**: 32 GB de RAM totales recomendados; el modelo principal ocupa 20,5 GB y la tabla de n-gramas 11,5 GB adicionales. El autor indica explícitamente que la tabla de n-gramas debe permanecer en el SSD, no en RAM, usando `--lazy-mode on`.
- **Alternativa de 16 GB**: el autor remite a HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon para equipos con 16 GB.
- **Hardware objetivo**: procesadores Qualcomm Snapdragon X (y probado en Snapdragon X2 Elite Extreme con 48 GB por un colaborador externo). El motor HexaDragon usa CPU, NPU y GPU conjuntamente.
- **GPU dedicada**: no se especifican modelos consumer (RTX 4090, etc.); la propuesta es ejecución on-device en ARM64. No hay datos sobre si el GGUF cabe en GPU consumer con cuantización Q4_K_M (20,5 GB) — cabría en GPU con 24 GB de VRAM, pero no está documentado por el autor.
- **Despliegue**: llama.cpp (b13489 o superior), llama-server, motor HexaDragon (binarios y código fuente en `engine-omarchy` y `engine-windows`); también se recomienda el motor ToRc para usuarios no avanzados.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HexaDragon-32GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon | 35B totales / 3B activos (nombre); 55.5B en metadatos Hub | 32.768 | Apache 2.0 | GGUF en HF |
| Huihui-Qwen4-35B-A3B-abliterated | 35B / 3B activos | no disponible | Apache 2.0 | HF (modelo base) |
| HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon | 35B / 3B activos | no disponible | Apache 2.0 | GGUF en HF |
| HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon | 35B / 3B activos | no disponible | Apache 2.0 | GGUF en HF |

No se ofrecen datos de rendimiento comparativo en la información disponible; la diferencia entre variantes es principalmente el presupuesto de memoria (16 GB frente a 32 GB) y la receta de cuantización.

## Limitaciones y advertencias

- **Modelo abliterated sin salvaguardas**: el autor advierte explícitamente de que las respuestas "pueden ser incorrectas, ofensivas o dañinas". No es apto para aplicaciones de cara al público sin filtrado adicional.
- **Sesgos**: al derivar de un Qwen4 base en inglés y chino, hereda los sesgos del modelo original; la abliteration puede amplificarlos al eliminar rechazos.
- **Idiomas**: solo inglés y chino; el castellano no está soportado explícitamente.
- **Contexto**: 32K tokens según el comando de ejemplo; no se confirma cual es la longitud nativa completa del modelo original.
- **Metadatos inconsistentes**: el Hub reporta 55,5B parámetros de pesos totales, mientras el nombre del modelo indica 35B; la discrepancia no queda aclarada en la información disponible y debe verificarse antes de planificar hardware.
- **Cuantización Q4_K_M**: pérdida de precisión esperable frente al modelo en BF16; puede degradar tareas de razonamiento complejo o matemáticas.
- **Consumo de RAM y SSD**: requiere gestionar la tabla de n-gramas en disco (`--lazy-mode on`); un uso incorrecto puede saturar la memoria.
- **Motor HexaDragon "no recomendado para producción"** según el propio autor: la alternativa recomendada para usuarios finales es ToRc.
- **Compatibilidad**: llama.cpp b13489 o superior; no funciona en versiones anteriores.
- **Licencia Apache 2.0**: uso comercial permitido, pero siguiendo las obligaciones de la licencia; el autor indica que solo la compresión es suya y que el modelo original pertenece a huihui-ai.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Variante Chiseled: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Variante de 16 GB: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon
- Motor ToRc: https://github.com/Rendeverance/ToRc
- Motor HexaDragon (Omarchy/Linux): https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/tree/main/engine-omarchy
- Motor HexaDragon (Windows): https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/tree/main/engine-windows
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/blob/main/LICENSE
- NOTICE: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/blob/main/NOTICE
- Perfil de huihui-ai: https://huggingface.co/huihui-ai
- Perfil de RagingGirlAI: https://huggingface.co/RagingGirlAI
