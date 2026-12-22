# ridloabelian/nusadialek-qwen3-4b-gguf

## Resumen

NusaDialek-4B v1.0 es un modelo de generacion de texto en formato GGUF derivado de Qwen/Qwen3-4B-Instruct-2507, ajustado mediante un adaptador LoRA (r=32, alpha=64) y orientado a las lenguas regionales de Indonesia (nusantara) y a variantes de registro formal como el javanes krama inggil y el sundanes lemes. Lo publica el usuario ridloabelian como parte de la suite NusaStack v2.4 y del benchmark NusaBench 1.0, descritos en el informe tecnico arXiv:2612.31735.

El modelo se distribuye como GGUF cuantizado en Q4_K_M (2,33 GB) y como adaptador LoRA en GGUF F16 (126 MB), con soporte directo para Ollama y llama.cpp, lo que permite ejecutarlo en hardware de consumo. Su relevancia radica en que cubre nueve idiomas de Indonesia (id, jv, su, min, ban, bbc, bug, bjn, bew) con mejoras medidas en traduccion, precision de registro formal, generacion de JSON estricto para pymes y QA con abtencion, partiendo de la base instruct de Qwen3 de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) con adaptador LoRA fusionado (r=32, alpha=64) |
| Parametros totales | 4B (heredados del modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (modelo fusionado); LoRA en F16 |
| Idiomas soportados | id, jv, su, min, ban, bbc, bug, bjn, bew |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (standalone Q4_K_M y adaptador LoRA F16) |
| Tamano del repositorio | 5,3 GB |
| Herramientas de inferencia | Ollama, llama.cpp (b13097) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 + ridloabelian/nusadialek-qwen3-4b-lora |
| Dataset de evaluacion | ridloabelian/nusadialek-bench |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4B parametros, y se adapta mediante un LoRA de rango 32 y alpha 64 entrenado sobre datos de las lenguas nusantara. El adaptador se fusiona con la base y se convierte a GGUF con llama.cpp build b13097, generando un unico archivo cuantizado Q4_K_M de 2,33 GB y, por separado, un adaptador LoRA en GGUF F16 de 126 MB.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales sobre el ajuste LoRA. El informe tecnico asociado (arXiv:2612.31735) describe la suite NusaStack v2.4 y el benchmark NusaBench 1.0 con evaluaciones "zero-leakage", pero los detalles de entrenamiento no aparecen en la model card.

## Capacidades

- Generacion de texto en nueve idiomas de Indonesia, incluyendo javanes, sundanes, minangkabau, balines, batak, bugines, banjar y betawi.
- Traduccion entre lenguas nusantara y hacia/desde indonesio, con mejora medida en chrF++.
- Manejo de registros formales: javanes krama inggil y sundanes lemes, con precision reportada del 50,0% en el conjunto no visto.
- Generacion de JSON estricto en escenarios de code-switching para pymes (96,7% de aprobacion estricta).
- QA con fundamento y capacidad de abtencion (88,0% en el conjunto no visto).
- Conversacion multi-turno mediante plantilla ChatML de Qwen3 y system prompt especifico de NusaDialek incluido en el Modelfile.
- Compatibilidad con Ollama y llama.cpp para despliegue local.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido.

## Casos de uso

- Atencion al cliente en lenguas regionales: el modelo puede mantener conversaciones multi-turno en javanes, sundanes o minangkabau usando la plantilla ChatML de Qwen3, lo que permite desplegar agentes conversacionales locales para usuarios que no hablan indonesio estandar.
- Traduccion automatica de contenidos institucionales: con una mejora de chrF++ de 34,52 a 40,39 en el conjunto no visto, es adecuado para traducir comunicados, formularios y documentacion administrativa entre indonesio y lenguas nusantara.
- Generacion de registros formales en javanes y sundanes: la precision del 50,0% en krama inggil y lemes lo hace util para sistemas que deban dirigirse a interlocutores con jerarquia social, como administraciones o instituciones educativas.
- Extraccion estructurada para pymes: el 96,7% de aprobacion en JSON estricto con code-switching permite construir pipelines que parseen pedidos, facturas o formularios escritos mezclando indonesio y lengua regional.
- Sistemas de QA con abtencion: el 88,0% en QA fundamentado con abtencion lo hace apto para asistentes documentales que deban responder solo cuando tengan evidencia, evitando alucinaciones en consultas fuera de dominio.
- Despliegue en entornos con hardware limitado: al estar en GGUF Q4_K_M (2,33 GB), puede ejecutarse en portatiles y equipos sin GPU dedicada mediante Ollama o llama.cpp, facilitando su uso en administraciones locales con infraestructura modesta.
- Prototipado de asistentes multilingues en investigacion: el par modelo + adaptador LoRA F16 permite experimentar con ajustes adicionales sobre las lenguas nusantara sin partir del modelo base completo.

## Benchmarks y rendimiento

Evaluacion sobre conjunto no visto (n = 400), segun la model card:

| Metrica | Base | NusaDialek-4B v1.0 |
|---|---|---|
| Translation chrF++ | 34,52 | 40,39 |
| Jawa Krama Inggil & Sunda Lemes Acc | 0,0% | 50,0% |
| Code-Switch UMKM JSON Strict Pass | 0,0% | 96,7% |
| Grounded QA + Abstention | 73,9% | 88,0% |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con la cuantizacion Q4_K_M, dependiendo de la longitud de contexto y del backend.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090); en servidores, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/ridloabelian/nusadialek-qwen3-4b-gguf:Q4_K_M`) y llama.cpp (`llama-cli -hf ridloabelian/nusadialek-qwen3-4b-gguf:Q4_K_M -cnv`). No se documentan otras opciones como vLLM o TGI para este formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| NusaDialek-4B v1.0 | 4B | No disponible | Lenguas nusantara (9 idiomas) | Apache 2.0 |
| Qwen3-4B-Instruct-2507 | 4B | No disponible en esta ficha | Multilingue general | Apache 2.0 |
| Gemma 2 2B | 2B | No disponible en esta ficha | Multilingue general | Gemma Terms |
| Llama 3.2 3B Instruct | 3B | No disponible en esta ficha | Multilingue general | Llama Community License |

No se dispone de comparativas publicadas de NusaDialek-4B frente a otros modelos especificos para lenguas nusantara en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un ajuste LoRA sobre Qwen3-4B-Instruct-2507; hereda los sesgos y limitaciones del modelo base, que no se detallan en la model card.
- La precision en registros formales (krama inggil y lemes) es del 50,0%, lo que implica un riesgo alto de errores de registro en produccion para esas variantes.
- El chrF++ de traduccion (40,39) indica calidad moderada; no es adecuado para traduccion profesional sin revision humana.
- La longitud de contexto no se especifica en la informacion disponible; debe verificarse contra la del modelo base antes de usarlo en tareas de contexto largo.
- Riesgo de alucinacion presente, aunque el benchmark de QA con abtencion muestra una tasa de abtencion del 88,0% en el conjunto evaluado; fuera de ese dominio el comportamiento no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la compatibilidad con las condiciones del modelo base Qwen3.
- El modelo se distribuye unicamente en GGUF; para otros formatos (safetensors, etc.) habria que recurrir al adaptador LoRA original o al modelo base.
- No se documentan capacidades de tool calling, vision ni audio; no deben asumirse.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusadialek-qwen3-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusadialek-qwen3-4b-lora
- Dataset de evaluacion: https://huggingface.co/datasets/ridloabelian/nusadialek-bench
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
