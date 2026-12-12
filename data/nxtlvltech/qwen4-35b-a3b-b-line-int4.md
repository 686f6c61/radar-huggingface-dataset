# nxtlvltech/Qwen4-35B-A3B-B-Line-int4

## Resumen

Qwen4-35B-A3B-B-Line-int4 es una cuantizacion a 4 bits (int4, grupo de 128) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por nxtlvltech. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, capaz de procesar texto e imagenes (pipeline image-text-to-text). Esta version comprime los expertos enrutados a int4 mediante AutoRound con calibracion en GPU, manteniendo el resto del checkpoint (tronco, tabla engram, capa MTP, tokenizer) byte a byte identico al original en BF16.

La relevancia de esta ficha esta en su formato de despliegue: los pesos no estan en safetensors estandar ni en GGUF, sino en el formato preempaquetado propio de Xenithium, un motor de inferencia de Niluthon. El modelo solo carga con B-Line (fork modificado de Xenithium mantenido por el autor) o con Xenithium v0.1.0 o superior. No funciona en transformers, vLLM, SGLang ni llama.cpp; para esos motores existe una copia en formato estandar (AutoRound/GPTQ) en el repositorio hermano `nxtlvltech/Qwen4-35B-A3B-B-Line-int4-std`.

El objetivo declarado es exprimir las tarjetas Intel Arc Pro B70 y B65 (arquitectura Battlemage, 32 GB de VRAM) con decodificacion especulativa mediante el drafter DFlash2 de RadixArk, alcanzando 439-443 tok/s por usuario en configuracion de dos tarjetas. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + imagen), base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo base) |
| Longitud de contexto | 1M tokens (hasta 1M en 2 tarjetas; 192K en 1 tarjeta; 131K en modo 16 GB; 65K en modo 12 GB) |
| Tipos de cuantizacion | int4 con grupo de 128 (AutoRound, 200 iteraciones, calibrado en GPU); KV cache int8/int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato preempaquetado propio de Xenithium/B-Line (no safetensors estandar, no GGUF); variante estandar AutoRound/GPTQ en repo hermano |
| Tamano del repositorio | 61,8 GB |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Motores compatibles | B-Line (fork de Xenithium), Xenithium v0.1.0+ |
| Revision de referencia | d22d73d8 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos, disenado para entrada multimodal (texto e imagen). Esta publicacion no entrena el modelo desde cero: parte del checkpoint BF16 oficial y re-cuantiza unicamente los expertos enrutados (`experts-L00..L39.safetensors`, 40 capas) a int4 con AutoRound y calibracion en GPU durante 200 iteraciones, usando exclusivamente datos publicos. El resto del checkpoint (tronco, tabla engram, capa MTP para decodificacion especulativa, tokenizer) permanece identico al original.

