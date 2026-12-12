# nexiloopofficial/nexi-35-GGUF

## Resumen

NEXI-35 (GGUF) es un empaquetado en formato GGUF del modelo Qwen4-35B-A3B, publicado por el usuario nexiloopofficial el 12 de diciembre de 2026. Se trata de un modelo de arquitectura MoE (mixture of experts) de nueva generacion que combina 35.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token, e incorpora atencion lineal hibrida. El objetivo del repositorio no es tanto distribuir el modelo original como ofrecer una version cuantizada en Q4_K_M acompanada de mediciones independientes en CPU, sin cifras de marketing.

La relevancia de este paquete reside en que demuestra que un MoE de 35B puede ejecutarse en un equipo de 32 GB de RAM sin GPU, alcanzando velocidades de decodificacion superiores a las de modelos densos de 9B y 12B en el mismo hardware. El autor reconoce explicitamente que los GGUF son los UD-quant de unsloth reempaquetados, y aporta mediciones propias en un Xeon de 8 vCPU con 31 GB de RAM, ademas de corroboraciones de terceros en Ryzen 9800X3D.

El modelo base, Qwen4-35B-A3B, fue publicado por el equipo Qwen el 3 de diciembre de 2026 bajo licencia Apache 2.0. Este repositorio hereda esa licencia y anade el formato GGUF listo para llama.cpp, con soporte de plantilla de chat y modo de razonamiento activado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atencion lineal hibrida |
| Parametros totales | 56.376.690.560 (segun safetensors del repo; la model card indica 35B, discrepancia no resuelta) |
| Parametros activos | ~3B por token (A3B, segun model card) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (UD-quant de unsloth); se menciona IQ2 en el modelo hermano NEXI-16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 partes: 23,7 GB + 11,5 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion lineal hibrida. La caracteristica definitoria es la relacion entre parametros totales y activos: alrededor de 3.000 millones de parametros se activan por token sobre un total declarado de 35.000 millones, lo que permite obtener la calidad de un modelo grande con coste de decodificacion propio de un modelo mucho menor. La atencion lineal hibrida reduce el coste computacional en contextos largos frente a la atencion cuadratica clasica.

El modelo incorpora pesos de multi-token prediction (MTP), que funcionan como decodificacion especulativa nativa sin necesidad de un modelo borrador separado. Segun las mediciones del autor, MTP aporta entre un 25 % y un 40 % adicional de velocidad de decodificacion en maquinas con alto ancho de banda de memoria, aunque en equipos limitados de RAM el peso extra compite con el propio modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo es de tipo razonamiento: el modo thinking viene activado por defecto y puede desactivarse mediante la plantilla de chat.

## Capacidades

