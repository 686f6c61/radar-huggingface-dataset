# tekneenes/CyberSec-Bilge-9B-v1-LoRA

## Resumen

CyberSec-Bilge-9B-v1-LoRA es un adaptador PEFT LoRA de rango 128 (alpha 256) entrenado sobre el modelo base BILGEM-AI/Bilge-9B-base, un transformer de 9.000 millones de parametros de la familia Qwen3. Lo desarrolla el usuario tekneenes y esta especializado en ciberseguridad bilingue turco-ingles, con enfasis en terminologia tecnica turca del dominio. El adaptador se entreno en precision BF16 pura sobre 55.000 ejemplos (23,32 millones de tokens) en una NVIDIA A100 de 80 GB, alcanzando una perdida de validacion de 1,084 y reduciendo la perplejidad de 15,811 a 13,388.

El modelo resuelve el problema de la baja cobertura de vocabulario especializado en ciberseguridad dentro de los LLM genericos para el turco: el ajuste fino supervisado (SFT) concentra el conocimiento en conceptos como analisis de vulnerabilidades, respuesta a incidentes y normativa turca de seguridad. Es relevante porque el ecosistema de modelos abiertos en turco es escaso y porque el modelo base Bilge-9B cuenta con una licencia propia (bilge-community-1.0) vinculada a la agencia gubernamental turca BILGEM.

El repositorio contiene unicamente los pesos del adaptador (1,5 GB en safetensors), no el modelo fusionado; para inferencia es necesario cargar primero el modelo base y aplicar el adaptador con PEFT. Existe una version fusionada completa en BF16 publicada en el mismo espacio de nombres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) con adaptador PEFT LoRA (r=128, alpha=256) |
| Parametros totales | 9.000 millones (modelo base); adaptador LoRA de 1,5 GB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en BF16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (licencia propia de BILGEM) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo base Bilge-9B-base es un transformer decoder-only denso de aproximadamente 9.000 millones de parametros, derivado de la arquitectura Qwen3 segun las etiquetas del repositorio. Sobre el se aplico un ajuste fino supervisado (SFT) mediante LoRA de rango 128 y alpha 256, lo que implica un escalado de 2,0 sobre las actualizaciones de bajo rango. El entrenamiento se realizo en BF16 puro sobre una unica NVIDIA A100 de 80 GB, con un conjunto de 55.000 ejemplos que suman 23,32 millones de tokens.

La perdida de validacion final fue de 1,084, y la perplejidad paso de 15,811 en el modelo base a 13,388 tras el ajuste, lo que indica una mejora medible en la modelizacion del dominio de ciberseguridad. No se documentan en la informacion disponible detalles sobre la composicion exacta del dataset, el uso de RLHF o DPO, ni innovaciones arquitectonicas adicionales mas alla del propio ajuste LoRA. El tokenizer debe cargarse desde el repositorio fusionado tekneenes/CyberSec-Bilge-9B-v1, no desde el adaptador.

## Capacidades

- Generacion de texto especializada en ciberseguridad en turco e ingles.
- Razonamiento tecnico sobre vulnerabilidades, amenazas y respuesta a incidentes.
- Conocimiento de terminologia turca del dominio (evaluado con 12/12 en la categoria TR del benchmark interno).
- Razonamiento matematico (12/12 en la categoria MAT del benchmark de 54 preguntas).
- Capacidades generales heredadas del modelo base Qwen3 de 9B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo texto.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de vulnerabilidades en turco: el modelo puede redactar y revisar informes tecnicos de CVE y CVSS en turco, aprovechando el ajuste SFT sobre terminologia local y la mejora de perplejidad en el dominio.
- Respuesta a incidentes: generacion de guias de contencion y erradicacion paso a paso para equipos SOC turcoparlantes, con explicaciones en turco e ingles segun el publico.
- Formacion y concienciacion en seguridad: creacion de material didactico y simulaciones de phishing etico adaptadas al marco normativo turco.
- Asistencia en redaccion de politicas de seguridad: borradores de procedimientos alineados con la normativa turca de proteccion de datos y seguridad de la informacion.
- Traduccion tecnica de documentacion de seguridad: conversion de guias en ingles (NIST, OWASP) a turco manteniendo precision terminologica.
- Chatbot interno de soporte para analistas: asistente conversacional que responde dudas sobre herramientas y procedimientos de seguridad en entornos corporativos turcos.
- Evaluacion de configuraciones: revision de reglas de firewall, politicas de IAM y configuraciones de sistemas descritas en texto.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son benchmarks internos, no estandarizados:

