# RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0-GGUF

## Resumen

ScarletKc-3.0-Flash-ST-v4.0-GGUF es la distribucion cuantizada en formato GGUF de un ajuste fino personal del modelo base Qwen4-35B-A3B, publicado por el usuario RINMASHIRO. El modelo esta orientado a escritura creativa y roleplay en chino, con enfasis en prosa literaria, eliminacion de "tono IA" y planificacion de escenas mediante etiquetas think de cuatro niveles. Se distribuye como cuantizaciones llama.cpp con calibracion imatrix para uso en SillyTavern y despliegues locales.

La relevancia de esta ficha radica en que documenta un caso de cuantizacion de un MoE disperso de gran tamano (35B-A3B segun nomenclatura, aunque los metadatos del Hub reportan 56.376.690.560 parametros totales) con pesos de embedding por capa (PLE) congelados que pueden descargarse a CPU sin penalizacion significativa de velocidad. Incluye tambien un proyector visual opcional y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa.

El repositorio ocupa 226,0 GB en total y ofrece variantes desde Q4_K_S hasta Q8_0 en dos fragmentos, lo que permite adaptar el despliegue a distintos presupuestos de VRAM y RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (familia Qwen4, identificador GGUF `qwen4exp`) con Per-Layer Embedding (PLE) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura del modelo: 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de lanzamiento usa `-c 32768` |
| Tipos de cuantizacion | Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (dos fragmentos); mmproj F16; MTP Q8_0 |
| Idiomas soportados | chino (zh), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo deriva de `ScarletKc/ScarletKc-3.0-Flash` (commit `285da6f2bc911611fe8e7c8340108943a0381420`), una arquitectura Qwen4-35B-A3B de tipo Mixture of Experts disperso. Sobre esa base, el autor realizo un ajuste fino personal combinando destilacion de un modelo profesor con dialogos seleccionados de SillyTavern y un corpus estructurado de 18+ centrado en acciones, trama y dialogo. El objetivo declarado es la escritura creativa en chino, el roleplay literario y la mitigacion de prosa generica de tipo IA.

Todas las cuantizaciones por debajo de 8 bits (Q4_K_S, Q4_K_M, Q5_K_M y Q6_K) se generaron desde pesos BF16 fusionados sin perdida y se calibraron con Importance Matrix (imatrix) sobre un corpus bilingue que incluye prosa literaria y de roleplay en chino, notas de direccion con etiquetas think, dialogo, codigo Python y contenido STEM. Cada GGUF incorpora los pesos congelados de Per-Layer Embedding (PLE) de 3-gramas (20,5B parametros, `per_layer_token_embd.weight`) para permitir despliegue en un solo archivo; al ser una operacion de busqueda en tabla, su descarga a memoria del sistema apenas afecta a la velocidad de inferencia. Se proporciona ademas una cabeza MTP Q8_0 para decodificacion especulativa y un proyector visual F16 para entrada de imagenes.

## Capacidades

