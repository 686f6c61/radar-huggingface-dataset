# Truthseeker87/solarhive-26b-a4b-merged

## Resumen

SolarHive 26B A4B Merged es un modelo multimodal de tipo image-text-to-text obtenido al fusionar (merge) los adaptadores LoRA del proyecto solarhive-26b-a4b-lora sobre los pesos base de google/gemma-4-26B-A4B-it. Lo desarrolla Truthseeker87 en el contexto de un hackathon (the-gemma4-good-hackathon-solarhive) y esta especializado en inteligencia energetica solar comunitaria: produccion fotovoltaica, gestion de baterias compartidas, optimizacion de red y coordinacion vecinal. Al estar fusionado, se carga directamente con AutoModelForCausalLM de transformers sin necesidad de Unsloth ni PEFT en inferencia.

Tecnicamente es un transformer MoE con 25.805.936.206 parametros totales (dato real de safetensors), de los cuales se activan aproximadamente 3.8B por token, con ventana de contexto de 256K tokens y un encoder de vision de unos 550M parametros. El modelo incorpora function calling nativo para cinco herramientas energeticas y responde a preguntas visuales (VQA) sobre cielo, paneles y entorno, aunque el autor advierte que la VQA no fue evaluada.

Su relevancia es acotada y experimental: se trata de un prototipo de aprendizaje, no de un sistema validado en produccion. No controla equipamiento real, la bateria comunitaria es un simulador y ninguna comunidad real lo ha probado. Los benchmarks publicados corresponden al modelo base de Google, no al ajuste fino, y las metricas propias del proyecto (8/8, 9/10, 10/10) no son un benchmark publico ni se evaluaron sobre datos retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (8/128 expertos) con encoder de vision, base Gemma 4 26B A4B |
| Parametros totales | 25.805.936.206 (25.2B segun model card) |
| Parametros activos | ~3.8B por token |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |
| Encoder de vision | ~550M parametros |
| Modalidades | texto e imagen |
| Metodo de ajuste | LoRA fusionado (merged) sobre modelo base |
| Dataset de ajuste | Truthseeker87/solarhive-community-solar-multimodal |
| Tamano del repo | 103.3 GB |
| Descargas | 68 |
| Fecha de creacion | 2026-04-17 |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 26B A4B, una arquitectura Mixture of Experts con 8 de 128 expertos activos por token, lo que resulta en unos 3.8B parametros activos sobre 25.2B totales. Incorpora un encoder de vision de aproximadamente 550M parametros que habilita la entrada de imagenes junto al texto. El ajuste fino se realizo mediante LoRA sobre el dataset propietario Truthseeker87/solarhive-community-solar-multimodal, orientado a energia solar comunitaria, y posteriormente los adaptadores se fusionaron en los pesos base para eliminar la dependencia de Unsloth y PEFT en inferencia.

El autor no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO. La perdida de entrenamiento reportada es de 0.6956 (media de los ultimos 20 pasos) para 26B A4B, sin validacion medida, por lo que el autor advierte explicitamente que ese valor no permite comparar calidad entre modelos. No se documentan innovaciones tecnicas adicionales mas alla del propio function calling nativo heredado del modelo base y la fusion de adaptadores.

## Capacidades

- Generacion de texto y razonamiento en dominio energetico: produccion solar, gestion de baterias, optimizacion de red y coordinacion comunitaria.
- Function calling nativo para cinco herramientas energeticas definidas por el proyecto.
- Respuestas fundamentadas en herramientas que pueden citar datos de API en vivo, con riesgo reconocido de cifras incorrectas.
- VQA multimodal: analisis de cielo, inspeccion de paneles y evaluacion del entorno vecinal a partir del encoder de vision del modelo base (no evaluada por el autor).
- Capacidad de vision heredada del modelo base Gemma 4 (texto e imagen).
- Soporte multilingue limitado al ingles.
- No se documenta modo thinking explicito, audio ni otras capacidades especiales.

## Casos de uso

- Asesor energetico para microredes comunitarias: el modelo puede razonar sobre excedentes solares de mediodia, irradiancia y cobertura nubosa usando sus 256K tokens de contexto para incorporar historicos y previsiones en una sola conversacion.
- Planificacion de carga de bateria compartida: mediante las cinco herramientas energeticas y function calling nativo, puede consultar estado de carga, prevision de produccion y demanda para proponer horarios de carga y descarga.
- Inspeccion visual de paneles solares: subir una fotografia de una instalacion y pedir al modelo que describa el estado aparente, apoyandose en el encoder de vision de ~550M parametros, con la cautela de que la VQA no fue evaluada.
- Analisis de cielo y prediccion de produccion a corto plazo: a partir de imagenes del cielo, el modelo puede estimar condiciones de irradiancia como entrada a un sistema de prevision, siempre como componente auxiliar y no como fuente unica de verdad.
- Asistente conversacional para coordinacion vecinal: gestion de conversaciones multi-turno en ingles sobre reparto de excedentes, turnos de uso de bateria y acuerdos comunitarios, aprovechando el contexto largo.
- Prototipo de integracion en pipelines de agentes: al soportar function calling y cargarse con transformers estandar, puede integrarse en un orquestador de agentes multi-paso para simular decisiones energeticas en entornos de prueba.
- Educacion y divulgacion: generacion de explicaciones sobre autoconsumo, balances energeticos y sostenibilidad en el ambito de comunidades solares.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a los benchmarks del modelo base Gemma 4 de Google, que sirven como contexto de seleccion y no miden la calidad, velocidad ni coste de SolarHive. No se han publicado resultados de benchmarks propios del ajuste fino en la informacion disponible.

