# UGREENDEV/ASR-Qwen3-ASR-1.7B-T20

## Resumen

ASR-Qwen3-ASR-1.7B-T20 es un paquete de configuraciones de despliegue en formato RKNN para el modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B, publicado por el usuario UGREENDEV. No se trata de un modelo entrenado desde cero, sino de artefactos derivados y cuantizados del modelo original de Qwen, preparados especificamente para ejecutarse sobre el acelerador NPU RK1828 con el runtime RKNN v1.2.0.

El repositorio incluye dos configuraciones: una orientada a reconocimiento offline (encoder de audio completo) y otra orientada a streaming (encoder_online), ambas compartiendo la misma arquitectura de modelo de lenguaje con cuantizacion w4a16 en el LLM, encoder en fp16, contexto de 8192 tokens y KVCache en int4. Esta orientacion a hardware embebido lo hace relevante para escenarios de transcripcion en el borde (edge), donde no se dispone de GPU y se busca baja latencia y consumo reducido.

El modelo base Qwen3-ASR-1.7B pertenece a la familia Qwen3 de Alibaba, con 1.7 mil millones de parametros, y esta distribuido bajo licencia Apache 2.0. El repositorio ocupa 5.5 GB e incluye scripts de verificacion SHA-256 y documentacion en ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR con encoder de audio (offline u online) y LLM compartido; arquitectura interna del LLM no detallada en la informacion disponible |
| Parametros totales | 1.7B (segun el nombre del modelo base Qwen3-ASR-1.7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (LLM) |
| Tipos de cuantizacion | Encoder: fp16; LLM: w4a16; KVCache: int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (artefactos de despliegue para runtime RKNN v1.2.0); el tag del repo indica gguf, aunque la model card describe configuraciones RKNN |

## Arquitectura y entrenamiento

El paquete se compone de dos configuraciones de despliegue sobre RKNN: `Qwen3-ASR-1.7B-w4a16-4-8192-kv-int4-offline`, con encoder de audio offline en fp16 y LLM cuantizado a w4a16, y `Qwen3-ASR-1.7B-w4a16-4-8192-kv-int4-online`, que sustituye el encoder por una variante online para audio en streaming. Ambas reservan 4 nucleos NPU para el encoder y 4 para el LLM, con KVCache en int4 y ventana de contexto de 8192 tokens.

No se proporcionan en la informacion disponible datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, tecnicas de RLHF o DPO) ni innovaciones tecnicas internas mas alla de la propia cuantizacion y del diseno del encoder online para streaming. El tokenizer empleado es el de Qwen3-0.6B, tambien bajo Apache 2.0.

## Capacidades

- Reconocimiento automatico del habla (ASR) a partir de audio, en modalidad offline y en modalidad streaming mediante encoder online.
- Transcripcion con contexto de hasta 8192 tokens en el LLM, lo que permite procesar segmentos de audio relativamente largos o mantener contexto conversacional.
- Despliegue sobre NPU RK1828 con runtime RKNN v1.2.0, pensado para dispositivos embebidos.
- Verificacion de integridad de los artefactos mediante ficheros SHA256SUMS incluidos en cada configuracion.
- Soporte de tool calling, agentes, vision, audio bidireccional o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se listan idiomas soportados).

## Casos de uso

- Transcripcion en dispositivos embebidos con NPU RK1828: el paquete esta disenado para ejecutarse en el runtime RKNN v1.2.0 sobre chips RK1828, por lo que encaja en dispositivos de borde sin GPU donde se requiere ASR local con cuantizacion w4a16 e int4 en KVCache.
- Subtitulado o dictado en tiempo real: la configuracion `online` con encoder_online permite procesar audio en streaming, adecuada para subtitulado en directo o dictado por voz con baja latencia.
- Procesamiento por lotes de grabaciones offline: la configuracion `offline` con encoder completo en fp16 es adecuada para transcribir ficheros de audio previamente grabados con mayor fidelidad de encoder.
- Asistentes de voz en el hogar o automocion: el bajo consumo implicito de un despliegue NPU y la ventana de 8192 tokens permiten mantener contexto de conversacion en asistentes locales.
- Cumplimiento y privacidad de datos: al ejecutarse en local sobre hardware embebido, permite transcribir audio sensible sin enviarlo a servicios en la nube.
- Integracion en pipelines de transcripcion de reuniones: la ventana de 8192 tokens del LLM facilita transcribir y mantener contexto de segmentos largos en un unico proceso.
- Verificacion de artefactos en produccion: los ficheros SHA256SUMS permiten validar la integridad de los pesos antes del despliegue en flotas de dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: chips RK1828 con runtime RKNN v1.2.0; no se indica soporte para GPU convencionales (A100, H100, RTX 4090) ni para despliegue en llama.cpp, Ollama, vLLM o TGI.
- Reparto de recursos NPU: 4 nucleos para el encoder (offline u online) y 4 nucleos para el LLM en ambas configuraciones.
- Memoria: no se especifica VRAM ni RAM necesaria; el repositorio completo ocupa 5.5 GB, aunque cada configuracion se descarga por separado.
- Cuantizacion: encoder fp16, LLM w4a16 y KVCache int4, orientados a reducir huella de memoria en el NPU.
- Latencia y throughput: no disponibles.
- Cabe en GPU consumer: no aplica segun la informacion disponible, al tratarse de artefactos RKNN para NPU RK1828.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| ASR-Qwen3-ASR-1.7B-T20 | 1.7B | 8192 | RKNN / NPU RK1828 | Apache 2.0 | Derivado cuantizado de Qwen3-ASR-1.7B |
| Qwen3-ASR-1.7B (modelo base) | 1.7B | no disponible | Pesos originales de Qwen | Apache 2.0 | Modelo fuente sin cuantizar para RKNN |
| Alternativas ASR de ~1.7B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El paquete solo es compatible con los chips indicados por configuracion (RK1828) y el runtime RKNN v1.2.0; no es un modelo generico para GPU.
- Es un derivado convertido: los terminos de copyright y licencia del modelo original Qwen3-ASR-1.7B y del tokenizer Qwen3-0.6B siguen aplicando, ambos Apache 2.0.
- Debe usarse el conjunto de ficheros de una misma configuracion; mezclar ficheros de configuraciones distintas puede provocar fallos.
- No se documentan sesgos conocidos, tasas de alucinacion ni idiomas soportados en la informacion disponible.
- La model card no detalla el pipeline de Hugging Face ni el rendimiento en benchmarks, por lo que la evaluacion de calidad debe hacerse contra el modelo base Qwen3-ASR-1.7B.
- El tag del repositorio indica `gguf`, pero la documentacion describe artefactos RKNN; conviene verificar el contenido real antes de asumir un formato de pesos concreto.
- El repositorio tiene 692 descargas y 0 likes en el momento de la consulta; es un artefacto comunitario de terceros, no una publicacion oficial de Qwen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/ASR-Qwen3-ASR-1.7B-T20
- Modelo base citado en la model card: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Configuracion offline: https://huggingface.co/UGREENDEV/ASR-Qwen3-ASR-1.7B-T20/tree/main/Qwen3-ASR-1.7B-w4a16-4-8192-kv-int4-offline
- Configuracion online: https://huggingface.co/UGREENDEV/ASR-Qwen3-ASR-1.7B-T20/tree/main/Qwen3-ASR-1.7B-w4a16-4-8192-kv-int4-online
