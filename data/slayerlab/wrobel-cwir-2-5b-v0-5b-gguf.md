# SlayerLab/Wrobel-Cwir-2.5B-v0.5b-GGUF

## Resumen

Wrobel-Cwir-2.5B-v0.5b-GGUF es la cuantizacion en formato GGUF del checkpoint experimental `SlayerLab/Wrobel-Cwir-2.5B-v0.5b`, un modelo de lenguaje de 2,46 mil millones de parametros desarrollado por Fabryka AI / SlayerLab (Arkadiusz Słota). Se trata de una variante polaca-primero (con soporte de ingles) disenada para operar como agente autonomo de codigo y uso de herramientas dentro de `Oh-My-Pi` (OMP), LM Studio y `llama-server --jinja`. La ficha corresponde a una version `v0.5` obtenida tras 36 pasos de aprendizaje por refuerzo con recompensas verificables (RLVR), cuyo efecto el propio autor califica de no concluyente.

El modelo emplea una arquitectura hibrida de 36 capas que combina `ShortConv` con atencion de consultas agrupadas (Grouped-Query Attention), lo que lo encuadra en la familia tecnica LFM3 de Liquid. El archivo GGUF se genero con `llama.cpp` (release `b13561`) a partir de los pesos `bf16` del repositorio base, e incluye una plantilla Jinja de chat ajustada para bucles multi-turno compatibles con OpenAI y con soporte de tool calling.

