# puranikyashaswinsharma/qwen4-35b-a3b-ferrotensor-q4

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura mixture-of-experts (MoE) desarrollado por el equipo Qwen (Alibaba). Cuenta con 35.000 millones de parametros totales, de los cuales aproximadamente 3.000 millones se activan por token, lo que le permite mantener un coste de inferencia cercano al de un modelo denso de 3B pese a su capacidad total. Esta ficha describe la conversion cuantizada a 4 bits publicada por el usuario puranikyashaswinsharma para el runtime Ferrotensor.

El artefacto publicado no es el modelo original, sino un empaquetado en formato FerroPack (un GGUF con una cola especifica de Ferrotensor) de aproximadamente 30 GiB. Su caracteristica principal es que Ferrotensor transmite los expertos desde el SSD en tiempo de ejecucion, de modo que el modelo puede operar en una maquina con solo 8 GB de memoria unificada, a costa de una velocidad de decodificacion reducida (unos 5 tokens por segundo en un Apple M2 MacBook Air).

Es relevante para desarrolladores que quieran experimentar con un MoE de 35B en hardware de consumo o en equipos modestos, siempre que acepten las restricciones del runtime (Ferrotensor 0.7.43 o superior, GPU Metal o Vulkan, y ausencia de soporte probado en otros motores de inferencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles de capas no disponibles |
| Parametros totales | 35.000 millones (aproximado, segun model card) |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 8192 tokens por defecto (configurable con `--context`); maximo no disponible |
| Tipos de cuantizacion | 4 bits (formato FerroPack); modo de calidad con sidecar de 8 bits no incluido en este repo |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con cola Ferrotensor (FerroPack); fichero unico `qwen4-35b-a3b-q4.ft.gguf` mas carpeta de tokenizer |
| Tamano del repositorio | 32.305.516.962 bytes (30,09 GiB) |
| Runtime requerido | Ferrotensor 0.7.43 o superior |
| Plataformas | macOS Apple silicon (Metal), Linux x86_64 (Vulkan), Windows (DX12, compilando desde fuente) |

## Arquitectura y entrenamiento

La model card del empaquetado no detalla la arquitectura interna del modelo base Qwen4-35B-A3B mas alla de indicar que es un MoE con 35B de parametros totales y unos 3B activos por token. No se especifican el numero de capas, la dimension oculta, el numero de expertos por capa ni el mecanismo de enrutamiento. Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del corpus, fases de RLHF o DPO) ni innovaciones tecnicas del modelo original.

La innovacion relevante de este artefacto es el sistema de despliegue: Ferrotensor mantiene en GPU solo una parte de los pesos (unos 2,2 GB en modo ligero) y transmite los expertos desde el disco a ranuras en memoria de video (`--expert-slots 8`), con lectura anticipada de la capa siguiente (`--read-ahead predict`) y dos hilos de lectura. La cache de conversacion consume 20 KiB por token (unos 160 MiB con la ventana por defecto de 8192 tokens). No se dispone de informacion sobre el proceso de cuantizacion mas alla de que es de 4 bits y que existe un modo de calidad con sidecar de 8 bits no incluido en el repositorio.

## Capacidades

- Generacion de texto conversacional en ingles, con temperatura, top-p y top-k configurables.
- Razonamiento y conocimiento general: la model card reporta que el pack conserva el 99,5 % del rendimiento del modelo completo en matematicas y el 102 % en conocimiento, medido sobre las mismas filas de evaluacion.
- Generacion de codigo: se reporta un 96,2 % del rendimiento del modelo completo en tareas de codigo.
- Tool calling / function calling: soportado, aunque el pack en modo ligero conserva solo el 80 % del rendimiento del modelo completo en llamadas a herramientas.
- Servidor compatible con la API de chat completions de OpenAI (`ferrotensor serve`), lo que permite integrarlo con clientes existentes.
- Cache de prompt para prefijos fijos (por ejemplo, mensajes de sistema), con configuracion de numero de ficheros y tamano maximo.
- Capacidades multimodales, de audio o de modo de pensamiento: no disponibles en la informacion proporcionada.
- Soporte multilingue: limitado al ingles segun los metadatos; no se documentan otros idiomas.

## Casos de uso

- Prototipado local de asistentes conversacionales: un desarrollador puede levantar `ferrotensor serve` en un portatil con 8 GB de memoria y consumir el modelo desde cualquier cliente compatible con la API de OpenAI, sin necesidad de GPU de datacenter.
- Evaluacion de modelos MoE de gran tamano en hardware de consumo: permite medir el comportamiento cualitativo de un MoE de 35B antes de invertir en infraestructura mayor, aceptando la latencia de unos 5 tokens por segundo.
- Generacion de codigo en entornos con recursos limitados: el pack conserva el 96,2 % del rendimiento del modelo completo en tareas de codigo, suficiente para autocompletado, explicacion de fragmentos o generacion de tests en flujos de desarrollo individuales.
- Experimentacion con tool calling y agentes simples: aunque el rendimiento en llamadas a herramientas cae al 80 % respecto al modelo completo, sigue siendo util para prototipos de agentes de un solo paso o pipelines internos no criticos.
- Analisis de documentos con contexto medio: la ventana por defecto de 8192 tokens y la cache de prompt permiten procesar conversaciones o documentos de varias paginas manteniendo un prefijo fijo cacheado.
- Despliegue en estaciones de trabajo Linux con GPU Vulkan: equipos sin CUDA pueden ejecutar el modelo gracias al backend Vulkan, lo que amplia el hardware compatible en entornos de investigacion.
- Pruebas de integracion continua de aplicaciones LLM: el servidor local con API compatible permite ejecutar tests de integracion contra un modelo real sin depender de servicios en la nube.

