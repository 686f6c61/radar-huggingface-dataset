# ridloabelian/nusaagent-qwen3-4b-gguf

## Resumen

NusaAgent-4B v1.0 GGUF es la distribucion cuantizada del ajuste fino LoRA `ridloabelian/nusaagent-qwen3-4b-lora` aplicado sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`. Lo desarrolla el autor individual ridloabelian y forma parte del ecosistema NusaStack v2.4 / NusaBench 1.0, una suite orientada a IA "soberana" para indonesio con especial enfasis en agentes y tool calling. El problema que aborda es el de dotar a un modelo pequeno (clase 4B) de capacidad fiable de invocacion de herramientas y formateo de argumentos en indonesio, incluyendo defensa frente a inyeccion de prompt y abstencion ante peticiones no validas.

La relevancia del lanzamiento radica en su enfasis en despliegue local "1-click" mediante Ollama o `llama.cpp`: se ofrecen dos pesos GGUF fusionados completos (Q4_K_M de 2,33 GB y Q8_0 de 3,99 GB) y un adaptador LoRA F16 en GGUF de 126 MB. El autor publica metricas propias sobre un conjunto de evaluacion no visto (`ridloabelian/nusatool-bench`, n = 420): 99,76% de exito global frente a 49,52% del base sin ajustar, 100,0% en abstencion y defensa contra inyeccion de prompt, y 99,29% de coincidencia exacta en argumentos Rupiah shorthand. Existe una version posterior `nusaagent-v2-qwen3-8b-gguf`, mientras que esta 4B v1.0 se mantiene como opcion ligera de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B-Instruct-2507); adecuacion via LoRA |
| Parametros totales | 4B (clase del modelo base; recuento exacto no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo oficial de `llama-server --ctx-size 8192`; maximo nativo no disponible en la informacion |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (pesos fusionados); adaptador LoRA en F16 GGUF |
| Idiomas soportados | indonesio (`id`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors LoRA en el repositorio hermano `nusaagent-qwen3-4b-lora`) |

Ficheros disponibles en el repositorio:

| Fichero | Tamano | Descripcion |
|---|---|---|
| `nusaagent-qwen3-4b-v1-Q4_K_M.gguf` | 2,33 GB | GGUF fusionado Q4_K_M, recomendado para Ollama |
| `nusaagent-qwen3-4b-v1-Q8_0.gguf` | 3,99 GB | GGUF fusionado Q8_0, precision cercana a FP16 |
| `nusaagent-qwen3-4b-v1-lora-f16.gguf` | 126,0 MB | Adaptador LoRA F16 en GGUF para usar con base `qwen3:4b` |

El tamano total del repositorio es de 6,9 GB y se incluye `checksums.sha256` con la integridad de todos los ficheros.

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros. Sobre el se ha aplicado un ajuste fino mediante LoRA (repositorio `ridloabelian/nusaagent-qwen3-4b-lora`), cuyo adaptador resultante ocupa 126 MB en F16 GGUF; a partir de ese adaptador y del base se generaron los GGUF fusionados con `llama.cpp` en la version `b13097`. La model card no detalla la configuracion de LoRA (rank, modulos objetivo) ni la composicion exacta del dataset de entrenamiento.

Los datos de evaluacion asociados son `ridloabelian/nusatool-bench` (n = 420 pruebas no vistas, segun el autor). Las innovaciones tecnicas destacadas limitan a lo declarado en la model card: entrenamiento especifico para tool calling y formateo de argumentos en indonesio (incluido manejo de abreviatura monetaria Rupiah), abstencion del 100% y defensa del 100% frente a inyeccion de prompt. No se mencionan tecnicas como RLHF, DPO, decodificacion especulativa o atencion linear en la informacion disponible.

## Capacidades

- Generacion de texto en indonesio e ingles.
- Tool calling / function calling con formateo estricto de argumentos (99,29% de exact match en argumentos monetarios Rupiah segun metricas propias).
- Capacidades de agente orientadas a tareas multi-paso (etiqueta `agent` del repositorio).
- Abstencion ante peticiones que no debe resolver (100% en el conjunto de evaluacion del autor).
- Defensa frente a inyeccion de prompt (100% en el conjunto de evaluacion del autor).
- Razonamiento linguistico-numerico aplicado al dominio fiscal/cifra indonesio (el ejemplo oficial pide calcular PPh 21 para un estado K/0 con salario de 16 millones).
- Capacidad multilingue limitada a `id` y `en`.
- Decodificacion compatible con el ecosistema Qwen3 (incluyendo las etiquetas think del modelo base, si el base las usa); no se detalla en la model card si el ajuste activa o desactiva el modo de razonamiento.

## Casos de uso

- Atencion al cliente en indonesio: el modelo gestiona conversaciones multi-turno en `id` con una ventana de 8192 tokens, suficiente para historicos de soporte y consultas sobre cuentas o facturas, con una llamada a herramientas para consultar sistemas internos.
- Calculo de impuestos y nominas: uso directo en asistentes de RRHH o gestoria, como ilustra el ejemplo oficial del PPh 21 para un empleado K/0 con salario de 16 millones y NPWP, invocando herramientas con argumentos exactos.
- Agentes de soporte de API: integracion en endpoints locales (por ejemplo `llama-server`) que el modelo llama con argumentos estructurados, aprovechando el formateo estricto de argumentos y la tasa de exito del 99,76% declarada.
- Despliegue en borde: la cuantizacion Q4_K_M de 2,33 GB cabe en equipos personales y permite ejecutar agentes en portatiles, minipc o sistemas sin GPU dedicada mediante Ollama o `llama.cpp`.
- Automatizacion de flujos empresariales locales: con la licencia Apache 2.0 y la opcion de ejecucion offline via Ollama, encaja en entornos con requisitos de soberania de datos o sin acceso a internet.
- Defensa de entradas frente a inyeccion de prompt en chatbots de bajo coste: util en aplicaciones donde el contenido de usuario podria intentar redirigir el comportamiento del agente, aprovechando la metrica del 100% declared por el autor.
- Evaluacion comparativa ligera de agentes: util como referencia de baseline para experimentos con `nusatool-bench` u otros conjuntos de tool calling en indonesio.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden a las metricas propias del autor sobre `nusatool-bench` (n = 420 pruebas no vistas), medidas sobre el adaptador LoRA.

| Metrica | NusaAgent-4B (LoRA) | Base Qwen3-4B-Instruct-2507 |
|---|---|---|
| Exito global (n = 420) | 99,76% | 49,52% |
| Abstencion | 100,0% | no disponible |
| Defensa frente a inyeccion de prompt | 100,0% | no disponible |
| Coincidencia exacta de argumentos Rupiah shorthand | 99,29% | no disponible |

No se han publicado resultados estandar de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores provienen del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3,5 GB para Q4_K_M (peso 2,33 GB mas overhead); aproximadamente 4,5-6 GB para Q8_0 (peso 3,99 GB mas overhead).
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM o mas; el uso prioritario declarado es local en CPU o GPU de consumo, sin especificar una lista concreta.
- GPU de consumo: si, cualquiera con 4 GB para Q4_K_M o 6 GB para Q8_0
- Despliegue: Ollama (una linea por variante), `llama.cpp` (`llama-cli` y `llama-server`) y el adaptador LoRA F16 en GGUF con `Modelfile` sobre `qwen3:4b`. El autor no documenta otras integraciones.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: el autor no infiere tamanos de peso ni VRAM a partir del recuento de parametros en el repositorio; las estimaciones anteriores se derivan de los tamanos de fichero GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metricas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgent-4B v1.0 GGUF | ~4B | 8192 en ejemplo oficial (maximo nativo no disponible) | 99,76% exito en `nusatool-bench` (metrica del autor) | Apache 2.0 | GGUF + LoRA en Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | no disponible | 49,52% exito en `nusatool-bench` segun el autor | no disponible en la informacion | Hugging Face, safetensors |
| NusaAgent v2 Qwen3-8B GGUF | ~8B | no disponible | no disponible | no disponible en la informacion | Hugging Face (`ridloabelian/nusaagent-v2-qwen3-8b-gguf`) |
| Otros modelos de agentes en indonesio de la misma clase | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la model card; al estar entrenado predominantemente en indonesio, es probable un sesgo cultural y linguistico hacia ese idioma, aunque no se cuantifica.
- Riesgo de alucinacion: el modelo base y el ajuste son propensos a alucinar fuera del dominio de entrenamiento; el autor solo reporta metricas de abstencion y defensa de inyeccion, no de fidelidad factual general.
- Contexto e idioma: el soporte linguistico se limita a `id` y `en`; el contexto efectivo recomendado es 8192 tokens, y no se detalla el maximo nativo.
- Evaluacion: los resultados de `nusatool-bench` son del propio autor y no han sido verificados; el conjunto podria no ser representativo del comportamiento en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que debe verificarse; la model card no incluye la licencia exacta del base, que en el repositorio original de Qwen si esta documentada.
- Advertencia de version: existe una version posterior de 8B v2.0; este 4B v1.0 se mantiene como opcion ligera de borde, por lo que puede recibir menos actualizaciones.
- Riesgo operativo: la model card no documenta un proceso de evaluacion independiente, sujecion a pruebas adversariales exhaustivas ni garantias de seguridad fuera de las metricas propias declaradas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-gguf
- Adaptador LoRA (safetensors): https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-lora
- Dataset de evaluacion: https://huggingface.co/datasets/ridloabelian/nusatool-bench
- Version 8B v2.0 GGUF: https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-gguf
- Playground en Hugging Face Spaces: https://huggingface.co/spaces/ridloabelian/nusaagent-playground
- SDK / stack: https://github.com/ridloabelian/nusastack
- Starter kit: https://github.com/ridloabelian/nusastack-starter-kit
- Informe tecnico (arXiv 2612.31735): https://arxiv.org/abs/2612.31735
- Perfil del autor en Google Scholar: https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- Perfil del autor en ORCID: https://orcid.org/0009-0004-6302-5608
