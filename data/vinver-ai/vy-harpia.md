# vinver-ai/vy-harpia

## Resumen

Vy Harpia es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Vinver, Inc. como derivado de Qwen/Qwen4-35B-A3B de Alibaba Cloud. Con 35 000 millones de parametros totales y aproximadamente 3000 millones activos por token, esta disenado para ejecutarse en una unica tarjeta de estacion de trabajo mediante el motor propietario Vinver engine, exponiendo una API compatible con el dialecto OpenAI.

El modelo se distribuye en formato cuantizado a 4 bits (.vqw) con un peso total de 20,0 GB, acompanado de una tabla de embeddings N-grama en disco (20,5 GB), una cabeza de prediccion multi-token (0,5 GB) para decodificacion especulativa y una lista de expertos calientes para mantener en memoria de GPU. La relevancia actual reside en que permite desplegar un MoE de 35B con tool calling y modo de razonamiento (etiquetas think) en hardware de consumo de 24 GB de VRAM, delegando a memoria del sistema los expertos que no caben en la tarjeta.

La licencia es Apache 2.0, heredada del modelo base, con un NOTICE que documenta las modificaciones introducidas por Vinver. No se trata de un checkpoint de `transformers`: requiere el motor Vinver engine para su ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer derivado de Qwen4-35B-A3B |
| Parametros totales | 35B (aproximado, segun el modelo base) |
| Parametros activos | ~3B por token |
| Longitud de contexto | No disponible (el motor dimensiona el contexto segun la VRAM disponible) |
| Tipos de cuantizacion | 4 bits (.vqw); incluye tabla N-grama en disco ("cold companion") y cabeza MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .vqw (Vinver engine), almacenado en shards con manifiesto `vy-harpia.vqw.shards.json` |

## Arquitectura y entrenamiento

Vy Harpia es una cuantizacion a 4 bits de Qwen/Qwen4-35B-A3B, un modelo MoE de 35B parametros con unos 3B activos por token. Vinver no entrena el modelo base: la model card indica explicitamente que el entrenamiento corresponde a Qwen (Alibaba Cloud) y que las modificaciones de Vinver consisten en la cuantizacion y el empaquetado para su motor. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El despliegue incorpora tres componentes tecnicos propios del ecosistema Vinver: una tabla de embeddings N-grama leida desde disco (fichero "cold companion"), una cabeza de prediccion multi-token (MTP) de 0,5 GB que habilita decodificacion especulativa cuando esta presente, y una lista de expertos calientes firmada y vinculada al modelo para mantener en GPU los expertos mas usados cuando no todos caben en la tarjeta. El motor gestiona automaticamente el intercambio de expertos entre VRAM y memoria del sistema.

## Capacidades

- Generacion de texto conversacional con soporte de plantilla de chat (`chat_template.jinja`).
- Modo de razonamiento mediante etiquetas think, segun la model card.
- Tool calling / function calling bajo el dialecto OpenAI.
- Despliegue como servidor de API compatible con OpenAI mediante `vy-serve`.
- Decodificacion especulativa con la cabeza MTP incluida.
- Razonamiento multi-paso y uso como asistente de agente (el modelo se presenta como el asistente "Vy" de Vinver).
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: el modelo se sirve con `vy-serve` en una unica GPU de 24 GB y expone una API compatible con OpenAI, lo que permite integrarlo en herramientas de chat internas sin depender de servicios en la nube.
- Agentes con herramientas en entornos con requisitos de privacidad: el soporte de tool calling y de razonamiento multi-paso permite construir agentes que consulten APIs internas o bases de datos locales sin sacar datos de la organizacion.
- Automatizacion de desarrollos con integracion CI/CD: al hablar el dialecto OpenAI, puede conectarse a clientes y frameworks existentes para generacion de codigo y revisiones asistidas dentro de pipelines internos.
- Prototipado rapido de aplicaciones de IA en hardware de consumo: con 20 GB de pesos en 4 bits y desbordamiento controlado de expertos a RAM, es viable en tarjetas de 24 GB para equipos de investigacion con presupuesto limitado.
- Evaluacion comparativa de cuantizaciones MoE: el paquete incluye MTP y expertos calientes, lo que permite medir el impacto de la decodificacion especulativa y de la gestion de expertos fuera de GPU sobre latencia y calidad.
- Servidor de inferencia para un usuario por tarjeta: el diseno "single workstation card" encaja en escenarios de un solo inquilino o de pocos usuarios concurrentes donde se prioriza la simplicidad de despliegue frente al throughput agregado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos cuantizados ocupan 20,0 GB; se recomienda una tarjeta de 24 GB para mantener el modelo y dejar margen para contexto largo. Los expertos que no caben en la tarjeta se alojan en memoria del sistema, que el motor gestiona automaticamente.
- Espacio en disco: alrededor de 42 GB libres para todos los ficheros (mas durante la union de shards tras la descarga).
- GPU recomendadas: cualquier tarjeta y controlador certificados por el motor; `vy-serve check` lista las tarjetas y drivers compatibles y verifica el modelo. No se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo de 24 GB (por ejemplo, la clase RTX 4090/3090) segun la model card, siempre que la GPU y el driver esten certificados.
- Opciones de despliegue: exclusivamente el motor Vinver (`vy-serve`), con API en dialecto OpenAI. No es un checkpoint de `transformers`, por lo que no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del numero de expertos que permanezcan en GPU y del uso de la cabeza MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Vy Harpia | 35B totales / ~3B activos | No disponible | Apache 2.0 | .vqw / Vinver engine | Hugging Face (0 descargas, 1 like) |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | Apache 2.0 | Checkpoint original de Qwen | Hugging Face |
| Otras alternativas MoE de ~35B en 4 bits | No disponible | No disponible | No disponible | No disponible | No disponible |

Respecto al modelo base, Vy Harpia reduce el peso a 4 bits y anade MTP y gestion de expertos fuera de GPU, a cambio de quedar ligado a un runtime propietario y de no ofrecer ficheros estandar (safetensors o GGUF). No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime: los pesos .vqw no son compatibles con `transformers` ni con motores estandar; sin Vinver engine el modelo no puede ejecutarse.
- Hardware restringido: requiere una GPU y un driver certificados por Vinver; una tarjeta no certificada impide el despliegue aunque tenga VRAM suficiente.
- Rendimiento condicionado por la memoria: cuando los expertos no caben en GPU, el intercambio con memoria del sistema degrada la latencia; el rendimiento real depende del porcentaje de expertos residentes en tarjeta.
- Riesgo de alucinacion: al ser un modelo generativo cuantizado a 4 bits, puede producir contenido incorrecto; la cuantizacion anade una fuente adicional de perdida de calidad frente al modelo base que no se ha cuantificado en la informacion disponible.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento multilingue mas alla del modelo base sin datos explicitos.
- Contexto no documentado: el tamano efectivo de ventana depende del motor y de la VRAM, pero no se publica un valor nominal.
- Licencia Apache 2.0 permisiva con obligaciones de atribucion: el NOTICE debe conservarse y las modificaciones de Vinver deben declararse al redistribuir.
- Madurez temprana: el repositorio muestra 0 descargas, 1 like y creacion en noviembre de 2026; no hay evidencia publica de uso en produccion ni benchmarks independientes.
- El modelo es un derivado: los sesgos y limitaciones del entrenamiento original de Qwen se heredan integramente.
- Los shards deben unirse tras la descarga y verificarse con `SHA256SUMS`; una verificacion incompleta puede dejar pesos corruptos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vinver-ai/vy-harpia
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentacion del runtime, paper o blog de Vinver: no disponibles en la informacion proporcionada.
