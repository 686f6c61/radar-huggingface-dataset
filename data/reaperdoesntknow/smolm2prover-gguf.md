# reaperdoesntknow/SMOLM2Prover-GGUF

## Resumen

SMOLM2Prover-GGUF es la distribucion en formato GGUF del modelo SMOLM2Prover, un ajuste fino (SFT) de SmolLM2-CoT-360M orientado a la generacion de demostraciones matematicas, razonamiento paso a paso (chain-of-thought) y logica. Lo desarrolla el usuario reaperdoesntknow bajo la marca Convergent Intelligence LLC: Research Division, y se distribuye con licencia Apache 2.0. Su interes practico es que comprime un modelo de 361,8 millones de parametros a ficheros de 258 MB (Q4_K_M) ejecutables en CPU, lo que permite desplegar razonamiento matematico basico en entornos sin GPU.

El modelo parte de la arquitectura SmolLM2 (LlamaForCausalLM) con 32 capas, dimension de embedding 960 y atencion con query grouping (GQA) de 15 cabezas de consulta y 5 de clave/valor. El contexto declarado es de 8192 tokens. El ajuste se realizo sobre el dataset AI-MO/NuminaMath-1.5, especializado en problemas matematicos con solucion razonada, lo que explica su enfoque hacia proof, calculus y logic.

