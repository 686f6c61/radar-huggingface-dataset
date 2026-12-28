# NovaCorp/SCHOOL_DAYS-GGUF-IMatrix

## Resumen

SCHOOL_DAYS-GGUF-IMatrix es un ajuste fino de Llama 3.2 1B desarrollado por NovaCorp (Novaciano), orientado a rol interpretativo de personajes, narrativa interactiva y simulación de novela visual inspirada en el universo de *School Days*. El modelo base es la arquitectura Llama 3.2 1B de Meta (1.498.482.720 parámetros), y se ha adaptado mediante LoRA supervisado sobre un conjunto de 124 ejemplos propios, con el castellano como idioma principal y el inglés como secundario.

El repositorio distribuido es una versión cuantizada en GGUF con calibración iMatrix, pensada para su ejecución en motores de inferencia local como KoboldCpp, llama.cpp o interfaces de rol tipo SillyTavern. Se ofrecen tres niveles de cuantización (Q4_K_M, Q5_K_M y Q6_K), lo que permite desplegarlo en GPU de consumo o incluso en CPU.

Su relevancia es limitada y acotada: no es un modelo generalista ni compite en benchmarks de razonamiento o código, sino un experimento comunitario ligero para experiencias conversacionales de rol en castellano. El entrenamiento es muy reducido (1 época, rango LoRA 8 sobre q_proj y v_proj), por lo que sus capacidades se limitan a la generación de diálogo narrativo dentro de un dominio muy estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 3.2 1B (transformer decoder-only) |
| Parametros totales | 1.498.482.720 (aproximadamente 1B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita; la longitud máxima de secuencia usada en entrenamiento fue de 1024 tokens |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q6_K (variantes con y sin iMatrix) |
| Idiomas soportados | en, es (castellano como idioma principal) |
| Licencia | llama3.2 (Meta Llama 3.2 Community License) |
| Formato de pesos | GGUF (el repositorio incluido es GGUF con iMatrix; existe versión fusionada BF16 en otro repositorio) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 1B, un transformer decoder-only denso de aproximadamente 1.500 millones de parámetros. El ajuste se realizó con LoRA supervisado (supervised fine-tuning) durante 1 época, con rango 8 y alpha 16, aplicado únicamente a los módulos `q_proj` y `v_proj`. El conjunto de entrenamiento consta de 124 ejemplos personalizados preparados específicamente para el proyecto School Days, con una longitud máxima de secuencia de 1024 tokens.

El adaptador resultante se fusionó con el modelo base para generar los pesos finales. No consta el uso de RLHF, DPO ni técnicas de alineación adicionales, ni datos sobre el volumen total de tokens procesados o la composición del dataset más allá del número de ejemplos. Las variantes GGUF con iMatrix emplean datos de calibración propios del proyecto para mejorar la cuantización.

## Capacidades

- Generación de texto conversacional en castellano e inglés, orientada a diálogo y narrativa.
- Interpretación de personajes del universo *School Days* (Makoto Itou, Kotonoha Katsura, Sekai Saionji y otros), así como de personajes originales.
- Narrativa interactiva con desarrollo de escenas condicionado por las decisiones del usuario.
- Simulación de atmósfera de novela visual: descripciones de escena, diálogo y progresión narrativa.
- Exploración de rutas alternativas, escenarios hipotéticos y finales originales.
- Conversaciones entre múltiples personajes manteniendo perspectivas diferenciadas.
- Interacciones emocionales: amistad, romance, celos, malentendidos y conflictos relacionales.
- Drama psicológico y desarrollo de tramas de suspense.
- No consta soporte de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Rol interpretativo con personajes del universo School Days: el modelo mantiene conversaciones multi-turno con definiciones de personaje en el system prompt, adecuado por su entrenamiento específico en ese dominio narrativo.
- Simulación de novela visual local: integrado en KoboldCpp o llama.cpp, reproduce el bucle de diálogo, elección y progresión típico de una novela visual, con cuantizaciones Q4_K_M o Q5_K_M para reducir el consumo de VRAM.
- Escritura creativa de fan fiction: genera escenas y diálogos de personajes originales o canónicos con rutas alternativas, siempre que el usuario aporte el contexto y las indicaciones narrativas.
- Partidas de rol jugadas por texto en entornos tipo SillyTavern: el modelo está etiquetado para estas interfaces, que gestionan el historial de mensajes y las fichas de personaje.
- Prototipado de sistemas de diálogo con personas sintéticas: por su tamaño (1B) y su soporte de castellano, sirve como modelo de pruebas barato en pipelines de investigación sobre interacción narrativa.
- Generación de guiones y borradores para proyectos de ficción interactiva: útil como primer borrador de diálogos en castellano que luego se revisa manualmente, dado que el modelo es pequeño y su coherencia a largo plazo es limitada.
- Experimentación con cuantización iMatrix: el repositorio incluye variantes con y sin iMatrix en tres niveles, lo que permite comparar la pérdida de calidad entre cuantizaciones en un modelo de tamaño reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica explícitamente que no se proporcionan resultados de benchmarks estandarizados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en Q4_K_M, en torno a 1,2-1,4 GB en Q5_K_M y alrededor de 1,6-1,9 GB en Q6_K (estimación basada en el tamaño de 1B parámetros y el tamaño del repositorio de 6,6 GB, que agrupa las tres cuantizaciones en ambas variantes).
- Cabe con holgura en cualquier GPU de consumo, incluidas tarjetas de 4 GB o menos (GTX 1650, RTX 3050, etc.), y puede ejecutarse en CPU mediante llama.cpp o KoboldCpp.
- GPU recomendadas: no requiere GPU de datacenter; cualquier RTX 3060 o superior ofrece margen sobrado. No aplica el uso de A100 o H100 para este tamaño.
- Opciones de despliegue: llama.cpp, KoboldCpp, Ollama (importando el GGUF) y SillyTavern como frontend de rol. También puede cargarse en transformers usando la versión fusionada BF16.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en GPU de consumo un modelo de 1B en Q4 debería generar decenas de tokens por segundo, pero no consta ninguna medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Ajuste especifico |
|---|---|---|---|---|---|
| SCHOOL_DAYS-GGUF-IMatrix | ~1,5B | No disponible (entrenado a 1024) | Rol y novela visual | llama3.2 | LoRA sobre 124 ejemplos |
| Llama 3.2 1B (base) | ~1,5B | 128K tokens (según la especificación de Llama 3.2) | Modelo generalista | llama3.2 | Ninguno |
| Otros modelos de rol de 1B-3B en GGUF | No disponible | No disponible | Rol en inglés predominantemente estructurado estándar | Variable según el modelo base | Variable |

Nota: la ventana de contexto efectiva del modelo ajustado no está documentada; aunque el modelo base Llama 3.2 1B soporta contextos largos, el ajuste se realizó con secuencias de 1024 tokens y la model card advierte de coherencia limitada en contextos largos.

## Limitaciones y advertencias

- Modelo pequeño (1B) con capacidades restringidas frente a modelos de mayor tamaño: comportamiento de personaje inconsistente en conversaciones largas, repeticiones ocasionales, incoherencias narrativas y mezcla de idiomas.
- Coherencia limitada en contextos largos; el ajuste se hizo con secuencias de 1024 tokens.
- Recuerdo inexacto de detalles que no estén en el prompt o la conversación; no es fiable para preguntas factuales.
- El entrenamiento se hizo con solo 124 ejemplos y 1 época: el efecto del ajuste fino es acotado y depende fuertemente del system prompt, las fichas de personaje y los parámetros de generación.
- Contenido etiquetado como `not-for-all-audiences`: existe riesgo de generar contenido para adultos según el estilo de rol solicitado; conviene filtrar y aplicar salvaguardas en producción.
- Restricciones de licencia: se debe cumplir la Meta Llama 3.2 Community License; el uso comercial está sujeto a sus términos y a las políticas de Meta. La model card añade que es un proyecto fan no oficial y que los derechos sobre *School Days* pertenecen a sus titulares.
- Advertencia de propiedad intelectual: los personajes y la ambientación proceden de una obra con derechos de autor; el proyecto se declara independiente y no afiliado a 0verflow ni a Meta.
- Sin benchmarks publicados, por lo que no se dispone de evidencia cuantitativa de su rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NovaCorp/SCHOOL_DAYS-GGUF-IMatrix
- Modelo fusionado BF16: https://huggingface.co/NovaCorp/NOVACIANO-SCHOOL-DAYS-1B-MERGED
- GGUF con iMatrix (otra referencia del autor): https://huggingface.co/NovaCorp/NOVACIANO-SCHOOL-DAYS-GGUF-IMATRIX
- GGUF sin iMatrix: https://huggingface.co/NovaCorp/NOVACIANO-SCHOOL-DAYS-GGUF
- Imagen de portada de la model card: https://i.ibb.co/xK5GkChs/20261228015234.png
- Licencia Meta Llama 3.2: no se ha incluido un enlace directo en la información disponible; consúltese la página oficial de Llama de Meta.
