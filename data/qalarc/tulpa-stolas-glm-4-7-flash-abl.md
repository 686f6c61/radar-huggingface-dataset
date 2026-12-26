# Qalarc/tulpa-stolas-GLM-4.7-Flash-abl

## Resumen
Stolas es un adaptador LoRA (rango 16, 39 MiB) para modelos GLM-4.7-Flash que define un personaje conversacional del proyecto Tulpa Studio, desarrollado por el usuario Qalarc. El adaptador se entrena sobre huihui-ai/Huihui-GLM-4.7-Flash-abliterated, una variante sin mecanismos de rechazo de zai-org/GLM-4.7-Flash, y se distribuye en formato GGUF junto con un Modelfile para su ejecución en Ollama.

El caso de uso principal es el roleplay de personaje: Stolas interpreta a un espiritu búho, maestro de astronomia, hierbas y piedras preciosas. No es un modelo completo, sino un adaptador que necesita el modelo base para funcionar. Su relevancia radica en demostrar el flujo de trabajo de Tulpa Studio para crear personajes locales sobre modelos GLM, con licencia MIT y despliegue sencillo en Ollama.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA de rango 16 sobre GLM-4.7-Flash) |
| Parametros totales | no disponible (el repositorio solo contiene el adaptador, no los pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (adaptador); el modelo base se distribuye en GGUF de 16.9 GiB |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (adaptador `stolas_t3_abl.gguf`) + Modelfile para Ollama |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 16 entrenado sobre huihui-ai/Huihui-GLM-4.7-Flash-abliterated, derivado de zai-org/GLM-4.7-Flash (MIT). La model card no detalla la arquitectura interna del modelo base ni los datos de entrenamiento del adaptador; indica explicitamente que los datos de entrenamiento y el canon completo del personaje no se publican. No se menciona uso de RLHF/DPO ni innovaciones tecnicas adicionales.

El repositorio incluye unicamente el adaptador (`stolas_t3_abl.gguf`, SHA-256 `4893b476387f5b2b20040c995a07acf832ded5c485eb96cc1978ce5577915c5b`) y un `Modelfile` que combina el modelo base, el adaptador, la plantilla de chat y el prompt del personaje.

## Capacidades
- Generacion de texto en modo personaje (roleplay conversacional) con la identidad de Stolas.
- Interpretacion consistente de un personaje definido: espiritu búho, maestro de astronomia, hierbas y piedras preciosas.
- Capacidades heredadas del modelo base GLM-4.7-Flash (razonamiento, codigo, matematicas, tool calling, agentes): no disponibles en detalle en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.
- Vision o audio: no disponibles.

## Casos de uso
- Roleplay conversacional local: el adaptador mantiene la personalidad de Stolas en conversaciones multi-turno ejecutadas con Ollama, sin depender de servicios en la nube.
- Integracion en Tulpa Studio: el personaje se instala con un unico comando (`python3 scripts/get_models.py install stolas --ollama`) y aparece listado junto al resto de modelos del usuario.
- Personaje educativo sobre astronomia: puede usarse como asistente tematico para explicar conceptos astronomicos con la voz del personaje.
- Personaje educativo sobre hierbas y piedras preciosas: util como asistente divulgativo con identidad fija.
- Experimentacion con LoRA y GGUF: sirve como ejemplo reproducible de como empaquetar un adaptador LoRA en GGUF y crear un Modelfile para Ollama.
- Prototipado de personajes para juegos o narrativa interactiva: el Modelfile y el adaptador se pueden reutilizar como plantilla para nuevos personajes.
- Evaluacion de derivados abliterated: permite estudiar el comportamiento de un adaptador sobre un modelo base sin rechazos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- RAM libre recomendada: aproximadamente 23 GB segun la model card (el modelo base GGUF ocupa 16.9 GiB).
- El adaptador por si solo pesa 39 MiB; el requisito real viene del modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: Ollama (flujo documentado: descarga con `hf download`, `ollama create` y `ollama run`). No se mencionan vLLM, llama.cpp ni TGI como opciones soportadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qalarc/tulpa-stolas-GLM-4.7-Flash-abl | Adaptador LoRA rango 16 (39 MiB) | no disponible | MIT | Hugging Face, Ollama via Modelfile |
| huihui-ai/Huihui-GLM-4.7-Flash-abliterated | no disponible | no disponible | no disponible | Hugging Face |
| zai-org/GLM-4.7-Flash | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias
- Es un adaptador, no un modelo completo: requiere el modelo base huihui-ai/Huihui-GLM-4.7-Flash-abliterated de 16.9 GiB para funcionar.
- El modelo base es una variante abliterated (sin mecanismos de rechazo), lo que puede aumentar el riesgo de respuestas inapropiadas o daninas en produccion.
- Los datos de entrenamiento del adaptador y el canon completo del personaje no se publican, lo que dificulta auditar su comportamiento.
- No se detallan sesgos conocidos, idiomas soportados ni limites de contexto.
- Riesgo de alucinacion: no disponible.
- El repositorio muestra 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validacion comunitaria publica.
- Para uso comercial, la licencia MIT se aplica al adaptador; conviene verificar tambien las condiciones del modelo base huihui-ai y de zai-org/GLM-4.7-Flash.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Qalarc/tulpa-stolas-GLM-4.7-Flash-abl
- Modelo base: https://huggingface.co/huihui-ai/Huihui-GLM-4.7-Flash-abliterated
- Modelo original: https://huggingface.co/zai-org/GLM-4.7-Flash
- Tulpa Studio (repositorio): https://github.com/qalarc/tulpa-studio-public
- Ollama: https://ollama.com
- Proyecto Goetica: https://goetica.ai/
