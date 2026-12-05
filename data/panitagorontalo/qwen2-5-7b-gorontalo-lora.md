# panitagorontalo/qwen2.5-7b-gorontalo-lora

## Resumen

El modelo `panitagorontalo/qwen2.5-7b-gorontalo-lora` es un adaptador LoRA de 16 bits desarrollado por Panita Research Gorontalo sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Su objetivo es dotar a un LLM de gran tamano de capacidades de traduccion bidireccional y razonamiento morfologico entre el indonesio y el gorontalo (bahasa Hulontalo), una lengua regional de la isla de Sulawesi con recursos digitales muy limitados. La relevancia del proyecto reside en su enfoque de preservacion linguistica mediante NLP: en lugar de entrenar un modelo desde cero, aprovecha el conocimiento del indonesio del modelo base y lo especializa con datos derivados de dos diccionarios academicos.

El adaptador se entrena sobre un corpus multi-tarea de 130.499 muestras de instrucciones (Multi-Task SFT v6) construido a partir del *Kamus Bahasa Gorontalo–Indonesia* (2001) y el *Kamus Bahasa Indonesia–Gorontalo* (1987), ambas obras del profesor Mansoer Pateda. La version v6 incorpora cuatro estrategias linguisticas explicitas: un motor morfologico de prefijos, infijos y sufijos con reglas morfofonemicas; reglas de fonologizacion de prestamos del indonesio; descomposicion semantica con morfemas direccionales (mayi, mao, mola, mota); y un puente de sinonimos del KBBI con distincion de registro formal e informal.

El modelo se distribuye como adaptador PEFT (no como pesos completos), con un tamano de repositorio de 1,3 GB, licencia Apache 2.0 y soporte para los idiomas indonesio (id) y gorontalo (gor). Es un caso de uso especializado en traduccion y morfologia, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 7,6 mil millones (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en bfloat16 de 16 bits) |
| Idiomas soportados | indonesio (id), gorontalo (gor) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA (r) | 32 |
| lora_alpha | 64 |
| Precisión del adaptador | bfloat16 (16 bits) |
| Tamano del repositorio | 1,3 GB |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Libreria | peft / transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7,6 mil millones de parametros. El entrenamiento se realiza mediante LoRA con rango 32 y alpha 64 en precision bfloat16, lo que permite especializar el modelo sin modificar los pesos originales. El corpus de entrenamiento (Multi-Task SFT v6) contiene 130.499 muestras distribuidas en tareas de lexico (28.727 por direccion), traduccion de frases (20.479 por direccion en ejaño 2001, 11.395 para ejaño 1987), morfologia (9.302 muestras que cubren 31 prefijos, infijos `-um-`, `-il-`, `-im-`, sufijos `-lo`, `-a`, `-i`, y reglas de mutacion consonántica), adaptacion de prestamos (1.556 tareas), descomposicion semantica con morfemas direccionales (699 muestras) y expansion de sinonimos del KBBI (9.135 muestras).

La innovacion tecnica principal es el diseno de las cuatro "siasat" linguisticas (estrategias A-D) que estructuran el dataset: un motor morfologico productivo, reglas de fonologizacion de prestamos del indonesio al gorontalo, parafrasis analitica con morfemas de direccion, y distincion de registro (formal vs. informal) con puente de sinonimos. No se especifica en la informacion disponible si se aplico RLHF o DPO; el entrenamiento se describe como SFT multi-tarea.

## Capacidades

- Traduccion bidireccional indonesio-gorontalo y gorontalo-indonesio, incluyendo variantes ortograficas de 1987 y 2001.
- Razonamiento morfologico: derivacion de palabras mediante prefijos, infijos y sufijos, con reglas de morfofonemica (mutacion de consonantes iniciales y cambio vocalico final).
- Adaptacion de prestamos del indonesio moderno al gorontalo mediante reglas de fonologizacion (terminaciones vocalicas abiertas).
- Descomposicion semantica de verbos direccionales usando morfemas `mayi`, `mao`, `mola`, `mota`.
- Consulta lexica bidireccional (busqueda de vocabulario y significados).
- Distincion de registro: formas informales (`wau`/`yio`) frente a formales (`wa:tiya`/`ito`).
- Generacion de texto conversacional en indonesio y gorontalo (heredada del modelo base).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Traduccion de documentos oficiales y administrativos del indonesio al gorontalo: el adaptador puede traducir frases completas con SacreBLEU de 32,86 en direccion ID→GOR, util para señaletica, formularios y comunicaciones publicas en la region de Gorontalo.
- Digitalizacion y preservacion de textos historicos en ejaño de 1987: la tarea especifica `translate_gor1987_to_id` (SacreBLEU 27,68) permite convertir textos antiguos a indonesio moderno para su catalogacion en archivos digitales.
- Herramienta educativa de aprendizaje de lengua: el modelo responde consultas lexicas y explica derivaciones morfologicas (31 prefijos, infijos y sufijos), adecuado para materiales didacticos de escuelas locales.
- Asistencia a traductores humanos: como generador de borradores con descomposicion semantica y distincion de registro, el traductor puede revisar y ajustar la salida en lugar de partir de cero.
- Normalizacion de prestamos linguisticos: la estrategia B permite adaptar terminos modernos del indonesio (tecnologia, administracion) al gorontalo con reglas fonologicas consistentes, util en neologia y terminologia.
- Chatbot de atencion ciudadana bilinguee: desplegado como adaptador sobre Qwen2.5-7B-Instruct, puede gestionar conversaciones multi-turno en indonesio y gorontalo para servicios publicos locales, con la ventaja de que el modelo base aporta fluidez conversacional.
- Investigacion linguistica computacional: el corpus y las metricas publicadas permiten reproducir experimentos de traduccion de bajos recursos y comparar estrategias morfologicas en lenguas austronesias.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) sobre el conjunto Clean Test v6 del corpus `panitagorontalo/gorontalo-indonesia-parallel`:

