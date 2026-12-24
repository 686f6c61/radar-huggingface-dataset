# zai-org/GLM-5.4-FP8

## Resumen

GLM-5.4 es el primer modelo insignia de la familia GLM construido sobre la arquitectura Loop Transformer, desarrollado por zai-org (equipo GLM). Se presenta como un paso hacia lo que el autor denomina «Generalized Coding», un enfoque en el que la generacion de codigo actua como base para resolver un abanico mas amplio de tareas. El modelo esta disponible en el Hub en formato FP8 (ID `zai-org/GLM-5.4-FP8`), con 753.985.860.610 parametros totales segun los metadatos del Hub y un repositorio de 757 GB.

La propuesta principal es alcanzar niveles de inteligencia comparables a modelos de 2T-3T de parametros segun sus creadores, con una arquitectura experimental denominada Loop Transformer que integra el modulo `glm_loop` en `transformers`. El modelo se publica bajo licencia `other`, con soporte de inferencia en SGLang, vLLM, TokenSpeed y Transformers.

Su relevancia ahora reside en que combina una nueva arquitectura (no un transformer estandar) con un despliegue cuantizado en FP8 que reduce sustancialmente el coste de inferencia frente a pesos de precision completa, y en que su encuadre hacia agentes de codigo lo posiciona como alternativa de servidor para desarrollo asistido y automatizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (modulo `glm_loop` en transformers) |
| Parametros totales | 753.985.860.610 (aprox. 754B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (version publicada); otras no disponibles |
| Idiomas soportados | Ingles, chino (en, zh) |
| Licencia | other |
| Formato de pesos | safetensors |
| Tamano del repositorio | 757,0 GB |
| Pipeline | text-generation |
| Fecha de publicacion | 2026-12-01 |
| Descargas / likes | 449 / 13 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Loop Transformer, descrita en el informe tecnico de arXiv (2602.15763) titulado «GLM-5: from Vibe Coding to Agentic Engineering». Segun la model card, se trata de la primera arquitectura de bucle de la familia y su objetivo declarado es igualar el comportamiento de modelos de mayor escala (2T-3T de parametros) con 754B parametros totales. No se detalla en la informacion disponible cuantas iteraciones de bucle aplica, ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplicaron fases de RLHF o DPO.

La model card no aporta datos cuantitativos sobre el proceso de entrenamiento. Si se explicita que, ademas de la version FP8 here, existen recetas de despliegue para SGLang, vLLM, TokenSpeed y Transformers, lo que indica compatibilidad con los motores de inferencia optimizados mas habituales. El repositorio incluye un diagrama de la arquitectura del modelo en la documentacion de GitHub del proyecto.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Generacion de codigo y tareas de «programacion generalizada» (generalized coding), eje central del modelo segun su autor.
- Razonamiento multi-paso orientado a ingenieria agente, segun la terminologia de la documentacion («Agentic Engineering»).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues limitadas a en y zh segun los metadatos del Hub.
- Modo de pensamiento (thinking) y etiquetas think: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de programacion en IDE: el modelo esta orientado al codigo y puede integrarse en extensiones que completan funciones, generan tests y refactorizan, aprovechando su licencia y el soporte en vLLM para servir peticiones concurrentes.
- Agentes de ingenieria automatica: la model card lo encuadra en «Agentic Engineering», de modo que es adecuado para pipelines donde un agente planifica, edita archivos y ejecuta herramientas sobre un repositorio.
- Servicio de chat multilingue en ingles y chino: el modelo cubre conversacion en ambos idiomas, util en productos con usuarios en mercados angloparlantes y chinos.
- Generacion de codigo en produccion con cuantizacion FP8: al publicarse ya en FP8, permite despliegues con menor huella de memoria que pesos BF16 y con motores como SGLang o vLLM.
- Evaluacion comparativa de arquitecturas emergentes: investigadores pueden usar el modelo para estudiar el comportamiento de los Loop Transformers frente a transformers clasicos, con pesos safetensors y modulo `glm_loop` en transformers.
- Automatizacion de tareas generales apoyadas en codigo: la propuesta de «Generalized Coding» permite usar el modelo para tareas de analisis o procesamiento donde la salida es codigo ejecutable (scripts de datos, parsers, conversores).
- Despliegue on-premise para organizaciones que requieren control de datos: su formato safetensors, licencia propietaria y versiones FP8 facilitan instalaciones locales con SGLang o TokenSpeed.
- Investigacion academica en modelos de gran escala: el informe tecnico (arXiv 2602.15763) y el catalogo de autores (equipo GLM) permiten disponer de una referencia publicada para empresas y universidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona que el modelo alcanza «niveles de inteligencia comparables a modelos de 2T-3T de parametros», pero no incluye tablas con MMLU, HumanEval, GSM8K ni otros resultados, ni cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos publicados ocupan 757,0 GB en FP8 (754B parametros). Se requiere acceso a un nodo multi-GPU; no cabe en una GPU consumer.
- Datos exactos de memoria activa (KV cache, overhead): no disponibles en la informacion proporcionada.
- GPU recomendadas: nodos con GPUs de datacenter con capacidad FP8, tipicamente H100/H200 o B200. No se especifican configuraciones recomendadas en la model card.
- Cabe en consumer GPU: no, por el tamano del repositorio (757 GB FP8).
- Opciones de despliegue: SGLang (cookbook publicado), vLLM (recipes publicados), TokenSpeed y Transformers (modulo `glm_loop`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado datos de benchmarks ni comparativas oficiales en la informacion disponible, por lo que la tabla incluye solo parametros, contexto y licencia; los campos sin dato se marcan como no disponibles.

| Modelo | Parametros | Contexto | Licencia | Formatos |
|---|---|---|---|---|
| GLM-5.4-FP8 (zai-org) | 754B | no disponible | other | safetensors (FP8) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: los metadatos solo declaran ingles y chino; el soporte en castellano no esta garantizado.
- Licencia `other`: deben revisarse los terminos concretos del repositorio y de la web del proyecto antes de un uso comercial.
- Tamano: 757 GB en FP8 implican requisitos de infraestructura propios de un centro de datos; no es viable en entornos de sobremesa.
- Arquitectura Loop Transformer: al ser un diseno nuevo, el ecosistema de herramientas puede ser menos maduro que el de transformers convencionales.
- Sesgos y alucinaciones: no se han publicado analisis especificos en la informacion proporcionada; se aplican las advertencias habituales de los LLM de gran escala.
- No hay datos publicados de contexto maximo, rendimiento en tareas de razonamiento o comportamiento en tool calling, lo que dificulta evaluar su idoneidad para pipelines en produccion sin pruebas propias.
- El uso de FP8 puede introducir perdida de calidad frente a versiones de mayor precision; no se ha publicado comparativa de rendimiento entre formatos.

## Enlaces

- Hugging Face: https://huggingface.co/zai-org/GLM-5.4-FP8
- Blog oficial: https://z.ai/blog/glm-5.4
- Informe tecnico (arXiv): https://arxiv.org/abs/2602.15763
- Documentacion de la API: https://docs.z.ai/guides/llm/GLM-5.4
- Repositorio GLM-5: https://github.com/zai-org/GLM-5
- SGLang: https://github.com/sgl-project/sglang
- Cookbook SGLang para GLM-5.4: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- vLLM: https://github.com/vllm-project/vllm
- Recipes vLLM para GLM-5.4: https://recipes.vllm.ai/zai-org/GLM-5.4
- TokenSpeed: https://github.com/lightseekorg/tokenspeed
- Receta TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#glm-5-4
- Documentacion de `glm_loop` en Transformers: https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md
- Comunidad Discord: https://discord.gg/QR7SARHRxK
