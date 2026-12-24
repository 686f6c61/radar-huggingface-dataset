# Twu31/Qwen3-Omni-30B-A3B-Instruct-Ascend-W8A8-BF16

## Resumen

Qwen3-Omni-30B-A3B-Instruct-Ascend-W8A8-BF16 es una conversión comunitaria experimental del modelo multimodal Qwen/Qwen3-Omni-30B-A3B-Instruct de Alibaba, publicada por el usuario Twu31. Se trata de un modelo any-to-any (audio-text-to-text y audio-to-audio) que integra en un único checkpoint las tres etapas de Qwen3-Omni: Thinker (razonamiento multimodal), Talker (generación de habla) y Code2Wav (síntesis de voz a 24 kHz). La conversión está orientada a hardware Ascend 910B2 de Huawei mediante torch-npu y CANN.

La cuantización aplicada es W8A8 (pesos y activaciones en int8) combinada con BF16 en componentes críticos: el Talker mantiene los expertos enrutados de cuatro capas en BF16 para preservar la calidad del habla. El checkpoint ocupa 39,328 GB en safetensors (frente a 70,523 GB del original BF16), una reducción del 44,23 % en disco. El modelo base es un Mixture-of-Experts con 35.311.198.769 parámetros totales en los pesos y aproximadamente 3B activos por token, según la nomenclatura A3B.

Su relevancia radica en que permite ejecutar un modelo omni completo (entrada de audio y salida de voz) en un único acelerador Ascend 910B2 con requisitos de memoria reducidos, algo que el BF16 original no permite. Es una conversión experimental de la comunidad, sin descargas ni validación amplia todavía, y con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-Omni MoE (Thinker + Talker + Code2Wav), transformer con mezcla de expertos |
| Parametros totales | 35.311.198.769 (según metadatos del Hub) |
| Parametros activos | A3B (aproximadamente 3B activos por token, según nomenclatura del modelo base) |
| Longitud de contexto | no disponible (el test de 41 preguntas usó 512 posiciones KV por stack; el ejemplo por defecto usa 256) |
| Tipos de cuantizacion | W8A8 (int8 en pesos y activaciones) + BF16 en capas seleccionadas del Talker |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (39,328 GB en disco, 39,3 GB de tamaño de repo) |

## Arquitectura y entrenamiento

