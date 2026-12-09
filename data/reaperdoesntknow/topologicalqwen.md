# reaperdoesntknow/TopologicalQwen

## Resumen

TopologicalQwen es un modelo de lenguaje de 2.031.739.904 parámetros (~2,03B, con 1,7B efectivos) desarrollado por reaperdoesntknow bajo el sello Convergent Intelligence LLC (Research Division). Se trata de un destilado del profesor Qwen3-30B-A3B-Thinking-2507 sobre el estudiante Disctil-Qwen3-1.7B, aplicando una metodología propietaria denominada Topological Knowledge Distillation (TKD) que descompone la transferencia de conocimiento en tres canales: destilación suave (componente AC), correcciones de salto en fronteras conceptuales y correcciones de deriva (componente singular-continuo de Cantor).

El modelo emplea la arquitectura Qwen3ForCausalLM con 28 capas, hidden size 2048, atención GQA con 16 cabezas de consulta y 8 de clave-valor, vocabulario de 151.936 tokens y una ventana de contexto de 40.960 tokens. Se entrenó sobre un corpus reducido de aproximadamente 1.599 muestras de chain-of-thought de física (ecuaciones diferenciales, mecánica teórica, electromagnetismo y relatividad general) reformateadas en el denominado formato DualMind, que estructura cada respuesta en bloques explore, examine y response.

Su relevancia radica en dos frentes: por un lado, propone una alternativa metodológica a la destilación KL estándar para capturar estructura en las fronteras del conocimiento del profesor; por otro, empaqueta un bucle cognitivo de autocrítica en un modelo de 1,7B parámetros apto para edge, con licencia Apache 2.0 y compatibilidad con text-generation-inference. El repositorio acumula 3.047 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, GQA) |
| Parametros totales | 2.031.739.904 (~2,03B; 1,7B efectivos) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible (entrenamiento FP32, inferencia BF16/FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Hidden size | 2048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV), GQA |
| Intermediate size | 6144 |
| Vocabulario | 151.936 tokens |
| Precision de entrenamiento | FP32 (autocast BF16) |
| Modelo base | reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT |
| Profesor | Qwen3-30B-A3B-Thinking-2507 |
| Tamano del repo | 4,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de la familia Qwen3, con 28 capas, hidden size 2048, FFN de 6144 y atención con grouped-query attention (16 cabezas Q, 8 KV). El vocabulario de 151.936 tokens y la ventana de 40.960 tokens heredan la configuración de Qwen3-1.7B. No hay innovaciones arquitectónicas respecto a la base: la contribución se concentra en el pipeline de destilación y en el formato de datos.

El entrenamiento parte del estudiante Disctil-Qwen3-1.7B (Qwen3-1.7B con SFT sin censura y refinamiento DISC) y destila del profesor Qwen3-30B-A3B-Thinking-2507 sobre un corpus de física CoT de ~1.599 muestras (636 de ecuaciones diferenciales, 307 de mecánica teórica, 580 de electromagnetismo, 76 de relatividad general). Cada muestra se reestructura en formato DualMind con bloques explore (derivación), examine (verificación y autocrítica) y response (respuesta limpia). El pipeline TKD consta de cuatro fases: caché de logits del profesor con compresión top-64 en una sola pasada; pasada de topología DISC con detección de saltos a umbral 3σ y amplificación 1,25×; ventaneo adaptativo de 512 tokens cortado en posiciones de baja discrepancia; y KD continuo con currículo de 4 fases (30% más fácil primero), pérdida ponderada por prueba (2,25× → 1,1×), alpha KD de 0 → 0,45, KL a T=2,0, batch efectivo 32 (2 × 16 acumulación), LR coseno 5e-6 → 5e-7, warmup 30 pasos, weight decay 1e-3 y grad clip 1,0.

## Capacidades

