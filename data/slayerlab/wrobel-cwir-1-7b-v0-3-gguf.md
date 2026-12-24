# SlayerLab/Wrobel-Cwir-1.7B-v0.3-GGUF

## Resumen

Wrobel-Cwir-1.7B-v0.3-GGUF es la version cuantizada en formato GGUF del modelo SlayerLab/Wrobel-Cwir-1.7B-v0.3, desarrollado por SlayerLab (Fabryka AI, Arkadiusz Słota). Se trata de un modelo de lenguaje de 1.728.801.600 parametros (~1,73B) orientado a polaco como idioma principal, disenado para funcionar como agente autonomo de programacion y uso de herramientas (tool calling) en local.

El modelo parte de una arquitectura hibrida de 24 capas que combina ShortConv (convoluciones cortas) con atencion Grouped-Query Attention (GQA), una variante de la familia LFM3 (Liquid Foundation Model 3). Su objetivo es ejecutarse en entornos de desarrollo locales como Oh-My-Pi (OMP v19.7.1+), LM Studio o llama-server con soporte `--jinja`, ofreciendo bucles multi-turno compatibles con la API de OpenAI para tool calling.

Esta version GGUF ha sido convertida con llama.cpp release b13561 directamente desde los pesos bf16 del modelo base. Es relevante ahora porque permite desplegar un agente de codigo en polaco e ingles en equipos de consumo, con huellas de 1.02 GiB (Q4_K_M) o 1.72 GiB (Q8_0), y porque incorpora un chat template Jinja ajustado para tool calling JSON sin necesidad de flags adicionales en el cliente. Requiere un runtime llama.cpp con soporte LFM3 (release b11960 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas ShortConv + Grouped-Query Attention (familia LFM3) |
| Parametros totales | 1.728.801.600 (~1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens (ejemplo de despliegue `-c 65536`); entrenamiento SFT multi-turno verificado a 32K |
| Tipos de cuantizacion | Q8_0 (1.72 GiB) y Q4_K_M (1.02 GiB) |
| Idiomas soportados | pl (polaco), en (ingles) |
| Licencia | LFM Open License v1.0 (lfm1.0, etiquetada como "other") |
| Formato de pesos | GGUF (generado desde bf16 con llama.cpp b13561) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida de 24 capas que alterna bloques ShortConv con capas de atencion Grouped-Query Attention (GQA), perteneciente a la familia LFM3. Esta combinacion reduce el coste computacional de la atencion clasica manteniendo capacidad de modelado de contexto largo, lo que permite un entrenamiento y despliegue eficientes para un modelo de 1,73B. La cuantizacion GGUF no modifica la arquitectura: solo cambia la precision de los pesos y un bloque de generacion Jinja embebido en el chat template.

El entrenamiento del modelo base se realizo mediante SFT multi-turno verificado por ejecucion a 32K tokens de contexto (segun indica la model card del modelo base). La model card de esta version GGUF no detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. Como innovacion en el template, `enable_thinking` se establece por defecto en `false` (emitiendo un prefijo `think` cerrado) y los argumentos de tool calling serializados como JSON string se parsean mediante `fromjson`, habilitando bucles OpenAI-compatibles multi-turno sin flags adicionales del cliente.

## Capacidades

- Generacion de texto conversacional en polaco e ingles, con especial enfasis en polaco.
- Razonamiento sobre codigo y resolución de tareas de programacion dentro de un repositorio.
- Tool calling / function calling con argumentos en JSON, compatible con la API de OpenAI.
- Soporte de agentes y razonamiento multi-paso, orientado a flujos tipo OMP (Oh-My-Pi) con subtareas (`task` subagents).
- Gestion de contexto largo: soporta hasta 65.536 tokens en servidor llama.cpp y fue entrenado con SFT multi-turno verificado por ejecucion a 32K.
- Modo thinking controlable via `enable_thinking` (desactivado por defecto en el template).
- Capacidad multilingue limitada a polaco e ingles.

## Casos de uso

- Asistente de programacion local en IDE o terminal: el modelo puede ejecutarse con llama-server `--jinja` o LM Studio y resolver tareas de codigo dentro de un repositorio usando tool calling para `glob`/`grep`, edicion y ejecucion de comandos en un entorno OMP.
- Agentes autonomos de subtareas en CI/CD local: con 1.02 GiB en Q4_K_M y 65.536 tokens de contexto, permite lanzar varios subagentes `task` en paralelo en una sola GPU de consumo o incluso en CPU.
- Atencion al cliente en polaco: conversaciones multi-turno con contexto largo y respuestas en polaco, aprovechando la ventana de contexto extendida y el formato conversacional.
- Automatizacion de tareas de mantenimiento en repositorios polacos: indexado de codigo, generacion de parches y documentacion mediante llamadas a herramientas estructuradas.
- Evaluacion e investigacion de arquitecturas hibridas LFM3: el modelo sirve como referencia cuantizada para estudiar ShortConv + GQA en tareas de agente.
- Prototipado de agentes con API OpenAI-compatible: se puede conectar cualquier cliente OpenAI-compatible a `http://127.0.0.1:1234/v1` para probar flujos de tool calling sin cambios en el cliente.
- Ejecucion en portatiles y entornos sin GPU dedicada: la version Q4_K_M de 1.02 GiB permite inferencia en CPU con llama.cpp para tareas de codigo y tool calling.

## Benchmarks y rendimiento

La model card de esta version GGUF remite a la model card del modelo base para las tablas de evaluacion. Los datos explicitamente citados son:

| Evaluacion | Resultado | Notas |
|---|---|---|
| OMP v19.7.1 held-out decision accuracy | 24,64% -> 62,32% | Mejora del modelo base v0.3 frente a una version previa |
| NARZĘDZIA-PL | 81,25% macro | Evaluacion de herramientas en polaco |
| IFEVAL-PL v4 | Referenciado sin cifra en la informacion disponible | Segun model card del modelo base |
| MMLU, HumanEval, GSM8K | no disponible | No se han publicado resultados en la informacion disponible |

## Requisitos de hardware

- VRAM estimada en inferencia: ~1.0-1.1 GiB para Q4_K_M (1.02 GiB de pesos) y ~1.7-1.8 GiB para Q8_0 (1.72 GiB de pesos), mas la memoria de contexto KV; con 65.536 tokens de contexto la huella crece en funcion de la capa de atencion.
- GPU recomendadas: cualquier GPU con >= 2-3 GiB de VRAM efectiva; no se requiere A100 ni H100. En consumer GPU caben RTX 4090, RTX 3080, RTX 3060 (12 GB), incluso GPU integradas con 4-6 GB compartidos.
- Cabe en consumer GPU: si, tanto en GPU dedicadas como en CPU-only usando `--n-gpu-layers 0` o parcial.
- Opciones de despliegue: llama.cpp (b11960 o superior con soporte LFM3, ejemplo b13561), llama-server `--jinja`, LM Studio (versiones recientes; las antiguas reportan "unsupported architecture"), clientes OpenAI-compatibles y OMP v19.7.1+.
- Latencia y throughput: no disponible en la informacion proporcionada. El tamaño reducido (1,73B) sugiere throughput alto en GPU de consumo, pero no hay cifras medidas.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Se puede senalar como referencia que el modelo comparte familia con LFM3 (Liquid Foundation Model 3) y que su nicho (agente polaco de codigo y tool calling en 1,7B) no tiene una comparacion directa documentada en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.3-GGUF | 1,73B | hasta 65.536 | LFM 1.0 | Agente polaco tool-use | GGUF |
| Alternativas equivalentes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: es un checkpoint experimental de investigacion; la model card advierte explicitamente que las salidas y tool calls requieren ejecucion en sandbox y no constituyen asesoria profesional.
- Sesgos conocidos: no hay informacion disponible sobre sesgos especificos; al estar sesgado al polaco e ingles, el rendimiento en otros idiomas sera limitado.
- Limitaciones de contexto e idioma: soporta solo polaco e ingles; el entrenamiento SFT se verifico a 32K aunque el servidor admite 65.536 tokens, por lo que el rendimiento real mas alla de 32K no esta documentado.
- Restricciones de licencia: LFM Open License v1.0 permite uso comercial solo a usuarios o entidades con ingresos anuales no superiores a 10 millones de USD (seccion 5). Las obras derivadas deben incluir el aviso de cambio en `MODIFIED.txt` y las atribuciones de terceros en `THIRD_PARTY_DATA_ATTRIBUTION.md`.
- Caveat de produccion: requiere llama.cpp con soporte LFM3 (b11960+); LM Studio antiguo falla con "unsupported architecture". El chat template modifica el comportamiento de `enable_thinking` y el parseo de argumentos de herramientas, por lo que clientes no compatibles con su bloque Jinja pueden obtener resultados distintos.
- Recomendacion operativa de la model card: lanzar `omp` dentro del directorio del repositorio (no en `%TEMP%`) para acotar los escaneos de `glob`/`grep`.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.3-GGUF
- Modelo base en Hugging Face: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.3
- Licencia LFM Open License v1.0: referenciada como `LICENSE` en el repositorio del modelo
- Aviso de cambios: `MODIFIED.txt` en el repositorio del modelo
- Atribucion de datos de terceros: `THIRD_PARTY_DATA_ATTRIBUTION.md` en el repositorio del modelo
- llama.cpp (runtime requerido, b11960+): repositorio no enlazado en la informacion disponible
- Oh-My-Pi (OMP v19.7.1+): repositorio no enlazado en la informacion disponible
