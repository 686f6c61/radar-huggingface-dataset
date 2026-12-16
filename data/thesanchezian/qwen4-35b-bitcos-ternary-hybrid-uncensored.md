# TheSanchezian/Qwen4-35B-Bitcos-Ternary-Hybrid-Uncensored

## Resumen

Qwen4-35B-Bitcos-Ternary-Hybrid-Uncensored es una cuantizacion experimental de tipo ternario hibrido del modelo MoE `aimeri/Qwen4-35B-A3B-heretic`, publicada por el usuario TheSanchezian en Hugging Face. El modelo base tiene 35.000 millones de parametros totales con 3.000 millones activos por token (arquitectura Mixture of Experts), y esta cuantizacion busca comprimirlo por debajo de 2 bits efectivos para que quepa en una unica GPU de 16 GB, algo imposible con el padre en BF16 (aproximadamente 70 GB).

La relevancia de esta ficha es limitada y debe leerse con cautela: el repositorio tiene 0 descargas y 0 likes, fue creado en diciembre de 2026, el runtime de inferencia es propietario y solo esta validado en una Intel Arc A770 16 GB bajo Windows 11 con WDDM. Los resultados de benchmarks que declara el autor (HumanEval 90,85 %, BFCL-52 80,77 %, IFEval50 80,00 %, LCB50 66,00 %) no son verificables de forma independiente y se comparan contra "tiers de referencia" no enlazados, no contra el padre BF16 ejecutado en el mismo hardware.

