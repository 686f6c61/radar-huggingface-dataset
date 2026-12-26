# zafrem/tnscope-ko

## Resumen

tnscope-ko es un clasificador de texto en coreano desarrollado por el usuario zafrem como segunda etapa (Stage 2) del sistema tnscope, una herramienta de moderacion de contenido. Se trata de un fine-tuning de beomi/KcELECTRA-base-v2022, un modelo de tipo ELECTRA de 127,8 millones de parametros, publicado el 9 de diciembre de 2026 y actualizado el 26 de diciembre de 2026.

El modelo resuelve la deteccion de odio, toxicidad y contenido abusivo en coreano. Su uso previsto es actuar como filtro barato de primera pasada que marca texto para revision humana, sin tomar decisiones de bloqueo automaticas. Esta orientado a pipelines de moderacion de contenido que necesitan un clasificador ligero y desplegable en entornos con recursos limitados.

Su relevancia actual radica en que ofrece una alternativa open source con licencia CC BY-SA 4.0 para moderacion en coreano, un idioma con menos cobertura que el ingles en herramientas de toxicidad, y en que se integra mediante un paquete pip (tnscope[hf]) con un comando de instalacion especifico (tnscope install ko).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (transformer encoder, base) |
| Parametros totales | 127.778.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con pesos safetensors y ONNX) |
| Idiomas soportados | coreano (ko) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors, ONNX |

Datos adicionales del Hub: pipeline text-classification, libreria transformers, tamano del repo 0,6 GB, 28 descargas y 0 likes en el momento de la consulta. El modelo base declarado es beomi/KcELECTRA-base-v2022, con una variante cuantizada del mismo base model referenciada en los tags.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ELECTRA del checkpoint base beomi/KcELECTRA-base-v2022, un encoder transformer con 127,8 millones de parametros. No dispone de cabecera generativa ni de mecanismo de expertos: es un clasificador de secuencia con salida de etiquetas, orientado a text-classification.

El entrenamiento consistio en un fine-tuning sobre el corpus BEEP! (licencia CC BY-SA 4.0). La model card indica que los conjuntos de test nunca se usaron para entrenar ni para elegir hiperparametros. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas como RLHF o DPO. Tampoco se especifican innovaciones tecnicas adicionales mas alla del fine-tuning supervisado sobre el encoder preentrenado.

## Capacidades

- Clasificacion de texto en coreano para las etiquetas objetivo de tnscope (difamacion y odio), con deteccion adicional de lenguaje soez.
- Filtro de primera pasada: marca contenido sospechoso para revision humana.
- Integracion con el ecosistema tnscope mediante el paquete pip tnscope[hf] y el comando tnscope install ko.
- Disponibilidad de pesos en safetensors y ONNX, lo que facilita su conversion y despliegue en distintos runtimes.
- Compatible con la libreria transformers y con endpoints compatibles segun los tags del Hub.
- No se documentan capacidades de generacion de texto, razonamiento, tool calling, agentes, vision ni audio.

## Casos de uso

- Moderacion de comentarios en foros y comunidades coreanas: el modelo clasifica cada comentario como sospechoso o no, y los marcados pasan a revision humana antes de cualquier accion. Su tamano de 127,8 millones de parametros permite procesar volumen alto con coste bajo.
- Filtrado previo en redes sociales y aplicaciones de contenido generado por usuarios: al ser un clasificador ligero, se puede ejecutar en linea sobre cada publicacion para priorizar la cola de moderacion sin aplicar bloqueos automaticos.
- Revision de resenas y comentarios en comercio electronico en coreano: detecta insultos y lenguaje abusivo para que el equipo de confianza y seguridad los revise antes de retirar contenido.
- Clasificacion por lotes de repositorios de texto historico: los formatos safetensors y ONNX permiten ejecutar la inferencia en pipelines batch en CPU o GPU para auditar grandes volumenes de documentos.
- Complemento en un pipeline de moderacion multi-etapa: tnscope-ko actua como Stage 2 dentro de tnscope, de modo que una etapa previa filtra y este clasificador refina las etiquetas antes de la revision humana.
- Integracion en herramientas internas de plataformas de chat o comunidades coreanas mediante Laplace instalacion via pip, sin necesidad de infraestructura de modelos generativos. Ojo: en este caso concreto, la integracion se hace via `pip install "tnscope[hf]"` y `tnscope install ko`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no se guardaron resultados con el modelo y que las cifras, en caso de existir, procederian de una unica ejecucion. El conjunto gold_test mencionado es un set pequeno escrito por IA y sin revision de hablantes nativos, por lo que no se ofrece como benchmark.

## Requisitos de hardware

- Al tratarse de un encoder de 127,8 millones de parametros, la inferencia en precision completa (fp16/bf16) ocupa del orden de 0,25 GB de pesos, y menos de 1 GB de VRAM en la practica con overhead de activaciones.
- Cabe en cualquier GPU consumer, incluidas RTX 2060, RTX 3060, RTX 4090 y tarjetas de gama baja con 4 GB o mas; tambien puede ejecutarse en CPU para volumenes moderados.
- Opciones de despliegue: transformers, ONNX Runtime (hay pesos ONNX en el repo), y plataformas compatibles con endpoints. No se documentan integraciones especificas con vLLM, llama.cpp, Ollama ni TGI, que no son los runtimes habituales para un encoder de clasificacion.
- No se han publicado cifras de latencia ni de throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tnscope-ko | 127,8 M (ELECTRA base) | no disponible | Clasificacion de toxicidad en coreano | CC BY-SA 4.0 | Hugging Face (zafrem/tnscope-ko) |
| beomi/KcELECTRA-base-v2022 | similar (ELECTRA base) | no disponible | Modelo base preentrenado en coreano (no clasificador) | no disponible en los datos | Hugging Face |
| Alternativas de toxicidad en coreano | no disponible | no disponible | Clasificacion de toxicidad | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para una comparativa cuantitativa con otros clasificadores de toxicidad en coreano. El modelo base beomi/KcELECTRA-base-v2022 no es un comparador directo porque es un preentrenado, no un clasificador de la misma tarea.

## Limitaciones y advertencias

- Las etiquetas del dato publico de entrenamiento son mas amplias que el objetivo de tnscope (difamacion y odio), por lo que el modelo tambien marca lenguaje soez simple.
- Comete errores en ambas direcciones, especialmente en textos cortos o ambiguos.
- Las cifras de rendimiento, si existen, proceden de una unica ejecucion, sin validacion robusta.
- El conjunto gold_test es un set pequeno escrito por IA y sin revision de hablantes nativos.
- No debe usarse como unica base para tomar acciones contra una persona; su uso previsto es solo marcar para revision humana.
- La licencia CC BY-SA 4.0 aplica share-alike: cualquier modelo derivado o adaptacion debe distribuirse con la misma licencia y atribucion; revisar implicaciones antes de uso comercial cerrado.
- Solo cubre coreano; no hay soporte documentado para otros idiomas.
- La longitud de contexto y los tipos de cuantizacion no estan documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/zafrem/tnscope-ko
- Repositorio del proyecto tnscope: https://github.com/zafrem/tnscope
- Modelo base: se referencia beomi/KcELECTRA-base-v2022 en la model card, sin URL explicita en la informacion proporcionada.
- No se han encontrado en la informacion disponible papers, blogs, demos ni otros enlaces adicionales.
