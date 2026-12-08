# NovaeonStudio/Occamy-1.0-oQ8-fp16-mtp

## Resumen

Occamy-1.0 oQ8-fp16-mtp es una cuantización de 8 bits del modelo Accio-Lab/occamy-1.0, un MoE de tipo super-agentic orientado a uso de herramientas, desarrollado por Accio-Lab y empaquetado por Novaeon.Studio para Apple Silicon. Se trata de un modelo de 35 951 822 704 parámetros totales (35B) con aproximadamente 3B de parámetros activos por token, arquitectura de la familia Qwen3.5/3.6 con 256 expertos (8 enrutados más 1 compartido) y 40 capas, además de un codificador de visión que se preserva intacto en esta build.

El modelo resuelve el problema de ejecutar agentes locales con fiabilidad en tool calling y function calling sobre hardware de Apple, en formato nativo de MLX mediante el motor oMLX. La cuantización oQ8 emplea grupo de tamaño 64 con escalas en float16 y pesos no cuantizados en fp16, lo que da un rango efectivo de 6,8 a 8,6 bits por peso y unos 38 GB en disco. Incluye además el cabezal MTP (multi-token prediction) experimental del modelo oficial, aunque en esta build queda inerte bajo oQ8.

Es relevante ahora porque ofrece una alternativa documentada y reproducible para quien compara opciones de clase 35B-A3B en Mac: el autor publica un perfil de serving óptimo medido empíricamente (ANE-prefill más TurboQuant-KV) y cifras de rendimiento reales sobre un M5 Max de 128 GB, en lugar de un volcado genérico de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de la familia Qwen3.5/3.6 más codificador de visión; 256 expertos (8 enrutados + 1 compartido), 40 capas |
| Parametros totales | 35 951 822 704 (35B) |
| Parametros activos | aproximadamente 3B por token (35B-A3B) |
| Longitud de contexto | 262 144 nativo; 131 072 en SFT |
| Tipos de cuantizacion | oQ8 (8 bits casi uniforme, router en fp16), grupo de tamaño 64, escalas y pesos no cuantizados en float16; 6,8-8,6 bpw efectivos |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, librería mlx (oMLX); aproximadamente 38 GB en disco, repo de 40,3 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen3.5/3.6, con 40 capas y 256 expertos de los cuales se activan 8 enrutados más 1 compartido por token, lo que resulta en unos 3B de parámetros activos sobre 35B totales. Incorpora un codificador de visión que convierte al modelo en multimodal (texto e imagen a texto). El autor de esta build indica que el cabezal MTP oficial (occamy-1.0-MTP) se ha injertado bajo el espacio de nombres language_model.mtp, aunque su efecto es inerte bajo la cuantización oQ8.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La cuantización se realizó con oMLX sobre los pesos originales, preservando el router en fp16 y manteniendo el codificador de visión intacto. La innovación destacable de esta build es el perfil de serving medido empíricamente: prefill en ANE (con asistencia dual-ANE, GDN y CPU), TurboQuant-KV a 8 bits para sostener el decode en contexto largo y desactivación del MTP por su falta de aceleración bajo oQ8.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Capacidades de visión: entrada de imagen y texto, salida de texto (pipeline image-text-to-text).
- Tool calling y function calling con alta fiabilidad: selección de herramienta, llamadas en paralelo, cadenas secuenciales de herramientas y fidelidad de argumentos.
- Comportamiento agéntico multi-paso, con abstención correcta cuando no se necesita herramienta y sin invención de herramientas inexistentes.
- Seguimiento de instrucciones verificable: IFEval medido localmente en 84,58 de media con thinking desactivado.
- Capacidades multilingües limitadas al inglés según la model card.
- Cabezal MTP experimental incluido, aunque inerte en esta cuantización.

## Casos de uso

- Agentes locales en Mac para automatización de tareas: el modelo puede encadenar herramientas de forma secuencial y en paralelo con argumentos fieles, lo que permite construir flujos de trabajo que consultan APIs, leen ficheros y ejecutan acciones sobre el sistema sin salir del equipo.
- Asistente de programación con acceso a herramientas: integrado en un IDE o CLI mediante function calling, puede invocar compiladores, linters y ejecutores de tests, y razonar sobre los resultados en varios pasos.
- Procesamiento de documentos con imagen: gracias al codificador de visión preservado, puede recibir capturas, diagramas o páginas escaneadas junto con instrucciones de texto y extraer información estructurada.
- Automatización de atención al cliente con contexto largo: su ventana nativa de 262 144 tokens permite mantener conversaciones extensas o procesar historiales completos de tickets sin truncar.
- Extracción y validación de datos estructurados: con tool calling puede rellenar esquemas JSON, validar campos contra herramientas externas y abstenerse cuando la información no está disponible, reduciendo alucinaciones en pipelines de datos.
- Evaluación y comparación de modelos en Apple Silicon: al publicarse con un perfil de serving óptimo y cifras de throughput por contexto, sirve como referencia reproducible para medir alternativas de la clase 35B-A3B en MLX.
- Prototipado de asistentes multimodales en local: útil para investigadores que necesitan un modelo con visión y herramientas ejecutándose íntegramente en un M5 Max de 128 GB, sin depender de servicios en la nube.

