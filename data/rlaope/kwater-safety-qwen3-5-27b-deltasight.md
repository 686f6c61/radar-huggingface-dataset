# rlaope/kwater-safety-qwen3.5-27b-deltasight

## Resumen

K-water safety qwen3.5-27b deltasight es un conjunto de adaptadores LoRA (PEFT) sobre el modelo vision-language Qwen/Qwen3.5-27B, cuantizado en 4 bits NF4 con doble cuantización, orientado a la detección de riesgos de seguridad industrial y a la consulta normativa (statutory consulting). Lo desarrolla el equipo `deltasight` en el contexto de una competición de seguridad laboral (K-water), y el repositorio contiene únicamente los adaptadores, cabezas de clasificación, configuración y punto de entrada de inferencia, no los pesos completos del modelo base.

El paquete se organiza en dos bloques: `v22_final_selected` (envío final seleccionado, con puntuación pública 74.36) y `v24_198m_soups` (una ampliación con 198 checkpoints y sopas Post-SVD con restauración de amplitud). Incluye adaptadores bilingües (inglés y coreano) para clasificación multi-etiqueta de 12 slots con respuesta paralela Sí/No, verificadores especialistas de alta resolución (1.048.576 píxeles) para guarding físico y un generador de evidencias y medidas preventivas condicionado por un menú de leyes de seguridad coreanas.

Su relevancia es acotada pero concreta: demuestra un patrón de despliegue offline de un único backbone VLM de 27B en 4 bits con múltiples adaptadores especializados montados sobre él, lo que reduce coste de VRAM frente a mantener varios modelos y permite cubrir clasificación de peligros, verificación de guarding y generación de texto normativo desde una sola base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en transformer (Qwen3.5-27B) con adaptadores LoRA PEFT; cuantización NF4 de 4 bits con doble cuantización |
| Parametros totales | 27B en el modelo base (no se detalla el número de parámetros entrenables de los adaptadores) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantización (bitsandbytes); adaptadores en BF16 y en otros casos sin especificar |
| Idiomas soportados | inglés y coreano (adaptadores bilingües EN/KO); no se detallan más idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); el modelo base se carga vía transformers y se guarda en `models/vlm_base` |

## Arquitectura y entrenamiento

El sistema se construye sobre Qwen/Qwen3.5-27B, un modelo image-text-to-text, cargado con `AutoModelForImageTextToText` y cuantizado a 4 bits NF4 con doble cuantización y dtype de cómputo bfloat16. Sobre esa base se montan adaptadores LoRA de distintos rangos (r=24, r=32, r=48) organizados como "sopas" (soups) de múltiples checkpoints: la variante v22 usa 36 checkpoints para los clasificadores `SemanticLogit12` con Low-Rank QR-SVD y restauración de amplitud de logits post-SVD; la variante v24 amplía a 198 checkpoints con sopas Post-SVD de amplitud restaurada y validación cruzada anidada de 5 folds.

El entrenamiento se divide en dos etapas: Stage-1 para clasificación y verificación de peligros (cabezas de 12 slots paralelos Sí/No, verificadores especialistas de 6 slots a 1,05 MP para `struck_by_lifting`, `other` y guarding) y Stage-2 para generación de evidencias y medidas preventivas condicionada por un menú de leyes de seguridad coreanas (adaptador `H73-V2` en v22 y `H75@393k` en v24). Se mencionan componentes como Unfrozen-ViT, DeepStack, LM Core-9 y un módulo de margen de confusión dura entre fotos (`H79`, mAP8 real standalone de 0,8028). No se detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset, que además se excluye del repositorio por reglas de la competición.

## Capacidades

- Clasificación multi-etiqueta de riesgos de seguridad industrial en imagen, con 12 slots de respuesta paralela Sí/No en inglés y coreano.
- Verificación especialista de guarding físico a alta resolución (1.048.576 píxeles), incluyendo `struck_by_lifting`, `other` y un verificador de 6 slots.
- Generación de texto normativo: evidencias de seguridad y medidas preventivas condicionadas por un menú de leyes de seguridad coreanas (Stage-2).
- Procesamiento image-text-to-text: entrada conjunta de imagen y texto para producir clasificación o texto.
- Soporte bilingüe inglés/coreano en los adaptadores de clasificación y verificación.
- Capacidad de razonamiento multi-paso implícita en el pipeline (clasificación, verificación especialista y generación condicionada).
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo thinking, audio ni otras modalidades distintas de imagen y texto.

## Casos de uso