No hay informacion sobre idiomas soportados, tipos de cuantizacion disponibles fuera del formato propietario ni formatos de pesos estandar (safetensors, GGUF). La licencia declarada es Apache-2.0, pero el autor indica que las herramientas de cuantizacion y recuperacion son propietarias, lo que introduce ambiguedad legal para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun etiquetas del repositorio (`qwen4_moe`) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 32.768 tokens validados; el autor menciona capacidad de KV dispersa de hasta 1M tokens sin validar |
| Tipos de cuantizacion | Ternaria hibrida propietaria, "sub-2-bit" efectiva; no se documentan otros formatos |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (sujeta a los terminos del modelo base `aimeri/Qwen4-35B-A3B-heretic` y de Qwen4); herramientas de cuantizacion propietarias |
| Formato de pesos | No disponible (el runtime propio usa un directorio `./weights`; no se confirma safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del MoE `aimeri/Qwen4-35B-A3B-heretic`, que a su vez deriva de la familia Qwen4. La arquitectura es Mixture of Experts con 35B parametros totales y 3B activos por token, lo que explica que el coste de computo por token sea el de un modelo de 3B mientras que la huella de memoria corresponde a 35B comprimidos.

El metodo de compresion es una "cuantizacion ternaria hibrida" propietaria con recuperacion mediante auto-destilacion contra el padre BF16. El autor no publica detalles del esquema ternario (escalas, grupos, capas tratadas de forma hibrida), ni el numero de tokens de destilacion, ni la composicion del dataset. Tampoco se documenta si el modelo base `heretic` recibio ajuste por RLHF o DPO; la etiqueta "uncensored" sugiere que se elimino o reduzio el filtrado de seguridad, pero no se describe el procedimiento. Existe una version V2 anunciada con destilacion "frontier" y decodificacion especulativa MTP (multi-token prediction), no publicada en el momento de esta ficha.

## Capacidades

- Generacion de texto y razonamiento en un canal de pensamiento separado mediante etiquetas think, segun la model card.
- Generacion de codigo: el autor reporta 90,85 % pass@1 en HumanEval (164 problemas) y 66,00 % en LiveCodeBench-50 con tope de 16K tokens.
- Tool calling / function calling con el formato XML de Qwen4 (`<tool_call><function=...>`); el autor reporta 80,77 % en BFCL-52.
- Seguimiento de instrucciones: 80,00 % P-Strict y 84,21 % I-Strict en IFEval50.
- Capacidad multilingue: no documentada; la model card no lista idiomas.
- Capacidades de agente y razonamiento multi-paso: implicitas en el soporte de tool calling y en el canal de pensamiento, pero sin evaluacion especifica de tareas de agente.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Inferencia local en una GPU de consumo de 16 GB: el caso principal declarado por el autor. El modelo cabe en 13,67-14,14 GB de VRAM plana en una Intel Arc A770 16 GB, lo que permite ejecutar un MoE de 35B en hardware de gama media-alta sin depender de la nube.
- Asistente de codigo en estacion de trabajo: con 90,85 % en HumanEval y un contexto validado de 32K tokens, puede usarse para autocompletado y generacion de funciones en entornos donde no se permite enviar codigo a APIs externas.
- Automatizacion de llamadas a herramientas en local: el soporte de tool calling en formato XML de Qwen4 permite integrarlo en agentes que consultan APIs internas, siempre que se valide el 80,77 % de BFCL-52 en el dominio concreto de uso.
- Procesamiento de documentos largos con KV dispersa: el autor menciona capacidad de KV dispersa de hasta 1M tokens, aunque solo se ha validado a 32K; seria adecuado para resumen y extraccion sobre documentos extensos si se confirma la estabilidad mas alla de 32K.
- Entornos con requisitos de contenido sin filtrado: la variante "uncensored" esta pensada para investigacion sobre modelos sin rechazo de peticiones, no para despliegues orientados al publico.
- Prototipado de investigacion sobre cuantizacion ternaria: el repositorio sirve como referencia de un esquema sub-2-bit aplicado a un MoE, con cifras de VRAM y throughput publicadas por el autor.
- Despliegue en Windows con WDDM: el autor valida 0,000 GB de spill a memoria compartida, un problema frecuente en GPUs de 16 GB bajo Windows; relevante para equipos que no pueden migrar a Linux.

## Benchmarks y rendimiento

Datos declarados por el autor, medidos en una Intel Arc A770 16 GB con el runtime propietario. No hay verificacion independiente ni comparacion contra el padre BF16 ejecutado en el mismo hardware.

| Benchmark | Metrica | Resultado | Velocidad media de decodificacion | Notas |
|---|---|---|---|---|
| HumanEval (164) | pass@1 | 90,85 % (149/164) | 71,6 tok/s | El autor lo describe como paridad con INT4 / cercano a BF16 |
| BFCL-52 | AST / Schema Pass | 80,77 % (42/52) | 77,6 tok/s | simple 92,3 %, multiple 69,2 %, parallel 76,9 %, irrelevance 84,6 % |
| IFEval50 | P-Strict / I-Strict | 80,00 % / 84,21 % | 73,2 tok/s | 317,3 tokens de media por respuesta |
| LiveCodeBench-50 | pass@1 (Think-HIGH, tope 16K) | 66,00 % (33/50) | 48-56 tok/s | Easy 15/16, Med 9/12, Hard 9/22; 13/50 alcanzaron el tope de 16K; 56,00 % con tope de 8K |

Rendimiento de inferencia declarado: 88,1 tok/s en decodificacion M=1 en bruto (11,36 ms/token), 71,6-77,6 tok/s de extremo a extremo, y 376,2 tok/s de prefill con chunk M=512.

## Requisitos de hardware

- VRAM: 13,67 GB con contexto de 8K, 13,83 GB con 16K y 14,14 GB con 32K, segun el autor, con 0,000 GB de spill a memoria compartida WDDM.
- RAM del sistema: aproximadamente 14 GB con tablas `engram_int4` opcionales en DDR4 (unos 11,5 GB de tablas mas overhead); aproximadamente 2,5 GB con `--no-engram`.
- GPU validadas: Intel Arc A770 16 GB con runtime OpenCL / Intel Level Zero propio. No hay validacion publicada en NVIDIA ni AMD.
- GPU de consumo: cabe en GPUs de 16 GB o mas, pero solo hay evidencia en la Arc A770; en RTX 4090 (24 GB) o RTX 4080 (16 GB) el soporte no esta documentado.
- Despliegue: servidor OpenAI-compatible propio (`runtime/qwen4_server.py`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no es estandar, por lo que estos motores no son utilizables sin conversion.
- Latencia y throughput: 11,36 ms/token en decodificacion M=1; 376,2 tok/s de prefill con chunk de 512; 48-56 tok/s en modo Think-HIGH con LCB50.

## Comparativa con modelos similares

No hay datos suficientes para una comparativa rigurosa: el autor no enlaza los "tiers de referencia INT4 / BF16" contra los que dice comparar, y no se dispone de resultados del padre `aimeri/Qwen4-35B-A3B-heretic` en el mismo hardware.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-Bitcos-Ternary-Hybrid-Uncensored (este) | 35B totales / 3B activos | 32K validado | Apache-2.0 (con herramientas propietarias) | Hugging Face, 0 descargas | Runtime propietario, solo Arc A770 validada |
| aimeri/Qwen4-35B-A3B-heretic (padre) | 35B totales / 3B activos | No disponible | No disponible | Hugging Face | Padre BF16 de unos 70 GB; no cabe en 16 GB |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Apache-2.0 | Hugging Face | Modelo original de la familia Qwen4 |

## Limitaciones y advertencias

- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en produccion ni de revision por terceros.
- Benchmarks no verificables: todas las cifras provienen del autor, sin scripts de evaluacion publicados ni comparacion contra el padre BF16 en el mismo hardware.
- Runtime propietario: la inferencia depende de un servidor propio (`runtime/qwen4_server.py`) y de un formato de pesos no estandar; no hay soporte de vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integracion en pipelines existentes.
- Licencia ambigua: los pesos derivados se declaran Apache-2.0, pero el autor afirma que las herramientas de cuantizacion y recuperacion son propietarias; conviene revision legal antes de uso comercial.
- Hardware validado unico: solo Intel Arc A770 16 GB bajo Windows 11 WDDM con OpenCL / Level Zero; el comportamiento en NVIDIA, AMD o Linux no esta documentado.
- Modelo "uncensored": el filtrado de seguridad se ha reducido o eliminado; no es adecuado para aplicaciones orientadas al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de calibracion; el canal de pensamiento puede aumentar la longitud de respuesta y el coste.
- Contexto: 32K validados; la capacidad de KV dispersa de 1M tokens es una afirmacion del autor sin validacion publicada.
- Idiomas: no documentados; no se puede asumir buen rendimiento fuera del ingles sin evaluacion propia.
- Fecha y procedencia: el repositorio aparece creado en diciembre de 2026 y el modelo base no tiene ficha publica verificable en la informacion disponible; conviene confirmar la existencia y procedencia de `aimeri/Qwen4-35B-A3B-heretic` antes de adoptarlo.
- La busqueda web realizada no devolvio informacion relevante sobre este modelo; el unico resultado encontrado (Azure Private DNS Resolver) no guarda relacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TheSanchezian/Qwen4-35B-Bitcos-Ternary-Hybrid-Uncensored
- Perfil del autor: https://huggingface.co/TheSanchezian
- Modelo base declarado: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic (no verificado en la informacion disponible)
- Paper, blog o demo adicionales: no disponible