El modelo base Qwen3-Omni-30B-A3B-Instruct emplea una arquitectura Mixture-of-Experts con tres componentes acoplados: Thinker, que procesa entradas multimodales (audio y texto) y produce razonamiento; Talker, que genera códigos de habla a partir de la representación del Thinker; y Code2Wav, que convierte esos códigos en una onda de audio a 24 kHz. La conversión de Twu31 no modifica la arquitectura, sino que cuantiza los pesos a int8 (W8A8) y mantiene en BF16 los expertos enrutados de cuatro capas del Talker para limitar la degradación en la predicción del primer codebook.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica de esta ficha es la propia conversión: el autor reporta que, sobre 41 prompts sintéticos con historiales de habla emparejados, la predicción del primer codebook del Talker coincide con el Talker BF16 de referencia en el 98,04 % de los frames, frente al 96,75 % si se cuantizan las 20 capas. El runner incluido en el repositorio usa la voz propia del modelo y soporta decodificación acelerada (opción `--accelerate`), que en pruebas con Transformers redujo la latencia media de 1,118 s a 0,834 s (25,43 %) con salidas idénticas en tokens de texto, códigos de habla y bytes WAV.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entrada de audio (audio-text-to-text).
- Generación de voz a 24 kHz a partir de audio o texto (audio-to-audio), con la voz propia del modelo.
- Procesamiento de audio de 16 kHz mono PCM16 WAV como entrada.
- Soporte de instrucciones de sistema experimentales (por ejemplo, instrucciones de una frase para respuestas cortas).
- Capacidad de visión: el procesador carga clases de visión para peticiones de audio, aunque no se detalla el alcance funcional.
- Razonamiento multi-etapa a través del componente Thinker.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta capacidad multilingüe específica; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo acepta un WAV de 16 kHz y devuelve texto y una respuesta hablada a 24 kHz en un único acelerador Ascend 910B2, con latencias medidas de 1,5 a 2,5 s por petición completa (incluida la generación de la onda), lo que lo hace adecuado para prototipos de atención por voz.
- Atención al cliente automatizada con entrada de audio: el pipeline any-to-any permite gestionar conversaciones habladas de extremo a extremo sin separar ASR, LLM y TTS, simplificando la infraestructura en entornos con NPU Ascend.
- Generación de respuestas habladas con restricciones: el soporte de instrucciones de sistema (por ejemplo, limitar a una frase o imponer restricciones factuales y de pronombres) permite controlar el estilo y la longitud de la respuesta de voz, útil en avisos automatizados o confirmaciones de pedidos.
- Despliegue en infraestructura Huawei Ascend: para organizaciones con 910B2 y CANN 9.2.1, esta conversión W8A8 permite servir el modelo omni completo en un solo dispositivo con 39,172 GB de tensores residentes, frente a los 70,523 GB del BF16 original.
- Investigación en cuantización de modelos MoE multimodales: el repositorio incluye protocolos de evaluación (41 preguntas, comparación con MetaX W8A8, mediciones de latencia y memoria) que sirven como referencia reproducible para estudiar el impacto de W8A8 en la calidad del habla.
- Integración con vLLM-Omni en producción: el autor documenta un despliegue single-NPU con vLLM-Omni 0.32.0 y vLLM-Ascend 0.32.0rc1, con latencias de 3,059 s en modo eager, 2,065 s con compilación del Talker y 1,523 s con Thinker y Talker compilados, lo que permite planificar capacidad en servicios de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas internas de la conversión:

| Metrica | V2 (esta conversion) | MetaX W8A8 | BF16 original |
|---|---|---|---|
| Tamano en disco (safetensors con cabeceras) | 39,328 GB | 40,668 GB | 70,523 GB |
| Tensores residentes en NPU tras carga | 39,172 GB | 40,675 GB | no disponible |
| Pico de asignaciones PyTorch (test standalone) | 40,125 GB | 41,670 GB | no disponible |
| Acierto del primer codebook del Talker vs BF16 | 98,04 % (4 capas en BF16) | no disponible | referencia |
| Acierto del primer codebook con 20 capas cuantizadas | 96,75 % | no disponible | referencia |
| Latencia media, 18 prompts de voz nuevos | 1,522 s | 1,576 s | no disponible |
| Latencia media, 18 prompts con restricciones | 1,623 s | 1,583 s | no disponible |
| Latencia media, 41 prompts naturales | 2,480 s | 2,249 s | no disponible |
| Latencia media, 41 prompts con 8 tokens de texto y 24 frames de habla | 1,523 s | 1,557 s | no disponible |
| P90 de latencia (instrucción de una frase) | 1,790 s | 1,772 s | no disponible |

El autor concluye que no encontró una ventaja consistente de latencia frente a MetaX W8A8; el intervalo bootstrap del 95 % para la reducción media de tiempo fue de −1,60 % a +7,84 %. En la prueba con instrucción de una frase, ambos checkpoints devolvieron 36/36 respuestas completas y no silenciosas en menos de dos segundos. Con `--accelerate` en Transformers, la latencia media bajó de 1,118 s a 0,834 s (25,43 %), pero el tiempo de inicialización subió de 99,64 s a 116,09 s y el pico de memoria muestreada de 40,87 a 43,96 GiB.

## Requisitos de hardware

