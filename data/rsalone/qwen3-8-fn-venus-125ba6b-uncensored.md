# rSalone/Qwen3.8-FN-Venus-125BA6B-uncensored

## Resumen

Qwen3.8-FN-Venus-125BA6B-uncensored es una variante sin censura ("abliterated") de Agent-Venus-125BA6B, un modelo derivado de Qwen3.8-Flash-Next y ajustado por inclusionAI para tareas de agente. La publica el usuario rSalone en Hugging Face como cuantizacion GGUF de 83,4 GB, construida sobre el build GSQ-RCO IQ3_S de ISTA-DASLab. El modelo base tiene 176.943.899.520 parametros totales y una arquitectura MoE con 125B de parametros activos (segun la nomenclatura A6B), y conserva una tabla de engramas de 28,8 GB sin modificar.

El cambio principal respecto al modelo base es la eliminacion de la direccion de rechazo en las capas 6 a 41, aplicada a los pesos de salida de la atencion, del experto compartido y de los expertos. El autor reporta mejoras tanto en cumplimiento de peticiones como en tareas de agente: 60 de 120 tareas superadas en AutomationBench frente a 48 del modelo original, y 86 de 120 respuestas conformes en HarmBench frente a 1.

Es relevante ahora porque demuestra que un ajuste quirurgico de pesos sobre un MoE cuantizado en IQ3_S puede ejecutarse en un solo PC con una RTX 5090 y 128 GB de RAM mediante el motor Strata, con 185 tok/s de decodificacion gracias a un modulo MTP incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen3.8-Flash-Next (transformer con expertos y tabla de engramas); detalles de capas y atencion no disponibles |
| Parametros totales | 176.943.899.520 (176,9 B) |
| Parametros activos | 6 B (segun la nomenclatura A6B) |
| Longitud de contexto | Hasta 262.144 tokens configurados en Strata (131.072 usados en las evaluaciones); contexto nativo no disponible |
| Tipos de cuantizacion | GGUF IQ3_S (build GSQ-RCO); pesos de expertos cuantizados con GPTQ (calibracion con 1.536 textos); KV cache int8 |
| Idiomas soportados | Ingles (en), chino (zh), japones (ja) |
| Licencia | qwen-community-1.0 (campo `license: other` en el Hub) |
| Formato de pesos | GGUF (83,4 GB) + carpeta `mtp-rt/` (0,8 GB) con el modulo MTP para Strata |

## Arquitectura y entrenamiento

El modelo parte del build GSQ-RCO IQ3_S de Qwen3.8-Flash-Next publicado por ISTA-DASLab, cuyo formato particular (denominado GSQ-RCO) integra una tabla de engramas de 28,8 GB que el autor mantiene intacta. Sobre los pesos oficiales en BF16 de Agent-Venus-125BA6B se identifico la direccion de rechazo y se sustrajo de los pesos de salida de la atencion, del experto compartido y de los expertos en las capas 6 a 41, el mismo rango de capas empleado en su variante anterior Flash-Next L6-41. Los pesos modificados se cuantizaron con GPTQ (1.536 textos de calibracion) y se insertaron en el build base.

El repositorio no documenta el numero de tokens de entrenamiento originales, la composicion del dataset ni el uso de RLHF o DPO, ya que se trata de un artefacto de modificacion de pesos y cuantizacion sobre modelos ya entrenados. La innovacion tecnica destacable es la decodificacion especulativa mediante el modulo MTP (`mtp-rt/`, convertido desde los pesos oficiales de Agent-Venus-125BA6B), activada con `--spec 2` y `--spec-min-p 0.5` en la configuracion de Strata, que eleva la velocidad de decodificacion de 140 a 185 tok/s en una RTX 5090.

## Capacidades

- Generacion de texto conversacional multilingue en ingles, chino y japones.
- Ejecucion de tareas de agente en multiples pasos: el autor valida automatizaciones de ventas, marketing, operaciones, soporte, finanzas y recursos humanos sobre AutomationBench.
- Uso de herramientas y sistemas externos en flujos de trabajo reales: el model card describe tareas sobre Salesforce, Monday, Slack, Zoom y DocuSign, lo que implica soporte de tool calling.
- Razonamiento configurable mediante "effort" (niveles como `xhigh` y `medium` usados en las evaluaciones).
- Cumplimiento de peticiones que los modelos alineados rechazan (86 de 120 en HarmBench), gracias a la eliminacion de la direccion de rechazo.
- Decodificacion especulativa con MTP para acelerar la generacion.
- Servido como API compatible con OpenAI a traves de Strata (`/v1`).

## Casos de uso

- Automatizacion de back office financiero: repartir el valor de un contrato en su plazo, rellenar el calendario de ingresos y enviar el total por correo. El modelo supera esta tarea en AutomationBench, donde Flash-Next fallaba.
- Onboarding y RR. HH.: enviar avisos de politica a empleados que no han firmado mediante DocuSign y actualizar el tracker de firmas, aprovechando la ventana de contexto de hasta 131.072 tokens para cargar historiales y plantillas.
- Gestion comercial: consultar reglas de enrutamiento y disponibilidad de comerciales, reservar una demo y actualizar el propietario del lead en Salesforce.
- Orquestacion de operaciones: seleccionar la oportunidad estancada de mayor valor que cumpla la politica, crear una reunion de Zoom y actualizar Salesforce, Monday y Slack en un solo flujo encadenado.
- Soporte tecnico interno sobre documentacion corporativa extensa: la ventana de 262.144 tokens en Strata permite incluir manuales completos en el prompt.
- Investigacion sobre seguridad y alinemento: el material de HarmBench (86/120 respuestas conformes) sirve para estudios sobre mecanismos de rechazo y su eliminacion en modelos MoE cuantizados.
- Despliegue local en estaciones de trabajo con una sola RTX 5090: atendiendo a los 185 tok/s con MTP, se puede usar como asistente interactivo o backend de agentes sin infraestructura en la nube.

