# oaica/oaica-35b-a3b-malay-agents

## Resumen

`oaica/oaica-35b-a3b-malay-agents` es un repositorio de pesos de un modelo de lenguaje orientado a agentes y al idioma malayo, publicado por la organizacion `oaica`. El identificador indica una arquitectura de tipo mezcla de expertos (MoE) con aproximadamente 35 000 millones de parametros totales y unos 3000 millones de parametros activos por token, segun la convencion de nomenclatura "35b-a3b". El repositorio ocupa 39,9 GB y contiene un unico artefacto en formato propietario `.pqm` (fichero `agents-a1-malay35b-dare.pqm`), no pesos en safetensors ni GGUF.

La model card describe este repositorio como **superseded**: se conserva unicamente por trazabilidad para que ningun enlace publicado se rompa, y su contenido es byte a identico (verificado por sha256) al del repositorio canonico `oaica/oaica-35b-a3b-malay-agents`. El repositorio canonico anade ademas una compilacion en bf16 que este identificador no incluye. No hay informacion publicada sobre datos de entrenamiento, contexto, idiomas o resultados de evaluacion.

La relevancia practica es limitada para evaluacion tecnica: no se publican especificaciones de arquitectura, benchmarks ni pesos en formatos estandar, y la licencia es propietaria para el formato de contenedor y el motor de inferencia. Cualquier uso en produccion exige contactar con el titular de la licencia (BizTransit Sdn Bhd) para obtener el motor `oaica` y los terminos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la nomenclatura "35b-a3b" sugiere mezcla de expertos, sin confirmar en la model card) |
| Parametros totales | ~35 000 millones (inferido del identificador; no confirmado) |
| Parametros activos | ~3000 millones (inferido del identificador "a3b"; no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuye un contenedor `.pqm`; el repo canonico anade bf16) |
| Idiomas soportados | No disponible (el identificador sugiere enfoque en malayo) |
| Licencia | `biztransit-proprietary` (pesos base bajo Apache-2.0 segun la model card; contenedor `.oqm`, empaquetado y motor `oaica` propietarios, (c) 2026 BizTransit Sdn Bhd) |
| Formato de pesos | Contenedor propietario `.pqm` / `.oqm`; bf16 solo en el repositorio canonico |
| Tamano del repositorio | 39,9 GB |
| Fecha de creacion | 2026-08-24 |
| Ultima actualizacion | 2026-12-16 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card disponible. El identificador `35b-a3b` sigue la convencion habitual para modelos de mezcla de expertos con 35 000 millones de parametros totales y 3000 millones activos, pero la ficha del autor no confirma ni el tipo de capa, ni el numero de expertos, ni el mecanismo de enrutamiento. Tampoco se indica si emplea atencion completa, atencion lineal o una arquitectura hibrida.

Respecto al entrenamiento, no hay datos sobre volumen de tokens, composicion del corpus, tecnicas de alineacion (RLHF, DPO) ni procesos de ajuste para agentes. El nombre del fichero (`agents-a1-malay35b-dare.pqm`) sugiere un ajuste orientado a agentes y un posible uso de DARE (una tecnica de fusion de modelos), pero se trata de una inferencia a partir del nombre de fichero y no de un dato documentado. Tampoco se describe ninguna innovacion tecnica como decodificacion especulativa o modos de razonamiento extendido.

## Capacidades

- No se documentan capacidades explicitas en la model card.
- El identificador del repositorio sugiere uso como modelo de agentes ("agents") y cobertura del idioma malayo ("malay"), sin confirmacion documental.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (sugerido por el nombre, no confirmado).
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponible.

## Casos de uso

