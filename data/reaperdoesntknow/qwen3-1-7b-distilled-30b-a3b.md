# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B

## Resumen

Qwen3-1.7B-Distilled-30B-A3B es un modelo de lenguaje causal de aproximadamente 2.031 millones de parametros derivado de Qwen/Qwen3-1.7B mediante destilacion de conocimiento con profesores de mayor tamano (Qwen/Qwen3-30B-A3B-Instruct-2507). Lo desarrolla reaperdoesntknow, asociado a Convergent Intelligence LLC (Research Division), y su proposito es mejorar el razonamiento estructurado en disciplinas STEM (matematicas, fisica, ingenieria, biologia) en un modelo lo bastante pequeno para desplegarse en hardware de borde.

El modelo se ha entrenado sobre 6.122 muestras de cadena de pensamiento procedentes de 10 conjuntos de datos de dominio especifico, aplicando una metodologia propietaria denominada "discrepancy-informed knowledge distillation" (DISC v3) que pondera de forma adaptativa los tokens de "pivote" del razonamiento, suaviza los picos de entropia del estudiante y regulariza la deriva estructural. La relevancia actual reside en que demuestra que un modelo de 1,7B puede recibir conocimiento estructurado de un MoE de 30B con solo 3B activos sin necesidad de anotacion manual de pasos de razonamiento.

La longitud de contexto de entrenamiento es de 1.024 tokens y el modelo esta publicado bajo licencia Apache 2.0 con pesos en safetensors y precision bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 causal language model (transformer decoder causal) |
| Parametros totales | 2.031.739.904 (~2.031M) |
| Parametros activos | no disponible (no es MoE; es un modelo denso) |
| Longitud de contexto | 1.024 tokens en entrenamiento; no se especifica la ventana nativa de inferencia |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen3-1.7B |
| Modelo profesor | Qwen/Qwen3-30B-A3B-Instruct-2507 |
| Precision de entrenamiento | bf16 |
| Tamano del repositorio | 12,2 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-1.7B, un transformer causal de tipo decoder-only con atencion completa y sin componentes MoE. El modelo se ha obtenido mediante destilacion de conocimiento desde Qwen/Qwen3-30B-A3B-Instruct-2507 (un MoE de 30B totales y 3B activos) hacia el estudiante de 1.7B, sobre un corpus agregado de 6.122 muestras CoT de 10 datasets (Physics, Linear Algebra, Electromagnetism, Molecular Biology, Physiology, Classical Mechanics, Differential Equations, Engineering, Mathematics, entre otros; el desglose completo no figura en la informacion disponible). El reparto de entrenamiento es de 5.815 muestras de train y 307 de evaluacion.

La innovacion tecnica principal es la "discrepancy-informed knowledge distillation", que aplica tres operadores sobre la dinamica de entrenamiento: (1) KD ponderada por discrepancia a nivel de token, donde la divergencia KL por token se trata como una secuencia y su operador discreto detecta saltos locales que corresponden a pivotes de razonamiento, amplificados por un factor 3.0x cuando superan media + 2 sigma; (2) suavizado DG-limit en tokens de alta entropia del estudiante, reemplazando sus logits por una media de vecindad de 3 tokens antes de calcular la KD cuando la entropia supera media + 1 sigma; y (3) monitorizacion y regularizacion de "gap energy", que penaliza la deriva estructural independientemente de la perdida media. El objetivo combinado es L = 0.55 * CE_weighted + 0.45 * KD_disc + 0.02 * E_disc, con una ponderacion de la region de prueba que decae linealmente de 2.5x a 1.5x durante el entrenamiento (identificada entre las marcas "Proof:" y "Final Answer:"). El entrenamiento fue de 1 epoca, AdamW con weight decay 0.01, learning rate 1.5e-5 con decaimiento coseno y 30 pasos de warmup, batch efectivo 8 por acumulacion de gradiente (batch 1 x 8), temperatura de destilacion 2.0 y clipping de gradiente 1.0.

## Capacidades

- Generacion de texto autoregresiva en ingles con enfasis en razonamiento paso a paso.
- Razonamiento matematico y cientifico con estructura de prueba explicita (derivaciones, justificaciones y respuesta final).
- Resolucion de problemas de fisica, mecanica clasica, electromagnetismo, algebra lineal, ecuaciones diferenciales, ingenieria, biologia molecular y fisiologia.
- Soporte de cadena de pensamiento larga orientada a demostraciones, no solo a respuestas finales.
- Capacidad conversacional basica (segun los tags del repositorio).
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, uso de agentes, multimodalidad, vision, audio ni otros modos.
- Capacidad multilingue limitada al ingles, segun el campo `languages`.

## Casos de uso

