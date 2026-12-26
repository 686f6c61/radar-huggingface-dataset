# Zerval-Network-LLC/DeepSeek-V4.1-Flash-1214-uncensored-GB10-1.75

## Resumen

DeepSeek-V4.1-Flash-1214-uncensored-GB10-1.75 es una cuantizacion EXL3 de 1,75 bits por peso del modelo dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED, publicada por Zerval Network LLC. Su objetivo es conseguir que una arquitectura MoE de gran tamano (con 384 expertos enrutados por capa) pueda ejecutarse completa en una unica NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) con una calidad aceptable, combinando cuantizacion agresiva, un adaptador de bucle (loop adapter) y una gestion de expertos en frio sobre NVMe.

La innovacion principal es el "looping": las capas 24 a 35 se ejecutan una segunda vez con el adaptador `F1-000300`, entrenado especificamente para esta cuantizacion, lo que recupera parte de la calidad perdida en el cuantizado. Ademas, los 96 expertos menos usados de cada capa se almacenan en disco (cold store de ~28 GB generado a partir de `route_counts.json`), y las tablas Engram (203 GB) se leen por filas desde NVMe sin cargarse en RAM.

Es relevante ahora porque demuestra que modelos MoE de ultima generacion con contexto de 512K pueden servirse en un equipo de escritorio con 128 GB, sacrificando aproximadamente 2 de 92 tareas frente al modelo en precision completa segun los benchmarks del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bloques MTP (multi-token prediction) y tablas Engram; cuantizacion EXL3 con bucle en capas 24-35 |
| Parametros totales | no disponible (el autor indica que el recuento de parametros de Hugging Face no esta verificado) |
| Parametros activos | no disponible (384 expertos enrutados por capa, sin total confirmado) |
| Longitud de contexto | 512K tokens por peticion (4 peticiones concurrentes) |
| Tipos de cuantizacion | EXL3 a 1,75 bpw: expertos enrutados a 1,5 o 2 bits, capas densas a 4 bits, salida a 6 bits; routers, norms, compressor e indexer sin cuantizar |
| Idiomas soportados | en, zh, es, fr, ru, th |
| Licencia | dealignai-community-v0.3 (LICENSE) + MIT upstream de DeepSeek (LICENSE.upstream) |
| Formato de pesos | safetensors / EXL3 (formato del fork exllamav3 1.6.9) |

## Arquitectura y entrenamiento

Se trata de un modelo MoE basado en DeepSeek-V4.1-Flash-1214 (diciembre de 2026, segun el identificador) con 384 expertos enrutados por capa. Sobre la arquitectura original, Zerval Network ha aplicado tres cambios propios: (1) cuantizacion EXL3 de los pesos y de los bloques drafter con exllamav3 1.6.9, (2) un adaptador de bucle (`loop-adapter/F1-000300`) entrenado sobre esta cuantizacion concreta y (3) un mapa de uso de expertos (`route_counts.json`) que alimenta el cold store. Las tablas Engram (203 GB), el tokenizer y la plantilla de chat provienen sin cambios de la release base.

No hay informacion disponible sobre el dataset de entrenamiento original (tokens, composicion, RLHF/DPO). La unique innovacion documentada en esta ficha es la doble pasada (layer looping) de las capas 24-35, que actua como "upcycling" ligero para recuperar calidad, mas la decodificacion especulativa usando los propios bloques MTP del modelo como drafter (5 tokens en borrador).

## Capacidades

- Generacion de texto, razonamiento y modo "thinking" (el modelo base incluye etiquetas think).
- Tool calling / function calling, segun los tags y la model card.
- Capacidad multimodal de entrada imagen-texto (pipeline_tag: image-text-to-text).
- Razonamiento multi-paso y flujos de agente (categoria "Agentic" en sus benchmarks).
- Codigo de dificultad competitiva (LiveCodeBench).
- Multilingue: en, zh, es, fr, ru, th.
- Contexto de 512K tokens por peticion, con hasta 4 peticiones concurrentes.
- Decodificacion especulativa con bloques MTP (5 tokens de borrador).
- Soporte de LoRA: los adaptadores añadidos aparecen como nombres de modelo propios.
- Variante "uncensored": el base model ha sido modificado por DealignAI y Lyber AI para reducir rechazos; conviene tratarlo con cautela en produccion.

## Casos de uso

- Analisis de documentos muy largos: el contexto de 512K tokens permite procesar libros tecnicos, expedientes o codebases completos en una sola peticion, con la ventaja de que todo el flujo (pack, Engram, cold store) cabe en un DGX Spark.
- Atencion al cliente multi-turno en entornos privados: 4 peticiones concurrentes y ~60 tok/s agregados permiten atender un pequeno pool de usuarios en un dispositivo local, sin dependencia de la nube ni coste por token.
- Generacion de codigo con tool calling: se puede integrar como backend de un asistente de IDE o de pipelines de CI/CD que invoquen herramientas (tests, linters, ejecucion de comandos) gracias al soporte de function calling y agentic reasoning.
- Agente autonomo en produccion: los benchmarks "Agentic" del autor (14/19 tareas, mismo resultado que full precision) lo hacen viable para tareas de investigacion web, extraccion y orquestacion de herramientas en un entorno controlado.
- Prototipado de investigacion sobre cuantizacion y modelos MoE: el repositorio expone `route_counts.json`, el script del cold store y el adaptador de bucle, lo que facilita experimentos con politicas de offload de expertos.
- Procesamiento multimodal local con privacidad: el pipeline image-text-to-text permite analizar imagenes junto a texto en un salario cerrado (por ejemplo, revision de tickets con capturas de pantalla sin enviar datos a un servicio externo).
- Despliegue aislado con LoRA personalizados: al soportar LoRA adicionales con nombre propio, se pueden servir varias especializaciones (dominio legal, medico, industrial) sobre el mismo pack sin duplicar los 300+ GB de pesos.