- **Agentes conversacionales en malayo**: el nombre del repositorio apunta a un modelo ajustado para tareas de agente en malayo. Solo seria viable si el titular de la licencia proporciona el motor `oaica` y el contenedor `.pqm` se puede cargar en el entorno del usuario.
- **Prototipos de automatizacion de flujos internos**: para equipos que ya operen dentro del ecosistema BizTransit, el modelo podria integrarse en pipelines de atencion al cliente o tramitacion documental en malayo, siempre que se confirme el soporte de herramientas y el contexto disponible.
- **Evaluacion comparativa de arquitecturas MoE**: el repositorio permite inspeccionar el contenedor `.pqm` y analizar su estructura interna si se dispone del motor o de herramientas de conversion, aunque no se publican pesos en safetensors.
- **Investigacion sobre fusion de modelos**: el sufijo `dare` del fichero sugiere un modelo resultante de fusion; podria servir como referencia para estudiar tecnicas de merge, aunque sin model card tecnica la reproducibilidad es baja.
- **Base para ajuste fino en dominio malayo**: si se obtuviera acceso a los pesos en bf16 del repositorio canonico, el modelo podria servir de punto de partida para ajuste supervisado en tareas de agente, sujeto a los terminos de la licencia propietaria.
- **Trazabilidad de artefactos publicados**: el proposito declarado del repositorio es mantener enlaces estables; sirve para verificar integridad por sha256 de despliegues existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma oficial. Como referencia orientativa basada en el tamano del repositorio (39,9 GB), un modelo de ~35 000 millones de parametros en bf16 requeriria del orden de 70 GB de VRAM solo para pesos, mas memoria para el contexto y el estado de atencion; en cuantizacion de 4 bits se situaria en torno a 20-22 GB. Estos calculos son estimaciones generales, no datos del autor.
- **GPU recomendadas**: no disponibles. Por tamano, un despliegue en bf16 encajaria en A100 80 GB o H100 80 GB; en cuantizacion de 4 bits podria caber en una RTX 4090 de 24 GB, siempre que exista soporte de cuantizacion en el motor `oaica`.
- **Compatibilidad con GPU de consumo**: no confirmada; depende del motor propietario, no de formatos estandar como GGUF.
- **Opciones de despliegue**: no se documenta soporte para vLLM, llama.cpp, Ollama o TGI. El unico motor mencionado es `oaica`, propietario.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Disponibilidad |
|---|---|---|---|---|---|
| `oaica/oaica-35b-a3b-malay-agents` (este repo) | ~35B totales / ~3B activos (inferido) | No disponible | Propietaria (con pesos base Apache-2.0) | `.pqm` propietario; bf16 en el repo canonico | Publico en HF, sin motor de inferencia incluido |
| `oaica/oaica-35b-a3b-malay-agents` (repositorio canonico) | ~35B totales / ~3B activos (inferido) | No disponible | Propietaria (con pesos base Apache-2.0) | `.pqm` y bf16 | Publico en HF |
| Alternativas MoE abiertas de tamano similar (por ejemplo, familias Qwen MoE o Mixtral) | ~30-47B totales / ~3-13B activos | 32K-128K segun modelo | Apache-2.0 o similar | safetensors, GGUF | Amplia, con soporte en vLLM, llama.cpp y Ollama |

La comparacion con alternativas abiertas no puede ser cuantitativa: no hay benchmarks publicados para este modelo y el acceso a pesos en formatos estandar no esta confirmado para este identificador.

## Limitaciones y advertencias

- **Repositorio obsoleto**: la model card declara explicitamente que este id esta superseded y no recibira actualizaciones; el repositorio canonico es `oaica/oaica-35b-a3b-malay-agents`.
- **Formato propietario**: los pesos se distribuyen en un contenedor `.pqm`/`.oqm` que requiere el motor `oaica` de BizTransit; no hay garantia de conversion a safetensors o GGUF.
- **Licencia restrictiva**: aunque los pesos base se atribuyen a Apache-2.0, el contenedor, el empaquetado y el motor de inferencia son propietarios, (c) 2026 BizTransit Sdn Bhd. El uso comercial requiere revisar el fichero `NOTICE` del repositorio canonico.
- **Ausencia de documentacion tecnica**: no hay datos de arquitectura, contexto, idiomas, entrenamiento ni alineacion; esto impide evaluar riesgos de sesgo y de alucinacion con rigor.
- **Sesgos y alucinacion**: no evaluables con la informacion disponible; al estar orientado al malayo, el comportamiento en castellano u otros idiomas es desconocido.
- **Sin adopcion observable**: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de encontrar informes independientes de calidad.
- **Riesgo de enlaces rotos en dependencias**: cualquier integracion debe apuntar al repositorio canonico, no a este identificador.

## Enlaces

- Repositorio en Hugging Face (este id): https://huggingface.co/oaica/oaica-35b-a3b-malay-agents
- Repositorio canonico: https://huggingface.co/oaica/oaica-35b-a3b-malay-agents
- Aviso de licencia y atribucion (`NOTICE`): https://huggingface.co/oaica/oaica-35b-a3b-malay-agents/blob/main/NOTICE
