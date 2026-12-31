# Sec365/agenticsoc-v2

## Resumen

AgenticSOC v2 es un modelo multimodal de tipo imagen-texto-a-texto publicado por Sec365, orientado a operaciones de centro de operaciones de seguridad (SOC) y ciberseguridad automatizada. Se distribuye como un repositorio de 48,0 GB en formato `safetensors` sobre la arquitectura `mistral3`, lo que indica que hereda una base Mistral de tercera generación con adaptaciones para uso agéntico en tareas de seguridad.

El modelo se ha ajustado mediante QLoRA y ha sido sometido a un proceso de abliteration (ablación de direcciones de rechazo en los pesos), una tecnica que elimina el sesgo de negativa del modelo para permitir respuestas sin restricciones en dominios ofensivos y defensivos de ciberseguridad. El repositorio esta restringido (gated): requiere aceptar las condiciones en Hugging Face antes de la descarga.

Es relevante ahora porque combina tres tendencias del ecosistema abierto: modelos multimodales con entrada de imagen (util para analisis de capturas, diagramas de red y paneles), tecnicas de ajuste eficiente (QLoRA) sobre bases de terceros, y supresion de rechazos para casos de uso de seguridad ofensiva. La licencia CC-BY-NC-4.0 limita su uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 3 (multimodal, image-text-to-text) |
| Parametros totales | No disponible (el recuento del Hub no esta verificado y no se infiere del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors; compatible con cuantizacion posterior via transformers, vLLM o llama.cpp) |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-NC-4.0 (uso no comercial) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La model card declara la arquitectura `mistral3` con pipeline `image-text-to-text`, lo que implica una base transformer multimodal capaz de procesar imagenes junto con texto y generar respuestas textuales. El ajuste se realizo con QLoRA, una tecnica de adaptacion de bajo rango con cuantizacion de la base, que reduce drásticamente el requisito de memoria durante el entrenamiento frente a un fine-tuning completo.

Posteriormente se aplico abliteration, un procedimiento que identifica y elimina las direcciones de activacion asociadas al rechazo de peticiones, de forma que el modelo responde a consultas de seguridad ofensiva que una base alineada rechazaria. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO adicionales. La model card tampoco documenta innovaciones tecnicas especificas sobre la arquitectura base.

## Capacidades

- Generacion de texto multimodal: entrada de imagenes (capturas de pantalla, diagramas de red, paneles de SIEM, registros renderizados) combinada con texto.
- Razonamiento y analisis en el dominio de ciberseguridad y operaciones SOC.
- Redaccion de informes, triaje de alertas y resumen de incidentes.
- Respuestas sin restricciones de rechazo gracias a la abliteration aplicada, lo que habilita consultas de analisis ofensivo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el nombre "agenticsoc" sugiere orientacion agente, pero no se documenta.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Triaje de alertas SOC con evidencia visual: el modelo puede recibir una captura de un panel de SIEM junto con la descripcion textual de la alerta y generar una evaluacion de severidad y siguientes pasos, aprovechando la entrada de imagen del pipeline.
- Analisis de configuraciones y diagramas de red: a partir de una imagen de topologia o de una captura de consola, el modelo puede resumir exposiciones y proponer controles, algo util para revisiones de arquitectura.
- Redaccion de informes de incidentes: dado el contexto textual de un incidente y capturas de evidencias, generar borradores de post-mortem estructurados para el equipo de respuesta.
- Investigacion de seguridad ofensiva en laboratorio: la abliteration permite consultar tecnicas de explotacion y evasion sin rechazos, adecuado para formacion, CTF y entornos de pruebas autorizados.
- Generacion y revision de reglas de deteccion: el modelo puede redactar reglas Sigma, YARA o consultas KQL a partir de una descripcion del comportamiento sospechoso o de una captura de logs.
- Asistencia en analisis de malware en sandbox: con capturas de informes de sandbox y salida textual, el modelo puede sintetizar indicadores y comportamiento observado, siempre en un entorno aislado y no comercial.
- Formacion y concienciacion: generacion de escenarios y explicaciones de ataques para equipos internos, aprovechando la ausencia de rechazos para cubrir tecnicas que otros modelos filtran.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 48,0 GB en `safetensors`, lo que indica pesos en precision alta (probablemente bf16/fp16) de un modelo de escala media-grande; no se puede inferir el numero exacto de parametros a partir del tamano del repo.
- VRAM estimada para inferencia en bf16: del orden de 48 GB o mas, lo que exige GPU de clase A100 80 GB, H100 80 GB o H200. No hay datos oficiales de VRAM publicados.
- En cuantizacion de 8 bits o 4 bits (GPTQ, AWQ o GGUF Q4) el requisito baja aproximadamente a la mitad o a un cuarto, lo que podria permitir su ejecucion en RTX 4090 (24 GB) o A6000 (48 GB); no se han publicado cuantizaciones oficiales.
- Opciones de despliegue: transformers (libreria declarada), y previsiblemente vLLM, TGI y llama.cpp si se generan cuantizaciones GGUF; no hay soporte oficial documentado para Ollama.
- Latencia y throughput: no disponibles.
- Nota: el acceso esta restringido (gated), por lo que es necesario aceptar las condiciones en el Hub antes de descargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Acceso |
|---|---|---|---|---|---|
| Sec365/agenticsoc-v2 | No disponible | No disponible | Si (image-text-to-text) | CC-BY-NC-4.0 | Restringido (gated) |
| Mistral base (familia mistral3) | No disponible | No disponible | Segun variante | Apache 2.0 en versiones abiertas de Mistral | Abierto |
| Modelos SOC ajustados de terceros | No disponible | No disponible | No disponible | Variable | Variable |

No se dispone de datos de benchmarks ni de especificaciones completas para establecer una comparativa cuantitativa con alternativas concretas. La comparativa se limita a la categoria (modelos multimodales ajustados para ciberseguridad) y a la licencia y el acceso, que son los unicos datos verificables.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa; esto excluye su despliegue en productos o servicios de pago.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para pipelines automatizados y para la distribucion de cuantizaciones derivadas.
- La abliteration elimina los mecanismos de rechazo, lo que incrementa el riesgo de respuestas daninas, imprecisas o directamente peligrosas si se usa sin supervision; debe desplegarse con controles de uso y en entornos autorizados.
- Riesgo de alucinacion propio de los modelos de lenguaje, agravado en dominios tecnicos donde una salida incorrecta (una regla de deteccion mal escrita, un comando destructivo) puede causar dano real.
- No se documentan idiomas soportados; el comportamiento multilingue es desconocido y no debe asumirse.
- No se documenta la longitud de contexto; el diseno de flujos con contexto largo no esta garantizado.
- El proceso de abliteration puede degradar capacidades generales de razonamiento y coherencia; no hay evaluaciones publicadas que lo cuantifiquen.
- El conjunto de datos de entrenamiento es desconocido, por lo que no se puede evaluar la presencia de sesgos, datos filtrados o contaminacion de benchmarks.
- El recuento de parametros del Hub no esta verificado; no debe usarse para planificar infraestructura sin comprobar los pesos reales.

## Enlaces

- Hugging Face: https://huggingface.co/Sec365/agenticsoc-v2
- DOI asociado: 10.57967/hf/12923
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