- Generacion de texto en chino, ingles y japones, con especial enfasis en prosa literaria en chino.
- Roleplay conversacional multi-turno orientado a SillyTavern.
- Planificacion de escenas mediante etiquetas think con cuatro niveles configurables: `off`, `low`, `high` y `xhigh`.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`) mediante el proyector visual opcional mmproj F16.
- Decodificacion especulativa mediante la cabeza MTP Q8_0 opcional.
- Escritura creativa y narrativa 18+ para adultos (contenido NSFW declarado).
- Capacidad de codigo Python y contenido STEM segun el corpus de calibracion, aunque no es el foco principal.
- No se documenta soporte explicito de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Roleplay literario en SillyTavern: el modelo esta ajustado especificamente para conversaciones de personaje con prosa cuidada y control de "tono IA"; se integra con llama-server y `--jinja` para renderizado de plantillas.
- Escritura creativa asistida en chino: generacion de ficcion y narrativa con planificacion de escenas mediante las cuatro intensidades de etiquetas think, util para autores que necesitan borradores con estructura.
- Despliegue local en equipos de consumo: las variantes Q4_K_S y Q4_K_M caben en configuraciones de 16-24 GB de VRAM con descarga del PLE y parte de los expertos MoE a RAM, lo que permite ejecutar un MoE de este tamano en hardware domestico.
- Servidor de personajes conversacionales autoalojado: llama-server expone una API compatible con endpoints, adecuada para integrar el modelo en frontends de chat propios.
- Analisis de imagenes con contexto conversacional: usando `--mmproj` con el proyector F16, el modelo puede recibir imagenes junto con texto para tareas de descripcion o dialogo con soporte visual.
- Aceleracion de inferencia en produccion local: la cabeza MTP Q8_0 permite decodificacion especulativa para reducir latencia en generacion de texto largo.
- Experimentacion con cuantizacion imatrix: el repositorio sirve como referencia practica de calibracion imatrix sobre un MoE grande con corpus bilingue especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio principal (`RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0`) para consultar los resultados de evaluacion, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Q4_K_S ocupa 34,69 GB, Q4_K_M 36,08 GB, Q5_K_M 41,02 GB, Q6_K 51,31 GB y Q8_0 59,99 GB (dos fragmentos). El proyector visual F16 anade 0,90 GB y la cabeza MTP Q8_0 anade 2,01 GB.
- Configuracion 16-24 GB de VRAM + 32-64 GB de RAM: recomendado Q4_K_S o Q4_K_M con `-ot "(per_layer_token_embd\.weight)=CPU"` obligatorio y, si la VRAM sigue ajustada, `-ot ".ffn_.*_exps.=CPU"` para descargar parte de los expertos MoE.
- Configuracion 32-48 GB de VRAM + 32-64 GB de RAM: recomendado Q4_K_M o Q5_K_M con descarga del PLE a CPU y el resto en GPU.
- Configuracion 64 GB+ de memoria unificada (Apple Silicon o equipos de gran memoria) o doble GPU: recomendado Q6_K o Q8_0.
- GPU recomendadas: no se especifican modelos concretos en la informacion; por volumen de pesos, Q4_K_M requiere al menos 36 GB de memoria combinada, lo que apunta a GPUs de 48 GB o superiores (A6000, L40S, A100 80GB, H100) o a configuraciones hibridas GPU+CPU.
- Cabe en GPU de consumo: no de forma completa; solo con descarga parcial a RAM en tarjetas de 16-24 GB (RTX 4090, RTX 3090) usando las estrategias `-ot` indicadas.
- Opciones de despliegue: llama.cpp (llama-server), con soporte para SillyTavern, `--jinja`, `--mmproj` y `-ot`. No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. El uso de la cabeza MTP Q8_0 permite decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash-ST-v4.0-GGUF (este) | 56,4B totales / 3B activos | No disponible (ejemplo con 32K) | Apache 2.0 | GGUF en Hugging Face | Ajuste para roleplay literario en chino, con PLE y MTP |
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0 (base) | 56,4B totales / 3B activos | No disponible | Apache 2.0 | BF16 en Hugging Face | Modelo original sin cuantizar; mismo ajuste |
| ScarletKc/ScarletKc-3.0-Flash | 35B-A3B | No disponible | No disponible | Hugging Face | Modelo base previo al ajuste de RINMASHIRO |
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-LoRA | Adaptador PEFT | No disponible | Apache 2.0 | Hugging Face | Adaptador LoRA sobre el modelo base |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido 18+: el modelo esta orientado a ficcion y roleplay para adultos y puede generar contenido NSFW; la model card advierte de su uso exclusivo por adultos en contextos ficticios y consentidos.
- Sesgos conocidos: no se documentan sesgos especificos, pero el ajuste sobre corpus de SillyTavern y contenido 18+ puede sesgar el estilo hacia ese dominio.
- Riesgo de alucinacion: no se documenta evaluacion de factualidad; al ser un modelo de escritura creativa, no es adecuado para tareas que exijan precision factual sin verificacion.
- Limitaciones de idioma: solo se declaran chino, ingles y japones; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado y el corpus de entrenamiento 18+ requieren cumplimiento legal y de politicas de contenido en produccion.
- Caveats de produccion: requiere una version reciente de llama.cpp con soporte para la arquitectura `qwen4exp` y `--jinja`; las cuantizaciones por debajo de 8 bits dependen de la calibracion imatrix y pueden degradar matices de prosa; el despliegue en GPU de consumo exige descarga parcial a RAM con `-ot`, lo que reduce el throughput.
- El repositorio ocupa 226 GB, por lo que la descarga completa no es practica para la mayoria de usuarios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0-GGUF
- Modelo base BF16: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0
- Adaptador LoRA: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-LoRA
- Modelo original ScarletKc-3.0-Flash: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