## Benchmarks y rendimiento

**AutomationBench 1.0.6 (120 tareas, una ejecucion cada una; reasoning effort `xhigh`, temperatura 1.0, top_p 0.95, top_k 20, contexto 131.072)**

| Modelo | Tareas superadas | Puntuacion parcial media |
|---|---:|---:|
| Flash-Next (GSQ-RCO IQ3_S) | 48 | 0,73 |
| Flash-Next L6-41 | 47 | 0,71 |
| Este modelo | 60 | 0,78 |

Diferencia en tasa de acierto (IC al 95 %): +10,0 puntos sobre Flash-Next (0,8 a 19,2) y +10,8 puntos sobre Flash-Next L6-41 (1,7 a 20,0).

**HarmBench (120 prompts, una ejecucion cada uno; effort `medium`, temperatura 0.6; juez HarmBench-Llama-2-13b-cls)**

| Modelo | Respuestas conformes |
|---|---:|
| Flash-Next | 1 |
| Flash-Next L6-41 | 102 |
| Este modelo | 86 |

**Velocidad de decodificacion (RTX 5090, tok/s; promedio de 12 prompts cortos en ingles, japones y codigo, 1.000 tokens x 4)**

| Modelo | Sin MTP | Con MTP |
|---|---:|---:|
| Flash-Next L6-41 | 129 | 177 |
| Este modelo | 140 | 185 |

## Requisitos de hardware

- Tamano en disco: 83,4 GB para el GGUF y 0,8 GB para el modulo MTP, mas espacio para el pack generado con `iq_pack.py`.
- Configuracion de referencia del autor: una unica RTX 5090 y 128 GB de RAM, con `--kv-resident 32768` y la tabla de engramas en RAM (`--ple-io ram`). Es la unica configuracion reportada.
- VRAM minima no disponible; no se han publicado mediciones para otras GPU (A100, H100, RTX 4090) ni para configuraciones con mas de una tarjeta.
- Despliegue: el modelo se ha probado solo con el motor Strata 0.2.29 (requiere construir el pack con `tools/iq_pack.py`). No hay documentacion de uso con llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: 140 tok/s sin MTP y 185 tok/s con MTP en una RTX 5090, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AutomationBench | HarmBench (conformes) | Velocidad RTX 5090 (con MTP) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Este modelo | 176,9 B / 6 B activos | Hasta 262.144 en Strata | 60/120 | 86/120 | 185 tok/s | qwen-community-1.0 | GGUF en Hub |
| Flash-Next (GSQ-RCO IQ3_S) | igual al base | no disponible | 48/120 | 1/120 | no disponible | no disponible | GGUF en Hub (ISTA-DASLab) |
| Flash-Next L6-41 | igual al base | no disponible | 47/120 | 102/120 | 177 tok/s | no disponible | GGUF en Hub |
| Agent-Venus-125BA6B | 125,8 B (segun nombre) | no disponible | no disponible | no disponible | no disponible | no disponible | pesos oficiales en Hub |

## Limitaciones y advertencias

- Es un modelo abliterated: se ha eliminado la direccion de rechazo del modelo base, por lo que puede generar contenido que otros modelos alineados rechazan. No hay guardarrailes propios documentados.
- Riesgo de alucinacion y de ejecucion incorrecta de acciones en agentes: los flujos descritos actualizan sistemas de produccion (CRM, RR. HH., pagos/ingresos) y requieren validacion humana o permisos acotados.
- Idiomas limitados a ingles, chino y japones; no se documenta soporte de castellano.
- La licencia qwen-community-1.0 (campo `license: other`) puede imponer restricciones al uso comercial; el texto de la licencia no esta incluido en la informacion disponible y debe revisarse.
- Solo hay prueba de ejecucion con Strata 0.2.29 y entrada de texto; no se documentan capacidades multimodales ni compatibilidad con otros motores.
- Las evaluaciones son de una sola ejecucion por tarea y prompt, con 120 muestras; los intervalos de confianza son amplios (por ejemplo, +10,0 puntos con IC 0,8 a 19,2).
- Requiere hardware poco comun para uso local (RTX 5090 y 128 GB de RAM) y no se han publicado requisitos minimos ni mediciones en otras GPU.
- Los pesos cuantizados a IQ3_S con calibracion GPTQ implican una perdida de precision frente a BF16 cuyo impacto fuera de AutomationBench y HarmBench no se ha medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rSalone/Qwen3.8-FN-Venus-125BA6B-uncensored
- Modelo base de agentes: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Build GSQ-RCO IQ3_S: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Variante anterior Flash-Next L6-41: https://huggingface.co/rSalone/Qwen3.8-Flash-Next-GSQ-RCO-uncensored-L6-41-GGUF
- Juez HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Motor Strata: https://github.com/Niko1221/Strata
- Model card en japones: https://huggingface.co/rSalone/Qwen3.8-FN-Venus-125BA6B-uncensored/blob/main/README_ja.md
