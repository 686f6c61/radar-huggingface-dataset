# webbrain-one/WebBrain-LingLoop-8B-A1.3B-MLX-4bit

## Resumen

WebBrain-LingLoop-8B-A1.3B-MLX-4bit es una exportación cuantizada a 4 bits para MLX del modelo WebBrain-LingLoop-8B-A1.3B, un transformer híbrido de tipo mezcla de expertos (MoE) con capas recurrentes que el autor, webbrain-one, ha construido sobre los pesos base de inclusionAI/Ling-3.0-tiny. El modelo aplica una innovación estructural denominada "loop": las capas 4 a 19 del backbone se ejecutan dos veces con pesos compartidos, de modo que cada token atraviesa 40 ejecuciones de capa aunque el backbone solo tenga 24 capas. La arquitectura combina atención lineal (KDA) y atención multi-cabeza latente (MLA) con estado recurrente propio en cada pasada.

El modelo resuelve el problema de ejecutar un transformer con capacidad efectiva ampliada en hardware Apple Silicon, ya que esta exportación está pensada para MLX y MLX-LM. Los pesos totales son 7.905.987.712 parámetros (aproximadamente 7,9 mil millones), con 1,3 mil millones de parámetros activos por token según el sufijo A1.3B del nombre. El repositorio ocupa 5,2 GB en formato safetensors cuantizado.

Su relevancia actual radica en que demuestra una técnica poco habitual (looped transformer con adaptador entre pasadas) empaquetada para inferencia local en Mac, con un motor propio (LingLoop Engine) y un adaptador de 12,63 millones de parámetros que controla la segunda pasada. La licencia del modelo no está declarada en la información disponible, aunque se mencionan avisos MIT de los componentes base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con capas recurrentes (bailing_hybrid), looped transformer con atención KDA y MLA |
| Parametros totales | 7.905.987.712 (aprox. 7,9 B) |
| Parametros activos | 1,3 B (según denominación A1.3B) |
| Longitud de contexto | 32.768 tokens (probado en LingLoop Engine con servidor a 32.768 tokens) |
| Tipos de cuantizacion | 4-bit afín con group size 64; embedding y cabeza de salida en precisión original; adaptador de loop en FP32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se citan avisos MIT de inclusionAI y MLX-LM en el repo) |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

El backbone consta de 24 capas que se ejecutan una vez, salvo las capas 4 a 19 (16 capas) que se ejecutan dos veces con pesos compartidos. Cada token realiza por tanto 40 ejecuciones de capa. Ambas pasadas parten de la misma salida del preludio. Un adaptador de 12,63 millones de parámetros lee las activaciones de la primera pasada y actúa como puerta (gating) sobre la segunda. Cada pasada mantiene su propio estado recurrente KDA y su propia caché KV de MLA, lo que implica que el estado no se comparte entre pasadas. La arquitectura base es de tipo bailing_hybrid, derivada de inclusionAI/Ling-3.0-tiny.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La información disponible se centra en el proceso de conversión y validación, no en el entrenamiento. La innovación técnica destacable es el mecanismo de loop con adaptador entre pasadas y el mantenimiento de estado separado por pasada. La cuantización 4-bit se aplica a las matrices elegibles con cuantización afín y group size 64, dejando embedding, cabeza de salida y adaptador en mayor precisión.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento aritmético básico: la model card incluye una prueba con "17 por 23" y una validación de aritmética en LingLoop Engine.
- Tool calling estructurado: la validación reporta una llamada a herramienta estructurada correcta en un servidor configurado a 32.768 tokens.
- Chat con streaming: validado en LingLoop Engine.
- Modo thinking configurable mediante plantilla de chat (enable_thinking), con etiquetas think gestionadas por la plantilla.
- Ejecución local en Apple Silicon mediante MLX y MLX-LM.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente local en Mac para tareas de chat y preguntas factuales: el modelo cabe en 5,2 GB y se ejecuta con MLX-LM o LingLoop Engine, lo que permite conversaciones privadas sin conexión en un portátil Apple Silicon.
- Automatización de navegador y agentes web: el proyecto WebBrain se presenta como agente de navegador open source; este modelo puede gestionar tool calling estructurado, lo que encaja con la ejecución de acciones sobre páginas y PDFs.
- Cálculo y razonamiento aritmético en flujos de trabajo: la validación incluye pruebas de aritmética, adecuado para asistentes que resuelven operaciones simples dentro de un pipeline mayor.
- Prototipado de investigación sobre looped transformers: al ser una exportación fiel del modelo base con capas compartidas y adaptador entre pasadas, sirve para estudiar el efecto del loop en calidad y latencia sin reentrenar.
- Servidor de inferencia local con contexto largo: con 32.768 tokens de contexto probados, puede usarse para resumir documentos extensos o mantener conversaciones con historial amplio en un servidor MLX.
- Integración en herramientas de escritorio tipo chat con documentos: el banner del autor menciona chat con páginas y PDFs, por lo que el modelo encaja como motor de respuestas sobre contenido local.
- Evaluación comparativa de cuantización: el repo incluye VALIDATION.json con coincidencia de token top entre la versión sin cuantizar y la 4-bit, útil para medir el impacto de la cuantización en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta comprobaciones de fidelidad de la conversión: en el runtime CPU de MLX, el port sin cuantizar coincidió con la referencia de PyTorch en el token top en las 16 posiciones muestreadas de cuatro prompts, y la exportación 4-bit coincidió en 14 de 16. No hay cifras de MMLU, HumanEval, GSM8K ni latencia en Metal.

