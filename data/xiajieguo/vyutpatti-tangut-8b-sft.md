# XiajieGuo/vyutpatti-tangut-8b-sft

## Resumen

Vyutpatti-Tangut-8B v1.0 (SFT) es un ajuste fino supervisado de Qwen/Qwen3-8B orientado al procesamiento filológico del tangut (xishia), una lengua sinográfica muerta con escritura logográfica propia y escasísimos recursos digitales fiables. Lo desarrolla XiajieGuo y su rasgo diferencial es la extensión del tokenizador nativo con 6.176 tokens atómicos correspondientes a caracteres tangut de Unicode 16.0, lo que reduce la ratio de 3,975 a 1,000 tokens por carácter (compresión del 74,84 %).

El modelo se ha entrenado en dos fases sobre NVIDIA A100-SXM4-40GB: un preentrenamiento continuado budista y de párrafos (6,02 millones de tokens, 55,95 % de caracteres budistas) y un SFT unificado con 10.163 ejemplos. Su propósito es asistir en la lectura, transliteración, glosado según convenciones de Leipzig y restauración de textos tangut, además de responder con abstención calibrada cuando la evidencia es insuficiente.

Es relevante porque demuestra que un tokenizador adaptado a una escritura logográfica de baja densidad puede integrarse en un transformer de 8B sin degradar el comportamiento conversacional heredado, y publica métricas específicas de anti-alucinación en un dominio donde la fabricación de caracteres es el fallo crítico.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3-8B (etiquetas del Hub: qwen3) |
| Parametros totales | 8.239.494.144 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente BF16) |
| Idiomas soportados | txg (tangut), zh (chino), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 16,5 GB) |

Metadatos adicionales: `tied_embeddings=false`, 1,468B de parámetros entrenables durante el ajuste, pipeline `text-generation`, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B y sustituye ampliando el vocabulario con 6.176 tokens atómicos para caracteres tangut de Unicode 16.0, de los cuales 6.073 tienen embeddings inicializados de forma semántica. Al desatar tanto `embed_tokens` como `lm_head` (`tied_embeddings=false`), el ajuste moviliza 1,468B de parámetros mediante LoRA en BF16 con `paged_adamw_8bit` sobre NVIDIA A100-SXM4-40GB.

El entrenamiento consta de dos etapas. Primero, un preentrenamiento continuado (CPT) de tipo budista y de párrafos durante 3 épocas con 6,02 millones de tokens, de los cuales el 55,95 % son caracteres budistas, alcanzando una `cpt_train_loss` de 1,0739. Después, un SFT unificado en versión 3.1 durante 2 épocas sobre 10.163 ejemplos, con un `sft_eval_loss` de 0,2945. No se documenta en la información disponible el uso de RLHF ni de DPO, ni la composición completa del corpus más allá de la proporción budista.

## Capacidades

- Generación de texto en tangut, chino e inglés, orientada a dominios filológicos y budistas.
- Manejo de caracteres tangut a nivel atómico de token (1,000 token por carácter frente a 3,975 antes del ajuste).
- Glosado interlineal según convenciones de Leipzig (GLB) con alineación 1:1 y conservación de caracteres.
- Restauración de texto y reparación de glosarios en el formato V4 documentado por el autor.
- Traducción y paráfrasis sobre material budista mahāyāna y tántrico con contexto recuperado (RAG few-shot).
- Análisis fonológico sobre rebanadas del *Wenhai* y tareas de *cloze* y parseo tipo dependencias en el benchmark del autor.
- Abstención calibrada ante preguntas sin evidencia: 100,00 % de abstención calibrada y 0,00 % de caracteres falsos `U+1792D` en las 40 sondas anti-alucinación.
- Soporte de razonamiento tipo chain-of-thought heredado de Qwen3, con etiquetas think si el modelo base las emplea; no se documenta explícitamente en la información disponible.
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Edición crítica de manuscritos tangut: el modelo permite transcribir y glosar pasajes fragmentarios con el esquema de Leipzig y verificar la conservación de caracteres, tarea donde la alineación 1:1 exacta alcanza el 96,67 % en el protocolo del autor.
- Traducción asistida de sutras mahāyāna y tántricos: combinado con recuperación documental (RAG few-shot), obtiene resultados del 87,11 % en comentarios de *Mahāmudrā* y del 85,40 % en el *Avataṃsaka Sūtra*, lo que lo hace útil como copiloto para traductores especializados que necesitan borradores anotados.
- Control de calidad de corpus digitalizados: sus sondas anti-alucinación, con 95,75 % de acierto y 0 % de caracteres inventados del rango `U+1792D`, sirven para detectar glifos fabricados en transcripciones de catálogos y bases de datos filológicas.
- Investigación fonológica comparada: la evaluación en la rebanada de fonología *Wenhai* (34,33 %) y en *cloze* (12,33 %) refleja capacidad emergente para tareas de reconstrucción, útil en exploraciones preliminares antes de validación humana.
- Asistencia a estudiantes de filología sino-tibetana: el modelo puede generar glosas interlineales de ejemplo y explicar decisiones de anotación en chino o inglés, con la ventaja de que sus tasas de fabricación documentadas son bajas (1,25 % en texto corrido y 5,00 % en sondas).
- Construcción de pipelines de anotación morfológica: aunque el parseo tipo dependencias solo alcanza el 22,21 %, puede emplearse como primer pasador en un flujo que combine reglas y revisión manual para reducir carga de anotación.
- Búsqueda y resumen documental en corpus budistas multilingües: al operar en chino, inglés y tangut, permite indexar y resumir pasajes comparados sin cambiar de modelo.

