# PhoenixAI0/Comet-97M

## Resumen

Comet-97M es un modelo de lenguaje causal denso de 97.146.624 parámetros para texto en inglés, desarrollado por PhoenixAI0 y publicado en Hugging Face. Se entrenó desde inicialización aleatoria, sin reutilizar pesos de terceros ni hacer fusiones de modelos, y su checkpoint final incorpora una etapa de ajuste de preferencias mediante DPO. Utiliza la clase `Qwen3ForCausalLM` de Transformers, con 12 capas, anchura oculta de 768, seis cabezas de atención, SwiGLU de 1.920 y normalización de query/key con RoPE.

El modelo está pensado para investigación no comercial y para tareas de continuación de texto en inglés con ventanas cortas: su longitud de contexto es de 512 tokens y su vocabulario es un BPE a nivel de byte de 20.480 tokens. Por su tamaño reducido y su ventana limitada, es útil como banco de pruebas para experimentos de preentrenamiento, DPO y evaluación zero-shot, más que como modelo de producción generalista.

Su relevancia actual radica en que documenta de forma transparente el presupuesto de entrenamiento (11.010.048.000 tokens objetivo en 84.000 pasos) y publica mediciones locales de benchmarks con prompts estándar de `lm-evaluation-harness`, lo que facilita reproducir y auditar el proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (`Qwen3ForCausalLM`), 12 capas, hidden 768, 6 cabezas de atención, SwiGLU 1.920, RoPE, normalización de query/key, embeddings atados |
| Parametros totales | 97.146.624 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible en los metadatos del Hub; la model card indica uso previsto de investigación no comercial y cita las licencias de las fuentes de datos (CC BY-NC 4.0, Apache 2.0, ODC-By, CC BY 4.0) |
| Formato de pesos | safetensors (tamaño del repositorio: 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con 12 capas, anchura oculta de 768, seis cabezas de atención, anchura SwiGLU de 1.920, RoPE y normalización de query y key. Los embeddings están atados y cubren un vocabulario BPE a nivel de byte de 20.480 tokens. Se implementa con la clase integrada `Qwen3ForCausalLM` de Transformers, sin código remoto.

El preentrenamiento consumió 11.010.048.000 objetivos de siguiente token en 84.000 pasos, distribuidos en tres flujos: ClimbMix (10.323.437.568), texto educativo, factual y de preguntas y respuestas (494.592.000) y aritmética generada proceduralmente (192.018.432). Después se ejecutaron 512 actualizaciones que combinan DPO sobre 16.384 pares de respuestas generadas con entrenamiento de siguiente token sobre replay de ClimbMix, manteniendo el embedding congelado; esta etapa usó 4.703.852 posiciones de entrada de política sin padding. El checkpoint final se seleccionó con comprobaciones de desarrollo antes de la evaluación pública.

Las fuentes de datos incluyen el repack tokenizado de ClimbMix de Sambarboi (derivado de NVIDIA Nemotron-ClimbMix, CC BY-NC 4.0), FactBase-DCLM de AxiomicLabs y Cosmopedia de Hugging Face (Apache 2.0), SmolLM-Corpus (ODC-By) e IFM TxT360-v2 (CC BY 4.0). Se aplicó un filtro de solapamiento que excluye documentos con secuencias contiguas de 12 tokens coincidentes con prompts de evaluación de ARC, HellaSwag, PIQA y SciQ.

## Capacidades

- Generación de texto en inglés mediante continuación autoregresiva con ventana de 512 tokens.
- Razonamiento básico y respuesta a preguntas de opción múltiple en formato zero-shot, sin plantilla de chat.
- Aritmética elemental, reforzada con datos generados proceduralmente y evaluada en ArithMark-2 y ArithMark-3.
- Ajuste de preferencias mediante DPO, orientado a mejorar la calidad de las respuestas generadas frente a alternativas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explícito (etiquetas think) ni capacidades de visión o audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación sobre preentrenamiento a pequeña escala: el modelo sirve como referencia reproducible para estudiar curvas de aprendizaje con 11.010 millones de tokens objetivo y un presupuesto de 84.000 pasos, gracias a que se documentan los flujos de datos y el número de actualizaciones.
- Experimentos de DPO y alineación: los 512 pasos de DPO sobre 16.384 pares permiten comparar configuraciones de ajuste de preferencias con el embedding congelado en un modelo de menos de 100 millones de parámetros.
- Evaluación zero-shot con `lm-evaluation-harness`: el modelo se ejecuta en float32 con Transformers y ofrece mediciones de ARC-Easy, ARC-Challenge, HellaSwag y PIQA con prompts estándar, útil para validar pipelines de evaluación.
- Pruebas de aritmética elemental: los conjuntos ArithMark-2 y ArithMark-3 permiten medir el efecto de los 192 millones de tokens de aritmética procedural en tareas de cálculo simple.
- Prototipado de filtros de contaminación: el filtro de solapamiento de 12 tokens documentado en la model card puede reproducirse y compararse con otras estrategias de deduplicación sobre corpus como ClimbMix o Cosmopedia.
- Docencia y formación: por su tamaño (0,4 GB en safetensors) y su arquitectura estándar en Transformers, es adecuado para explicar el ciclo completo de preentrenamiento, DPO y evaluación en un entorno de laboratorio.
- Línea base para modelos pequeños en inglés: puede usarse como referencia de comparación frente a otros modelos de menos de 100 millones de parámetros en tareas de continuación de texto con contexto de 512 tokens.

## Benchmarks y rendimiento

Mediciones locales publicadas en la model card, en porcentaje, con `lm-evaluation-harness` 0.4.12, precisión normalizada por longitud, sin demostraciones ni plantilla de chat, en float32 con Transformers 5.5.0. Las cuatro tareas públicas cubren 15.428 ítems, todos dentro de la ventana de contexto.

| Tarea | Split o metrica | Correctas | Puntuacion |
|---|---|---:|---:|
| ARC-Easy | test, acc_norm | 1.182 / 2.376 | 49,7475 |
| ARC-Challenge | test, acc_norm | 335 / 1.172 | 28,5836 |
| HellaSwag | validation, acc_norm | 3.477 / 10.042 | 34,6246 |
| PIQA | validation, acc_norm | 1.205 / 1.838 | 65,5604 |
| ArithMark-2 | script oficial, acc | 1.399 / 2.500 | 55,96 |
| ArithMark-3 | script oficial, acc_norm | 523 / 1.000 | 52,30 |

No se publica puntuación de ArithMark-4 (retenido por el equipo del leaderboard) ni índice oficial de inteligencia. El archivo `eval_results.json` del repositorio contiene las mediciones sin redondear y los digests de los ficheros.

## Requisitos de hardware

- VRAM estimada para inferencia: con 97,1 millones de parámetros, los pesos en float32 ocupan aproximadamente 0,39 GB; en float16 o bfloat16, unos 0,19 GB. Sumando caché KV para 512 tokens y overhead de ejecución, el consumo se mantiene por debajo de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo se ejecuta sin problemas en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: Transformers (probado en float32 con Transformers 5.5.0), text-generation-inference y endpoints compatibles según los tags del Hub. No se documentan recetas oficiales para llama.cpp, Ollama o vLLM, aunque al ser un `Qwen3ForCausalLM` estándar deberían ser convertibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Los únicos datos de referencia son los benchmarks propios frente a tareas estándar (ARC, HellaSwag, PIQA, ArithMark), sin puntuaciones de modelos alternativos.

## Limitaciones y advertencias

- Modelo pequeño con contexto limitado a 512 tokens: no es adecuado para conversaciones largas ni documentos extensos.
- Puede producir texto falso o repetitivo y es sensible a cómo se presentan las respuestas.
- En una prueba separada de BoolQ predijo "yes" en el 94,4 % de las preguntas, lo que indica un sesgo fuerte hacia respuestas afirmativas.
- El filtro de solapamiento de 12 tokens reduce pero no elimina la contaminación de los benchmarks en los datos de entrenamiento.
- Uso previsto: investigación no comercial. Las licencias de las fuentes de datos (CC BY-NC 4.0 para ClimbMix; Apache 2.0, ODC-By y CC BY 4.0 para las fuentes suplementarias) condicionan la redistribución y el uso comercial.
- La licencia del modelo no aparece en los metadatos del Hub; debe consultarse con el autor antes de cualquier uso más allá de investigación.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- No debe usarse para decisiones factuales.
- No se documentan cuantizaciones oficiales ni recetas de despliegue en motores de inferencia alternativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PhoenixAI0/Comet-97M
- Dataset Sambarboi/climbmix-tokenized-20480-diloco: https://huggingface.co/datasets/Sambarboi/climbmix-tokenized-20480-diloco/tree/2a966419dfa661588272eb01b056297506988da4
- Dataset NVIDIA Nemotron-ClimbMix: https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
- Dataset AxiomicLabs/FactBase-DCLM: https://huggingface.co/datasets/AxiomicLabs/FactBase-DCLM
- Dataset HuggingFaceTB/cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset IFM/TxT360-v2: https://huggingface.co/datasets/IFM/TxT360-v2
- Dataset ArithMark-2: https://huggingface.co/datasets/AxiomicLabs/ArithMark-2.0/tree/5bd986c7305dcccec88432d630aae1ac9280a71f
- Dataset ArithMark-3: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0/tree/6f6e59dd9b7e2c63455f7af7f838f9ecc3d0a746
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