| Benchmark | Resultado |
|---|---|
| Ciberseguridad bilingue (20 preguntas) | 17/20 (85 %) |
| General 5 areas (54 preguntas) | 50/54 (92,6 %) |
| Subcategoria TR (turco) | 12/12 |
| Subcategoria MAT (matematicas) | 12/12 |
| Subcategoria KOR (?) | 8/8 |
| Perplejidad (validacion) | 15,811 (base) -> 13,388 (adaptado) |
| Perdida de validacion | 1,084 |

No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB para los pesos del modelo base de 9B; en cuantizacion de 8 bits unos 10-12 GB y en 4 bits unos 6-7 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: NVIDIA A100 80 GB (usada en entrenamiento), H100, o GPUs consumer de gama alta con 24 GB o mas (RTX 3090, RTX 4090) para BF16.
- Cabe en GPU consumer: si, en RTX 3090/4090 en BF16; en GPUs de 12-16 GB sera necesario cuantizar.
- Opciones de despliegue: transformers + PEFT (metodo documentado por el autor); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador en la informacion disponible, aunque el modelo fusionado podria convertirse a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberSec-Bilge-9B-v1 | 9B | no disponible | Ciberseguridad tr/en (LoRA sobre Qwen3) | bilge-community-1.0 | Hugging Face (adaptador + fusionado) |
| Qwen3-8B | 8B | no disponible | Generalista multilingue | Apache 2.0 | Hugging Face |
| Llama 3.1 8B | 8B | 128K | Generalista multilingue | Llama 3.1 Community | Hugging Face |
| Mistral 7B | 7B | 32K | Generalista | Apache 2.0 | Hugging Face |

La comparativa es orientativa: no se dispone de benchmarks estandar comparables entre estos modelos en la informacion proporcionada. La principal diferencia de CyberSec-Bilge-9B-v1 es su especializacion en ciberseguridad turca y su licencia restrictiva vinculada a BILGEM, frente a las licencias permisivas de los modelos generalistas.

## Limitaciones y advertencias

- Licencia bilge-community-1.0: licencia propia de la agencia gubernamental turca BILGEM, con posibles restricciones para uso comercial; es imprescindible revisar los terminos en bilge.gov.tr/license antes de desplegar en produccion.
- El repositorio contiene solo el adaptador LoRA; requiere cargar el modelo base BILGEM-AI/Bilge-9B-base y el tokenizer desde el repositorio fusionado, lo que anade pasos de despliegue.
- Riesgo de alucinacion en contenido tecnico de seguridad: como todo LLM, puede generar CVE, comandos o procedimientos inexactos; requiere validacion humana en contextos criticos.
- Sesgos: el ajuste se centra en turco e ingles y en el marco normativo turco; el rendimiento en otros idiomas o jurisdicciones no esta evaluado.
- Los benchmarks publicados son internos (20 y 54 preguntas), de muestra pequena y no comparables con estandares como MMLU o HumanEval.
- Longitud de contexto no documentada; no se debe asumir la ventana nativa de Qwen3 sin verificacion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion externa practicamente inexistente.
- Uso dual: un modelo especializado en ciberseguridad puede emplearse tanto para defensa como para actividades ofensivas; deben aplicarse controles de acceso y politicas de uso aceptable.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1-LoRA
- Modelo fusionado completo BF16: https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
