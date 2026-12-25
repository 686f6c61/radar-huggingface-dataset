# Xylolabs/NVIDIA-Nemotron-3.5-Decision-8B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-GGUF es la version cuantizada en formato GGUF del modelo nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16, publicada por Xylolabs el 20 de diciembre de 2026. Se trata de un modelo de 8.489.553.920 parametros (8,49 B) pensado especificamente para tareas de decision: recibe texto o peticiones JSON y devuelve decisiones en JSON, probabilidades y puntuaciones, en lugar de generar texto libre conversacional.

El modelo base emplea una arquitectura Ministral 3 de tipo transformer denso con atencion bidireccional, soporta hasta 131.072 tokens de entrada (128K) por lectura e incluye todos los elementos de la peticion (estado, instrucciones, opciones candidatas y tokens de plantilla) dentro de ese limite. La inferencia se realiza en un unico pase hacia delante por lectura y, por defecto, cada pregunta tiene su propia lectura.

La relevancia de esta publicacion radica en que permite ejecutar el modelo de decision de NVIDIA en entornos locales y en hardware de consumo mediante llama.cpp, con un conjunto amplio de cuantizaciones (de Q8_0 a Q3_K_M) que cubren desde 9,03 GB hasta 4,24 GB de peso en disco. El repositorio incluye mediciones de divergencia KL frente a BF16 para cada cuantizacion, lo que facilita elegir el compromiso entre tamano y fidelidad. La licencia es OpenMDW-1.1, la misma que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral 3 dense Transformer con atencion bidireccional |
| Parametros totales | 8.489.553.920 (8,49 B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) por lectura, incluyendo estado, instrucciones, opciones candidatas y tokens de plantilla |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS y Q3_K_M (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (base original en BF16) |
| Precision original | BFloat16 (BF16) |
| Entradas / salidas | Texto o peticiones JSON / decisiones JSON, probabilidades y puntuaciones |
| Inferencia | Un forward pass por lectura; por defecto una lectura por pregunta |
| Tamano del repositorio | 47,7 GB |
| Despliegue nativo (modelo base) | GPU NVIDIA Ampere o superiores (compute capability 8.0+) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso basado en Ministral 3 con atencion bidireccional, diseñado para clasificar o decidir sobre opciones candidatas en una sola pasada. A diferencia de un modelo conversacional, la tarea es leer un contexto completo (estado actual, instrucciones y conjunto de opciones) y emitir una decision estructurada en JSON junto con probabilidades y puntuaciones por opcion. El limite de 131.072 tokens se aplica a todos los diseños de atencion e incluye la totalidad de la entrada de la lectura.

La version GGUF distribuida por Xylolabs se ha generado mediante cuantizacion con matriz de importancia (imatrix), a partir de los pesos BF16 del commit cb83b363e8 del repositorio original de NVIDIA. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO u otras. La model card del modelo base no aporta datos sobre entrenamiento en el extracto disponible.

## Capacidades

- Decisiones estructuradas: emite decisiones en JSON, junto con probabilidades y puntuaciones por opcion candidata, en lugar de texto libre.
- Entrada de contexto largo: admite hasta 131.072 tokens por lectura, suficiente para incluir estado completo, instrucciones extensas y muchas opciones.
- Procesamiento batch por pregunta: cada pregunta se evalua en una lectura independiente; el modelo puede comparar multiples opciones en un mismo forward pass.
- Formato de doble via: acepta tanto texto plano como peticiones JSON.
- Orientacion a agentes y pipelines: la model card indica compatibilidad con endpoints y ofrece un quickstart para agentes basados en llama.cpp.
- Capacidades conversacionales basicas: el tag de pipeline es text-generation/conversational, aunque el uso previsto es de decision.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio y tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Enrutamiento de peticiones en agentes: el modelo lee el estado y las instrucciones del agente junto con una lista de herramientas o acciones candidatas, y devuelve en una sola lectura la decision en JSON con su probabilidad. Su contexto de 128K permite incluir historiales largos de conversacion y muchas opciones en una misma entrada.
- Clasificacion de tickets y correos: dado un texto y un conjunto de etiquetas, el modelo devuelve la etiqueta mas probable y su puntuacion; la salida JSON permite integrarlo directamente en un pipeline de triaje sin postprocesado complejo.
- Moderacion y revision de contenidos: con las politicas completas en el contexto y las categorias de riesgo como opciones candidatas, el modelo produce una decision con probabilidad por categoria, util para sistemas de moderacion automatizados.
- Seleccion de candidatos en procesos de ranking: en tareas donde hay que elegir entre multiples respuestas o documentos, el modelo puntua las opciones en un unico forward pass gracias a la atencion bidireccional y al contexto de 128K.
- Automatizacion de decisiones en flujos empresariales: aprobacion o rechazo de solicitudes segun reglas e instrucciones incluidas en el prompt; la salida con probabilidades permite fijar umbrales de confianza y derivar a revision humana los casos dudosos.
- Evaluacion de calidad en pipelines de datos: comparar opciones o rutas de procesamiento (por ejemplo, distintas salidas de un generador) y elegir la mejor con una decision estructurada y probabilidades.
- Ejecucion local con llama.cpp: la cuantizacion Q4_K_M (5,21 GB) o IQ4_XS (4,95 GB) permite usar el modelo en portatiles o workstations con GPU de consumo, con metricas de fidelidad frente a BF16 publicadas por cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. La model card de la version GGUF si publica mediciones de fidelidad frente al modelo BF16 (divergencia KL y acuerdo Top-1) realizadas con llama.cpp (build b13270, -ngl 99):

| Cuantizacion | Archivo | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | NVIDIA-Nemotron-3.5-Decision-8B-Q8_0.gguf | 9,03 GB | 0,00216 | 0,00087 | 0,00333 | 0,00212 | 99,38 % |
| Q6_K | NVIDIA-Nemotron-3.5-Decision-8B-Q6_K.gguf | 6,97 GB | 0,00388 | 0,00305 | 0,01372 | 0,00689 | 98,69 % |
| Q5_K_M | NVIDIA-Nemotron-3.5-Decision-8B-Q5_K_M.gguf | 6,24 GB | 0,00743 | 0,00695 | 0,01599 | 0,01013 | 98,66 % |
| Q5_K_S | NVIDIA-Nemotron-3.5-Decision-8B-Q5_K_S.gguf | 5,92 GB | 0,00979 | 0,00981 | 0,02226 | 0,01396 | 98,08 % |
| Q4_K_M | NVIDIA-Nemotron-3.5-Decision-8B-Q4_K_M.gguf | 5,21 GB | 0,01285 | 0,01332 | 0,02496 | 0,01704 | 97,68 % |
| Q4_K_S | NVIDIA-Nemotron-3.5-Decision-8B-Q4_K_S.gguf | 5,17 GB | 0,01529 | 0,01471 | 0,02729 | 0,01910 | 97,68 % |
| IQ4_XS | NVIDIA-Nemotron-3.5-Decision-8B-IQ4_XS.gguf | 4,95 GB | 0,02511 | 0,03225 | 0,06525 | 0,04087 | 96,43 % |
| Q3_K_M | NVIDIA-Nemotron-3.5-Decision-8B-Q3_K_M.gguf | 4,24 GB | 0,08824 | 0,06312 | 0,14716 | 0,09951 | 94,87 % |

Las cuantizaciones IQ4_XS y Q3_K_M se recomiendan para entornos con memoria limitada (por debajo de 4,5 bpw).

## Requisitos de hardware

- VRAM estimada para inferencia: el peso del archivo es el minimo imprescindible; con overhead de contexto KV se recomienda margen adicional. Referencias aproximadas: Q8_0 ~9,03 GB de pesos, Q6_K ~6,97 GB, Q5_K_M ~6,24 GB, Q4_K_M ~5,21 GB, IQ4_XS ~4,95 GB, Q3_K_M ~4,24 GB.
- Cabe en GPU de consumo: las cuantizaciones de Q4_K_M hacia abajo (5,21 GB o menos) son compatibles con GPUs de 8 GB o 12 GB de VRAM dedicada en la practica; las de Q5 y superiores requieren al menos 8-12 GB libres segun la longitud de contexto.
- GPUs recomendadas: el modelo base declara soporte para NVIDIA Ampere o superiores (compute capability 8.0+), lo que incluye A100, H100 y RTX 30/40/50. Con llama.cpp las cuantizaciones GGUF no dependen de esa restriccion del modelo base, pero la model card de esta version documenta sus mediciones con llama.cpp.
- Opciones de despliegue: llama.cpp es el metodo documentado (llama-cli -hf Xylolabs/NVIDIA-Nemotron-3.5-Decision-8B-GGUF:Q4_K_M -p "Hello"). No se menciona soporte verificado para vLLM, Ollama o TGI en la informacion disponible, aunque el formato GGUF es compatible con runners basados en llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos de rendimiento comparativo frente a modelos de la misma categoria en la informacion disponible. Comparativa de disponibilidad y formato:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-3.5-Decision-8B-GGUF (este) | 8,49 B | 131.072 tokens | GGUF (multiples cuantizaciones) | OpenMDW-1.1 | Hugging Face, 2.244 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8,49 B | 131.072 tokens | BF16 (safetensors, presumible) | OpenMDW-1.1 | Hugging Face, modelo base |
| nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4 | 8,49 B (no confirmado) | 131.072 tokens (no confirmado) | NVFP4 | OpenMDW-1.1 | Hugging Face, formato NVIDIA |
| Otros modelos de decision de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de decision, no conversacional: esta diseñado para emitir decisiones JSON con probabilidades; usarlo como chatbot de proposito general degrada la calidad esperada.
- Fidelidad reducida en cuantizaciones bajas: Q3_K_M muestra un Mean KL de 0,09951 y 94,87 % de Top-1 frente a BF16; para tareas sensibles se recomienda Q5_K_M o superior (Mean KL 0,01013, 98,66 % Top-1).
- Riesgo de alucinacion en salidas estructuradas: aunque la salida es JSON, las decisiones pueden ser erroneas cuando el contexto es ambiguo; las probabilidades emitidas deben usarse con umbrales de confianza.
- Idiomas soportados no documentados: la informacion disponible no detalla la cobertura linguistica; no se garantiza un rendimiento robusto en castellano u otros idiomas distintos del principal.
- Selgos conocidos: no disponibles en la informacion proporcionada; el modelo base no documenta sesgos en el extracto disponible.
- Licencia: OpenMDW-1.1, la misma que el modelo original; consultar los terminos de la licencia y el archivo NOTICE para atribuciones antes de uso comercial. La informacion proporcionada no detalla restricciones adicionales.
- Contexto de 128K: el limite incluye estado, instrucciones, opciones candidatas y tokens de plantilla; entradas cercanas al limite dejan menos margen para el estado del agente.
- Hardware del modelo base: NVIDIA Ampere o superior (compute capability 8.0+) para el BF16; las versiones GGUF de este repositorio estan validadas con llama.cpp, no con otros motores.
- Modelo cuantizado por terceros: Xylolabs no es el autor del modelo original; cualquier incidencia debe contrastarse contra el repositorio de NVIDIA.

## Enlaces

- Repositorio Hugging Face (version GGUF): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Decision-8B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Version NVFP4 del modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4
- NVIDIA API Catalog del modelo: https://build.nvidia.com/nvidia/nemotron-3.5-decision-8b
- Pagina de desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de fidelidad (BENCHMARKS.md): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Decision-8B-GGUF/blob/main/BENCHMARKS.md
- Datos de precision por tamano (accuracy-by-size.csv): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Decision-8B-GGUF/blob/main/accuracy-by-size.csv
