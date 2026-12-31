# ProprietaryLegal/Muse-Glimmer-1.5-30B-Megaspeed-Honeypot-BF16-INT8

## Resumen

Muse-Glimmer-1.5-30B-Megaspeed-Honeypot-BF16-INT8 es una cuantización mixta publicada por ProprietaryLegal (PLI Labs) sobre el modelo multimodal Muse-Glimmer-1.5-30B de meta-models. La propuesta es un esquema de precisión híbrida BF16/INT8: atención, tabla de embeddings, cabeza de salida y codificador de imagen permanecen en 16 bits, mientras que las capas MLP de las 52 capas se comprimen a 8 bits con una escala compartida por cada 128 pesos.

El objetivo declarado es servirlo en tarjetas Tesla V100 (Volta) de 32 GB con el motor propio del autor, V100 Megaspeed Honeypot Engine, escrito en Rust y CUDA, permitiendo hasta 3,6 millones de tokens de contexto conversacional junto al modelo. El autor reporta una fidelidad de 99,5 % en el token más probable respecto al original de 16 bits y una KL media de 0,0002, frente a 94,3 % y 0,0336 en la versión NVFP4 oficial.

Su relevancia radica en la combinación de pipeline image-text-to-text con cuantización selectiva orientada a hardware antiguo (Volta), publicado bajo licencia apache-2.0, aunque con muy poca tracción de momento (0 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), 52 capas; atención, embeddings, cabeza de salida y codificador visual en BF16, MLP en INT8 |
| Parametros totales | 30B (según nombre y modelo base; recuento no verificado en la información disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como cifra oficial; el autor cita capacidad de 3,6 millones de tokens de chats con dos V100 de 32 GB o cuatro de 16 GB |
| Tipos de cuantizacion | BF16 (atención, word table, output head, picture reader) e INT8 (MLP) con una escala por cada 128 pesos; formato compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 39,2 GB; pesos citados 39,1 GB) |

## Arquitectura y entrenamiento

Se trata de una cuantización del modelo base meta-models/Muse-Glimmer-1.5-30B, no de un entrenamiento nuevo. La arquitectura subyacente es un transformer multimodal de 52 capas con capacidad de procesar imagen y texto (pipeline image-text-to-text). El esquema de cuantización conserva en BF16 los componentes sensibles a la precisión: la atención de las 52 capas (8,9 GB), la tabla de palabras y cabeza de salida (5,4 GB) y el codificador de imagen (3,8 GB). Solo las capas MLP de las 52 capas se degradan a INT8 (21,1 GB).

El autor justifica esta partición empíricamente: frente a cuantizar un 30 % de pesos a 4 bits (NVFP4 propio) con el resto a 16 bits, que daba KL 0,0045, o cuantizar también la atención a 8 bits, con KL 0,0005, la división BF16/INT8 solo en MLP alcanza KL 0,00025 en 135 filas de prueba. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO, ya que la ficha del autor no lo documenta. Como innovación destacable, el motor asociado (V100 Megaspeed Honeypot Engine) permite además mantener la caché KV de las trece capas de atención completa en 8 bits, lo que según el autor lleva la fidelidad a 99,5 % con KL 0,0003.

## Capacidades

- Generación de texto conversacional multi-turno con una ventana de contexto muy amplia (capacidad citada de 3,6 millones de tokens de chats en el despliegue sugerido).
- Comprensión de imagen y texto combinados (pipeline image-text-to-text), con el codificador visual preservado en BF16.
- Generación de código: precisión reportada por el autor de 97,0 en HumanEval, 93,3 en HumanEval+, 96,8 en MBPP y 78,8 en MBPP+.
- Razonamiento matemático: 97,5 en GSM8K y 99,6 en MATH-500 según datos del autor.
- Razonamiento científico y general: GPQA Diamond 88,9 y MMLU-Pro 85,1 declarados en la model card.
- Cumplimiento de instrucciones: IFEval 93,0; dominio legal: LegalBench 77,6.
- Soporte de tool calling / function calling, inferido del análisis por tipo de texto del autor que mide fidelidad específicamente en respuestas con llamadas a herramientas (8 filas evaluadas).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: con capacidad citada de 3,6 millones de tokens de historial junto al modelo, puede mantener conversaciones multi-turno muy largas sin perder el hilo, y el codificador visual en BF16 permite adjuntar capturas o documentos escaneados en la conversación.
- Generación asistida de código en pipelines de CI/CD: los datos de HumanEval y MBPP del autor sugieren buen rendimiento en síntesis de funciones y tests; el modelo puede integrarse como generador de parches o tests que luego se validan automáticamente en el pipeline.
- Análisis de documentos legales: LegalBench con 77,6 declarado por el autor lo sitúa como candidato para extracción y resumen de cláusulas contractuales; el contexto extendido permite procesar contratos completos sin trocear.
- Tutoría matemática y razonamiento paso a paso: con GSM8K 97,5 y MATH-500 99,6, resulta adecuado para asistentes de resolución de problemas que explican el desarrollo intermedio.
- Agentes con uso de herramientas: el soporte de tool calling y la fidelidad alta reportada en ese tipo de texto (99,7 % de mismo token que el original) permiten construir agentes multi-paso que invocan APIs externas.
- Despliegue en infraestructura V100 heredada: el motor Rust/CUDA del autor y la cuantización BF16/INT8 están pensados específicamente para dos Tesla V100 de 32 GB o cuatro de 16 GB, lo que abre la puerta a inferencia de un 30B multimodal en centros de datos con hardware Volta que de otro modo quedarían fuera de juego.
- Asistente multimodal de documentos: la combinación image-text-to-text con contexto largo sirve para responder preguntas sobre informes con gráficos y tablas adjuntas como imagen.