| Tarea | Metrica | Valor |
|---|---|---|
| Traduccion ID → GOR | SacreBLEU | 32,86 |
| Traduccion ID → GOR | chrF++ | 51,60 |
| Traduccion GOR (2001) → ID | SacreBLEU | 25,27 |
| Traduccion GOR (2001) → ID | chrF++ | 50,50 |
| Traduccion GOR (1987) → ID | SacreBLEU | 27,68 |
| Traduccion GOR (1987) → ID | chrF++ | 52,77 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 1,3 GB, pero requiere cargar el modelo base Qwen2.5-7B-Instruct completo para la inferencia.
- VRAM estimada para inferencia en bfloat16: aproximadamente 15-16 GB (7,6 mil millones de parametros a 2 bytes por parametro, mas overhead de activaciones y cache KV).
- En cuantizacion de 8 bits: aproximadamente 8-9 GB de VRAM.
- En cuantizacion de 4 bits (GPTQ/AWQ/GGUF): aproximadamente 5-6 GB de VRAM, lo que permite ejecucion en GPUs de consumo como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090.
- GPU recomendadas: A100 40/80 GB, H100 para despliegue en produccion; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Opciones de despliegue: transformers + PEFT (carga directa del adaptador), vLLM (soporte de adaptadores LoRA), TGI, llama.cpp/Ollama (requiere fusionar el adaptador con el modelo base y convertir a GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de traduccion indonesio-gorontalo en la documentacion proporcionada. Como referencia estructural, se compara con el modelo base y con alternativas genericas de traduccion de bajos recursos:

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| qwen2.5-7b-gorontalo-lora | 7,6 B (LoRA r=32) | no disponible | Traduccion y morfologia ID↔GOR | Apache 2.0 |
| Qwen2.5-7B-Instruct (base) | 7,6 B | no disponible en la informacion | LLM generalista multilinguee | Apache 2.0 |
| NLLB-200 (Meta) | 600 M – 54 B | 512 tokens | Traduccion multilinguee (200 lenguas) | CC-BY-NC 4.0 |
| mT5-base (Google) | 580 M | 512 tokens | Traduccion y NLP multilinguee | Apache 2.0 |

La comparacion con NLLB y mT5 es estructural: ninguno de los dos incluye el gorontalo entre sus lenguas de entrenamiento declaradas en la informacion disponible, por lo que el adaptador de Panita Research cubre un hueco que estos modelos genericos no abordan.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`); deben tomarse con cautela hasta su reproduccion independiente.
- El modelo es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar Qwen2.5-7B-Instruct, lo que incrementa los requisitos de almacenamiento y VRAM.
- El corpus de entrenamiento proviene de dos diccionarios academicos (1987 y 2001), lo que puede introducir sesgos de cobertura lexica y de registro propios de esas obras.
- La calidad en ejaño de 1987 es inferior a la de 2001 (SacreBLEU 27,68 frente a 25,27 en direccion GOR→ID), y la direccion GOR→ID rinde peor que ID→GOR en general.
- Riesgo de alucinacion en terminos ausentes del corpus: el modelo puede generar traducciones plausibles pero incorrectas para vocabulario no cubierto.
- El soporte de tool calling, agentes y contexto largo no esta documentado en la informacion disponible; no debe asumirse su funcionamiento en produccion.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el modelo base Qwen2.5-7B-Instruct tiene su propia licencia que debe verificarse por separado.
- El modelo esta especializado en indonesio y gorontalo; su rendimiento en castellano u otras lenguas no esta garantizado y probablemente sea deficiente para tareas especializadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/panitagorontalo/qwen2.5-7b-gorontalo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Space de demostracion (traductor y diccionario): https://huggingface.co/spaces/panitagorontalo/penerjemah-bahasa-gorontalo
- Notebook tutorial (Google Colab): https://huggingface.co/panitagorontalo/qwen2.5-7b-gorontalo-lora/blob/main/Tutorial_Penerjemah_AI_Bahasa_Gorontalo_Panita_Research.ipynb
- Paper tecnico v6 (indonesio, PDF): https://huggingface.co/panitagorontalo/qwen2.5-7b-gorontalo-lora/blob/main/paper/paper_id.pdf
- Technical paper v6 (ingles, PDF): https://huggingface.co/panitagorontalo/qwen2.5-7b-gorontalo-lora/blob/main/paper/paper_en.pdf
- Dataset de traduccion paralela: https://huggingface.co/datasets/panitagorontalo/gorontalo-indonesia-parallel
