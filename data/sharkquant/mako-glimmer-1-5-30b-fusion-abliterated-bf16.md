# SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16

## Resumen

Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16 es un checkpoint experimental de tipo imagen-texto-a-texto derivado de la familia Muse Glimmer 1.5, publicado por SharkQuant. Se construye a partir del checkpoint BF16 sin censura de OpenUncensored (Muse-Glimmer-1.5-30B-Uncensored), al que se le aplica una fusión de dos adaptadores Pilot B de rango 16 combinados en rango 32, con escalas de mezcla de 0,1875 para código y 0,125 para herramientas. El resultado es un modelo de 29,8 mil millones de parámetros en BF16 con torre de visión completa y una ventana de contexto máxima de 1.048.576 posiciones.

El objetivo es doble: por un lado, mejorar el rendimiento en tareas de código, depuración y llamadas a herramientas respecto al modelo base sin censura; por otro, conservar las 104 ediciones direccionales de ablación que ya traía el checkpoint de OpenUncensored. La relevancia de esta ficha radica en que documenta un caso de ingeniería de modelos de código abierto con trazabilidad criptográfica de tensores, pero con evidencia empírica muy limitada y sin benchmark end-to-end publicado.

Se trata de un modelo de nicho, experimental y con cero descargas en el momento de la consulta, orientado a desarrolladores e investigadores que necesiten un modelo multimodal con capacidad de tool calling y quieran evaluar el efecto de la fusión de adaptadores sobre un modelo ya ablacionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MuseGlimmerForConditionalGeneration (transformer multimodal con torre de visión) |
| Parametros totales | 29.776.626.688 (29,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 posiciones (max_position_embeddings) |
| Tipos de cuantizacion | BF16 (checkpoint principal); existe una release EXL3 a 5,0 bpw del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0, sujeta además a la política de uso de Meta |
| Formato de pesos | safetensors (12 shards), con tokenizer, processor, chat template y generation config incluidos |

Otros datos del checkpoint: 52 capas de lenguaje, 50 capas de visión, fusión mediante mezcla de rango 32 de dos adaptadores de rango 16, 48 tensores fusionados editados (proyecciones query, value y MLP up en las capas 36–51), 104 ediciones de ablación direccional heredadas de OpenUncensored. Tamaño del repositorio: 59,6 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MuseGlimmerForConditionalGeneration, una pila de transformer multimodal con 52 capas de lenguaje y 50 capas de visión, capaz de procesar entradas de imagen y texto y generar texto. No es un modelo MoE: todos los parámetros están activos en cada pasada. La ventana de contexto declarada alcanza 1.048.576 posiciones, lo que lo sitúa en la categoría de contexto largo.

El entrenamiento de los adaptadores Pilot B se realizó sobre 164 ejemplos públicos y sintéticos, con pérdida calculada únicamente sobre los turnos del asistente y con trayectorias de entrenamiento y validación disjuntas. La mezcla de datos incluye trazas de código y depuración de Fable 5, DeepSeek V4.1 Flash, Kimi K3 y GLM 5.2, más ejercicios sintéticos de esquemas de herramientas simplificados. La fusión se ejecutó en aritmética FP32 y se convirtió una sola vez a BF16. Los 48 tensores fusionados coinciden con la auditoría SHA-256 original de los tensores Pilot B. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en modo multimodal (imagen-texto-a-texto).
- Razonamiento sobre código y depuración, reforzado por las trazas de entrenamiento de los adaptadores.
- Llamada a herramientas y function calling, con ejercicios sintéticos de esquemas de herramientas en el conjunto de entrenamiento.
- Procesamiento de imágenes mediante la torre de visión de 50 capas.
- Contexto largo de hasta 1.048.576 posiciones, adecuado para documentos extensos o repositorios completos.
- Capacidad de agente y razonamiento multi-paso: el autor advierte explícitamente de que debe evaluarse antes de usarlo en flujos autónomos de ejecución de herramientas.
- Idiomas soportados: no disponible.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente de depuración de código en IDE: el modelo puede recibir fragmentos de código y trazas de error, y aprovechar su entrenamiento en trazas de depuración de Fable 5, Kimi K3 y GLM 5.2 para proponer correcciones. Su contexto de 1,048M posiciones permite incluir archivos relacionados sin truncar.
- Generación de código con llamada a herramientas: al soportar tool calling, puede integrarse en pipelines que consulten APIs, ejecuten tests o lean archivos mediante herramientas externas, aunque el autor recomienda evaluar la fiabilidad antes de automatizar la ejecución.
- Análisis de capturas de pantalla y documentación técnica: la torre de visión permite extraer información de diagramas, interfaces o errores mostrados en pantalla y combinarla con texto para generar explicaciones o parches.
- Revisión de repositorios completos: con 1.048.576 posiciones de contexto, es viable cargar varios módulos de un proyecto y pedir análisis de dependencias, detección de patrones problemáticos o resúmenes de arquitectura.
- Investigación sobre ablación y alineación: las 104 ediciones direccionales preservadas lo convierten en un objeto de estudio para medir el efecto de la ablación sobre capacidades de código y herramientas, comparando contra el checkpoint original de OpenUncensored.
- Evaluación de fusiones de adaptadores: al documentarse la mezcla exacta (rango 32, escalas 0,1875 y 0,125, 48 tensores en capas 36–51), sirve como referencia reproducible para estudiar cómo afecta la fusión de adaptadores a un modelo multimodal.
- Prototipado de agentes multimodales en entornos controlados: útil para experimentar con razonamiento multi-paso sobre imágenes y texto antes de pasar a un modelo con benchmarks públicos.

## Benchmarks y rendimiento

Los únicos datos disponibles son evaluaciones offline previas del build Pilot B original, no de este repositorio reconstruido:

| Metrica | Abliterated BF16 | Pilot B BF16 |
|---|---:|---:|
| Suite local emparejada (sobre 500) | 494/500 | 495/500 |
| Pérdida de profesor en coding | 0,413 | 0,331 |
| Pérdida de profesor en llamadas de lectura adaptadas | 0,567 | 0,446 |
| Pérdida de profesor en ejercicios sintéticos de herramientas | 0,728 | 0,568 |

La diferencia en la suite local emparejada no es estadísticamente significativa (McNemar exacto p = 1,0). El autor indica que no se ha realizado un benchmark end-to-end nuevo en BF16 de este repositorio y que la superioridad en precisión general, rendimiento de visión y fiabilidad de agente no está establecida. Las mediciones de velocidad DFlash corresponden a la release EXL3, no a este checkpoint BF16. No hay resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,8B × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 80 GB para contexto moderado.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU. En consumer GPU no cabe en BF16 con una sola tarjeta de 24 GB.
- Opciones de cuantización: existe una release EXL3 a 5,0 bpw del mismo autor, pensada para reducir huella; no se documentan GGUF ni otras cuantizaciones en esta ficha.
- Despliegue: se requiere un runtime que soporte Muse Glimmer 1.5; la librería declarada es transformers. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles para este checkpoint. Las cifras DFlash publicadas pertenecen a la variante EXL3.
- Parámetros de muestreo por defecto: temperature 1,0, top_p 0,95, top_k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16 | 29,8B | 1.048.576 | Apache 2.0 + política Meta | Hugging Face (0 descargas) | Experimental, sin benchmark end-to-end |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 29,8B | No disponible | No disponible | Hugging Face | Modelo base del que deriva |
| Muse-Glimmer-1.5-30B (original Meta) | 29,8B | No disponible | Política de uso de Meta | Hugging Face | Modelo original sin ablación |
| Mako-Glimmer-1.5-30B-Fusion-Abliterated-EXL3-5.0bpw | 29,8B | No disponible | Apache 2.0 | Hugging Face | Variante cuantizada del mismo autor |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las pérdidas de profesor del apartado anterior.

## Limitaciones y advertencias

- El propio autor advierte de que el checkpoint ablacionado puede producir salidas dañinas, inexactas o inseguras; debe evaluarse antes de usarlo en flujos autónomos de ejecución de herramientas.
- Riesgo de alucinación no cuantificado: no hay benchmark de precisión general ni de visión para este repositorio.
- La evidencia empírica se limita a pérdidas de profesor y a una suite local de 500 tareas con diferencia no significativa frente al baseline.
- El modelo es experimental y tiene cero descargas y cero likes en el momento de la consulta; no hay validación comunitaria.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe amplia.
- La licencia Apache 2.0 va acompañada de la política de uso de Meta, que puede restringir usos comerciales o de investigación; conviene revisar USAGE_POLICY.md y NOTICE.md del repositorio.
- El entrenamiento de los adaptadores usó solo 164 ejemplos, lo que limita la generalización esperada.
- El contexto declarado de 1.048.576 posiciones no está respaldado por pruebas de rendimiento en contexto largo publicadas.
- La compatibilidad con runtimes de inferencia habituales (vLLM, llama.cpp, Ollama, TGI) no está confirmada; solo se declara transformers con soporte Muse Glimmer 1.5.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16
- Variante EXL3 5.0 bpw: https://huggingface.co/SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-EXL3-5.0bpw
- Muse Glimmer Abliterated BF16: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-Abliterated-BF16
- Modelo original Muse Glimmer: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Muse Glimmer assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Checkpoint base OpenUncensored: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored/tree/20b65fa2a6ff8dd329bb6943aae2a3ea3f84509d
- Dataset Fable 5: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Dataset DeepSeek V4.1 Flash: https://huggingface.co/datasets/Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill
- Dataset Kimi K3: https://huggingface.co/datasets/greghavens/kimi-k3-coding-and-debugging-traces
- Dataset GLM 5.2: https://huggingface.co/datasets/greghavens/glm-5.2-coding-and-debugging-traces