- Generacion de texto conversacional: la model card indica respuestas directas y limpias con el modo thinking desactivado.
- Razonamiento: el modelo es de tipo reasoning y activa etiquetas think por defecto.
- Inferencia en CPU: disenado y medido para ejecucion sin GPU mediante llama.cpp.
- Decodificacion especulativa nativa mediante pesos MTP.
- Soporte de plantilla de chat configurable (`--chat-template-kwargs`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Tool calling, function calling, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local sin GPU: un equipo de 32 GB de RAM puede ejecutar el modelo en Q4_K_M con llama.cpp y obtener respuestas directas desactivando el modo thinking, sin depender de servicios en la nube.
- Prototipado en estaciones de trabajo modestas: con 9,7 tok/s de decodificacion en un Xeon de 8 vCPU, resulta viable para iteracion de prompts y pruebas de calidad antes de desplegar en hardware mayor.
- Despliegue en servidores de CPU para cargas por lotes: el prefill caliente supera los 500 tok/s en Ryzen, lo que hace adecuado el procesamiento de documentos largos en pipelines por lotes donde la latencia no es critica.
- Evaluacion de modelos de razonamiento: al permitir alternar el modo thinking, sirve para comparar respuestas con y sin cadena de razonamiento sobre el mismo modelo.
- Entornos con requisitos de privacidad: al ejecutarse integramente en local bajo licencia Apache 2.0, permite procesar datos sensibles sin salida a terceros.
- Investigacion sobre MoE y decodificacion especulativa: la combinacion de 3B activos con MTP lo convierte en un banco de pruebas para medir el impacto del ancho de banda de memoria en la velocidad de decodificacion.
- Uso en equipos de 16 GB: mediante la cuantizacion IQ2 del modelo hermano NEXI-16, segun indica el autor, con 11-15 tok/s y 12,5 GB de RSS pico.

## Benchmarks y rendimiento

| Prueba | Valor | Entorno |
|---|---|---|
| Decodificacion (Q4_K_M) | 9,7 tok/s | 8 vCPU Xeon, 31 GB, solo CPU |
| Decodificacion denso 9B (referencia) | 7,3 tok/s | mismo equipo |
| Decodificacion denso 12B (referencia) | 5,6 tok/s | mismo equipo |
| Prefill en frio (mmap) | 20,7 tok/s | mismo equipo |
| Prefill caliente | 500+ tok/s | Ryzen (medicion independiente) |
| RAM pico Q4_K_M | 29,8 GB | mismo equipo |
| Decodificacion Ryzen 9800X3D | 24-25 tok/s (30-34 con MTP) | medicion de philippe-anel.fr |
| Decodificacion IQ2 2-bit | 11-15 tok/s | 8 vCPU, 16 GB (theforloops) |
| RSS pico IQ2 | 12,5 GB | mismo equipo |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica para ejecucion en CPU; para GPU se requeriria aproximadamente el mismo espacio que el peso del modelo (unos 30 GB en Q4_K_M), no confirmado.
- RAM: 29,8 GB pico en Q4_K_M; se necesita una maquina de 32 GB. No es apto para equipos de 16 GB en esta cuantizacion.
- GPU recomendadas: no disponible. El paquete esta orientado a CPU.
- Consumer GPU: no confirmado; el tamano del modelo en Q4_K_M (35,2 GB) excede la VRAM de la mayoria de GPU de consumo.
- Opciones de despliegue: llama.cpp (llama-cli, segun el ejemplo de la model card); compatibilidad con endpoints indicada por tag.
- Latencia y throughput: 9,7 tok/s de decodificacion y 20,7 tok/s de prefill en frio en Xeon de 8 vCPU; 24-25 tok/s en Ryzen 9800X3D, hasta 30-34 con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEXI-35 (Qwen4-35B-A3B GGUF) | 35B (56,4B segun safetensors) | ~3B | no disponible | Apache 2.0 | GGUF en HF |
| Denso 9B (referencia del autor) | 9B | 9B | no disponible | no disponible | no disponible |
| Denso 12B (referencia del autor) | 12B | 12B | no disponible | no disponible | no disponible |

El autor compara el rendimiento de decodificacion con modelos densos de 9B y 12B en el mismo equipo, sin ofrecer datos de calidad comparada. No se dispone de informacion sobre otras alternativas MoE de tamano similar.

## Limitaciones y advertencias

- Discrepancia de parametros: la model card declara 35B totales, pero los safetensors del repositorio suman 56.376.690.560 parametros. Conviene verificar la cifra real antes de planificar el despliegue.
- Requisito de memoria estricto: 29,8 GB pico en Q4_K_M implica que un equipo de 16 GB no puede ejecutarlo; se debe recurrir a la cuantizacion IQ2 del modelo hermano.
- MTP no siempre rentable: en equipos con RAM limitada el peso extra de los pesos MTP compite con el modelo y puede reducir el rendimiento neto.
- Modo thinking activado por defecto: si no se desactiva mediante la plantilla de chat, las respuestas incluyen razonamiento y aumentan la latencia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un modelo de razonamiento y debe validarse en produccion.
- Idiomas soportados: no declarados; no se puede asumir cobertura multilingue sin verificacion.
- Contexto maximo: no documentado; el ejemplo de uso limita a 8192 tokens.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion comunitaria.
- Procedencia: los GGUF son los UD-quant de unsloth reempaquetados; el autor lo reconoce y atribuye la cuantizacion a unsloth.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nexiloopofficial/nexi-35-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mediciones independientes en Ryzen: philippe-anel.fr (referenciado en la model card)
- Mediciones independientes theforloops (referenciado en la model card)
- Cuantizaciones UD de unsloth (referenciado en la model card)