## Benchmarks y rendimiento

Todos los datos siguientes están declarados por el autor en la model card y marcados como no verificados (verified: false).

| Benchmark | Resultado (accuracy) |
|---|---:|
| HumanEval | 97,0 |
| HumanEval+ | 93,3 |
| MBPP | 96,8 |
| MBPP+ | 78,8 |
| GSM8K | 97,5 |
| MATH-500 | 99,6 |
| MMLU-Pro | 85,1 |
| LegalBench | 77,6 |
| IFEval | 93,0 |
| GPQA Diamond | 88,9 |

Comparativa de fidelidad respecto al original y a la cuantización NVFP4 oficial, también declarada por el autor:

| Métrica | Este modelo | NVFP4 oficial | Original 16 bits |
|---|---:|---:|---:|
| Peso en disco | 39,1 GB | 17,4 GB | 59,6 GB |
| Mismo token siguiente más probable | 99,5 % | 94,3 % | 100 % |
| KL media del siguiente token | 0,0002 | 0,0336 | 0 |
| Tests públicos (4.750 preguntas) | 92,1 % | 91,8 % | 92,3 % |
| Tarjetas V100 necesarias | Dos de 32 GB o cuatro de 16 GB | Una de 32 GB | Dos de 32 GB (menos espacio para chats) |

El autor indica que la diferencia de este modelo frente al original en los tests públicos (92,1 % frente a 92,3 %, 66 aciertos únicos de este modelo frente a 78 del original) no es estadísticamente significativa (p = 0,36), y tampoco la diferencia frente al NVFP4 (p = 0,32).

## Requisitos de hardware

- VRAM para inferencia: los pesos ocupan 39,1 GB según el autor; se necesita espacio adicional para la caché KV, que con el motor del autor puede comprimirse a 8 bits en las trece capas de atención completa. No se indica VRAM exacta con caché para una longitud dada.
- GPU recomendadas: Tesla V100 de 32 GB (dos unidades) o V100 de 16 GB (cuatro unidades), según el autor. Para el original de 16 bits también se indican dos V100 de 32 GB; para el NVFP4 oficial, una de 32 GB.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; el diseño está orientado a Volta y el motor asociado es específico para V100.
- Opciones de despliegue: motor propio del autor, V100 Megaspeed Honeypot Engine (Rust y CUDA, gratuito en GitHub). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en cifras absolutas; el autor señala que en el original de 16 bits cada palabra cuesta un tercio más de lectura y que solo caben 2,4 millones de tokens de chats frente a 3,6 millones de esta versión.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato y tamaño | Mismo token que el original | Resultados públicos | Licencia | Hardware citado por el autor |
|---|---:|---|---:|---:|---|---|
| Este modelo (BF16/INT8) | 30B | safetensors, 39,1 GB | 99,5 % | 92,1 % (4.750 preguntas) | apache-2.0 | 2x V100 32 GB o 4x V100 16 GB |
| Muse-Glimmer-1.5-30B-NVFP4 oficial | 30B | cuantización oficial, 17,4 GB | 94,3 % | 91,8 % | no disponible | 1x V100 32 GB |
| Muse-Glimmer-1.5-30B original | 30B | BF16, 59,6 GB | 100 % | 92,3 % | no disponible | 2x V100 32 GB |

Contexto y rendimiento del original y del NVFP4 oficial en otros benchmarks: no disponible en la información proporcionada. No se ofrecen aquí alternativas de otras familias porque no se han aportado datos comparativos.

## Limitaciones y advertencias

- Todos los resultados de benchmarks están autodeclarados por el autor y marcados como no verificados; no se ha reproducido de forma independiente en la información disponible.
- El nombre incluye "Honeypot", lo que puede indicar un propósito de señuelo, trampa o evaluación; conviene verificar la intención real del autor antes de usarlo en producción.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, con fecha de creación y actualización de finales de diciembre de 2026; no existe historial de uso público que avale su estabilidad.
- El tamaño de 30B y 39,1 GB de pesos impide en la práctica el despliegue en GPU de consumo estándar; el autor orienta el uso a V100, hardware con soporte limitado en los frameworks modernos.
- El recuento de parámetros no está verificado expresamente en la información disponible; los 30B provienen del identificador y del modelo base.
- El motor recomendado (V100 Megaspeed Honeypot Engine) está escrito en Rust y CUDA con soporte orientado a V100; no se documenta integración con ecosistemas estándar como Transformers, vLLM o llama.cpp, lo que puede complicar el mantenimiento en producción.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del inglés sin evaluación propia.
- Riesgo de alucinación no cuantificado en la información disponible; como cualquier modelo generativo, aplicable especialmente en dominios legales y científicos donde se declaran resultados de 77,6 y 88,9.
- Licencia apache-2.0 declarada en los metadatos; no se detallan restricciones adicionales, pero el nombre del autor ("ProprietaryLegal") sugiere revisar la documentación legal antes de un uso comercial extensivo.
- El nombre del modelo y su descripción enfatizan la fidelidad de pesos, no la calidad de la atención sobre imágenes; el pipeline image-text-to-text no viene acompañado de benchmarks multimodales en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProprietaryLegal/Muse-Glimmer-1.5-30B-Megaspeed-Honeypot-BF16-INT8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Versión NVFP4 oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Motor de inferencia V100 Megaspeed Honeypot Engine: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-Engine
- Perfil de PLI Labs: https://proprietarylegal.com/labs.html