- Apoyo a estudiantes de matematicas y fisica: el modelo genera derivaciones estructuradas con justificacion intermedia gracias al entrenamiento con ponderacion de pruebas, lo que permite usarlo como tutor de resolucion paso a paso.
- Generacion asistida de problemas de ingenieria resueltos: la metodologia DISC y los datasets de Engineering (574 muestras) y Mecanica Clasica (343 muestras) lo hacen adecuado para producir explicaciones de calculos estructurales y fisicos.
- Desarrollo de asistentes tecnicos on-device para contextos educativos: con ~2B parametros y 1.024 tokens de contexto en entrenamiento, puede ejecutarse en portatiles o dispositivos de borde con GPU integrada y cuantizacion.
- Generacion de explicaciones cientificas en dominios de biologia molecular y fisiologia: adecuado para resumir mecanismos biologicos con pasos intermedios, aunque requiere validacion humana.
- Evaluacion comparativa de tecnicas de destilacion: el modelo sirve como referencia experimental (con hiperparametros y recetas publicadas) para investigar tecnicas de ponderacion y regularizacion de KD.
- Investigacion en destilacion desde modelos MoE: permite estudiar como un MoE profesor de 30B/3B activos transfiere conocimiento a un denso de 1.7B y hasta que punto se conserva el comportamiento de razonamiento.
- Generacion de contenido didactico de ejercicios tipo "Proof:/Final Answer:": la estructura de entrenamiento respeta ese formato, por lo que resulta adecuado para generar problemas resueltos con formato controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos del entrenamiento son el conjunto de evaluacion interno de 307 muestras y el seguimiento de discrepancia, sin valores numericos finales reportados.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 4-4,5 GB para los pesos (2.031M parametros x 2 bytes) mas margen para KV cache y activaciones.
- VRAM estimada en int8: aproximadamente 2,2 GB; en int4: aproximadamente 1,3 GB.
- GPU de datacenter recomendadas: A100, H100 o equivalentes para entrenamiento o inferencia de alta concurrencia.
- GPU de consumo compatibles: RTX 3060 (12 GB), RTX 4070 (12 GB), RTX 4080 y RTX 4090 (16-24 GB) pueden ejecutarlo sin problema en bf16 y con margen para cuantizacion.
- Tambien puede ejecutarse en Mac con Apple Silicon (>=16 GB) mediante llama.cpp si se convierte a GGUF, aunque la informacion disponible no publica esos formatos.
- Opciones de despliegue: transformers (formatos safetensors nativos), text-generation-inference (tag presente), endpoints compatibles (tag "endpoints_compatible"). No se ha anunciado soporte explicito en llama.cpp, Ollama ni vLLM, aunque el modelo es arquitectonicamente compatible con esas pilas al derivar de Qwen3.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B (este modelo) | ~2.031M | 1.024 tokens (entrenamiento) | Apache 2.0 | Destilado de Qwen3-30B-A3B-Instruct-2507 con DISC v3; especializado en STEM y pruebas |
| Qwen/Qwen3-1.7B (modelo base) | 1,7B aprox. | 32.768 tokens (ventana nativa Qwen3) | Apache 2.0 | Generalista; no especializado en destilacion de pruebas STEM |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (profesor) | 30B totales / 3B activos (MoE) | 256K tokens | Apache 2.0 | Instruccional generalista, calidad superior a costa de mayor hardware |
| Otros modelos destilados de Qwen3 (p. ej. Distill-Qwen3-1.7B genericos) | 1,7B | 32.768 (posible herencia de base) | Apache 2.0 segun base | No se dispone de comparativa cuantitativa en la informacion disponible |

No se dispone de benchmarks comparativos publicados para realizar una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos: no se documenta en la info disponible; hereda los sesgos del corpus Qwen3 base y de los 10 datasets CoT de dominio STEM, sesgados hacia el ingles academico.
- Riesgo de alucinacion: relevante en contenidos cientificos y demostraciones matematicas; la evaluacion interna se limita a 307 muestras.
- Limitacion de contexto: 1.024 tokens de entrenamiento, insuficiente para tareas de razonamiento largo, agentes multi-paso o documentos extensos. No queda claro si la ventana nativa de Qwen3 (32.768) sigue siendo operativa tras el ajuste fino, lo que deberia verificarse empiricamente.
- Restriccion de idioma: el modelo esta etiquetado solo en ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- No hay soporte documentado de tool calling, agentes ni multimodalidad; su uso en pipelines que requieran esas capacidades se desaconseja.
- Repositorio desproporcionado: 12,2 GB para un modelo de 2B sugiere checkpoints intermedios, optimizador o datos auxiliares en el repo; conviene revisar antes de descargar en entornos con espacio limitado.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3 tambien aplica la licencia y los terminos de uso de Qwen; conviene revisar la politica de Qwen para uso comercial en produccion.
- El modelo esta entrenado solo en 1 epoca sobre 6.122 muestras; el ajuste resultante puede sobreespecializarse en los dominios cubiertos y degradar capacidades generalistas del base.
- La metodologia DISC v3 no cuenta con evaluaciones externas independientes publicadas; los beneficios frente a la destilacion standard estan descritos en la model card pero no verificados por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Datasets de entrenamiento (todos bajo el usuario 0xZee en Hugging Face):
  - Physical Engineering / Physics: 0xZee/dataset-CoT-Physics-2254
  - Linear Algebra: 0xZee/dataset-CoT-Linear-Algebra-667
  - Theoretical Mechanics: 0xZee/dataset-CoT-Theoretical-Mechanics-307
  - Electromagnetism: 0xZee/dataset-CoT-Electromagnetism-580
  - Classical Mechanics: 0xZee/dataset-CoT-Classical-Mechanics-343
  - Differential Equations: 0xZee/dataset-CoT-Differential-Equations-636
  - Engineering: 0xZee/dataset-CoT-Engineering-574
  - Molecular Biology: 0xZee/dataset-CoT-Molecular-Biology-71
  - Physiology: 0xZee/dataset-CoT-Physiology-114
  - Mathematics: 0xZee/dataset-CoT-mathematics
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