La innovacion tecnica de esta version es doble. Por un lado, la calibracion de los expertos con AutoRound en lugar del simple redondeo al vecino mas cercano (round-to-nearest), lo que reduce el error de cuantizacion en todos los dominios evaluados. Por otro, el empaquetado en el formato de Xenithium, que permite cargar el modelo con decodificacion especulativa mediante el drafter DFlash2 de RadixArk y con un modo de memoria reducida (small-card mode) que limita la VRAM a 16 o 12 GB a costa de contexto y concurrencia. La calibracion se midio sobre 81.880 posiciones held-out en fragmentos de 2.047 tokens nunca usados en el proceso de calibracion.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens en configuracion de dos tarjetas.
- Procesamiento de imagen y texto (image-text-to-text), lo que habilita tareas de descripcion, extraccion de informacion visual y respuesta sobre documentos escaneados.
- Razonamiento matematico: el autor reporta mayor throughput en tareas de matematicas (482 tok/s en tarjeta completa) que en chat (245 tok/s), lo que sugiere un uso intensivo en generacion de cadenas de razonamiento.
- Generacion de codigo: throughput de 324 tok/s en tarjeta completa, con calidad medida especificamente en el dominio code.
- Tool calling / function calling: la model card cita evaluacion sobre transcripciones reales de function calling y agentes (hermes-function-calling-v1, SWE-smith); B-Line rc4 corrige el renderizado de herramientas cuando `tool_choice: "none"` y devuelve llamadas escritas dentro del bloque de razonamiento.
- Agentes y razonamiento multi-paso: soportado mediante el bucle de herramientas del motor; rc4 pasa 18 de 18 ejecuciones en seis tareas de agente segun el autor.
- Capacidad de razonamiento extendido (thinking mode): la model card menciona que cada motor ejecuta su propio ajuste de thinking y que las llamadas a herramientas pueden aparecer dentro del bloque de razonamiento (etiquetas think).
- Decodificacion especulativa con drafter DFlash2 de RadixArk, que multiplica el throughput (439-443 tok/s frente a 186 tok/s sin drafter en dos tarjetas).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens en dos tarjetas Arc Pro B70, lo que permite mantener historiales largos y documentos de referencia en el mismo prompt sin truncar.
- Generacion de codigo en produccion: con tool calling y 324 tok/s en tarjeta completa, puede integrarse en pipelines de CI/CD para autocompletar, revisar parches y ejecutar tareas de agente sobre repositorios, con calidad de cuantizacion medida en el dominio code (KL 0.1941 frente a BF16).
- Razonamiento matematico asistido: el mayor throughput en tareas de matematicas (482 tok/s) lo hace adecuado para generar cadenas de razonamiento largas en entornos de investigacion o educacion, donde el coste por token generado es el factor limitante.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer datos de facturas, formularios o capturas y responder preguntas sobre ellos, combinando vision y contexto largo en una sola pasada.
- Agentes autonomos con function calling: las transcripciones de hermes-function-calling-v1 y SWE-smith usadas en la calibracion indican un ajuste especifico para llamadas a herramientas; B-Line rc4 garantiza que las llamadas dentro del bloque de razonamiento se devuelvan correctamente.
- Despliegue en estaciones de trabajo con GPU Intel: el modo small-card permite ejecutar el modelo en una sola tarjeta con 16 GB o 12 GB de VRAM (131K y 65K de contexto respectivamente), habilitando prototipado local en hardware consumer de Intel con calidad declarada del 97,1 % en el banco de preguntas de B-Line.
- Servicio multi-usuario de alto rendimiento: con 16 slots y 1.122 tok/s agregados en dos tarjetas, es viable para servir a un equipo pequeno o mediano desde una unica maquina con multiples Arc Pro B70.

## Benchmarks y rendimiento

Calidad de cuantizacion frente al modelo BF16 (81.880 posiciones held-out, fragmentos de 2.047 tokens; KL menor es mejor):

| Dominio | KL round-to-nearest | KL este build | Mismo top token, antes | Mismo top token, ahora |
|---|---:|---:|---:|---:|
| code | 0,2030 | 0,1941 | 88,83 % | 89,89 % |
| math | 0,1336 | 0,1080 | 91,44 % | 92,26 % |
| chat | 0,0886 | 0,0626 | 93,42 % | 94,91 % |
| prose | 0,0496 | 0,0386 | 90,43 % | 91,90 % |
| real tool use | 0,2738 | 0,2594 | 87,91 % | 89,37 % |
| Todos | 0,1497 | 0,1325 (11,5 % menor) | 90,41 % | 91,67 % |

Throughput en Intel Arc Pro B70 (32 GB), compute-runtime 26.44, 16 slots, 1M de contexto, vision activada, KV cache int8/int4 y drafter DFlash2:

| Metrica | 2 tarjetas | 1 tarjeta |
|---|---:|---:|
| 1 usuario | 439-443 tok/s | 334 tok/s |
| 16 usuarios simultaneos (total) | 1.122 tok/s | 773 tok/s |
| Prompt mas largo probado | 1M tokens | 192K tokens |
| Sin drafter, 1 usuario | 186 tok/s | 141 tok/s |

Modo small-card (medido en una Arc Pro B70 de 32 GB con memoria limitada; el autor advierte que tarjetas reales mas pequenas rendiran por debajo):

| 1 usuario | Tarjeta completa (32 GB) | Modo 16 GB | Modo 12 GB |
|---|---:|---:|---:|
| Chat | 245 tok/s | 152 tok/s | 101 tok/s |
| Code | 324 tok/s | 215 tok/s | 140 tok/s |
| Math | 482 tok/s | 270 tok/s | 159 tok/s |