## Benchmarks y rendimiento

Rendimiento de decode medido por el autor sobre Apple M5 Max de 128 GB con oMLX y el perfil óptimo:

| Contexto de prompt | ~0 | ~3,9k | ~7,9k | ~15,9k | ~31,9k | ~64,7k |
|---|---|---|---|---|---|---|
| Decode (tok/s) | 92 | 86 | 82 | 76 | 58 | 43 |
| TTFT (s) | 0,29 | 0,92 | 0,80 | 5,0 | 1,6 | 49 |

La carga en frío se sitúa en 18-36 s para los 39 GB de pesos. El pico de TTFT a 15,9k y 64,7k corresponde a la primera compilación de prefill grande; el prefill en régimen estacionario es rápido.

| Benchmark | Resultado |
|---|---|
| IFEval prompt-strict | 79,67 |
| IFEval prompt-loose | 83,36 |
| IFEval inst-strict | 86,21 |
| IFEval inst-loose | 89,09 |
| IFEval media | 84,58 |
| Sonda agéntica interna (6 pruebas) | 6/6 |

El IFEval se midió con thinking desactivado y el verificador oficial sobre 541 prompts y 834 instrucciones. La model card del modelo base reporta IFEval 91,53; la diferencia refleja la cuantización a 8 bits y la configuración de evaluación sin cadena de pensamiento. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de la tabla pública de tool-use de Accio-Lab con cifras numéricas.

## Requisitos de hardware

- VRAM o memoria unificada: aproximadamente 38-39 GB de pesos en disco; con overhead de KV y runtime conviene disponer de 48 GB o más de memoria unificada.
- Hardware de referencia: Apple M5 Max con 128 GB, donde se midieron todos los benchmarks.
- GPU recomendadas: el formato es MLX, por lo que el destino natural son chips de Apple Silicon (M-series). Para CUDA haría falta reconvertir los pesos a otro formato, no disponible en esta build.
- Cabe en GPU de consumo: en Apple Silicon, sí en configuraciones con memoria unificada suficiente (48 GB o más recomendable); no está pensado para GPUs de consumo NVIDIA en este formato.
- Opciones de despliegue: oMLX (motor VLM para MLX). Otros motores como vLLM, llama.cpp, Ollama o TGI no se mencionan como compatibles con estos pesos.
- Latencia y throughput: 92 tok/s de decode a contexto cero y 43 tok/s a 64,7k tokens; TTFT de 0,29 s a contexto cero. Carga en frío de 18-36 s.
- Perfil óptimo documentado: qwen35_ane_prefill_enabled=true, dual-ANE y GDN activos, turboquant_kv_enabled=true con 8 bits, qwen35_oq_a8_enabled=false, mtp_enabled=false y moe_expert_offload_enabled=false.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Occamy-1.0 oQ8-fp16-mtp (esta build) | 35B totales, ~3B activos | 262 144 | apache-2.0 | Hugging Face, formato MLX | IFEval 84,58 medido; 6/6 en sonda agéntica propia; 92 tok/s en M5 Max |
| Accio-Lab/occamy-1.0 (base) | 35B totales, ~3B activos | 262 144 | apache-2.0 | Hugging Face | IFEval 91,53 reportado en la model card; pesos sin cuantizar |
| Qwen3.6-35B-A3B (referencia del autor) | 35B totales, ~3B activos | no disponible | no disponible | no disponible | Usado como punto de referencia de la clase 35B-A3B; sonda agéntica interna 5/6 en el asiento retirado del autor |

No se dispone en la información proporcionada de datos comparativos adicionales de benchmarks públicos frente a otras alternativas de la misma clase.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Pérdida de fidelidad por cuantización: el IFEval baja de 91,53 en el base a 84,58 en esta build de 8 bits, una diferencia atribuible a la cuantización y a la evaluación sin thinking.
- El cabezal MTP incluido es inerte bajo oQ8; activarlo solo añade cómputo de borrador desperdiciado.
- Riesgo de alucinación inherente a los modelos generativos; la sonda agéntica mide abstención y no invención de herramientas, pero no cubre todos los dominios.
- Sesgos: no se documentan en la información disponible análisis de sesgos del modelo base ni de esta cuantización.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales, no detalladas aquí.
- Formato específico para Apple Silicon (MLX); no es directamente desplegable en stacks CUDA sin conversión previa.
- La build procede de un tercero (Novaeon.Studio) y no del desarrollador original; los benchmarks publicados son mediciones del autor de la cuantización, no evaluaciones independientes.
- El modelo fue retirado como asiento principal de la flota del autor en favor de un distill más rápido, lo que sugiere que existen alternativas de mayor velocidad en la misma clase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NovaeonStudio/Occamy-1.0-oQ8-fp16-mtp
- Modelo base: https://huggingface.co/Accio-Lab/occamy-1.0
- Motor oMLX: https://github.com/jundot/omlx
- Sitio del autor de la build: https://novaeon.studio/
- Paper referenciado en los tags: arxiv:2609.11977 (no se dispone de URL verificada en la información proporcionada)