Es relevante ahora por dos motivos: por un lado, la familia SmolLM2 demuestra que modelos sub-500M pueden ser utiles para tareas acotadas si se especializan; por otro, la publicacion en GGUF con cuantizacion Q4_K_M (5,94 bits por peso) lo hace accesible a portatiles y equipos de gama baja. La model card incluye ademas un marco teorico propio (Discrepancy Calculus) que conviene leer con espiritu critico, ya que no aporta validacion empirica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (familia SmolLM2), transformer decoder-only con GQA |
| Parametros totales | 361.821.120 (361,8 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | F16 (sin cuantizar) y Q4_K_M (Q4_K con fallback Q5_0 y capas criticas Q6_K/Q8_0) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo original en transformers/safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia SmolLM2 con 32 capas, dimension de embedding 960 y atencion con query grouping (15 cabezas Q, 5 cabezas KV), lo que reduce el coste de memoria de la cache KV respecto a atencion multi-cabeza completa. El modelo base es prithivMLmods/SmolLM2-CoT-360M, ya orientado a chain-of-thought, y sobre el se aplico un ajuste supervisado (SFT) con TRL, segun las etiquetas generated_from_trainer, sft y trl.

El dataset de entrenamiento declarado es AI-MO/NuminaMath-1.5, una coleccion de problemas matematicos con soluciones razonadas que cubre algebra, calculo, logica y demostracion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset filtrado, ni si hubo fases de RLHF o DPO posteriores al SFT. La model card menciona un marco teorico propio (Discrepancy Calculus) con conceptos como operador de discrepancia, jump sets y ghost imprinting, pero no aporta detalles reproducibles sobre el proceso de entrenamiento ni metricas que lo respalden.

La innovacion tecnica destacable es la propia cuantizacion Q4_K_M documentada: Q4_K para la mayoria de pesos, Q5_0 como fallback para tensores no divisibles por 256 y Q6_K/Q8_0 en capas criticas, con un resultado de 5,94 bits por peso y una reduccion del 63 por ciento del tamano (692 MB a 258 MB). No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de pensamiento explicitos.

## Capacidades

- Generacion de texto en ingles con enfasis en razonamiento paso a paso (chain-of-thought).
- Resolucion de problemas matematicos: algebra, calculo y aritmetica de nivel escolar y preuniversitario, segun el dataset de entrenamiento.
- Razonamiento logico y construccion de demostraciones sencillas (de ahi el nombre Prover).
- Generacion de explicaciones intermedias antes de la respuesta final, util para auditar el razonamiento.
- Conversacion multi-turno basica (etiqueta conversational), limitada por el tamano del modelo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso con herramientas externas.
- Capacidades multilingues limitadas al ingles; no se declaran otros idiomas.
- No dispone de vision, audio ni modo thinking explicito mas alla del CoT aprendido en el ajuste.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede generar la resolucion paso a paso de un problema de calculo o algebra en ingles, mostrando el razonamiento intermedio, lo que encaja con su entrenamiento sobre NuminaMath-1.5.
- Generacion de ejercicios con solucion: util para crear bancos de problemas resueltos en plataformas educativas, ya que produce tanto el enunciado como la demostracion en un unico flujo.
- Verificacion de pasos en pipelines de correccion automatica: dado un problema y una solucion candidata, el modelo puede generar una traza de razonamiento que un sistema posterior compare con la solucion de referencia.
- Prototipado en CPU sin GPU: con el fichero Q4_K_M de 258 MB se puede desplegar en un portatil o en un contenedor pequeno para pruebas de concepto de razonamiento matematico antes de escalar a modelos mayores.
- Asistente de estudio offline: integrado en Ollama o LM Studio, permite a un usuario practicar problemas de logica y calculo sin conexion y sin coste de API.
- Filtrado y anotacion de datasets matematicos: el modelo puede generar cadenas de razonamiento para problemas sin solucion detallada, que luego se revisan manualmente antes de incorporarse a un corpus de entrenamiento mayor.
- Educacion en entornos con recursos limitados: al caber en 258 MB, es viable en Raspberry Pi o entornos edge donde otros modelos no se pueden cargar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en F16 y unos 0,3 GB en Q4_K_M para los pesos; la cache KV para 8192 tokens anade una cantidad modesta dado el bajo numero de capas KV (5).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; no requiere A100 ni H100. Una RTX 3060 o superior ofrece margen amplio.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas e integradas modernas; tambien en CPU.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (via Modelfile), LM Studio, y el modelo original con transformers. No se documenta soporte especifico para vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (361,8 M de parametros) se espera inferencia en tiempo real en CPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SMOLM2Prover-GGUF | 361,8 M | 8192 | Apache 2.0 | GGUF | Especializado en matematicas y proof, solo ingles |
| SmolLM2-CoT-360M (base) | 361,8 M | no disponible en esta ficha | no disponible | safetensors | Modelo base con CoT; el ajuste anade enfoque matematico |
| SmolLM2-360M-Instruct | 361,8 M | 8192 (segun familia) | Apache 2.0 | safetensors, GGUF | Modelo generalista de instrucciones de Hugging Face; mas amplio pero menos especializado en matematicas |
| Qwen2.5-0.5B-Instruct | ~494 M | 32768 (segun familia) | Apache 2.0 | safetensors, GGUF | Alternativa multilingue con contexto mayor; no especializada en proof |

La comparacion se limita a parametros, contexto y licencia porque no hay datos de benchmarks publicados para SMOLM2Prover en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para produccion en castellano sin un ajuste adicional.
- Con 361,8 M de parametros, la tasa de alucinacion en matematicas y logica puede ser alta en problemas complejos; no se han publicado evaluaciones que la cuantifiquen.
- El contexto de 8192 tokens es limitado para demostraciones largas o conversaciones extensas.
- El ajuste se realizo sobre un unico dataset (NuminaMath-1.5), lo que puede sesgar el modelo hacia el estilo y la distribucion de ese corpus.
- La model card incluye un marco teorico propio (Discrepancy Calculus) sin validacion empirica publicada en la informacion disponible; conviene tratarlo como material de marketing y no como evidencia de calidad.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de SmolLM2 conviene verificar las condiciones del modelo base y del dataset de entrenamiento.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling.
- El repositorio tiene 0 likes y un volumen de descargas moderado (3082), lo que sugiere poca validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-03-08) y la de actualizacion (2026-12-02) deben tomarse como metadatos del repositorio, no como garantia de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/SMOLM2Prover-GGUF
- Modelo original (transformers): https://huggingface.co/reaperdoesntknow/SMOLM2Prover
- Modelo base: https://huggingface.co/prithivMLmods/SmolLM2-CoT-360M
- Dataset de entrenamiento: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus (paper citado en la model card): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale (paper citado): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition (paper citado): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
