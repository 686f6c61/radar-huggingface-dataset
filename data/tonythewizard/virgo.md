# TonyTheWizard/Virgo

## Resumen

Virgo es una familia de modelos de lenguaje en formato GGUF desarrollada por TonyTheWizard, pensada para ejecucion local y offline en GPU de consumo y portatiles mediante `llama.cpp` y `Ollama`. El repositorio agrupa tres variantes cuantizadas con `imatrix` en `IQ4_XS`: Virgo-1-Pro (2,2 GB), Virgo-1 (964 MB) y Virgo-Coder (633 MB), todas orientadas a generacion de codigo, razonamiento y conversacion en italiano e ingles.

El modelo esta disenado con una filosofia de cero dependencias de nube y cero telemetria, priorizando el rendimiento por megabyte en hardware modesto. Segun los datos del autor, la variante Pro alcanza 154,5 tok/s y un 81,10% en HumanEval 164 (1-shot) sobre una RTX 3070 Ti de 8 GB de VRAM, mientras que Virgo-Coder supera los 500 tok/s en el mismo equipo.

Su relevancia actual radica en la demanda creciente de asistentes de codigo y chat ejecutables integramente en local, con licencia MIT permisiva y compatibilidad directa con el ecosistema `llama.cpp`, `Ollama` y `LM Studio`. Los metadatos del Hub indican 4.022.468.096 parametros de pesos completos y un tamano de repositorio de 3,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante concreta en la model card) |
| Parametros totales | 4.022.468.096 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (configuracion recomendada en `Modelfile` y ejemplos de `llama.cpp`) |
| Tipos de cuantizacion | IQ4_XS con calibracion `imatrix` |
| Idiomas soportados | Italiano (it) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (tres ficheros: Virgo-1-Pro.gguf, Virgo-1.gguf, Virgo-Coder.gguf) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna mas alla de tratarse de un modelo de lenguaje de tipo transformer empaquetado en GGUF. Tampoco detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los metadatos del Hub reflejan 4.022.468.096 parametros de pesos completos.

La innovacion tecnica destacable es el uso de calibracion `imatrix` para la cuantizacion `IQ4_XS`, que segun el autor maximiza la fluidez en codigo, razonamiento e italiano/ingles por megabyte. Los tres ficheros son pesos GGUF autocontenidos, listos para `llama.cpp`, `Ollama`, `LM Studio` y runners locales compatibles. El autor recomienda `repeat_penalty` de 1,08 y contexto de 8192 tokens.

## Capacidades

- Generacion de texto conversacional en italiano e ingles.
- Generacion de codigo en C y Python (segun la model card).
- Razonamiento y resolucion de problemas de programacion en modo 1-shot y agentico (evaluado con HumanEval 164).
- Ejecucion 100% offline, sin dependencias de nube ni telemetria.
- Compatibilidad con API local estilo OpenAI mediante `llama-server`.
- Integracion directa con `Ollama` (version >= 0.4) y `llama.cpp`.
- No se menciona soporte explicito de tool calling, function calling, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente de codigo en local para desarrolladores: Virgo-1-Pro (2,2 GB) permite autocompletar y generar funciones en C y Python sin conexion, con 81,10% en HumanEval 164 (1-shot) y 154,5 tok/s en una RTX 3070 Ti.
- Autocompletado ultrarrápido en IDE: Virgo-Coder (633 MB) supera los 500 tok/s, adecuado para sugerencias en tiempo real donde la latencia es critica.
- Chat conversacional en portatiles sin GPU dedicada: Virgo-1 (964 MB) cabe en CPU y GPU integradas, ofreciendo un asistente sub-1 GB con 254,7 tok/s en GPU de consumo.
- Servidor de API local compatible con OpenAI: `llama-server -m Virgo-1-Pro.gguf -ngl 99 -c 8192 --port 8080` expone un endpoint que aplicaciones existentes pueden consumir sin cambiar el cliente.
- Entornos con requisitos de privacidad o air-gapped: al ejecutarse con `HF_HUB_OFFLINE=1` y sin telemetria, es apto para entornos donde los datos no pueden salir de la maquina.
- Prototipado rapido de agentes de codigo en italiano: la fluidez bilingue it/en y el modo agentico evaluado en HumanEval permiten construir asistentes para equipos italoparlantes.
- Despliegue en contenedores ligeros: los ficheros de 633 MB a 2,2 GB facilitan imagenes Docker pequenas con `Ollama` o `llama.cpp`.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos 100% offline (`HF_HUB_OFFLINE=1`) sobre una NVIDIA RTX 3070 Ti (8 GB VRAM) con `llama.cpp` CUDA (`sm_86`):

| Modelo | Tamano | Cuantizacion | Velocidad (RTX 3070 Ti) | HumanEval 164 (1-shot) | HumanEval 164 (agentico) |
|---|---:|---|---:|---:|---:|
| Virgo-1-Pro.gguf | 2,2 GB | IQ4_XS (imatrix) | 154,5 tok/s | 81,10% | 86,59% |
| Virgo-1.gguf | 964 MB | IQ4_XS (imatrix) | 254,7 tok/s | 64,02% | 65,85% |
| Virgo-Coder.gguf | 633 MB | IQ4_XS (imatrix) | 500,8 tok/s | 37,20% | 54,88% |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para Virgo-1-Pro (2,2 GB de pesos), 1,2-1,5 GB para Virgo-1 (964 MB) y 0,8-1 GB para Virgo-Coder (633 MB), considerando overhead de contexto de 8192 tokens.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM para la variante Pro; RTX 3060, RTX 3070 Ti (equipo de referencia del autor), RTX 4060 y superiores funcionan con holgura. Para las variantes menores basta con 2 GB de VRAM.
- Cabe en GPU de consumo: si, las tres variantes caben en GPUs consumer de gama media y en portatiles con GPU integrada para las versiones de 964 MB y 633 MB.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), `Ollama` (>= 0.4, con `ollama run hf.co/TonyTheWizard/Virgo:...`), `LM Studio` y runners compatibles con GGUF.
- Latencia y throughput estimados: 154,5 tok/s (Pro), 254,7 tok/s (Virgo-1) y 500,8 tok/s (Virgo-Coder) en RTX 3070 Ti con CUDA; no hay datos para CPU u otras GPU.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. La model card solo reporta resultados propios entre las tres variantes de la familia Virgo. Como referencia de categoria, los modelos GGUF cuantizados de 1-4B orientados a codigo local (por ejemplo, variantes Qwen2.5-Coder o Llama 3.2 en GGUF) compiten en el mismo nicho, pero no se han facilitado metricas comparativas que permitan una tabla rigurosa.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni evaluaciones de seguridad; se recomienda auditoria propia antes de uso en produccion.
- Riesgo de alucinacion no cuantificado: no hay datos de benchmarks de fidelidad o tasas de alucinacion.
- Cobertura linguistica limitada a italiano e ingles; el rendimiento en otros idiomas no esta documentado.
- Contexto maximo recomendado de 8192 tokens; no se indica soporte de ventanas mayores.
- Rendimiento en HumanEval de Virgo-Coder notablemente inferior (37,20% 1-shot) frente a Virgo-1-Pro (81,10%), por lo que no es adecuado para tareas de codigo complejas.
- Los benchmarks proceden del propio autor y de un unico equipo (RTX 3070 Ti); no hay validacion independiente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Licencia MIT: permisiva para uso comercial, pero sin garantias ni soporte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/TonyTheWizard/Virgo
