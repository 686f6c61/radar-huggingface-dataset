# sciencemj/Qwen4-35B-A3B-4bit-dotori-16GB-Mac

## Resumen

Qwen4-35B-A3B-4bit-dotori-16GB-Mac es una redistribución cuantizada a 4 bits del modelo Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) de Qwen, preparada por el desarrollador independiente sciencemj para su uso en Apple Silicon. A diferencia de las cuantizaciones estándar, este repositorio separa los pesos de los expertos MoE en un fichero binario propio (`experts.bin`) fuera de los safetensors, de modo que un motor personalizado llamado dotori pueda cargarlos desde SSD bajo demanda en lugar de mantenerlos en memoria. El objetivo es ejecutar un modelo de 35B parámetros totales en un Mac de 16 GB de RAM, con un consumo en memoria de aproximadamente 7,2 GB y velocidades de 20 a 28 tokens por segundo medidas en un M5.

El modelo base tiene 40 capas con 256 expertos por capa y activa 8 expertos por token, lo que da nombre al modelo (A3B, parámetros activos en el orden de 3 mil millones). Incluye además un módulo de visión y una capa MTP (multi-token prediction) que acelera la generación. El repositorio tiene 34,3 GB y fue publicado el 25 de diciembre de 2026.

Su relevancia radica en proponer una arquitectura de ejecución alternativa (almacenamiento de expertos en SSD con prefetch predictivo) para hacer viable un MoE grande en hardware de consumo. No es, sin embargo, una distribución estándar: solo funciona con el motor dotori, y librerías como mlx-lm, LM Studio, Ollama, transformers o mlx-vlm no pueden abrir los ficheros de expertos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer; 40 capas, 256 expertos por capa, 8 expertos activados por token, más experto compartido; módulo de visión y capa MTP |
| Parametros totales | 35B (según nombre del modelo base); el repositorio ocupa 34,3 GB en disco |
| Parametros activos | A3B (aproximadamente 3 mil millones por token, según la nomenclatura del modelo base) |
| Longitud de contexto | Hasta 64.000 tokens en el servidor de dotori (sitio de prueba documentado); el contexto oficial del modelo base no disponible |
| Tipos de cuantizacion | 4 bits, grupos de 64 (pesos de lenguaje); expertos en piezas de 1,77 MB; visión en bf16 sin cuantizar; MTP en 4 bits con gate y normas en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `experts.bin` (18,1 GB, formato propietario de dotori), `model-*.safetensors` (13,1 GB), `vision.safetensors` (0,9 GB), `mtp.safetensors` (0,5 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts de 40 capas, cada una con 256 expertos, de los cuales 8 se activan por token, sumados a un experto compartido que usa siempre cada token. Esta configuración hace que, pese al tamaño total de 35B parámetros, el coste computacional por token esté en el orden de los 3B activos. La versión dotori añade un módulo de visión en bf16 sin modificar y una capa MTP (multi-token prediction) que predice la siguiente palabra y acelera la generación aproximadamente un tercio, según el autor.

No hubo entrenamiento ni nueva cuantización en la creación de este repositorio. Los pesos de lenguaje son los de mlx-community/Qwen4-35B-A3B-4bit-text (revisión `a273992`) byte a byte; solo se reorganizaron en `experts.bin` con una estructura determinista: capa tras capa, experto tras experto, cada uno con los pesos de `gate_proj`, `up_proj` y `down_proj` (pesos, escalas y sesgos). Los pesos de visión provienen de Qwen/Qwen4-35B-A3B en bf16 original (revisión `c93e56b`), y el MTP de la misma revisión. No se dispone de información sobre datos de entrenamiento, número de tokens o afinado (RLHF/DPO) del modelo base.

La innovación técnica clave es la gestión de expertos fuera de memoria en el motor dotori: los 10.240 expertos (18 GB) residen en SSD; en memoria solo se mantiene un pool de ~2.543 expertos recientemente usados (4,5 GB), junto con el resto de parámetros; el motor hace prefetch predictivo de los expertos de la siguiente capa mientras el GPU trabaja en las operaciones que no los requieren.

## Capacidades

- Generación de texto conversacional (pipeline text-generation).
- Razonamiento y generación de código inherente al modelo base Qwen4 (no detallado en la model card).
- Capacidad de visión: el repositorio incluye `vision.safetensors` y dotori lo descarga la primera vez que se procesa una imagen. El modelo base acepta entrada multimodal.
- Soporte multilingüe: no detallado en la información proporcionada.
- Aceleración de generación mediante MTP (multi-token prediction).
- Inferencia local en Apple Silicon optimizada para consumo de memoria moderado (7,2 GB para preguntas cortas, 8,9 GB en modo servidor con 64.000 tokens de contexto).
- No hay mención explícita a tool calling, function calling o agentes multi-paso en la model card; tales capacidades, de existir, serían las del modelo base.

## Casos de uso

- Asistente conversacional local en un Mac de 16 GB: el modelo puede ejecutarse con ~7,2 GB de RAM y dejar el resto disponible para el sistema y otras aplicaciones, gracias al diseño de pool de expertos de dotori.
- Análisis de imágenes con contexto textual largo: mediante `vision.safetensors` y una ventana de prueba de hasta 64.000 tokens en modo servidor, admite flujos de descripción y razonamiento sobre imágenes combinadas con textos extensos.
- Entorno de desarrollo sin conexión: `uvx dotori` descarga el modelo y abre una chat de terminal en Mac Apple Silicon, sin requerir infraestructura en la nube.
- Prototipado de agentes locales en Argos: el modelo se preparó específicamente para el "escritorio local-first" del autor (agendas, tareas, notas y agentes de IA); aunque Argos todavía no puede abrirlo, la distribución está alineada con ese escenario.
- Experimentación con arquitecturas de inferencia MoE fuera de memoria: investigadores que estudien el uso de SSD como nivel de memoria para expertos pueden usar dotori como banco de pruebas reproducible.
- Generación de texto en producción con restricciones de privacidad: al ejecutarse 100% en local y con licencia Apache 2.0, es válido para aplicaciones que no pueden enviar datos a terceros.
- Chat con respuestas largas más rápidas: la capa MTP reduce el tiempo de generación aproximadamente un 33% respecto a la decodificación autoregresiva estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento aportados por el autor son de infraestructura: 20 a 28 tokens por segundo en un Apple M5 con 16 GB, con 7,2 GB de memoria en preguntas cortas, 7,7 GB tras un prompt de 2.600 tokens, 7,9 GB tras un prompt de 16.000 tokens y 8,9 GB en modo servidor al límite de 64.000 tokens.

## Requisitos de hardware

- VRAM/RAM estimada: ~7,2 GB para preguntas cortas; 7,7 GB con prompts de 2.600 tokens; 7,9 GB con prompts de 16.000 tokens; 8,9 GB en modo servidor a 64.000 tokens. En todos los casos ~4,5 GB corresponden al pool de expertos.
- Disco: 33 GB libres requeridos (modelo de ~32 GB descargado; repositorio de 34,3 GB).
- GPU recomendadas: Apple Silicon (medido en M5 con 16 GB). No hay soporte documentado para NVIDIA, AMD ni otras plataformas.
- Cabe en consumer: sí, en Mac Apple Silicon con 16 GB de memoria unificada.
- Opciones de despliegue: únicamente dotori (`uvx dotori`, requiere `uv`). No compatibles: mlx-lm, mlx-vlm, LM Studio, Ollama y transformers. Para esas herramientas el autor remite a mlx-community/Qwen4-35B-A3B-4bit.
- Latencia y throughput: 20 a 28 tokens por segundo en M5 con 16 GB; la capa MTP mejora la velocidad en torno a un tercio.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sciencemj/Qwen4-35B-A3B-4bit-dotori-16GB-Mac | 35B totales / ~3B activos | 4 bits, grupos de 64 | Hasta 64.000 tokens en servidor dotori (probado) | `experts.bin` + safetensors, solo dotori | Apache 2.0 | Hugging Face, 27 descargas, 1 like; publicado el 25-12-2026 |
| mlx-community/Qwen4-35B-A3B-4bit | 35B totales / ~3B activos | 4 bits | No disponible | safetensors, mlx-lm | Apache 2.0 | Hugging Face (referenciado por el autor) |
| mlx-community/Qwen4-35B-A3B-4bit-text | 35B totales / ~3B activos | 4 bits, grupos de 64 | No disponible | safetensors, mlx-lm | Apache 2.0 | Hugging Face (fuente de los pesos de lenguaje de esta versión) |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / ~3B activos | bf16 | No disponible | safetensors, transformers | Apache 2.0 | Hugging Face |

La versión dotori se diferencia de las cuantizaciones mlx-community en el empaquetado (expertos fuera de safetensors) y en el motor compatible (solo dotori), lo que le permite reducir el consumo de memoria a cambio de perder compatibilidad con el ecosistema estándar.

## Limitaciones y advertencias

- Solo funciona con el motor dotori; mlx-lm, mlx-vlm, LM Studio, Ollama y transformers no pueden abrir los ficheros de expertos.
- No es una versión oficial de Qwen: fue redistribuida por sciencemj y el comportamiento, límites y ajustes recomendados son los del modelo original.
- Requiere Apple Silicon, 16 GB de memoria, 33 GB de disco libre y `uv`; no hay soporte documentado para otras plataformas.
- Argos, el entorno para el que se preparó el modelo, todavía no puede abrirlo.
- El uso de SSD para cargar expertos implica latencia ligada al almacenamiento; el autor advierte que conversaciones más largas consumen más memoria (hasta 8,9 GB a 64.000 tokens).
- El mimo modelo base puede presentar sesgos y alucinaciones habituales en modelos de lenguaje, no analizados en la model card.
- No se documentan idiomas soportados, por lo que no se pueden garantizar capacidades multilingües específicas.
- Licencia Apache 2.0 heredada del modelo base, adecuada para uso comercial; conviene revisar el archivo `LICENSE` del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sciencemj/Qwen4-35B-A3B-4bit-dotori-16GB-Mac
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor dotori: https://github.com/sciencemj/dotori
- README de dotori (funcionamiento interno): https://github.com/sciencemj/dotori#how-it-works
- Argos: https://github.com/sciencemj/argos
- Alternativa compatible con mlx-lm, Ollama y LM Studio: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- Fuente de los pesos de lenguaje cuantizados: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Utilidad requerida `uv`: https://docs.astral.sh/uv/