- VRAM/NPU: el modelo requiere un Ascend 910B2 con al menos 39,172 GB de tensores residentes; el pico de asignaciones PyTorch medido fue de 40,125 GB (hasta 43,96 GiB con `--accelerate` en Transformers).
- GPU/NPU recomendadas: Ascend 910B2 (probado); no se documenta compatibilidad con GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: no. El tamaño mínimo de 39,3 GB en disco y 39,172 GB residentes supera la memoria de cualquier GPU de consumo actual.
- Entorno probado: Linux ARM64, CANN 9.2.1, Python 3.12.16, torch 2.10.0, torch-npu 2.10.0.post7, Transformers 4.57.3, torchvision 0.25.0+cpu y Pillow 13.0.0.
- Opciones de despliegue: runner propio incluido en el repositorio (`fast_moe/infer.py`) con soporte de predictor en grafo y decodificación completa acelerada; Transformers con `Qwen3OmniMoeProcessor`; vLLM-Omni 0.32.0 con vLLM-Ascend 0.32.0rc1 y un parche de compatibilidad local.
- Latencia y throughput estimados: 1,522 s por petición en el escenario de 18 prompts de voz (V2); 2,480 s en el escenario de 41 prompts naturales; 1,523 s con vLLM-Omni y Thinker/Talker compilados. No se reporta throughput en tokens por segundo ni tiempo hasta el primer audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Twu31/Qwen3-Omni-30B-A3B-Instruct-Ascend-W8A8-BF16 | 35,3B totales, ~3B activos | no disponible | W8A8 + BF16 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-Omni-30B-A3B-Instruct (BF16 original) | 35,3B totales, ~3B activos | no disponible | BF16 | Apache 2.0 | ModelScope, 70,523 GB |
| metax-tech/Qwen3-Omni-30B-A3B-Instruct-W8A8 | 35,3B totales, ~3B activos | no disponible | W8A8 | Apache 2.0 | ModelScope, 40,668 GB |

Frente al BF16 original, esta conversión reduce el tamaño en un 44,23 % y hace viable la ejecución en un único Ascend 910B2. Frente a la conversión W8A8 de MetaX, ahorra 1,34 GB en disco y 1,50 GB de tensores residentes (3,29 % y 3,70 % respectivamente), con latencias comparables y sin ventaja consistente según el propio autor.

## Limitaciones y advertencias

- Conversión experimental de la comunidad con 0 descargas y 0 likes en el momento de la ficha; no ha sido validada de forma independiente.
- La métrica de calidad del habla (98,04 % de coincidencia en el primer codebook) es una comprobación de siguiente código frente a la referencia BF16 y no mide calidad de voz percibida ni compara calidad de audio con MetaX.
- El modelo requiere hardware Ascend 910B2 y el stack CANN/torch-npu; no hay soporte documentado para GPU NVIDIA, AMD ni Apple Silicon.
- Los expertos enrutados empaquetados requieren el cargador incluido en el repositorio; el código estándar de Hugging Face no los carga directamente.
- Los límites de generación por defecto (32 tokens de texto y 96 pasos del Talker) truncan respuestas largas; es necesario ajustar `--text-limit` y `--audio-limit` y revisar los flags EOS.
- En una prueba con vLLM-Omni, 2 de 164 respuestas naturales de V2 alcanzaron el límite de habla.
- El tiempo de inicialización es elevado (99,64 s sin aceleración, 116,09 s con `--accelerate`).
- La instrucción de sistema de una frase es experimental y no forma parte del prompt original.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero al ser una conversión derivada conviene verificar las condiciones del modelo base Qwen3-Omni-30B-A3B-Instruct.
- El repositorio ocupa 39,3 GB, lo que exige espacio en disco y ancho de banda considerables para su descarga y carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Twu31/Qwen3-Omni-30B-A3B-Instruct-Ascend-W8A8-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Modelo base en ModelScope (BF16): https://modelscope.cn/models/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Conversión W8A8 de MetaX: https://modelscope.cn/models/metax-tech/Qwen3-Omni-30B-A3B-Instruct-W8A8
- Documentación de comparación justa (referenciada en la model card): docs/fair-comparison.json, docs/fair-comparison.md
- Documentación de respuestas cortas: docs/short-replies.md
- Protocolo de 41 preguntas: docs/crossover.md
- Pruebas de latencia: docs/latency.md, docs/latency.json, docs/timings.json
- Despliegue con vLLM-Omni: deployment/README.md, deployment/piece.yaml
