# shanewei/pad-qwen3vl-lora-v1-GGUF

## Resumen

pad-qwen3vl-lora-v1-GGUF es la version cuantizada en formato GGUF de un ajuste fino mediante LoRA sobre el modelo multimodal Qwen3-VL-4B-Instruct, desarrollado por el usuario shanewei. El ajuste se ha realizado sobre el conjunto de datos dermatologico PAD-UFES-20 y esta orientado a tareas de clasificacion e investigacion medica sobre imagenes de lesiones cutaneas. El modelo base pertenece a la familia Qwen3-VL de Alibaba, con 4.000 millones de parametros y capacidad de procesamiento conjunto de texto e imagen.

El artefacto publicado contiene unicamente los pesos del modelo de lenguaje cuantizados en Q4_K_M (2,50 GB, 4,95 bits por peso), generados con llama.cpp build b13024. Para la inferencia multimodal es necesario emparejarlo con el proyector de vision (mmproj) correspondiente en formato GGUF, que no se incluye en este repositorio. La inferencia puramente textual funciona de forma directa en llama-cli o LM Studio.

El modelo declara una precision de validacion del 77,5% sobre 111 imagenes, un dato que debe interpretarse con cautela dado el tamano reducido del conjunto de validacion y la ausencia de benchmarks estandar publicados. La licencia es Apache 2.0, heredada del modelo base, aunque el autor restringe explicitamente el uso a investigacion y prohibe su empleo en diagnostico clinico o atencion al paciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), base Qwen3-VL-4B-Instruct con adaptador LoRA |
| Parametros totales | 4.000 millones (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-VL-4B-Instruct, no especificada en la model card) |
| Tipos de cuantizacion | Q4_K_M (4,95 BPW); unico archivo publicado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `pad_qwen3vl_lora_v1_q4_k_m.gguf`); requiere mmproj GGUF para vision |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer multimodal de la familia Qwen3-VL que combina un codificador de vision con un modelo de lenguaje para tareas de comprension de imagen y texto. Sobre esta base se aplico un ajuste fino mediante LoRA, cuyos pesos se han fusionado y posteriormente cuantizado a Q4_K_M con llama.cpp. No se especifican en la model card el rango del adaptador LoRA, la tasa de aprendizaje, el numero de pasos ni la composicion exacta del dataset mas alla de su origen.

El entrenamiento utiliza el conjunto PAD-UFES-20, un dataset dermatologico publico con licencia CC BY 4.0 que contiene imagenes clinicas de lesiones cutaneas con anotaciones diagnosticas. No se documenta si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion adicionales sobre el ajuste supervisado. La unica metrica reportada es una precision de validacion del 77,5% sobre 111 imagenes, sin desglose por clase ni intervalos de confianza.

## Capacidades

- Generacion de texto e inferencia puramente textual directa en llama-cli o LM Studio con el archivo GGUF cuantizado.
- Procesamiento multimodal de imagenes (clasificacion de lesiones cutaneas) siempre que se empareje con el proyector de vision mmproj compatible en formato GGUF.
- Clasificacion dermatologica orientada a las clases del dataset PAD-UFES-20, segun el ajuste fino realizado.
- Capacidades generales heredadas del modelo base Qwen3-VL-4B-Instruct (razonamiento, codigo, matematicas, tool calling), aunque no se garantiza que se conserven intactas tras el ajuste LoRA y la cuantizacion.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio adicional: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en dermatologia asistida por IA: el modelo permite experimentar con clasificacion de lesiones cutaneas sobre el dataset PAD-UFES-20 y comparar arquitecturas multimodales en entornos de laboratorio con recursos limitados.
- Prototipado rapido en local: al ocupar 2,50 GB en Q4_K_M, se puede desplegar en un portatil o estacion de trabajo sin GPU dedicada para validar pipelines de vision-lenguaje antes de escalar a modelos mayores.
- Docencia y formacion: sirve como ejemplo practico de ajuste fino LoRA sobre un modelo multimodal y de cuantizacion GGUF para cursos de machine learning aplicado a imagen medica.
- Evaluacion de tecnicas de cuantizacion: permite medir el impacto de Q4_K_M sobre la precision de un modelo multimodal ajustado, comparando con los pesos sin cuantizar del adaptador original.
- Generacion de descripciones textuales de imagenes dermatologicas: en pipelines de anotacion asistida para investigadores que necesiten preetiquetar grandes volumenes de imagenes antes de la revision humana.
- Integracion en herramientas de escritorio: mediante llama.cpp o LM Studio se puede incorporar a aplicaciones locales de analisis de imagenes medicas con requisitos de privacidad estrictos, sin enviar datos a la nube.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Precision de validacion | 77,5% | 111 imagenes de validacion (PAD-UFES-20) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato reportado es la precision de validacion sobre 111 imagenes, sin comparacion con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para el archivo Q4_K_M; para vision hay que sumar el proyector mmproj GGUF, cuyo tamano no se especifica.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM es suficiente para el modelo de lenguaje; para vision conviene disponer de 8 GB o mas.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien puede ejecutarse en CPU dada la baja huella de memoria.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), LM Studio; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| pad-qwen3vl-lora-v1-GGUF | 4B (base) | no disponible | Apache 2.0 | GGUF Q4_K_M | Ajuste dermatologico, solo investigacion |
| Qwen3-VL-4B-Instruct | 4B | no disponible | Apache 2.0 | safetensors | Modelo base generalista sin ajuste medico |
| Alternativas medicas multimodales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con modelos medicos multimodales especificos de forma rigurosa. La comparacion natural es con el modelo base Qwen3-VL-4B-Instruct, que ofrece capacidades generales sin especializacion dermatologica.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: el autor prohibe explicitamente el uso para diagnostico clinico, consejo medico o atencion al paciente.
- Precision limitada: el 77,5% se calculo sobre solo 111 imagenes, un conjunto demasiado pequeno para extraer conclusiones robustas sobre el rendimiento real.
- Sesgos del dataset: PAD-UFES-20 procede de una poblacion concreta (Brasil) y puede no generalizar a otras demografias, tonos de piel o condiciones de captura.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar descripciones o diagnosticos plausibles pero incorrectos, especialmente fuera de la distribucion de entrenamiento.
- Limitacion multimodal: el archivo GGUF publicado no incluye el proyector de vision; sin el mmproj adecuado, la entrada de imagenes no funciona.
- Impacto de la cuantizacion: Q4_K_M puede degradar la precision respecto a los pesos originales del adaptador, y no se documenta la magnitud de esa perdida.
- Idiomas y contexto: no se especifican los idiomas soportados ni la longitud de contexto efectiva tras el ajuste.
- Ausencia de benchmarks estandar: no hay resultados en MMLU, HumanEval ni otros conjuntos de referencia, lo que dificulta la comparacion objetiva.
- Repositorio con 0 descargas y 1 like: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shanewei/pad-qwen3vl-lora-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset PAD-UFES-20: no disponible enlace directo en la informacion proporcionada
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
