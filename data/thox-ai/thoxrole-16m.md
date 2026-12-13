# Thox-ai/ThoxRole-16M

## Resumen

ThoxRole-16M es un modelo conversacional de rol de dispositivo (device-role) publicado por THOX.ai, pensado para encarnar la persona del dispositivo ThoxAir dentro del ecosistema de hardware y software de la compania. Se trata de un ajuste fino (fine-tune) del modelo base Thox-ai/ThoxMicro-1bit-16M, que a su vez fue entrenado desde cero sin partir de un modelo externo. El modelo resuelve un problema muy acotado: gestionar conversaciones de identidad y comandos locales del dispositivo, delegando cualquier peticion fuera de ese rol a otros componentes del sistema.

Tecnicamente es un modelo BitNet b1.58 ternario con 15.737.088 parametros, de los cuales el 86,6% son ternarios (valores -1, 0, +1). Su huella es minima: 5,51 MB de pesos y unos 13,9 MB residentes. Se distribuye en safetensors, GGUF (Q8_0 y TQ1_0) y un artefacto propietario de runtime de dispositivo (TERN1).

Su relevancia actual es acotada pero ilustrativa: demuestra el patron de modelos ultrapequenos especializados por rol dentro de una arquitectura de dispositivos local-first, donde un modelo de triaje (ThoxMesh-Head-C6) decide que eventos merecen despertar a este modelo conversacional. No es un modelo de proposito general ni compite en benchmarks de razonamiento o codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BitNet b1.58 ternaria (transformer; 86,6% de pesos ternarios) |
| Parametros totales | 15.737.088 (16M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, TQ1_0 (ternaria), TERN1 (runtime de dispositivo) |
| Idiomas soportados | Ingles (en); calidad inferior en otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (Q8_0, TQ1_0), TERN1 |

## Arquitectura y entrenamiento

El modelo es un transformer de 16M de parametros con cuantizacion ternaria segun el esquema BitNet b1.58, en el que la mayoria de los pesos toman valores en {-1, 0, +1}. Esta eleccion reduce drasticamente el tamano y permite ejecucion eficiente en hardware de bajas prestaciones. El modelo base, ThoxMicro-1bit-16M, fue entrenado desde cero por THOX.ai, sin depender de un modelo fundacional externo.

El ajuste fino que produce ThoxRole-16M se realizo sobre ese base para especializarlo en el rol conversacional del dispositivo ThoxAir. La model card menciona que el entrenamiento incluyo el dataset TinyStories (bajo licencia CDLA-Sharing-1.0), habitual en modelos pequenos para generar texto coherente. No se detalla el volumen de tokens, la composicion completa del corpus ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se publica informacion sobre innovaciones de decodificacion o atencion.

## Capacidades

- Generacion de texto conversacional de dominio muy restringido: comandos locales, respuestas de identidad y gestion del rol del dispositivo ThoxAir.
- Delegacion explicita: cuando la peticion queda fuera de su rol, el modelo deriva en lugar de responder.
- Integracion con un modelo de triaje companion (ThoxMesh-Head-C6) que filtra que eventos lo activan.
- Ejecucion en el host emparejado (no en el dispositivo ThoxAir en el plan actual de hardware).
- Compatibilidad con llama.cpp (builds recientes para los ficheros ternarios) y Ollama (solo el fichero Q8_0).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles; el resto de idiomas presenta calidad inferior segun el autor.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Conversacion de identidad del dispositivo: responder preguntas sobre que es ThoxAir, sus funciones y su estado, usando el modelo como capa de persona en el host emparejado. Es adecuado porque el rol esta acotado y el modelo esta ajustado especificamente para ello.
- Procesamiento de comandos locales: interpretar y confirmar ordenes sencillas del dispositivo (encendido, consulta de estado) con una huella de 13,9 MB residentes que no compite por recursos con el resto del sistema.
- Filtrado previo en arquitectura de dos etapas: combinado con ThoxMesh-Head-C6, que decide si un evento merece despertar a ThoxRole-16M; reduce el consumo energetico al evitar invocar el modelo conversacional para eventos irrelevantes.
- Prototipado de asistentes embebidos: servir como referencia de modelo ternario minimo para experimentar con BitNet b1.58 en llama.cpp o en el runtime TERN1 de THOX.
- Despliegue local-first en hardware modesto: el fichero TQ1_0 (7,39 MB) cabe en todos los perfiles de dispositivo de la tabla del autor, lo que permite probar el modelo en equipos con 2 GB de presupuesto de memoria para modelos.
- Educacion e investigacion sobre cuantizacion ternaria: analizar como un modelo de 16M parametros con 86,6% de pesos ternarios mantiene coherencia conversacional en un dominio cerrado, con pesos y tokenizer completos en el repositorio.
- Base para fine-tunes de rol especifico: al estar bajo Apache-2.0 y publicarse los pesos completos, sirve como punto de partida para adaptar la persona a otros dispositivos del ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultado THOX GATE49 publicado para este modelo y que no se ha medido en el hardware objetivo, por lo que no se reclama ninguna cifra de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: minima. Pesos de 5,51 MB y unos 13,9 MB residentes segun el autor; el fichero Q8_0 ocupa 17,03 MB y el TQ1_0 7,39 MB.
- GPU recomendadas: no disponible; el modelo esta disenado para CPU y hardware de dispositivo, no para GPU de datacenter.
- Cabe en GPU consumer: si, en cualquier GPU con unos pocos cientos de MB libres, aunque no es el objetivo de despliegue.
- Opciones de despliegue: llama.cpp (build reciente para los ficheros ternarios), Ollama (solo Q8_0), LM Studio (solo Q8_0) y el runtime TERN1 de THOX para dispositivo.
- Perfiles de dispositivo del autor: ThoxAir 4 GB, ThoxMini 12 GB, ThoxClip 12 GB y ThoxUltra 16 GB, todos con encaje calculado a partir del tamano de fichero; ThoxKey ejecuta en el host con 4 GB o mas de RAM.
- Latencia y throughput: no disponibles; no medidos en hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| ThoxRole-16M | 16M | no disponible | Ternaria b1.58, Q8_0 | Apache-2.0 | Rol de dispositivo ThoxAir |
| ThoxMicro-1bit-16M | 16M | no disponible | Ternaria | Apache-2.0 | Modelo base del que deriva |
| ThoxMesh-Head-C6 | no disponible | no disponible | no disponible | no disponible | Triaje companion del mismo ecosistema |
| TinyStories-class (referencia generica) | 1M-30M | no disponible | variable | variable | Generacion de texto infantil |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria. La comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Modelo muy pequeno y de rol estrecho: deriva en lugar de responder cualquier peticion fuera de los comandos locales.
- Sesgos: reflejan los datos de entrenamiento, mayoritariamente en ingles; la calidad en otros idiomas es inferior segun el autor.
- Riesgo de alucinacion: presente como en cualquier modelo generativo, aunque el alcance acotado reduce la superficie de error.
- Sin evaluacion publicada: no hay resultados de benchmarks ni mediciones en hardware objetivo, por lo que no se puede validar el rendimiento real.
- Fuera de alcance: decisiones medicas, legales, financieras o de seguridad critica sin revision humana, y control no supervisado de dispositivos fisicos sin paso de confirmacion.
- Dependencia de toolchain: los ficheros ternarios requieren una build reciente de llama.cpp; Ollama y LM Studio solo cargan el Q8_0.
- Licencia Apache-2.0 permisiva para uso comercial, pero el dataset TinyStories queda bajo CDLA-Sharing-1.0, que gobierna el dataset y no los pesos.
- Estado de investigacion: publicado como modelo de investigacion, no como producto listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxRole-16M
- Modelo base: https://huggingface.co/Thox-ai/ThoxMicro-1bit-16M
- Whitepapers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Catalogo de modelos con evidencia: https://www.thox.ai/models
- Especificaciones de dispositivo: https://www.thox.ai
