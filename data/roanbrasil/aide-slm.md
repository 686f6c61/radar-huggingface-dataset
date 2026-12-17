# roanbrasil/aide-slm

## Resumen

AIDE-SLM 0.5B es un modelo de lenguaje pequeno (SLM) de 0,5 mil millones de parametros desarrollado por Daath AI (repositorio de roanbrasil) como modelo complementario desacoplado para AIDE (Artificial Intelligent Development Environment). Se trata de un fine-tuning mediante LoRA sobre el modelo base Qwen/Qwen2.5-Coder-0.5B-Instruct, orientado a generar artefactos especificos del ecosistema AIDE: manifiestos `aide.yaml`, bloques `@aide.node(...)` en Python y TypeScript, ficheros de politicas y evaluaciones, y configuraciones de tablero y escuadrones de agentes.

El modelo destaca por su portabilidad: se distribuye en formato GGUF cuantizado Q8_0 de 507 MB, funciona completamente offline en portatiles con CPU o dispositivos edge, y alcanza entre 220 y 490 tokens por segundo en GPUs de consumo. Su licencia Apache 2.0 y su integracion con Ollama y con el plugin oficial `plugins/portable-slm/` de AIDE lo convierten en una opcion practica para flujos de desarrollo asistido en entornos aislados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-0.5B-Instruct) |
| Parametros totales | 0,5B (500 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (507 MB); el modelo base admite otras cuantizaciones GGUF |
| Idiomas soportados | Ingles (en), portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de 0,5B parametros especializado en codigo. Sobre esa base se aplico un fine-tuning con LoRA de rango r=16, alpha=32, precision bfloat16 y schedule coseno.

El dataset de entrenamiento consta de 290 ejemplos SFT deduplicados y libres de PII, procedentes del repositorio github.com/roanbrasil/aide-slm. El entrenamiento se realizo en una NVIDIA GeForce RTX 3080 de 10 GB, con 185 pasos completados en 79,35 segundos, un pico de VRAM de 4.642,7 MB y una perdida final de entrenamiento de 0,7321. La version documentada en la model card es v0.3.0.

## Capacidades

- Generacion de manifiestos `aide.yaml` validos.
- Generacion de bloques `@aide.node(...)` en Python y TypeScript para los 18 tipos disponibles.
- Produccion de ficheros `policies/*.yaml`, `evals/*.yaml`, `.aide/board.yaml` y `agents/squads/*.yaml`.
- Generacion de endpoints FastAPI con Pydantic v2 y suites de QA con `TestClient`.
- Emision de payloads JSON estrictos para tool calling.
- Generacion de comandos exactos de la CLI `aide`.
- Ejecucion completamente offline o en entornos air-gapped sobre CPU o dispositivos edge.
- Capacidades multilingues limitadas a ingles y portugues.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de manifiestos de proyecto AIDE: el modelo produce ficheros `aide.yaml` validos que el plugin `plugins/portable-slm/` detecta automaticamente, lo que permite arrancar proyectos nuevos sin escribir la configuracion a mano.
- Creacion de nodos de grafo en Python y TypeScript: genera bloques `@aide.node(...)` de los 18 tipos soportados, util para prototipar pipelines de agentes en el IDE AIDE.
- Generacion de endpoints FastAPI con Pydantic v2: el fine-tuning sobre ejemplos de codigo permite producir handlers y modelos de validacion coherentes, junto con suites de QA basadas en `TestClient`.
- Tool calling en agentes locales: emite payloads JSON estrictos que pueden alimentar directamente a un orquestador de herramientas sin postprocesado adicional.
- Asistencia en entornos air-gapped: al ejecutarse en CPU con un GGUF Q8_0 de 507 MB, es adecuado para portatiles sin GPU o dispositivos edge donde no se puede depender de APIs externas.
- Automatizacion de politicas y evaluaciones: genera ficheros `policies/*.yaml` y `evals/*.yaml` que definen reglas y pruebas dentro de un proyecto AIDE.
- Generacion de comandos CLI: produce invocaciones exactas de la CLI `aide`, util para scripts de automatizacion y documentacion reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son de inferencia: entre 220 y 490 tokens por segundo en GPUs de consumo, y funcionamiento viable en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el GGUF Q8_0 ocupa 507 MB en disco, por lo que la huella en memoria es del orden de menos de 1 GB.
- GPU recomendadas: el entrenamiento se realizo en una RTX 3080 de 10 GB (pico de 4.642,7 MB); para inferencia basta con cualquier GPU de consumo.
- Cabe en GPU de consumo: si, incluida cualquier RTX moderna y GPUs integradas con memoria suficiente.
- Cabe en CPU: si, el modelo esta disenado para ejecutarse en portatiles solo-CPU.
- Opciones de despliegue: Ollama (via `ollama run hf.co/roanbrasil/aide-slm:Q8_0` o `ollama create aide-slm:latest -f Modelfile`), llama.cpp (formato GGUF), y el plugin `plugins/portable-slm/` de AIDE.
- Latencia y throughput estimados: 220-490 tokens por segundo en GPUs de consumo; latencia en CPU no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AIDE-SLM 0.5B | 0,5B | No disponible | Apache 2.0 | Hugging Face (GGUF, LoRA), Ollama |
| Qwen2.5-Coder-0.5B-Instruct | 0,5B | No disponible | Apache 2.0 | Hugging Face |
| Modelos SLM de codigo de ~0,5B (p. ej. variantes de StarCoder/CodeLlama) | 0,5B-1B | No disponible | Variable | Hugging Face |

La comparativa directa con alternativas concretas no esta disponible en la informacion proporcionada. El modelo base Qwen2.5-Coder-0.5B-Instruct es la referencia natural, ya que AIDE-SLM es un fine-tuning LoRA sobre el mismo.

## Limitaciones y advertencias

- Tamano muy reducido (0,5B): la calidad en tareas generales de razonamiento o codigo fuera del dominio AIDE sera limitada.
- Entrenamiento con solo 290 ejemplos: el modelo esta fuertemente especializado en artefactos AIDE y puede degradarse en peticiones genericas.
- Idiomas limitados a ingles y portugues; no hay soporte declarado de castellano.
- Longitud de contexto no documentada: no se puede asumir una ventana amplia para conversaciones multi-turno largas.
- Riesgo de alucinacion en payloads JSON y comandos CLI: conviene validar la salida antes de ejecutarla.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero el modelo base Qwen2.5-Coder-0.5B-Instruct tambien es Apache 2.0, por lo que no hay conflicto de licencias.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente, sin validacion externa.
- Tamano del repo en Hugging Face reportado como 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o que el repo solo contiene metadatos y adaptadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roanbrasil/aide-slm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Repositorio AIDE: https://github.com/roanbrasil/aide
- Repositorio de datos y entrenamiento: https://github.com/roanbrasil/aide-slm
