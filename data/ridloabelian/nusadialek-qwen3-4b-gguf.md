# ridloabelian/nusadialek-qwen3-4b-gguf

## Resumen

NusaDialek-4B v1.0 es un ajuste fino por LoRA del modelo Qwen/Qwen3-4B-Instruct-2507 orientado a las lenguas regionales de Indonesia (Nusantara), con especial enfasis en los registros de cortesia javanes krama inggil y sundanes lemes. Lo desarrolla el usuario ridloabelian y se distribuye en formato GGUF cuantizado Q4_K_M, ademas de un adaptador LoRA F16 en GGUF, lo que permite ejecutarlo directamente con Ollama o llama.cpp sin infraestructura adicional.

El modelo resuelve un problema concreto: los LLM generalistas de 4B no manejan de forma fiable los registros honorificos de las lenguas regionales indonesias ni el cambio de codigo (code-switching) entre indonesio y lenguas locales en contextos de negocio. Segun la model card, el ajuste eleva la precision en krama inggil y lemes del 0,0 % al 50,0 % en un conjunto no visto de 400 ejemplos, y el cumplimiento estricto de JSON para casos de uso de pymes (UMKM) del 0,0 % al 96,7 %.

La relevancia actual es practica: es un modelo pequeno (repo de 5,3 GB, pesos Q4_K_M de 2,33 GB) que cabe en hardware de consumo y se integra en un solo comando con Ollama, lo que lo hace util para despliegues locales en Indonesia y para investigacion sobre adaptacion linguistica de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) con adaptador LoRA r=32, alpha=64 |
| Parametros totales | 4B en el modelo base; el dato de safetensors de 66.060.288 corresponde al adaptador LoRA, no al modelo completo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | Q4_K_M (modelo fusionado); adaptador LoRA en F16 |
| Idiomas soportados | id, jv, su, min, ban, bbc, bug, bjn, bew (indonesio, javanes, sundanes, minangkabau, balines, batak toba, bugis, banjar, bajau) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo fusionado y adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parametros, sobre el que se aplica un ajuste fino con LoRA de rango 32 y alpha 64. La conversion a GGUF se realizo con llama.cpp build b13097. Se distribuyen dos artefactos: el modelo fusionado cuantizado Q4_K_M (2,33 GB) y el adaptador LoRA F16 en GGUF (126 MB), lo que permite elegir entre inferencia directa o carga del adaptador sobre el base.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor referencia el dataset ridloabelian/nusadialek-bench para la evaluacion. La innovacion principal es el enfoque en registros honorificos y code-switching para lenguas regionales indonesias, con un Modelfile de Ollama que incorpora un system prompt especifico de NusaDialek y plantilla ChatML de Qwen3.

## Capacidades

- Generacion de texto en indonesio y ocho lenguas regionales (javanes, sundanes, minangkabau, balines, batak toba, bugis, banjar, bajau).
- Manejo de registros de cortesia: krama inggil (javanes) y lemes (sundanes), con una tasa de acierto del 50,0 % en el conjunto no visto.
- Traduccion entre indonesio y lenguas regionales (chrF++ de 40,39).
- Code-switching en contextos de pymes, con salida JSON estricta (96,7 % de cumplimiento).
- QA fundamentado (grounded QA) con abtencion cuando no hay respuesta (88,0 %).
- Hereda las capacidades del base Qwen3-4B-Instruct-2507: razonamiento, codigo y matematicas, aunque no se documentan resultados especificos.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Atencion al cliente en lenguas regionales: el modelo puede responder en javanes krama inggil o sundanes lemes, registros adecuados para interacciones formales con clientes, alli donde un LLM generalista falla.
- Extraccion de datos de pymes (UMKM): genera JSON estricto a partir de conversaciones con code-switching, util para digitalizar pedidos o inventarios en lenguaje coloquial mixto.
- Traduccion de contenidos institucionales: traduccion indonesio-javanes/sundanes de comunicados, con chrF++ de 40,39 en el conjunto de evaluacion.
- Asistentes locales sin conexion: al caber en 2,33 GB en Q4_K_M, se puede desplegar con Ollama en equipos modestos para zonas con conectividad limitada.
- Investigacion linguistica: banco de pruebas para medir adaptacion de LLM a registros honorificos y lenguas de bajos recursos.
- Chatbots educativos: ensenanza de registros de cortesia javaneses y sundaneses con correccion de nivel de habla.
- QA documental con abtencion: responde solo cuando tiene fundamento, util en entornos donde la alucinacion es costosa.

## Benchmarks y rendimiento

Evaluacion sobre conjunto no visto (n = 400), segun la model card:

| Metrica | Base (Qwen3-4B-Instruct-2507) | NusaDialek-4B v1.0 |
|---|---:|---:|
| Traduccion chrF++ | 34,52 | 40,39 |
| Precision krama inggil y lemes | 0,0 % | 50,0 % |
| JSON estricto UMKM (pass) | 0,0 % | 96,7 % |
| Grounded QA + abtencion | 73,9 % | 88,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB para el modelo Q4_K_M fusionado; el adaptador LoRA F16 anade unos 126 MB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de 4 GB o superior; tambien en CPU via llama.cpp.
- Opciones de despliegue: Ollama (`ollama run hf.co/ridloabelian/nusadialek-qwen3-4b-gguf:Q4_K_M`), llama.cpp (`llama-cli -hf ... -cnv`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaDialek-4B v1.0 | 4B | no disponible | Lenguas regionales indonesias, registros honorificos | Apache 2.0 | GGUF en HF |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Proposito general, multilingue | Apache 2.0 | HF |
| Modelos multilingues de 4B (p. ej. variantes de Llama/Mistral) | 4B aprox. | no disponible | Proposito general | varía | HF |

La comparativa cuantitativa con alternativas especificas de lenguas indonesias no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Precision del 50,0 % en krama inggil y lemes: la mitad de los casos evaluados fallan en el registro honorifico, por lo que no es apto para produccion sin revision humana en contextos formales.
- Sesgos: no documentados; el ajuste sobre un dataset limitado puede sobrerrepresentar ciertas variantes dialectales.
- Riesgo de alucinacion: el 12 % de fallo en grounded QA con abtencion indica que aun puede responder sin fundamento.
- Contexto e idiomas: solo se documentan nueve lenguas; el rendimiento fuera de ellas no esta evaluado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-4B-Instruct-2507.
- El dato de parametros de safetensors (66.060.288) corresponde al adaptador LoRA, no al modelo completo; no confundirlo con el tamano total.
- No hay informacion sobre tool calling, agentes o modo de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusadialek-qwen3-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusadialek-qwen3-4b-lora
- Dataset de evaluacion: https://huggingface.co/datasets/ridloabelian/nusadialek-bench