## Benchmarks y rendimiento

Benchmarks publicados por el autor (92 tareas, mismo harness y ajustes para las tres variantes):

| Tarea | Full precision | Plain quant | Esta release |
|---|---|---|---|
| LiveCodeBench (53 tareas) | 47 | 45 | 46 |
| Agentic (19 tareas) | 14 | 13 | 14 |
| Hard (20 tareas) | 17 | 16 | 16 |
| Total (92 tareas) | 78 | 74 | 76 |

Rendimiento medido por el autor en una DGX Spark con el bucle activado:

| Metrica | Valor |
|---|---|
| Una sola stream | ~36 tok/s |
| Cuatro streams simultaneas | ~60 tok/s |
| Lectura de prompt de 46K tokens | ~525 tok/s |
| Primer token de peticion corta mientras otra lee 46K | ~3 s |
| Arranque del servicio | 18-24 minutos |

## Requisitos de hardware

- DGX Spark (NVIDIA GB10) con 128 GB de memoria unificada y Docker con NVIDIA runtime; es el unico hardware soportado oficialmente por el autor.
- El servicio consume aproximadamente 110 de los 121 GB disponibles, por lo que la maquina debe dedicarse exclusivamente a esto.
- Espacio en disco: ~320 GB de NVMe para el pack y las tablas Engram, mas ~28 GB para el cold store.
- El pack tiene 122 GB; las tablas Engram ocupan 203 GB y se leen por filas desde disco durante la inferencia. Se recomienda NVMe rapido.
- No se puede cargar con transformers, vLLM estandar ni exllamav3 sin modificar; requiere el fork `Zerval-Network-LLC/vllm-gb10-looper`, rama `dsv41-loop-gb10`.
- No hay datos sobre despliegue en GPUs consumer (RTX 3090/4090) ni en A100/H100; el procedimiento documentado esta pensado para GB10.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parametros | Contexto | Licencia |
|---|---|---|---|---|
| Zerval DeepSeek-V4.1-Flash-1214 GB10 1.75 (esta ficha) | Cuantizacion EXL3 1,75 bpw con bucle y cold store | no disponible (384 expertos/capa) | 512K | dealignai-community-v0.3 + MIT upstream |
| dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED | Base del anterior, cuantizacion estander | no disponible | no disponible | dealignai-community-v0.3 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo original de DeepSeek | no disponible | no disponible | MIT |
| Looped-DeepSeek-V4.1 | Mismo concepto de loop, sin cold store documentado | no disponible | no disponible | no disponible |

No se dispone de datos de terceros para una comparativa numerica con modelos como Qwen o Llama; el autor referencia explicitamente vLLM, exllamav3 y el recetario `dgx-spark-deepseek-v41` como piezas relacionadas.

## Limitaciones y advertencias

- Solo funciona con el fork de vLLM del autor (`vllm-gb10-looper`); no es compatible con vLLM estandar, transformers ni exllamav3 sin parchear.
- El pack, el drafter y el adaptador de bucle estan acoplados: mezclarlos con otras versiones degrada calidad o rendimiento, segun el autor.
- Arranque lento: 18-24 minutos para levantar el servicio.
- Discrepancia de rendimiento fuera del ecosistema GB10: no hay soporte documentado para A100/H100/RTX; el cuantizado a 1,75 bits sin el bucle y el cold store no esta probado.
- Riesgo de alucinacion propio de modelos "uncensored": la variante base ha sido modulada por DealignAI y Lyber AI para reducir rechazos; conviene interponer filtros y evaluaciones de seguridad antes de exponerlo a usuarios finales.
- Variabilidad de benchmarks: el propio autor advierte que el total puede moverse 2-3 tareas entre ejecuciones, por lo que diferencias de 1 tarea no son significativas.
- Licencia "other" con dealignai-community-v0.3: hay que revisar las condiciones antes de uso comercial; ademas aplica la MIT upstream de DeepSeek y ninguna de las tres entidades (DealignAI, Lyber AI, DeepSeek) respalda esta release.
- Idiomas: solo se declaran en, zh, es, fr, ru, th; el rendimiento en otros idiomas no esta caracterizado.
- El recuento de parametros visualizado en Hugging Face esta sin verificar, sin confirmacion del tamano exacto.
- El contenido generado hereda sesgos del modelo base; no hay documentacion sobre mitigaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zerval-Network-LLC/DeepSeek-V4.1-Flash-1214-uncensored-GB10-1.75
- Modelo base (DealignAI): https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Modelo base (Lyber AI): https://huggingface.co/lyber-ai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Modelo upstream (DeepSeek): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fork de vLLM: https://github.com/Zerval-Network-LLC/vllm-gb10-looper (rama `dsv41-loop-gb10`, instrucciones en `gb10/`)
- Paper / blog / demo: no disponible
