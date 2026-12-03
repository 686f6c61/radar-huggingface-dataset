# reaperdoesntknow/TopologicalQwen

## Resumen

TopologicalQwen es un modelo de lenguaje de 1,7B parámetros efectivos (~2,03B reales en safetensors) desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) mediante una técnica propietaria denominada Topological Knowledge Distillation (TKD). El modelo se obtiene destilando el teacher Qwen3-30B-A3B-Thinking-2507 sobre un estudiante derivado de Qwen3-1.7B, aplicando una descomposición de la distribución del teacher en tres componentes (suave, saltos y deriva) inspirada en la teoría de funciones de variación acotada. La propuesta central es que la destilación estándar por KL solo captura la componente suave y pierde estructura en los cambios de tema, registro o modo de razonamiento.

El modelo emplea una arquitectura Qwen3ForCausalLM estándar (transformer decoder-only con GQA), con 28 capas, hidden size 2048, 16 cabezas de atención Q y 8 KV, vocabulario de 151.936 tokens y una ventana de contexto de 40.960 tokens. Se entrena con un formato propietario llamado DualMind que estructura cada respuesta en tres bloques: `<explore>` (derivación), `<examine>` (autocrítica) y `<response>` (respuesta final limpia).

Su relevancia actual radica en dos factores: por un lado, explora metodologías alternativas de destilación de knowledge transfer más allá del KL estándar; por otro, el dominio de entrenamiento es muy específico (razonamiento físico-matemático con chain-of-thought en ecuaciones diferenciales, mecánica teórica, electromagnetismo y relatividad general), lo que lo posiciona como un modelo de nicho para tareas de razonamiento científico y no como un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, GQA) |
| Parametros totales | 2.031.739.904 (~2,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en safetensors BF16/FP16 (entrenamiento en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Hidden size | 2.048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV) |
| Intermediate size | 6.144 |
| Vocabulario | 151.936 |
| Precision de inferencia | BF16 / FP16 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only convencional de la familia Qwen3, con atención de tipo grouped-query (16 cabezas de query y 8 de key/value) y 28 capas. No incorpora mecanismos híbridos tipo SSM ni atención lineal; la innovación está en el procedimiento de entrenamiento, no en el bloque arquitectónico. El estudiante parte de la cadena Disctil-Qwen3-1.7B (una variante "uncensored" refinada con DISC) y se destila desde Qwen3-30B-A3B-Thinking-2507.

El entrenamiento se organiza en cuatro fases. La fase 1 cachea los logits del teacher con compresión top-64 en disco en un único forward pass. La fase 2 aplica un operador de discrepancia vectorizado que detecta saltos en la distribución del teacher con umbral 3σ y amplificación 1,25×, calculando densidad de energía de huecos sobre ventanas de 64 tokens. La fase 3 realiza ventaneo adaptativo de 512 tokens cortando en posiciones de baja discrepancia (solapamiento 32–128). La fase 4 ejecuta KD continuo con currículo de 4 fases (30% más fácil primero), pérdida ponderada por prueba (2,25× → 1,1× en tokens de razonamiento), α de KD que sube de 0 a 0,45, KL a temperatura 2,0, batch efectivo 32 (2 × 16 acumulación), LR coseno de 5e-6 a 5e-7, warmup 30 pasos, weight decay 1e-3 y gradient clip 1,0. El dataset de entrenamiento son ~1.599 muestras de CoT de física (636 ecuaciones diferenciales, 307 mecánica teórica, 580 electromagnetismo, 76 relatividad general), reformateadas al esquema DualMind.

## Capacidades

- Generación de texto y razonamiento paso a paso en dominios físico-matemáticos (ecuaciones diferenciales, mecánica teórica, electromagnetismo, relatividad general).
- Razonamiento estructurado en tres fases mediante el formato DualMind: derivación (`<explore>`), autocrítica (`<examine>`) y respuesta sintetizada (`<response>`).
- Resolución de problemas matemáticos con verificación interna (el bloque `<examine>` actúa como autocrítica adversarial).
- Generación de cadenas de razonamiento largas, hasta 2.048 tokens nuevos en el ejemplo de uso de la model card.
- Compatibilidad con `text-generation-inference` y `endpoints_compatible` según los tags del repositorio.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni multimodalidad.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la model card).

## Casos de uso