| Benchmark | Uso previsto | E4B | 26B A4B | 31B |
|---|---|---|---|---|
| MMMU Pro (vision) | VQA de cielo y paneles | 52.6% | 73.8% | 76.9% |
| MATH-Vision | Razonamiento visual sobre datos solares | 59.5% | 82.4% | 85.6% |
| OmniDocBench (menor es mejor) | Comprension de documentos | 0.181 | 0.149 | 0.131 |
| MMLU Pro | Experiencia de dominio (asesoria energetica) | 69.4% | 82.6% | 85.2% |
| GPQA Diamond | Razonamiento cientifico | 58.6% | 82.3% | 84.3% |
| MRCR v2 128K | Recuperacion en contexto largo | 25.4% | 44.1% | 66.4% |

Las metricas propias del proyecto (8/8 en abril de 2026 y 9/10, 10/10 en mayo de 2026) no son un benchmark publico: la mitad Q&A no esta calificada, solo se evalua por codigo el enrutamiento de herramientas y When2Call, los prompts no estan retenidos y el matcher de When2Call es una comprobacion laxa por palabras clave. Cada puntuacion proviene de una unica ejecucion a temperatura 1.0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 25.8B parametros en safetensors, en BF16 se requeririan del orden de 52 GB solo para pesos, mas overhead de contexto y activaciones; en cuantizaciones de 8 o 4 bits el requisito bajaria aproximadamente a la mitad o a un cuarto, aunque el autor no publica cifras ni recetas de cuantizacion.
- GPU recomendadas: para BF16 se necesitarian GPU de 80 GB como A100 o H100; no se documentan configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible. No se confirma soporte en RTX 4090 ni en otras GPU consumer, y el tamano del repo (103.3 GB) sugiere que la carga completa excede la memoria de una GPU consumer.
- Opciones de despliegue: transformers con AutoModelForCausalLM (sin Unsloth ni PEFT). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI. El autor menciona una variante E4B para Ollama en otro repositorio, no este modelo.
- Latencia y throughput: no disponibles. El autor indica que no midio velocidad ni coste.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolarHive 26B A4B Merged | 25.8B / ~3.8B | 256K | Si (~550M) | MIT | Hugging Face |
| Gemma 4 26B A4B (base) | 25.2B / 3.8B | 256K | Si (~550M) | no disponible en la informacion | Google |
| Gemma 4 31B | 30.7B / 30.7B (denso) | 256K | Si (~550M) | no disponible en la informacion | Google |
| Gemma 4 E4B | 8B / 4.5B efectivos | 128K | Si (~150M) | no disponible en la informacion | Google |

En benchmarks del modelo base, el 31B supera al 26B A4B en unos 3 puntos en MMMU Pro y MMLU Pro y en 22 puntos en MRCR v2 128K, a cambio de requerir mas memoria al activar los 30.7B parametros. El E4B es sensiblemente inferior en vision y razonamiento (52.6% frente a 73.8% en MMMU Pro) pero esta pensado para despliegue en el borde. No se dispone de comparativas con otros modelos especializados en energia solar.

## Limitaciones y advertencias

- Prototipo experimental: no controla equipamiento real, la bateria comunitaria es un simulador y ninguna comunidad real lo ha probado.
- VQA no evaluada: el autor no puntuo las capacidades de analisis de cielo o paneles, por lo que no hay evidencia de su calidad.
- Riesgo de alucinacion reconocido: las respuestas fundamentadas en herramientas pueden contener cifras incorrectas aunque citen datos de API.
- Sin validacion medida: la perdida de entrenamiento (0.6956) no se compara con validacion, por lo que no indica calidad.
- Metricas propias no fiables: los resultados 8/8, 9/10 y 10/10 no son benchmark publico, no estan retenidos, la mitad Q&A no se califica y el matcher es laxo.
- Idioma: solo ingles, sin soporte documentado de castellano ni otros idiomas.
- Contexto largo no verificado: aunque soporta 256K tokens, el proyecto no ejecuto una evaluacion de contexto largo.
- Licencia MIT: permite uso comercial, pero al derivar de Gemma 4 conviene revisar los terminos del modelo base de Google antes de un despliegue productivo.
- Sin datos de cuantizacion, latencia ni throughput, lo que dificulta planificar un despliegue real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Truthseeker87/solarhive-26b-a4b-merged
- Variante LoRA: https://huggingface.co/Truthseeker87/solarhive-26b-a4b-lora
- Variante E4B para Ollama: https://huggingface.co/Truthseeker87/solarhive-e4b-ollama
- Dataset de ajuste: https://huggingface.co/datasets/Truthseeker87/solarhive-community-solar-multimodal
- Repositorio del proyecto: https://github.com/youshen-lim/the-gemma4-good-hackathon-solarhive
- Notebooks archivados: https://github.com/youshen-lim/the-gemma4-good-hackathon-solarhive/tree/main/archive/final_run
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Paper referenciado (arxiv:2504.18851): https://arxiv.org/abs/2504.18851
- Paper referenciado (arxiv:2512.14982): https://arxiv.org/abs/2512.14982
- Paper referenciado (arxiv:2211.17192): https://arxiv.org/abs/2211.17192