## Benchmarks y rendimiento

Los datos proceden del informe `v1_0_8b_summary.json` del propio autor y se comparan cuando se indica con la variante 4B v3.1.

| Benchmark | Resultado |
|---|---|
| Texto corrido budista multigénero, 80 ítems (few-shot RAG) | 54,40 % (1,25 % de fabricación) |
| *Mahāmudrā Commentary* | 87,11 % |
| *Avataṃsaka Sūtra* | 85,40 % (+6,65 puntos sobre 4B v3.1) |
| *Naropa Six Yogas* | 67,21 % (+8,20 puntos sobre 4B v3.1) |
| *Pramāṇa* | 59,99 % |
| *Five-Fold Dharmadhātu* | 41,06 % |
| Sondas anti-alucinación, 40 ítems | 95,75 % (0,00 % de `U+1792D` falso, 100,00 % de abstención calibrada, 5,00 % de fabricación) |
| *Leilin* V4 retenido, 30 ítems (RAG + GLB Repair) | 100,00 % de glosa válida y conservación de caracteres; 96,67 % de alineación exacta 1:1; 0,00 % de prosa arcaica o etiquetas V3; 97,17 % de cumplimiento V4 |
| Tangut-Bench: traducción | 54,37 % |
| Tangut-Bench: glosa de Leipzig | 38,84 % |
| Tangut-Bench: parseo UD | 22,21 % |
| Tangut-Bench: restauración cloze | 12,33 % |
| Tangut-Bench: fonología *Wenhai* | 34,33 % (entrenado con la rebanada compacta de 1.610 ítems frente al currículo de 5.605 caracteres del 4B) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 8.239.494.144 parámetros, en BF16 se necesitan aproximadamente 16,5 GB solo de pesos, y en cuantizaciones de 8 y 4 bits bajaría a rangos de 8-9 GB y 4,5-5 GB respectivamente, si bien no se documentan versiones cuantizadas publicadas.
- GPU recomendadas: no se indica un objetivo de despliegue concreto; el entrenamiento se realizó en NVIDIA A100-SXM4-40GB, lo que sugiere que la inferencia en BF16 puede ejecutarse en GPU de 24 GB o superiores.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio (16,5 GB) y el número de parámetros apuntan a que en BF16 no cabe en tarjetas de 16 GB y requeriría cuantización para tarjetas de 8-12 GB.
- Opciones de despliegue: no disponibles en la información proporcionada; al ser safetensors y estar basado en Qwen3-8B, los formatos estándar de la familia (vLLM, llama.cpp, Ollama) serían los candidatos habituales, pero el modelo no publica pesos GGUF y además lleva un vocabulario extendido que deberá soportar cualquier runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos alternativos en la información disponible. El único contraste documentado es interno frente a la variante 4B v3.1 (diferencias de +6,65 y +8,20 puntos en *Avataṃsaka* y *Naropa*, y un currículo fonológico más grande en el 4B). No se conocen modelos públicos comparables especializados en tangut con tokenizador nativo.

| Modelo | Parametros | Contexto | Tangut nativo | Licencia | Datos |
|---|---|---|---|---|---|
| Vyutpatti-Tangut-8B v1.0 (SFT) | 8.239.494.144 | No disponible | Si (6.176 tokens) | Apache 2.0 | Publicados por el autor |
| Vyutpatti-Tangut 4B v3.1 | No disponible | No disponible | Si | No disponible | Referencia interna del autor |
| Qwen/Qwen3-8B (base) | No disponible | No disponible | No | Apache 2.0 | No específicos de tangut |

## Limitaciones y advertencias

- Rendimiento bajo en tareas de generación estructurada: parseo UD (22,21 %) y restauración cloze (12,33 %) son insuficientes para uso sin revisión humana.
- Tasa de fabricación de 5,00 % en las sondas anti-alucinación: aunque es baja, no es cero, y en filología un solo carácter inventado invalida una cita.
- Entrenamiento con corpus muy acotado: 6,02 millones de tokens son pocos para un dominio nuevo, por lo que la cobertura de géneros, dialectos y periodos puede ser muy desigual.
- Currículo fonológico reducido a 1.610 ítems, frente a los 5.605 caracteres del *Wenhai* usados en el 4B, lo que penaliza la fonología (34,33 %).
- No se documenta la ventana de contexto efectiva del modelo tras el ajuste, ni se advierte sobre posibles regresiones en las capacidades generales de Qwen3-8B heredadas del fine-tuning.
- Licencia Apache 2.0 permisiva para uso comercial, con la salvedad de que el autor declara 100 % de "open-safe" con componentes ajenos en CC BY-SA 4.0 y dominio público: conviene revisar el origen del corpus antes de redistribuir derivados.
- Solo se declaran los idiomas txg, zh y en; no se ha evaluado el multilingüismo general.
- Con 0 descargas y 0 likes, el modelo carece de validación externa independiente; el creado y actualizado en la misma fecha (29 de diciembre de 2026) indica publicación inmediata antes de revisión comunitaria.
- Las especificaciones de despliegue, cuantización y contexto no están documentadas, lo que aumenta el riesgo de integraciones erróneas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-8b-sft
- Repositorio con código y JSON de evaluación: https://github.com/LeonieGUO/vyutpatti-tangut
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Unicode 16.0 (rango de caracteres tangut): no se proporciona enlace en la información disponible.