## Requisitos de hardware

- VRAM/espacio: el repo ocupa 5,2 GB en 4-bit; en Apple Silicon se comparte memoria unificada, por lo que se recomienda al menos 8 GB de memoria unificada y preferiblemente 16 GB para contexto largo.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) por el uso de MLX; no se documenta soporte para GPU NVIDIA en esta exportación.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no se indica compatibilidad con RTX 4090 u otras GPU discretas.
- Opciones de despliegue: MLX-LM (versiones fijadas mlx==0.32.5 y mlx-lm==0.32.2), LingLoop Engine (repositorio esokullu/lingloop-engine), con flag --trust-remote-code y plantilla de chat configurable.
- Latencia y throughput: no disponibles; la model card indica explícitamente que las cifras de velocidad en Metal aún no están incluidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WebBrain-LingLoop-8B-A1.3B-MLX-4bit | 7,9 B totales / 1,3 B activos | 32.768 tokens (probado) | no disponible | Hugging Face, MLX |
| inclusionAI/Ling-3.0-tiny (base) | no disponible en la información | no disponible | MIT (según aviso en el repo) | Hugging Face |
| WebBrain-LingLoop-8B-A1.3B (sin cuantizar) | 7,9 B totales / 1,3 B activos | no disponible | no disponible | Hugging Face, safetensors |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- La licencia del modelo no está declarada; antes de uso comercial hay que verificar los términos del modelo base inclusionAI/Ling-3.0-tiny y del autor.
- La cuantización 4-bit introduce divergencia: coincidencia de 14 de 16 tokens top frente a la referencia sin cuantizar, lo que puede afectar a tareas sensibles a la precisión.
- Solo se documenta ejecución en MLX y Apple Silicon; no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI en esta exportación.
- No hay datos de benchmarks estándar ni de latencia en Metal, lo que dificulta evaluar su calidad frente a alternativas.
- No se especifican idiomas soportados; el comportamiento multilingüe es desconocido.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- La validación se limita a cuatro prompts y 16 posiciones, una muestra pequeña que no garantiza comportamiento robusto en producción.
- El uso de --trust-remote-code implica ejecutar código del repositorio; conviene revisar lingloop_mlx_model.py y verificar SHA256SUMS antes de desplegar.
- El contexto de 32.768 tokens está probado en LingLoop Engine, pero no se detalla el comportamiento de la caché KV por pasada a esa longitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B-MLX-4bit
- Modelo base sin cuantizar: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B
- Pesos safetensors de referencia: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B/tree/6cd99926f92814c991585f48254dbd172cd8d162
- Modelo base original: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- LingLoop Engine: https://github.com/esokullu/lingloop-engine
- MLX-LM: https://github.com/ml-explore/mlx-lm
- WebBrain: https://webbrain.one/
- Repositorio WebBrain en GitHub: https://github.com/webbrain-one/webbrain