- Generación de texto y razonamiento estructurado en un bucle de tres fases (explore, examine, response) que separa derivación, autocrítica y respuesta final.
- Razonamiento matemático y físico de nivel académico, orientado a demostraciones y derivaciones paso a paso (ecuaciones diferenciales, mecánica, electromagnetismo, relatividad).
- Chain-of-thought explícito con autoverificación adversarial dentro del propio proceso generativo.
- Generación de código y texto conversacional (heredado de la base Qwen3-1.7B, aunque no validado en la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no documentado explícitamente, aunque el bucle explore/examine/response puede orquestarse como razonamiento multi-etapa.
- Capacidades multilingües: no disponible; la model card no declara idiomas y los ejemplos están en inglés.
- Modo thinking: sí, mediante etiquetas think y los bloques DualMind.
- Visión y audio: no soportados.

## Casos de uso

- Tutoría de física y matemáticas a nivel universitario: el modelo genera derivaciones completas con autocrítica, útil para explicar paso a paso ecuaciones diferenciales o relatividad general en plataformas educativas.
- Generación de soluciones verificadas en entornos de investigación: el bloque examine permite filtrar derivaciones erróneas antes de exponer la respuesta final, reduciendo el riesgo de propagar errores en cadenas de demostración.
- Asistente de estudio offline en dispositivos edge: con ~2B parámetros y licencia Apache 2.0, puede desplegarse en portátiles o mini-PC con GPU consumer para práctica de problemas sin conexión.
- Generación de material docente con estructura controlada: el formato DualMind facilita producir apuntes con derivación, revisión crítica y resumen final en un único flujo.
- Prototipado de pipelines de razonamiento con autocrítica: sirve como banco de pruebas para investigar bucles de verificación en modelos pequeños antes de escalar a modelos mayores.
- Fine-tuning posterior en dominios científicos: al ser un modelo pequeño con licencia permisiva, es base para SFT adicional en química, biología o ingeniería con presupuesto de cómputo reducido.
- Evaluación de metodologías de destilación: investigadores pueden reproducir o comparar el pipeline TKD frente a destilación KL estándar usando el modelo como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,1 GB en BF16/FP16 (pesos completos), ~2,1 GB en cuantización de 8 bits y ~1,1 GB en 4 bits (estimación a partir de 2,03B parámetros; las cuantizaciones no están publicadas en el repo).
- GPU recomendadas: A100, H100 o L40S para servicio concurrente con contexto largo (40.960 tokens); RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en BF16.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en 4 bits cabría incluso en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF (no hay GGUF publicado en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TopologicalQwen | ~2,03B | 40.960 | Apache 2.0 | Hugging Face | Destilado TKD de Qwen3-30B-A3B con formato DualMind |
| Qwen3-1.7B | ~1,7B | 32.768 (configuración típica de la familia) | Apache 2.0 | Hugging Face | Base original; sin bucle de autocrítica ni destilación TKD |
| Qwen3-4B | ~4B | 32.768 (configuración típica de la familia) | Apache 2.0 | Hugging Face | Mayor capacidad bruta, sin formato DualMind |
| SmolLM2-1.7B | ~1,7B | 8.192 | Apache 2.0 | Hugging Face | Alternativa edge de Hugging Face, contexto mucho menor |

Los datos de contexto de Qwen3-1.7B, Qwen3-4B y SmolLM2-1.7B corresponden a configuraciones habituales de esas familias; conviene verificarlos en sus model cards antes de usarlos en producción. No se dispone de comparativas de rendimiento publicadas para TopologicalQwen.

## Limitaciones y advertencias

- El corpus de entrenamiento es muy reducido (~1.599 muestras) y monotemático (física CoT), por lo que el rendimiento fuera de ese dominio puede degradarse respecto a la base Qwen3-1.7B.
- El modelo parte de una variante "uncensored" (Disctil-Qwen3-1.7B), lo que puede implicar menor alineación de seguridad y mayor probabilidad de generar contenido sensible sin filtros.
- Riesgo de alucinación en derivaciones físicas y matemáticas: la autocrítica del bloque examine no garantiza corrección formal; las respuestas deben validarse.
- Idiomas soportados no declarados; los ejemplos de la model card están en inglés y no hay evidencia de calidad en castellano.
- El formato DualMind exige prompts con la estructura esperada (por ejemplo, abrir el bloque explore); usos fuera de ese formato pueden producir salidas inconsistentes.
- La metodología TKD y el paper asociado (DOI 10.57967/hf/8165) son propietarios de Convergent Intelligence LLC; la licencia Apache 2.0 cubre los pesos, pero conviene revisar términos de la metodología si se reutiliza comercialmente.
- No hay benchmarks publicados ni GGUF oficial, lo que dificulta evaluar su calidad frente a alternativas y desplegarlo en llama.cpp/Ollama sin conversión manual.
- El repositorio registra 0 likes y la model card está truncada, lo que sugiere escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Modelo base: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Estudiante Disctil-Qwen3-1.7B: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Paper de metodología (Structure Over Scale): https://doi.org/10.57967/hf/8165