- Tutoría de física universitaria: el modelo puede generar derivaciones paso a paso de problemas de mecánica teórica o electromagnetismo, y el bloque `<examine>` permite mostrar al estudiante la verificación del resultado, útil en plataformas educativas que quieran exponer el razonamiento completo.
- Asistencia en resolución de ecuaciones diferenciales: dado el entrenamiento específico en 636 ejemplos de CoT de EDOs, puede emplearse como generador de borradores de solución que un humano revise, con contexto de 40.960 tokens suficiente para incluir el enunciado y desarrollos previos.
- Generación de material didáctico con razonamiento explícito: el formato DualMind facilita producir apuntes con secciones separadas de derivación, crítica y respuesta final, útil para editoriales técnicas o generación de contenido formativo.
- Investigación en destilación de conocimiento: el modelo sirve como caso de estudio reproducible de la metodología TKD, permitiendo a investigadores comparar la calidad de la destilación frente a KD estándar sobre el mismo teacher.
- Prototipado en edge: con ~2B parámetros y pesos BF16/FP16 (repo de 4,1 GB), es desplegable en GPUs de consumo y en entornos con restricciones de memoria, adecuado para demos locales de razonamiento científico.
- Filtrado y clasificación de soluciones físicas: puede emplearse como generador de críticas (`<examine>`) sobre soluciones candidatas en un pipeline de evaluación, aportando señal cualitativa sobre la corrección de derivaciones.
- Experimentación con formatos de razonamiento estructurado: investigadores interesados en "thinking modes" pueden usar el esquema `<explore>/<examine>/<response>` como referencia para diseñar prompts y evaluar la estabilidad del formato en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K, GPQA ni métricas comparativas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: en torno a 4–5 GB solo para pesos (2,03B × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: ~2,5 GB; en 4 bits: ~1,5 GB (estimaciones a partir del número de parámetros; el autor no publica GGUF ni cuantizaciones oficiales).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para inferencia local; A100/H100 no necesarias por tamaño, pero útiles para servir en lote.
- Cabe en GPUs de consumo: sí, en cualquier GPU con al menos 6–8 GB de VRAM en BF16, y en GPUs de 4 GB con cuantización.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte oficial en llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TopologicalQwen | ~2,03B | 40.960 | Apache 2.0 | Hugging Face | Destilado de Qwen3-30B-A3B con TKD y formato DualMind |
| Qwen3-1.7B (base) | 1,7B | 32.768 (según ficha oficial de Qwen3) | Apache 2.0 | Hugging Face | Modelo generalista original; contexto y rendimiento general superiores en cobertura de tareas |
| Qwen3-30B-A3B-Thinking-2507 (teacher) | 30B totales / 3B activos (MoE) | no disponible en la información proporcionada | Apache 2.0 | Hugging Face | Teacher del destilado; calidad muy superior pero requiere hardware de gama alta |
| Disctil-Qwen3-1.7B (estudiante previo) | 1,7B | no disponible | no disponible | Hugging Face | Etapa intermedia de la cadena de destilación, sin formato DualMind |

No se dispone de datos de benchmarks que permitan comparar rendimiento cuantitativo entre estos modelos.

## Limitaciones y advertencias

- Dominio de entrenamiento muy restringido: ~1.599 muestras de CoT de física. Es previsible un rendimiento pobre fuera de matemáticas y física, y no hay evaluación publicada que lo contradiga.
- Riesgo de alucinación elevado en dominios fuera de distribución, dado el tamaño reducido (1,7B efectivos) y la especialización del dataset.
- El formato DualMind exige que el prompt abra el bloque `<explore>` para que el modelo responda en el esquema esperado; fuera de ese formato el comportamiento no está documentado.
- La model card no declara los idiomas soportados; no hay garantía de calidad en castellano ni en otros idiomas distintos del inglés de entrenamiento (los datasets no especifican idioma).
- El modelo se apoya en un estudiante "uncensored" (Disctil-Qwen3-1.7B), lo que puede implicar menor alineación de seguridad que el Qwen3 original; no se documentan evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el teacher tienen sus propias condiciones; conviene verificar la cadena completa antes de desplegar en producción.
- Sin cuantizaciones oficiales publicadas (GGUF, AWQ, GPTQ), el despliegue eficiente en hardware limitado requiere que el usuario las genere por su cuenta.
- La metodología TKD se describe en un documento con DOI, pero no hay evaluación independiente publicada que valide las ventajas frente a KD estándar.
- El repositorio tiene 0 likes y 2.639 descargas en el momento de la consulta; es un modelo de investigación sin adopción comunitaria significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Modelo base (etapa previa): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Estudiante previo (Disctil-Qwen3-1.7B): https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Paper de metodología "Structure Over Scale": https://doi.org/10.57967/hf/8165
- Teacher Qwen3-30B-A3B-Thinking-2507: no disponible en la información proporcionada (referenciado por nombre en la model card)
