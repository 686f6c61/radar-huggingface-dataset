# routerhub/GLM-5.4-Abliterated

## Resumen

routerhub/GLM-5.4-Abliterated es una version modificada de GLM-5.4, el modelo de lenguaje de gran escala desarrollado por Z.AI (zai-org). La modificacion aplica tecnicas de "abliteration", una tecnica de edicion de pesos que reduce las negativas del modelo a responder (refusals) manteniendo intactas sus capacidades de razonamiento, programacion y escritura creativa. El resultado es un modelo "uncensored" orientado a casos de uso donde las restricciones de seguridad del modelo original resultan un obstaculo.

El modelo conserva la arquitectura y el entrenamiento del base GLM-5.4, del cual solo se han alterado componentes de los pesos relacionados con el comportamiento de rechazo. El repositorio de Hugging Face es ligero (0,0 GB) y contiene principalmente la configuracion, el tokenizer y la plantilla de chat, mientras que el acceso a los pesos completos se redirige a la plataforma RouterHub. Esta reciente (creada en diciembre de 2026) y tiene un uso muy limitado por ahora, con 85 descargas y 2 likes.

Es relevante para desarrolladores e investigadores que necesiten evaluar variantes sin censura de modelos fronterizos para tareas de red teaming, generacion creativa sin filtros o investigacion sobre alineacion y seguridad de LLMs, siempre teniendo en cuenta las implicaciones legales y eticas de usar modelos abliterated en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer, arquitectura glm_loop segun tags; sin detalle de MoE o denso) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mxfp8 (segun tag); no se detallan otras cuantizaciones disponibles |
| Idiomas soportados | en, zh |
| Licencia | other (GLM-5.4 License, propiedad de Z.AI) |
| Formato de pesos | no disponible (el repo contiene configuracion, tokenizer y plantilla de chat; pesos no alojados en el repo) |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna del modelo en la informacion disponible. Los tags indican la arquitectura `glm_loop` (la arquitectura propia de la familia GLM de Z.AI) y que el modelo se basa en zai-org/GLM-5.4 mediante finetune/edicion de pesos. No se especifica si GLM-5.4 es un transformer denso o MoE, ni el numero de parametros, ni los datos de entrenamiento.

El unico detalle tecnico relevante es el proceso de abliteration: una intervencion sobre los pesos que identifica y neutraliza las direcciones responsables del comportamiento de rechazo, reduciendo las negativas del modelo a generar contenido sin necesidad de reentrenamiento completo. El autor afirma que este proceso preserva las capacidades de razonamiento, programacion, vision y escritura creativa del modelo base, aunque no se aportan metricas que lo verifiquen.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y resolucion de problemas (segun el autor, preservados tras la abliteration).
- Generacion de codigo (segun el autor, preservada).
- Capacidades de vision (mencionadas por el autor como preservadas, aunque no se detalla el soporte multimodal).
- Escritura creativa sin las restricciones de rechazo tipicas del modelo base.
- Reduccion significativa de negativas (refusals) gracias a la abliteration.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Formato de cuantizacion mxfp8 soportado segun tags.
- No se menciona tool calling, soporte de agentes, modo thinking ni capacidades de audio en la informacion disponible.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite generar contenido que el modelo base rechazaria, lo que resulta util para pruebas de seguridad y auditorias de sistemas de filtrado en pipelines propios.
- Investigacion sobre alineacion y abliteration: comparar el comportamiento del modelo abliterated frente al base ayuda a estudiar como las direcciones de rechazo se relacionan con otras capacidades.
- Escritura creativa sin filtros: guiones, narrativa o ficcion con tematicas que el modelo base podria rechazar; el modelo mantiene (segun el autor) la calidad creativa.
- Generacion de codigo en entornos experimentales: integrable en entornos de desarrollo donde las restricciones de contenido no son un requisito, gracias a su preservada capacidad de programacion.
- Asistentes conversacionales multilingues en ingles y chino: uso en aplicaciones donde se requiere conversacion multi-turno en ambos idiomas.
- Prototipado de aplicaciones con requisitos de contenido flexible: escenarios de investigacion o entornos controlados donde las politicas de moderacion del modelo base resultan demasiado restrictivas.
- Evaluacion comparativa de variantes: analisis de los efectos de la edicion de pesos sobre las metricas de calidad del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor afirma que el proceso de abliteration preserva razonamiento, programacion, vision y escritura creativa, pero no aporta cifras que lo demuestren.

## Requisitos de hardware

- VRAM estimada: no disponible (no se especifica el numero de parametros ni el tamano de los pesos).
- GPU recomendadas: no disponible.
- Posibilidad de ejecutar en GPU consumer: no disponible.
- Opciones de despliegue: compatible con `transformers` (libreria declarada) y endpoints compatibles (tag `endpoints_compatible`). El acceso a los pesos se gestiona a traves de la plataforma RouterHub; no se indica soporte directo de llama.cpp, vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.
- Formato de cuantizacion mxfp8 mencionado en tags, orientado a inferencia eficiente en aceleradores que lo soporten.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| routerhub/GLM-5.4-Abliterated | no disponible | no disponible | GLM-5.4 License (other) | Repo de configuracion en HF; pesos en RouterHub |
| zai-org/GLM-5.4 | no disponible | no disponible | GLM-5.4 License | HF y plataforma Z.AI |
| Otras variantes abliterated (p. ej. de familias Llama, Qwen) | varian | varian | varian | no disponible para comparacion concreta en la informacion suministrada |

## Limitaciones y advertencias

- La abliteration elimina mecanismos de refinamiento de seguridad del modelo base; el modelo puede generar contenido danino, ilegal o eticamente questionable. No debe desplegarse en aplicaciones publicas sin moderacion propia.
- Riesgo de alucinacion: no se han publicado evaluaciones que confirmen que la edicion de pesos no degrade la factualidad.
- Sesgos: heredados del modelo base GLM-5.4 y de sus datos de entrenamiento; no se documenta mitigacion adicional.
- Limitaciones de idioma: solo se declaran ingles y chino (en, zh); no hay soporte documentado de castellano.
- Licencia: GLM-5.4 License (other). Es una licencia propietaria de Z.AI, no una licencia open source estandar. Es obligatorio revisar los terminos del archivo LICENSE antes de cualquier uso comercial; la modificacion (abliteration) puede requerir autorizacion expresa segun los terminos.
- El repositorio no contiene los pesos completos (tamano 0,0 GB); la disponibilidad del modelo depende de la plataforma RouterHub y su politica de acceso.
- Contexto y parametros no documentados: dificil planificar despliegue y presupuesto de recursos sin datos tecnicos del modelo base.
- Proyecto muy reciente y de escasa traccion (85 descargas, 2 likes); sin garantias de mantenimiento.
- Riesgo de degradacion de capacidades tras la edicion de pesos: la afirmacion de que se preservan razonamiento, codigo, vision y escritura creativa no esta verificada con benchmarks.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/routerhub/GLM-5.4-Abliterated
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Anuncio de arquitectura GLM-5.4: https://z.ai/blog/glm-5.4
- Plataforma RouterHub: https://routerhub.si/models/glm-5.4-abliterated?utm_source=huggingface&utm_medium=readme&utm_campaign=glm
- Licencia: archivo LICENSE del repositorio (GLM-5.4 License © 2026 Z.AI)
