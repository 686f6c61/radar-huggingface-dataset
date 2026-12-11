# yusufpapurcu/Bilge-9B-base-mlx-4bit

## Resumen

Bilge-9B-base-mlx-4bit es una cuantización comunitaria de 4 bits en formato MLX del modelo BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigación tecnológica del estado turco). El modelo original es un transformer causal de tipo Qwen3ForCausalLM con aproximadamente 9.030 millones de parámetros, entrenado como modelo base (no instruido) para generación de texto en turco e inglés. Esta versión concreta no es un lanzamiento oficial: es una conversión independiente realizada por el usuario yusufpapurcu con `mlx-lm 0.32.2`, pensada para ejecutarse en Apple Silicon mediante el framework MLX.

La relevancia de esta ficha radica en dos factores. Primero, Bilge-9B es uno de los modelos abiertos de mayor tamaño entrenados específicamente con foco en turco, un idioma con escasa representación en el ecosistema open source. Segundo, la cuantización MLX de 4 bits (affine, group_size=64, ~4,5 bits por peso) reduce el repositorio a 5,1 GB, lo que permite desplegar un modelo de 9B en equipos con memoria unificada modesta de Apple. Al tratarse de un modelo base, no incluye ajuste por instrucciones ni alineación conversacional: su uso previsto es el fine-tuning posterior o la generación de texto sin formato de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3ForCausalLM) |
| Parametros totales | 9.031.693.312 (~9,03B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX affine 4-bit, group_size=64 (~4,500 bits/peso); el modelo base admite otras cuantizaciones no documentadas aqui |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License Agreement) |
| Formato de pesos | MLX safetensors (repo de 5,1 GB) |

## Arquitectura y entrenamiento

El modelo subyacente sigue la arquitectura Qwen3ForCausalLM, es decir, un transformer decoder-only denso con atención causal estándar, tal como se deduce de la clase de modelo indicada en la model card. No se dispone de información sobre el número de capas, dimensión oculta, cabezas de atención ni longitud de contexto nativa en la información proporcionada. Tampoco se documentan el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; al ser un modelo base, es esperable que no incluya alineación conversacional, pero este extremo no se confirma en la documentación disponible.

La innovación técnica de esta ficha no reside en el modelo original sino en el proceso de cuantización: se aplicó `mlx_lm.convert` con cuantización afín de 4 bits y tamaño de grupo 64, lo que produce aproximadamente 4,5 bits efectivos por peso. Esta configuración es un compromiso habitual en MLX entre calidad y huella de memoria, y permite ejecutar un modelo de 9B en Apple Silicon con memoria unificada limitada. No se han publicado métricas de degradación de perplejidad tras la cuantización en la información disponible.

## Capacidades

