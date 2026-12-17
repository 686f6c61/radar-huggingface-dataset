# Polygl0t/Pilea-0.6B-Base

## Resumen

Pilea-0.6B-Base es un modelo de lenguaje de tipo base (sin ajuste fino instructivo) desarrollado por Polygl0t, orientado principalmente al aleman y, de forma secundaria, al ingles. Se trata de un transformer autoregresivo de arquitectura Llama con 670.127.616 parametros totales (aproximadamente 0,6B), entrenado desde cero sobre un corpus propio llamado GigaWort v1 combinado con datasets publicos de alta calidad como FineWeb-Edu, FineMath, InfiMM-WebMath-40B y StarCoderData.

Su relevancia radica en ser un modelo pequeno y de licencia Apache 2.0 especializado en aleman, un idioma tradicionalmente infrarrepresentado en los modelos abiertos de gran tamano. Al ser un modelo base, no incorpora alineamiento instructivo ni soporte de chat: su proposito es servir como punto de partida para ajuste fino (SFT, DPO, RLHF) o para investigacion en modelado de lenguaje en aleman con requisitos de computo reducidos.

El modelo fue entrenado en Alemania sobre hardware NVIDIA GH200, con unas emisiones declaradas de 1.085.197 kg de CO2 equivalente segun CodeCarbon. El repositorio ocupa 79,1 GB, lo que sugiere la presencia de multiples checkpoints o artefactos de entrenamiento ademas de los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo tipo Llama (familia llama en transformers) |
| Parametros totales | 670.127.616 (aproximadamente 0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ/GPTQ no declaradas) |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama estandar (transformer decoder-only con atencion causal y normalizacion RMSNorm), con aproximadamente 670 millones de parametros. No se han publicado detalles sobre el numero exacto de capas, dimensiones ocultas, cabezas de atencion ni sobre la longitud de contexto de entrenamiento.

El preentrenamiento se realizo sobre una mezcla de datos que incluye el corpus propietario Polygl0t/gigawort-v1 (orientado al aleman), FineWeb-Edu (texto educativo en ingles), FineMath e InfiMM-WebMath-40B (matematicas), y bigcode/starcoderdata (codigo). No se indica el numero total de tokens procesados ni la composicion porcentual de cada fuente. No consta que se haya aplicado RLHF, DPO ni ningun tipo de ajuste por preferencias, coherente con su condicion de modelo base. El entrenamiento se llevo a cabo en Alemania sobre NVIDIA GH200.

## Capacidades

- Generacion de texto autoregresiva en aleman e ingles (modelo base, sin formato instructivo).
- Continuacion de texto y few-shot prompting mediante ejemplos en el contexto.
- Capacidades emergentes de razonamiento y conocimiento general limitadas por el tamano (0,6B), evaluadas en benchmarks alemanes como HellaSwag, ARC-Challenge, XNLI o Global-MMLU.
- Cierta competencia en matematicas y codigo derivada de los datasets FineMath, InfiMM-WebMath-40B y StarCoderData, aunque sin evaluacion publicada en esas areas.
- No dispone de soporte nativo de tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No dispone de capacidades de vision, audio ni multimodalidad.
- No dispone de plantilla de chat ni alineamiento conversacional.

## Casos de uso

- Ajuste fino supervisado (SFT) para aleman: al ser un modelo base Apache 2.0 de 0,6B, es adecuado como inicializacion para entrenar asistentes o clasificadores especializados en aleman con un solo GPU de gama alta o media.
- Investigacion academica en modelado de lenguaje aleman: permite reproducir experimentos de preentrenamiento, tokenizacion o tecnicas de adaptacion (LoRA, QLoRA) con coste computacional bajo.
- Generacion de texto y continuacion en aplicaciones de bajo coste: util para autocompletado, redaccion asistida o generacion de borradores en aleman en entornos con recursos limitados.
- Destilacion de conocimiento: puede emplearse como modelo alumno en pipelines de destilacion desde modelos mayores, aprovechando su licencia permisiva y su sesgo hacia el aleman.
- Evaluacion comparativa de tecnicas de entrenamiento: su tamano (0,6B) y su mezcla de datos documentada permiten usarlo como banco de pruebas para estudiar el efecto de datos alemanes frente a ingleses.
- Base para modelos especializados de dominio: partiendo del modelo base, se puede adaptar a dominios concretos (legal, medico, tecnico) en aleman mediante ajuste fino con datasets reducidos.
- Experimentacion con cuantizacion: los pesos safetensors pueden convertirse a GGUF o formatos de 4/8 bits para desplegar el modelo en CPU o GPU de consumo, aunque el autor no publica cuantizaciones oficiales.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Configuracion | Metrica | Valor |
|---|---|---|---|
| HellaSwag (DE) | 10-shot, validation | acc_norm | 50,30 |
| LAMBADA (DE) | 5-shot, test | acc | 30,58 |
| ARC-Challenge (DE) | 25-shot, test | acc_norm | 33,22 |
| Winogrande (DE) | 5-shot, validation | acc | 67,48 |
| GlobalPIQA (DE) | 5-shot, test | acc_norm | 81,00 |
| XNLI (DE) | 0-shot, validation | acc | 47,75 |
| GermanQuAD | 3-shot, test | F1 | 48,23 |
| German Language Proficiency | 0-shot, train | acc_norm | 92,67 |
| Global-MMLU (DE) | 5-shot, test | acc | 26,50 |
| INCLUDE (DE) | 0-shot, test | acc | 23,74 |
| Belebele (DE) | 0-shot, test | acc_norm | 25,00 |
| PAWS-X (DE) | 0-shot, test | acc | 50,85 |

