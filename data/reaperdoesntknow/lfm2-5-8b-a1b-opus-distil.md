# reaperdoesntknow/LFM2.5-8B-A1B-Opus-Distil

## Resumen

LFM2.5-8B-A1B-Opus-Distil es un checkpoint de ajuste fino experimental publicado por el usuario reaperdoesntknow sobre el modelo base LiquidAI/LFM2.5-8B-A1B, un modelo de lenguaje causal de la familia Liquid Foundation Model con arquitectura híbrida y dispersa (MoE). El ajuste se realizó sobre el dataset `angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k`, orientado a generar respuestas con estilo de razonamiento en inglés, y emplea un stack de optimización propio denominado CIxOpt con participación dispersa de parámetros.

El modelo declara 8.467.856.832 parámetros en los metadatos del Hub (8,47 mil millones, coherente con el sufijo A1B del nombre del modelo base, que indica aproximadamente 1.000 millones de parámetros activos por token en el MoE). Se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamaño de repositorio de 33,9 GB. Su relevancia actual es de tipo metodológico: no es un modelo de producción, sino un banco de pruebas para estudiar la adaptación eficiente de backbones LFM mediante optimizadores heterogéneos y congelación selectiva.

El autor lo describe explícitamente como un checkpoint de investigación experimental destinado a evaluación continua, adaptación de dominio y pruebas de arquitectura y optimizador, no a despliegues autónomos de alto riesgo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model (LFM), modelo causal híbrido con mezcla de expertos (MoE) |
| Parámetros totales | 8.467.856.832 (8,47 B) |
| Parámetros activos | aproximadamente 1 B (inferido del sufijo A1B del modelo base; no confirmado explícitamente en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El backbone pertenece a la familia Liquid Foundation Model de Liquid AI, un modelo causal híbrido con arquitectura MoE, etiquetado en el Hub como `lfm2_moe`. El ajuste fino se llevó a cabo con el optimizador CIxOpt, un stack propio que aplica enrutamiento heterogéneo según el tipo de parámetro y la estructura del tensor: momentum con signo estilo Lion para matrices de proyección grandes, actualizaciones estilo AdamW para superficies de normalización sensibles, manejo estilo Adamax para embeddings o cabezas de lenguaje, estado del optimizador en fp32 para seguridad con modelos bf16/fp16, centralización de gradientes en gradientes matriciales elegibles, filtrado de cautela basado en discrepancia para actualizaciones con signo, decaimiento de peso desacoplado y recorte de gradientes.

La estrategia de participación dispersa congeló la mayor parte de la estructura preentrenada y adaptó únicamente superficies seleccionadas, en especial módulos de proyección y normalización de las capas superiores, preservando el sustrato representacional inferior. El objetivo declarado era evitar la modificación innecesaria del backbone completo y estudiar la adaptación eficiente de modelos LFM con cómputo restringido. El dataset de ajuste se procesó en formato de chat compatible con el tokenizador, filtrando ejemplos vacíos o malformados antes de la tokenización. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con estilo de razonamiento, orientada a trazas analíticas y explicaciones técnicas.
- Compresión de cadenas de razonamiento y producción de explicaciones paso a paso.
- Seguimiento de instrucciones en formato conversacional, tras el ajuste sobre ejemplos tipo chat.
- Generación de explicaciones técnicas y respuestas analíticas.
- Capacidad potencial como backbone experimental de agentes a pequeña escala (mencionada por el autor, no validada).
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.
- Tool calling, function calling y razonamiento multi-paso: no documentados en la información disponible.
- Modo de pensamiento con etiquetas think: el dataset de origen tiene temática de razonamiento, pero la model card no documenta un modo de pensamiento explícito ni el formato de etiquetas.

## Casos de uso

- Investigación sobre ajuste fino de modelos LFM: el checkpoint sirve como referencia reproducible para comparar estrategias de adaptación dispersa frente a ajuste completo en backbones Liquid.
- Experimentos con el optimizador CIxOpt: permite evaluar el efecto del enrutamiento heterogéneo de parámetros y del estado fp32 en tareas de razonamiento.
- Generación de explicaciones técnicas: adecuado para producir respuestas analíticas en inglés sobre temas de ingeniería, aprovechando el ajuste sobre datos de estilo razonamiento.
- Compresión de trazas de razonamiento: el modelo puede reformatear cadenas de pensamiento largas en resúmenes más breves para análisis comparativos en entornos de investigación.
- Evaluación comparativa ligera: útil como baseline adicional en estudios de modelos causales pequeños o con adaptación dispersa, comparándolo con el modelo base LFM2.5-8B-A1B.
- Adaptación de dominio posterior: al ser un checkpoint experimental con licencia Apache 2.0, puede servir de punto de partida para nuevos ajustes en dominios concretos tras validación previa.
- Estudio de comportamiento de modelos: escenarios de laboratorio para medir sensibilidad al formato de prompt y tendencia a alargar excesivamente las explicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el modelo no ha sido evaluado exhaustivamente en suites de seguridad, factualidad, código, matemáticas o seguimiento de instrucciones.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 17 GB solo para pesos (8,47 B de parámetros a 2 bytes), más KV cache y overhead, de modo que se recomiendan 24 GB o más en FP/BF16.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia sin cuantizar; RTX 4090 (24 GB) es viable en bf16 con contexto moderado y gestión cuidadosa de memoria.
- Cuantización: no hay GGUF ni AWQ publicados en la información disponible; para consumer GPU de 12-16 GB sería necesario generar cuantizaciones propias (por ejemplo 4-bit o 8-bit) y validar la pérdida de calidad, especialmente en módulos MoE.
- Compatible con GPU consumer: sí en RTX 4090 en bf16; en GPUs de 12-16 GB solo tras cuantización no oficial.
- Opciones de despliegue: transformers (ejemplo oficial de la model card con `trust_remote_code=True`), endpoints compatibles del Hub; vLLM, llama.cpp, Ollama o TGI no están documentados y requerirían verificar el soporte de la arquitectura `lfm2_moe`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| reaperdoesntknow/LFM2.5-8B-A1B-Opus-Distil | 8,47 B (≈1 B activos) | no disponible | Apache 2.0 | Ajuste fino experimental con CIxOpt sobre dataset de razonamiento en inglés |
| LiquidAI/LFM2.5-8B-A1B (base) | 8,47 B (≈1 B activos) | no disponible | Apache 2.0 | Modelo base oficial de Liquid AI; sin ajuste de razonamiento específico |
| Otros MoE pequeños de la misma horquilla (por ejemplo, familias con 7-9 B totales y 1-2 B activos) | 7-9 B | variable | variable | Comparativa no disponible con datos concretos en la información proporcionada |

La comparación más directa es contra el modelo base LiquidAI/LFM2.5-8B-A1B, del que este checkpoint hereda arquitectura, tokenizador y licencia, diferenciándose solo en el ajuste con CIxOpt sobre datos de razonamiento en inglés. No hay datos de rendimiento que permitan cuantificar la mejora o el deterioro respecto al base.

## Limitaciones y advertencias

- Riesgo de alucinación: el autor advierte de posibles invenciones de hechos, citas, fechas o atribuciones de fuentes.
- Sesgos heredados: puede arrastrar sesgos del modelo base y del dataset de ajuste `angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k`.
- Tendencia a respuestas excesivamente largas: puede sobreproducir explicaciones de estilo razonamiento cuando se prefieren respuestas breves.
- Sensibilidad al formato de prompt: el comportamiento puede degradarse con plantillas distintas a las usadas en el ajuste.
- Sin evaluación exhaustiva: no hay benchmarks públicos de seguridad, factualidad, código, matemáticas ni seguimiento de instrucciones.
- El ajuste sobre datos de estilo razonamiento no garantiza razonamiento correcto.
- Adaptación desigual: la participación dispersa puede dejar algunas capacidades cercanas al modelo base y modificar otras de forma no uniforme.
- Idioma: soporte documentado únicamente en inglés.
- Licencia: Apache 2.0 permite uso comercial, pero el autor restringe explícitamente usos de alto riesgo (diagnóstico médico, juicios legales, decisiones financieras, respuesta de emergencias, automatización ofensiva, selección de personal, vigilancia) y recomienda validación independiente, evaluación de toxicidad y sesgos, pruebas de rechazo, evaluación de alucinación, guardarraíles de dominio y verificación con recuperación para tareas factuales.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar código del repositorio y debe revisarse antes de usar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-8B-A1B-Opus-Distil
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Dataset de ajuste: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
