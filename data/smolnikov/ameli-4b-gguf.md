# smolnikov/Ameli-4B-GGUF

## Resumen

Ameli-4B es un modelo multimodal de tipo edge con prioridad por el ruso, desarrollado por Kirill Smolnikov (CapyAgent) y distribuido bajo licencia Apache-2.0. El repositorio `smolnikov/Ameli-4B-GGUF` contiene los pesos cuantizados en formato GGUF de la version v1.0.1-soup, pensados para ejecucion local con llama.cpp en entornos de recursos limitados.

El modelo resuelve la necesidad de un asistente agentico pequeno (4.326.350.848 parametros declarados en los metadatos del Hub) capaz de gestionar tool calling, razonamiento multiturno y comprension de imagen y texto, con soporte nativo de ruso e ingles. Su relevancia actual reside en la combinacion de tamano reducido, cuantizaciones de 2,69 GB a 4,61 GB y una puntuacion declarada de 79/80 (98,8 %) en la evaluacion interna Agent80, que lo posiciona como alternativa practica para despliegues en portatiles y dispositivos edge.

La version por defecto del repositorio es un fusionado de pesos (soup) de las versiones v0.8 y v1.0, con un proyector de vision independiente (`mmproj`) en Q8_0 y BF16 y soporte de MTP (multi-token prediction) preservado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo multimodal image-text-to-text con MTP (multi-token prediction) y proyector de vision separado |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, Q8_0 (pesos); Q8_0 y BF16 (proyector de vision `mmproj`) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del transformer ni el volumen o composicion del dataset de entrenamiento. Los datos disponibles indican que Ameli-4B incorpora MTP (multi-token prediction), un proyector de vision externo en GGUF (`mmproj-Ameli-4B-Q8_0.gguf`, 367 MB; `mmproj-Ameli-4B-BF16.gguf`, 676 MB) y un modo conversacional con soporte de herramientas.

La version `v1.0.1-soup` es un fusionado exacto de pesos con la formula `v0.8 + 0.75 * (v1.0 - v0.8)`, con `lora_alpha` ajustado de 32.0 a 24.0 y MTP nativo preservado. Segun el autor, este fusionado supera a ambos progenitores en la mayoria de metricas. No se especifica si hubo RLHF, DPO u otras fases de alineamiento, ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional multirronda en ruso e ingles.
- Comprension de imagen y texto (pipeline `image-text-to-text`), con evaluacion interna de vision 5/5 en las tres cuantizaciones.
- Tool calling y function calling, evaluado con BFCL v3 Non-Live (78,30 % macro / 80,08 % micro).
- Uso agentico y razonamiento multi-paso: seleccion de herramientas, seguridad sin herramienta, recuperacion de errores y ejecucion en sandbox segun la evaluacion interna Agent80.
- Razonamiento matematico en ingles y ruso (GSM8K, MATH-500, MGSM-ru).
- Generacion de codigo (HumanEval, HumanEval+, MBPP, MBPP+).
- Seguimiento de instrucciones con restricciones (IFEval, IFBench).
- MTP (multi-token prediction) para acelerar la decodificacion.
- Capacidad multilingue limitada a ruso e ingles.

## Casos de uso

- Atencion al cliente en ruso: el modelo mantiene conversaciones multiturno y admite llamadas a funciones para consultar pedidos o abrir incidencias, con una huella de 2,69-4,61 GB que permite desplegarlo en servidores modestos.
- Agente local en escritorio o portatil: con Agent80 declarado en 76-79 de 80, puede seleccionar herramientas y recuperarse de errores en flujos de automatizacion de escritorio ejecutados en llama.cpp.
- Asistente de codigo en pipelines de CI/CD: su puntuacion de 78,60 % en MBPP y 78,70 % en HumanEval (pass@1 base) lo hace util para sugerencias y correccion de fragmentos en un entorno controlado.
- Procesamiento de documentos con imagenes: la entrada `/русский/` y la evaluacion de vision 5/5 permiten extraer informacion de capturas o formularios en ruso en aplicaciones de back office.
- Tutoria de matematicas en ruso: el 75,60 % en MGSM-ru y el 86,50 % en GSM8K permiten resolver problemas escolares paso a paso con explicacion en lengua rusa.
- Automatizacion de tareas con restricciones de formato: el 73,01 % prompt strict y 79,38 % inst strict en IFEval lo habilitan para generar respuestas estructuradas (JSON, plantillas) en integraciones de bajo coste.
- Clasificacion y enrutado de peticiones con function calling: las puntuaciones de BFCL (simple 90,0 %, multiple 92,0 %) permiten usarlo como enrutador de herramientas en sistemas de agentes pequenos.