Los resultados son coherentes con un modelo base de 0,6B: buenos en tareas de fluidez y comprension superficial en aleman (German Language Proficiency, GlobalPIQA, Winogrande) y debiles en conocimiento factual y razonamiento complejo (Global-MMLU, INCLUDE, Belebele). No se han publicado resultados de benchmarks en la informacion disponible para tareas de codigo, matematicas o ingles.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,4 GB para los pesos, mas overhead de activaciones y cache KV (tipicamente 2-3 GB en total segun longitud de contexto).
- VRAM estimada en cuantizacion 8 bits: en torno a 0,7-1 GB; en 4 bits: en torno a 0,4-0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100, H100 o GH200 son mas que suficientes. Cabe holgadamente en GPU de consumo.
- Tambien es viable en CPU mediante llama.cpp u Ollama tras convertir los pesos a GGUF, aunque el autor no publica cuantizaciones oficiales.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (etiqueta tgi en la model card), vLLM, llama.cpp y Ollama tras conversion. El modelo es compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles. Por el tamano (0,6B), en una RTX 4090 se espera un throughput de cientos a miles de tokens por segundo en batching, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Pilea-0.6B-Base | 0,67B | No disponible | de, en | Apache 2.0 | Base, especializado en aleman |
| Qwen2.5-0.5B | 0,49B | 32K | Multi (incluye de, en) | Apache 2.0 | Base e instruct, multilingue |
| SmolLM2-360M | 0,36B | 8K | en (principalmente) | Apache 2.0 | Base e instruct, orientado a ingles |
| Llama-3.2-1B | 1,24B | 128K | Multi (incluye de, en) | Llama 3.2 Community | Base e instruct, mayor contexto |
| GEITje 7B / LeoLM 7B | 7B | 4K-8K | de, en | Permisiva (LeoLM) | Modelos alemanes de mayor tamano |

No se dispone de comparativas directas publicadas por el autor frente a estos modelos. La ventaja principal de Pilea-0.6B-Base es su licencia Apache 2.0 combinada con un enfoque especifico en aleman y un tamano muy reducido, mientras que su desventaja es la ausencia de contexto declarado y de resultados en benchmarks en ingles o de codigo.

## Limitaciones y advertencias

- Es un modelo base sin ajuste instructivo: no responde a instrucciones de forma fiable y no debe usarse directamente como asistente conversacional.
- Riesgo elevado de alucinacion y de generar texto incoherente en tareas de conocimiento factual, como reflejan los resultados bajos en Global-MMLU (26,50) e INCLUDE (23,74).
- Capacidad limitada por el tamano (0,6B): razonamiento multi-paso, matematicas complejas y codigo en produccion quedan fuera de su alcance sin ajuste fino.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con entradas largas.
- El sesgo del entrenamiento hacia el aleman puede degradar el rendimiento en ingles frente a modelos multilingues de tamano similar.
- No se han publicado evaluaciones independientes; todos los benchmarks proceden del autor y figuran como no verificados.
- La licencia Apache 2.0 permite uso comercial sin restricciones significativas, pero al ser un modelo base los riesgos de salida recaen en quien lo despliega.
- El repositorio ocupa 79,1 GB, muy por encima del tamano de los pesos finales, lo que puede indicar checkpoints intermedios o artefactos de entrenamiento que conviene revisar antes de descargar.
- El modelo tiene un numero muy bajo de descargas (2) y likes (0) en el momento de la consulta, por lo que la comunidad y el soporte son practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/Polygl0t/Pilea-0.6B-Base
- Dataset GigaWort v1: https://huggingface.co/datasets/Polygl0t/gigawort-v1
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- InfiMM-WebMath-40B: https://huggingface.co/datasets/Infi-MM/InfiMM-WebMath-40B
- StarCoderData: https://huggingface.co/datasets/bigcode/starcoderdata
- Fork de lm-evaluation-harness usado por el autor: https://github.com/Polygl0t/lm-evaluation-harness/tree/polyglot_harness_german