## Benchmarks y rendimiento

La model card no publica puntuaciones absolutas de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Solo reporta ratios de rendimiento del pack cuantizado respecto al modelo completo, medidos sobre las mismas filas y prompts:

| Medida | Resultado (pack / modelo completo) | Maquina y fecha |
|---|---|---|
| Matematicas | 0,995 | Apple M2 MacBook Air, 8 GB, 6 de diciembre de 2026 |
| Codigo | 0,962 | Apple M2 MacBook Air, 8 GB, 6 de diciembre de 2026 |
| Conocimiento | 1,020 | Apple M2 MacBook Air, 8 GB, 6 de diciembre de 2026 |
| Llamadas a herramientas (modo ligero) | 0,80 | Apple M2 MacBook Air, 8 GB, 6 de diciembre de 2026 |
| Velocidad de decodificacion (modo ligero) | Aproximadamente 5 tokens/s | Apple M2 MacBook Air, 8 GB, 6 de diciembre de 2026 |

No se han publicado resultados absolutos de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: probado en 8 GB de memoria unificada (Apple M2 MacBook Air). Mas memoria permite ampliar la cache de expertos y acelera la ejecucion.
- Disco: 31 GiB libres para el modelo y un SSD rapido, ya que los expertos se leen del fichero del pack durante la inferencia.
- Memoria de GPU: el modo ligero mantiene unos 2,2 GB de pesos en la GPU; los expertos se transmiten a ranuras y la cache de conversacion consume 20 KiB por token (unos 160 MiB con 8192 tokens).
- GPU compatibles: Apple silicon con Metal, GPU Vulkan en Linux x86_64, y DX12 en Windows compilando desde fuente. Si `ferrotensor info --check` no lista ninguna GPU, el modelo no puede ejecutarse.
- GPU recomendadas: no disponibles; la model card solo cita el M2 MacBook Air como maquina de prueba.
- Cabe en GPU de consumo: si, segun la model card, en equipos con 8 GB de memoria unificada o mas, siempre que la GPU soporte Metal o Vulkan.
- Opciones de despliegue: Ferrotensor 0.7.43 o superior (CLI y servidor con API OpenAI). No se ha probado en otros runtimes como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 5 tokens por segundo en decodificacion sobre Apple M2 MacBook Air con 8 GB; no se reportan datos para otras maquinas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks absolutos ni de especificaciones detalladas del modelo base que permitan una comparacion rigurosa con alternativas de la misma categoria. La siguiente tabla recoge unicamente los datos confirmados de este artefacto frente a lo que se conoce del modelo base:

| Modelo | Parametros | Activos por token | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (ferrotensor q4) | 35B | Aproximadamente 3B | 8192 por defecto | Apache 2.0 | FerroPack (GGUF + cola Ferrotensor) |
| Qwen4-35B-A3B (original) | 35B | Aproximadamente 3B | No disponible | Apache 2.0 | No disponible |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen en la informacion proporcionada modelos comparables adicionales con datos verificables.

## Limitaciones y advertencias

- El pack esta hecho exclusivamente para Ferrotensor y no se ha probado en otros runtimes; no es portable a llama.cpp, vLLM, Ollama ni TGI sin conversion adicional.
- El rendimiento en llamadas a herramientas cae al 80 % del modelo completo en modo ligero, lo que limita su uso en agentes o pipelines que dependan intensamente de function calling.
- La velocidad de decodificacion es de unos 5 tokens por segundo en el hardware de prueba, insuficiente para aplicaciones interactivas de baja latencia o alto throughput.
- El servidor integrado atiende una peticion a la vez, escucha solo en 127.0.0.1 y no tiene autenticacion; no debe exponerse en redes no confiables.
- El repositorio no incluye el sidecar de 8 bits del modo de calidad, por lo que es obligatorio ejecutar con `--no-q8-sidecar`.
- El modelo solo declara soporte de ingles; no se documentan capacidades multilingues.
- No se publican datos sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo original ni del pack.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del pack cuantizado en produccion.
- El modelo depende de lectura continua desde SSD; un disco lento degradara significativamente la velocidad de inferencia.
- En Windows es necesario compilar desde fuente y fijar `--expert-slots N` de forma explicita.

## Enlaces

- Repositorio del pack en Hugging Face: https://huggingface.co/puranikyashaswinsharma/qwen4-35b-a3b-ferrotensor-q4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Ferrotensor: https://github.com/puranikyashaswin/ferrotensor
- Release de Ferrotensor 0.7.43 para macOS: https://github.com/puranikyashaswin/ferrotensor/releases/download/v0.7.43/ferrotensor-cli-v0.7.43-aarch64-apple-darwin.tar.gz
- Release de Ferrotensor 0.7.43 para Linux: https://github.com/puranikyashaswin/ferrotensor/releases/download/v0.7.43/ferrotensor-cli-v0.7.43-x86_64-unknown-linux-gnu.tar.gz