## Benchmarks y rendimiento

Resultados declarados por el autor para `Ameli-4B-v1.0.1-Q4_K_M` (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt strict (%) | 73,01 |
| IFEval | Instr. strict (%) | 79,38 |
| IFBench | Prompt strict (%) | 22,33 |
| IFBench | Instr. strict (%) | 22,97 |
| MATH-500 | Accuracy (%) | 54,8 |
| GSM8K | Accuracy (%) | 86,5 |
| MGSM (ru) | Accuracy (%) | 75,6 |
| HumanEval+ | pass@1 base (%) | 78,7 |
| HumanEval+ | pass@1 plus (%) | 72,0 |
| MBPP+ | pass@1 base (%) | 78,6 |
| MBPP+ | pass@1 plus (%) | 67,5 |
| BFCL v3 Non-Live | Macro accuracy (%) | 78,3 |
| BFCL v3 Non-Live | Micro accuracy (%) | 80,08 |

Evaluacion interna Agent80 declarada por el autor:

| Cuantizacion | Tamano | Agent80 | Identity | Vision |
|---|---|---|---|---|
| Q4_K_M | 2,88 GB | 79/80 (98,8 %) | 20/20 | 5/5 |
| Q8_0 | 4,61 GB | 78/80 (97,5 %) | 20/20 | 5/5 |
| IQ4_XS | 2,69 GB | 76/80 (95,0 %) | 20/20 | 5/5 |

El autor indica una media de 68,48 % en los 8 benchmarks publicos para Q4_K_M. No se han publicado resultados de benchmarks de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB con IQ4_XS (2,69 GB de pesos) y Q4_K_M (2,88 GB), y alrededor de 5 GB con Q8_0 (4,61 GB). Debe sumarse el proyector de vision: 367 MB en Q8_0 o 676 MB en BF16, mas la cache KV segun contexto.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060) es suficiente para las cuantizaciones de 4 bits; modelos de datacenter como A100 o H100 no son necesarios.
- Cabe en GPU consumer: si, en tarjetas de 6 GB o superiores con cuantizaciones IQ4_XS o Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo, con soporte MTP y `mmproj` para vision), y cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la misma categoria (multimodal de ~4B con prioridad por el ruso y licencia Apache-2.0) en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ameli-4B (v1.0.1-soup, Q4_K_M) | 4.326.350.848 | No disponible | Apache-2.0 | GGUF en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

El autor menciona en la model card otros modelos de la familia Ameli (2B, 4B, E4B Omni, 9B, 27B, 35B-A3B MoE, Decision-0.6B, Trajectory-4B), todos con licencia Apache-2.0, aunque no se aportan metricas comparativas detaladas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al estar entrenado con prioridad por el ruso, el comportamiento en otros idiomas no esta evaluado.
- Riesgo de alucinacion: inherente a modelos de 4B; las metricas de IFBench (22,33 % prompt strict) indican un seguimiento debil de instrucciones complejas o de formato poco comun.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; el soporte multilingue se limita a ruso e ingles. En BFCL, las categorias `parallel` (59,0 %) e `irrelevance` (75,0 %) muestran margen de mejora en llamadas paralelas y deteccion de irrelevancia.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; no se identifican restricciones adicionales.
- Caveats para produccion: los benchmarks son declarados por el autor y no verificados; la evaluacion Agent80 es interna y propia, por lo que conviene validar el modelo con datos propios antes de desplegarlo. La version por defecto es un fusionado de pesos (soup) que puede comportarse de forma distinta a los modelos originales en casos limite. El modelo requiere llama.cpp con soporte de `mmproj` para las capacidades de vision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smolnikov/Ameli-4B-GGUF
- Coleccion Ameli: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Hub del proyecto: https://huggingface.co/smolnikov/ameli
- Repositorio GitHub: https://github.com/smolnikov-k/ameli