- Inspección de seguridad en obra: el pipeline clasifica una foto de planta o taller con los adaptadores de 12 slots y devuelve las etiquetas de riesgo presentes, lo que permite priorizar revisiones humanas sobre las imágenes marcadas.
- Verificación de sistemas de protección física: el verificador especialista a 1,05 MP evalúa imágenes de barandillas, protecciones de maquinaria o sistemas anticaída y confirma si el guarding está presente y es correcto.
- Detección de riesgo de golpe por carga izada: el adaptador `struck_by_lifting` analiza imágenes de operaciones con grúa o elevación para señalar situaciones de exposición bajo cargas.
- Generación de informes de seguridad en coreano: el adaptador Stage-2, condicionado por un menú de leyes, redacta evidencias y medidas preventivas alineadas con la normativa coreana de seguridad laboral.
- Asistencia a técnicos de prevención: consulta de una imagen junto con una pregunta en coreano o inglés para obtener la clasificación de peligro y el texto normativo asociado en una sola pasada offline.
- Despliegue en entornos sin conectividad: al ser un bundle offline sobre un único backbone en 4 bits, puede ejecutarse en infraestructura local sin depender de APIs externas, útil en plantas industriales con red restringida.
- Auditoría y triaje de archivos fotográficos: procesamiento por lotes de imágenes históricas para etiquetar riesgos y generar un inventario de exposiciones por tipo de peligro.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Puntuación pública (v22) | 74.36 | Envío final seleccionado de la competición |
| mAP8 real, validación cruzada anidada de 5 folds (v24) | 0.8108 | Sopas Stage-1 de 198 checkpoints |
| mAP8 real standalone (`H79`) | 0.8028 | Módulo de margen de confusión dura entre fotos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son métricas internas de la competición y no son comparables con evaluaciones generales.

## Requisitos de hardware

- VRAM estimada: el backbone de 27B en 4 bits NF4 requiere del orden de 14-16 GB solo para los pesos cuantizados; con el procesador de imagen, caché KV y adaptadores montados, el consumo real es considerablemente mayor y no se detalla en la información disponible.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para ejecución cómoda; el modelo se carga con `device_map="auto"`, lo que permite repartir entre varias GPU.
- GPU de consumo: una RTX 4090 de 24 GB puede alojar los pesos en 4 bits, pero el margen para visión de alta resolución (1,05 MP) y contexto es ajustado; no se garantiza su viabilidad sin cuantización adicional o descarga parcial a CPU.
- Despliegue: transformers con bitsandbytes y PEFT; el repositorio incluye `main.py`, `requirements.lock`, `pipeline_config.json` y `submission_main_v23.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y la cuantización NF4 de bitsandbytes limita las opciones de servido de alto rendimiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K-water safety qwen3.5-27b deltasight | 27B (base) + LoRA | no disponible | VLM de seguridad industrial y consulta normativa | apache-2.0 | Adaptadores en Hugging Face; requiere el base Qwen3.5-27B |
| Qwen/Qwen3.5-27B | 27B | no disponible | VLM generalista image-text-to-text | no disponible en la información | Hugging Face |
| Alternativas VLM generalistas de tamaño similar | no disponible | no disponible | VLM generalista | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. La diferencia principal frente al base es la especialización mediante adaptadores y la cuantización NF4 para despliegue offline.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo base ni el dataset de la competición; es necesario descargar Qwen/Qwen3.5-27B por separado y reconstruir el pipeline según `main.py` y `pipeline_config.json`.
- La especialización está acotada al dominio de seguridad industrial coreana; el rendimiento fuera de ese contexto no está documentado.
- Los adaptadores están entrenados en inglés y coreano; no se garantiza calidad en castellano ni en otros idiomas.
- La cuantización NF4 de 4 bits puede degradar la precisión respecto a BF16, especialmente en tareas de generación normativa; los adaptadores Stage-2 se indican en BF16 en la variante v24.
- Riesgo de alucinación en la generación de evidencias y medidas preventivas: el texto normativo generado debe validarse contra la legislación vigente antes de usarse en producción.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre imágenes de un dominio concreto, puede generalizar mal a condiciones de iluminación, ángulos o equipos distintos.
- Las métricas publicadas (74.36 público, mAP8 0.8108) provienen de la competición y no son comparables con benchmarks estándar.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones de uso del modelo base Qwen3.5-27B antes de un despliegue comercial.
- El pipeline depende de bitsandbytes y de versiones concretas fijadas en `requirements.lock`; cambios de versión pueden romper la carga de los adaptadores.

## Enlaces

- Hugging Face: https://huggingface.co/rlaope/kwater-safety-qwen3.5-27b-deltasight
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Informe técnico incluido en el repo: `Kwater_AI_Safety_Technical_Report_Final_V22.md`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