Su relevancia actual es acotada pero util para quien busque un modelo pequeno (menos de 2,5 GB en Q8_0), ejecutable en hardware de consumo, orientado a agentes de programacion y con licencia LFM Open License v1.0, que permite uso comercial solo a entidades con ingresos anuales no superiores a 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida: 36 capas `ShortConv` + Grouped-Query Attention (familia LFM3) |
| Parametros totales | 2.458.992.960 (2,46B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens en la configuracion de servicio recomendada (`-c 65536`) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (archivos GGUF publicados) |
| Idiomas soportados | pl (polaco, idioma principal), en (ingles) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | GGUF (generado con `llama.cpp` b13561 desde `bf16`) |

Archivos publicados:

| Archivo | Cuantizacion | Tamano | Destino de despliegue |
|---|---|---|---|
| `cwir-2.5b-v0.5b-Q8_0.gguf` | Q8_0 | 2,44 GiB (2.622.629.024 B) | Cuantizacion de 8 bits para codigo y tool calling multi-turno en OMP (el archivo usado en `W1`) |
| `cwir-2.5b-v0.5b-Q4_K_M.gguf` | Q4_K_M | 1,43 GiB (1.536.427.168 B) | Version de 4 bits mas pequena; no medida |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido de 36 capas que alterna bloques `ShortConv` (convoluciones cortas) con capas de atencion con consultas agrupadas (GQA), esquema propio de la familia LFM3 de Liquid. El modelo base proviene de la receta `v0.5`, sobre la que se aplico una fase de RLVR de 36 pasos; los metadatos GGUF (`general.name` = `Wrobel-Cwir-2.5B-v0.5-R`, `general.finetune` = `R_patched`) conservan la etiqueta interna `R` de esa ejecucion de refuerzo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como SFT, DPO o RLHF adicionales.

La conversion a GGUF solo modifica, ademas de la cuantizacion, la plantilla Jinja incrustada: el prompt de generacion emite siempre un prefijo cerrado de etiquetas think (con `enable_thinking` en `false` por defecto) y los argumentos de tool call codificados como cadena JSON se parsean mediante `fromjson`, lo que habilita bucles de herramientas multi-turno compatibles con OpenAI sin flags adicionales en el cliente. El autor advierte de que el checkpoint es experimental: en el pool de tareas RL la tasa de exito paso del 3,9 % al 6,3 %, con pruebas apareadas p = 0,34 y p = 0,11, valores que no permiten concluir un efecto real; ademas, el bucle agente real de 60 tareas (`OMP`, `W1`) no se ha medido aun para esta variante. La referencia medida es `SlayerLab/Wrobel-Cwir-2.5B-v0.5-GGUF`. Como caveat de entrenamiento, las ejecuciones de la receta `v0.5` buscaron en el disco desde la raiz (`find /`) dentro del bucle de agente.

## Capacidades

- Generacion de texto conversacional en polaco e ingles, con identidad declarada como "Wróbel-Ćwir 2.5B v0.4" (los datos de identidad se mantuvieron sin cambios de forma deliberada).
- Razonamiento y resolucion de tareas de codigo dentro de un bucle de agente local.
- Tool calling y function calling compatibles con la API de OpenAI, con argumentos JSON parseados mediante `fromjson` y soporte de bucles multi-turno sin flags extra.
- Operacion como agente autonomo en `Oh-My-Pi` (OMP), LM Studio y `llama-server --jinja`, incluyendo uso de herramientas de tipo `glob` y `grep` sobre un repositorio.
- Modo de pensamiento controlado por la plantilla: el prompt emite un prefijo cerrado de etiquetas think y `enable_thinking` es `false` por defecto.
- Capacidad multilingue limitada a pl y en.
- No se documentan capacidades de vision, audio ni modalidad distinta de texto.

## Casos de uso

- Agente de programacion local sobre repositorios: ejecutado con `llama-server --jinja -c 65536 --n-gpu-layers 99` y conectado por `http://127.0.0.1:1234/v1`, el modelo puede encadenar lecturas de archivo, `glob` y `grep` dentro del directorio del proyecto; es adecuado porque su contexto de 65.536 tokens permite mantener el estado de un repositorio mediano en multiples iteraciones.
- Automatizacion de tareas de edicion de codigo en entornos con GPU de consumo: el archivo Q8_0 (2,44 GiB) cabe en tarjetas con 4-8 GB de VRAM, lo que permite desplegarlo en estaciones de trabajo sin infraestructura dedicada.
- Evaluacion de agentes con recompensas verificables (RLVR): investigadores que quieran reproducir o extender el pipeline de RL de SlayerLab pueden usar este GGUF (o el bf16) como punto de partida para medir tasas de exito en pools de tareas con verificacion automatica, teniendo en cuenta que la propia ficha reporta resultados no concluyentes.
- Asistentes de codigo en polaco: el modelo tiene el polaco como idioma primario, por lo que es adecuado para equipos que trabajen en ese idioma y necesiten generacion de codigo y explicaciones tecnicas en la misma lengua.
- Bucles de tool calling en pipelines compatibles con OpenAI: gracias a la plantilla Jinja que parsea argumentos JSON con `fromjson`, puede integrarse en clientes u orquestadores que ya consuman la API OpenAI sin adaptadores adicionales.
- Pruebas de cuantizacion y despliegue en `llama.cpp`: con dos archivos publicados (Q8_0 y Q4_K_M) y hashes SHA256 documentados, sirve como caso de prueba para validar conversiones y comparar calidad entre cuantizaciones en entornos de desarrollo.
- Integracion en OMP lanzado dentro del directorio objetivo: el propio autor recomienda iniciar `omp` en el repositorio de destino (y no en `%TEMP%`) para acotar los escaneos de `glob`/`grep`, un caso practico de uso acotado y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos de evaluacion presentes en la ficha son de la propia fase de RL: tasa de exito en el pool de tareas RL de 3,9 % a 6,3 %, con pruebas apareadas p = 0,34 y p = 0,11, y la ausencia de medicion del bucle `W1` de 60 tareas en `OMP` para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5-3 GB en Q8_0 (archivo de 2,44 GiB) y en torno a 1,5-2 GB en Q4_K_M (archivo de 1,43 GiB), mas el margen del contexto KV cache para la longitud configurada.
- GPU recomendadas: no se indican modelos concretos en la informacion disponible; con `--n-gpu-layers 99` el autor asume descarga completa de capas en GPU, compatible con tarjetas de 4-8 GB o superiores.
- Cabe en GPU de consumo: si, dado el tamano de los archivos (1,43-2,44 GiB); el autor no especifica modelos de tarjeta concretos.
- Opciones de despliegue: `llama-server` (con `--jinja -c 65536 --n-gpu-layers 99 --host 127.0.0.1 --port 1234`), LM Studio y `Oh-My-Pi` (OMP) u otros clientes compatibles con la API OpenAI contra `http://127.0.0.1:1234/v1`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SlayerLab/Wrobel-Cwir-2.5B-v0.5b-GGUF | 2,46B | 65.536 (config. de servicio) | RL no concluyente (3,9 % → 6,3 %, p = 0,34 / 0,11); `W1` no medido | LFM Open License v1.0 | GGUF Q8_0 y Q4_K_M |
| SlayerLab/Wrobel-Cwir-2.5B-v0.5-GGUF | 2,5B | no disponible | Version de referencia medida en el bucle `W1` | LFM Open License v1.0 | GGUF en Hugging Face |
| SlayerLab/Wrobel-Cwir-2.5B-v0.5b (bf16) | 2,46B | no disponible | Base sin cuantizar del presente GGUF | LFM Open License v1.0 | Pesos bf16 en Hugging Face |

No se dispone de modelos comparables de terceros con datos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental: el efecto del RLVR de 36 pasos es no concluyente (p = 0,34 y p = 0,11) y el bucle agente real `W1` de 60 tareas en `OMP` no se ha medido para esta variante.
- Riesgo de operacion insegura: las ejecuciones de la receta `v0.5` realizaron busquedas desde la raiz del sistema (`find /`) dentro del bucle de agente; el autor recomienda ejecutar en sandbox porque el modelo puede listar o leer archivos fuera del directorio del proyecto.
- Limite de licencia comercial: la LFM Open License v1.0 solo autoriza uso comercial a usuarios o entidades con ingresos anuales no superiores a 10 millones de dolares (seccion 5).
- Riesgo de alucinacion: no se documenta una evaluacion especifica; los resultados de tareas son bajos (tasa de exito del 6,3 % en el pool RL), lo que sugiere fiabilidad insuficiente para tareas criticas sin supervision.
- Ambiguedad de version: el modelo se presenta como "Wróbel-Ćwir 2.5B v0.4" porque los datos de identidad no se actualizaron, aunque el checkpoint es `v0.5b`.
- Sesgos conocidos: no disponibles; la ficha no incluye analisis de sesgos.
- Idiomas: solo pl y en; el rendimiento fuera de esos idiomas no esta documentado.
- Advertencia del autor: checkpoint de investigacion experimental; las salidas y las llamadas a herramientas requieren ejecucion en sandbox y no constituyen asesoramiento profesional.
- Contexto: la longitud de 65.536 tokens corresponde a la configuracion de servicio recomendada, no a un valor declarado de contexto nativo en la informacion disponible.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5b-GGUF
- Modelo base (bf16): https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5b
- Version de referencia medida: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5-GGUF
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5b-GGUF/blob/main/LICENSE
- Aviso de modificaciones: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5b-GGUF/blob/main/MODIFIED.txt
- Atribucion de datos de terceros: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5b-GGUF/blob/main/THIRD_PARTY_DATA_ATTRIBUTION.md