- Generación de texto autoregresiva en turco e inglés, en modo completado (modelo base, sin plantilla de chat).
- Razonamiento y conocimiento general heredados del modelo base Bilge-9B, sin garantías de alineación por no estar instruido.
- Capacidad multilingüe limitada a turco e inglés según los metadatos del modelo.
- Punto de partida para fine-tuning supervisado o ajuste con instrucciones en tareas específicas de turco.
- Ejecución en Apple Silicon mediante `mlx-lm`, con API de Python (`load`, `generate`) y CLI (`mlx_lm.generate`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información proporcionada.

## Casos de uso

- Fine-tuning para atención al cliente en turco: al ser un modelo base de 9B con foco en turco, sirve como inicialización para ajuste supervisado con datos propios de un dominio concreto (telecomunicaciones, banca, administración pública), aprovechando su conocimiento del idioma antes de la fase de instrucción.
- Generación de texto y completado en aplicaciones de escritorio para macOS: la cuantización MLX 4-bit permite integrar el modelo en apps nativas de Apple Silicon con memoria unificada de 16-24 GB, sin depender de servidores externos.
- Prototipado rápido en portátiles Apple: investigadores pueden validar pipelines de generación y evaluar prompts sobre un modelo de 9B en local antes de escalar a infraestructura GPU, usando `mlx_lm.generate` como banco de pruebas.
- Creación de datasets sintéticos en turco: el modelo puede generar corpus de texto para entrenar modelos más pequeños o para aumentar datos en tareas de clasificación y extracción de información en turco.
- Investigación lingüística comparativa tr/en: permite estudiar el comportamiento de un modelo entrenado con foco en turco frente a modelos multilingües genéricos, analizando sesgos de dominio y calidad gramatical.
- Base para modelos especializados en dominios técnicos turcos: partiendo del checkpoint base, se puede aplicar continued pretraining sobre corpus jurídicos, médicos o industriales en turco antes de un ajuste fino supervisado.
- Despliegue embebido en entornos sin conexión: al no requerir GPU dedicada y caber en 5,1 GB de pesos, es viable en escenarios de borde (edge) con Mac mini o MacBook para tareas de generación de texto offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 5,1 GB solo para pesos en 4-bit; con caché KV y overhead de runtime, se recomienda un mínimo de 8-10 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante el framework MLX. No es un formato ejecutable en GPU NVIDIA o AMD sin conversión previa.
- Cabe en Mac consumer: sí, en equipos con 16 GB de memoria unificada o superior; en configuraciones de 8 GB el margen es muy ajustado y puede provocar swapping.
- Opciones de despliegue: `mlx-lm` (CLI y API de Python). Para otros runtimes (llama.cpp, Ollama, vLLM, TGI) sería necesario convertir los pesos a GGUF o safetensors estándar, lo cual no está documentado en esta ficha.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del chip Apple concreto y de la longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bilge-9B-base-mlx-4bit (esta ficha) | ~9,03B | No disponible | tr, en | bilge-community-1.0 | MLX 4-bit |
| BILGEM-AI/Bilge-9B-base (original) | ~9,03B | No disponible | tr, en | bilge-community-1.0 | Safetensors (fp16/bf16) |
| Qwen3-8B (referencia de arquitectura) | ~8B | No disponible en esta ficha | Multilingüe | Apache 2.0 (segun modelo original) | Safetensors, GGUF, MLX |
| Llama 3.1 8B | ~8B | 128K (segun model card oficial) | Multilingüe | Llama 3.1 Community License | Safetensors, GGUF |

La comparación con Qwen3-8B y Llama 3.1 8B es pertinente por tamaño y arquitectura, pero conviene señalar que Bilge-9B se distingue por su especialización en turco y por una licencia comunitaria propia (bilge-community-1.0) que puede imponer restricciones distintas a las de Apache 2.0. No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo base, no instruido: no está diseñado para seguir instrucciones ni para conversación multi-turno; su uso directo en un chatbot producirá respuestas sin formato de asistente.
- Cuantización de terceros: esta versión MLX 4-bit no está respaldada ni validada por TÜBİTAK BİLGEM; la calidad puede diferir del checkpoint original y no se documenta la degradación introducida.
- Licencia restrictiva: la bilge-community-1.0 es una licencia comunitaria propia, no una licencia open source estándar; es imprescindible revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de cualquier uso comercial, y respetar las condiciones de atribución y marca de TÜBİTAK.
- Cobertura lingüística limitada: solo turco e inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Riesgo de alucinación: inherente a los modelos de lenguaje, agravado en un modelo base sin alineación; no debe usarse en producción sin validación humana en dominios sensibles.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; al estar entrenado con datos de origen no especificado, pueden aparecer sesgos culturales y lingüísticos propios del corpus turco.
- Longitud de contexto desconocida: no se confirma la ventana nativa del modelo, lo que impide planificar tareas de contexto largo con garantías.
- Ecosistema restringido: el formato MLX limita el despliegue a Apple Silicon; para servidores GPU se requiere reconversión no documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yusufpapurcu/Bilge-9B-base-mlx-4bit
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Documentación de MLX-LM: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