Prefill medido en rc4: aproximadamente 9.850 tok/s con prompt de 6K y 10.300 tok/s con 32K. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el modelo completo ocupa 61,8 GB en disco; en inferencia requiere una Arc Pro B70 de 32 GB por tarjeta en configuracion de dos tarjetas. El modo small-card limita el uso a 16 GB o 12 GB por tarjeta a costa de contexto (131K y 65K respectivamente) y de concurrencia (un chat a la vez).
- GPU recomendadas: Intel Arc Pro B70 (32 GB) y Arc Pro B65 (Battlemage), las unicas validadas por el autor. No hay soporte documentado para A100, H100 ni RTX 4090.
- GPU consumer: no cabe en tarjetas consumer convencionales; el modo de 12 GB esta pensado para tarjetas Intel con esa cantidad de memoria, aunque el autor advierte que el rendimiento en hardware real sera inferior al medido con memoria capada.
- Memoria de sistema: el modo small-card necesita aproximadamente 45 GiB de RAM de host libre.
- Opciones de despliegue: B-Line rc4 o superior (fork de Xenithium) o Xenithium v0.1.0+. Para vLLM, SGLang, transformers o llama.cpp debe usarse la variante estandar `Qwen4-35B-A3B-B-Line-int4-std` en formato AutoRound/GPTQ.
- Instalacion: `scripts/install.sh --small-cards` para deteccion automatica del preset, o manualmente `SMALL=16 CARD=0 scripts/b70/serve-smallcard.sh` (`SMALL=12` para 12 GB).
- Latencia y throughput: ver tablas de la seccion anterior; el autor advierte que su caja de pruebas usa 12 tarjetas en una maquina con PCIe x8 Gen4, por lo que equipos de escritorio con slots x16 podrian obtener cifras superiores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-B-Line-int4 (este) | 35B totales / 3B activos | 1M (2 tarjetas); 192K (1 tarjeta) | Xenithium/B-Line | Apache 2.0 | Hugging Face, 343 descargas |
| Qwen4-35B-A3B-B-Line-int4-std | 35B totales / 3B activos | no disponible | AutoRound/GPTQ, compatible con vLLM | Apache 2.0 | Hugging Face (repo hermano) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible en la informacion | safetensors estandar | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks academicos ni de comparativas con modelos de otros fabricantes (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos solo cargan en B-Line o Xenithium. No funcionan en transformers, vLLM, SGLang ni llama.cpp; usar la variante `-std` para esos motores.
- Hardware restringido: validado unicamente en Intel Arc Pro B70 y B65. No hay soporte documentado para GPU NVIDIA o AMD.
- Perdida de calidad por cuantizacion: aunque el KL baja un 11,5 % respecto al redondeo simple, sigue habiendo divergencia frente a BF16, especialmente en tool use (KL 0,2594, 89,37 % de mismo top token) y code (KL 0,1941, 89,89 %).
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion a 4 bits puede incrementarlo en dominios con mayor error (tool use y code).
- Modo small-card experimental: el autor lo marca como experimental, con contexto reducido (131K/65K), un solo chat concurrente y necesidad de 45 GiB de RAM de host; el rendimiento en tarjetas reales de 12/16 GB sera inferior al reportado.
- Comparativa de velocidad no concluyente: frente a Xenithium upstream, B-Line va 3-8 % por detras en respuestas normales con 4-16 usuarios, aunque empatan en escritura pura; cada motor ejecuta su propio ajuste de thinking, por lo que la comparacion no es equivalente.
- Idiomas: no se especifican los idiomas soportados en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion; verificar el archivo LICENSE del repositorio.
- Repositorio con historial de revisiones: los archivos round-to-nearest anteriores siguen accesibles en el historial git; conviene fijar la revision `d22d73d8` para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int4
- Variante estandar para vLLM: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int4-std
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio B-Line: https://github.com/nxtlvlyt/b-line
- Documentacion de small-card mode: docs/SMALLCARD.md del repositorio B-Line
- Motor Xenithium (Niluthon): no disponible como enlace directo en la informacion proporcionada
- Drafter DFlash2 (RadixArk): no disponible como enlace directo en la informacion proporcionada
