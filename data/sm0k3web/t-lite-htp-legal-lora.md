# sm0k3web/t-lite-htp-legal-lora

## Resumen

`sm0k3web/t-lite-htp-legal-lora` es un adaptador LoRA (PEFT) publicado en Hugging Face por el usuario sm0k3web, construido sobre el modelo base `t-tech/T-lite-it-2.1`. Se trata, por tanto, de un ajuste fino ligero orientado a generacion de texto conversacional, con un enfasis declarado en el dominio legal segun el identificador del repositorio ("htp-legal"). El repositorio ocupa 0,2 GB, un tamano coherente con un adaptador de bajo rango y no con un modelo completo.

La relevancia de esta ficha es limitada: la model card es la plantilla por defecto de Hugging Face sin rellenar, con todos los campos marcados como "More Information Needed". No hay informacion sobre el dataset de entrenamiento, hiperparametros, evaluacion ni licencia. El modelo base `T-lite-it-2.1` pertenece a la familia T-lite de T-Tech, pero sus especificaciones concretas no se detallan en la informacion proporcionada.

En la practica, este adaptador debe evaluarse como un experimento de ajuste fino de dominio sobre un modelo conversacional pequeno. Cualquier uso en produccion exige validacion independiente, ya que el autor no documenta ni el proceso de entrenamiento ni los resultados obtenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base transformer `t-tech/T-lite-it-2.1`; arquitectura del base no disponible |
| Parametros totales | no disponible (adaptador LoRA; repo de 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, sin especificar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango compatible con la libreria PEFT (version 0.21.2 segun la model card) y con `transformers`. No se especifican el rango, el alpha, los modulos objetivo ni la estrategia de fusion. El modelo base es `t-tech/T-lite-it-2.1`, un modelo de la familia T-lite de T-Tech; la informacion disponible no detalla su arquitectura interna, numero de parametros, longitud de contexto ni composicion del corpus de preentrenamiento.

No hay datos sobre el dataset de ajuste fino: no se indica numero de ejemplos, procedencia, filtrado, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan hiperparametros de entrenamiento (learning rate, batch size, epocas, precision). El unico dato tecnico verificable es el tamano del repositorio (0,2 GB) y la referencia al paper de Lacoste et al. (2019) sobre impacto medioambiental, que aparece en la plantilla por defecto y no implica que se haya realizado dicho calculo.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base instruct (`-it-`).
- Ajuste orientado a dominio legal segun el identificador del repositorio, sin documentacion que lo respalde.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes legales internos: el adaptador podria probarse como capa de especializacion sobre T-lite-it-2.1 para responder consultas sobre terminologia juridica, siempre con validacion humana y sin uso en asesoramiento real sin auditoria.
- Experimentacion academica con LoRA: util como ejemplo de adaptador de dominio para estudiar como se comporta un ajuste de bajo rango sobre un modelo conversacional pequeno.
- Generacion de borradores de documentos legales: redaccion asistida de clausulas o resumenes, con revision obligatoria por un profesional.
- Clasificacion y extraccion de entidades en textos juridicos: posible uso como base para pipelines de etiquetado, previa evaluacion empirica.
- Fine-tuning incremental: servir como punto de partida para otros adaptadores sobre el mismo modelo base, aprovechando la modularidad de PEFT.
- Investigacion sobre sesgos en dominios especializados: comparar las respuestas del adaptador con las del modelo base para medir el efecto del ajuste.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 0,2 GB, puede cargarse junto al base en GPUs de gama media, aunque el requisito real depende del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador aislado; depende del modelo base `t-tech/T-lite-it-2.1`, cuyas especificaciones no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el adaptador LoRA en si ocupa poco espacio, pero la inferencia requiere cargar el modelo base completo.
- Opciones de despliegue: PEFT + transformers (segun la model card); compatibilidad con vLLM, llama.cpp, Ollama o TGI no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento del modelo base o de otros adaptadores LoRA del mismo dominio.

## Limitaciones y advertencias

- Model card sin rellenar: no hay informacion sobre entrenamiento, datos, evaluacion ni uso previsto.
- Licencia no especificada: riesgo legal para uso comercial; debe consultarse la licencia del modelo base y del adaptador antes de desplegar.
- Riesgo de alucinacion inheritido del modelo base, agravado en dominio legal donde los errores tienen consecuencias graves.
- Sin garantias de calidad ni validacion empirica del ajuste legal.
- Idiomas soportados no documentados; el comportamiento en castellano es incierto.
- Sin informacion sobre sesgos, filtrado de datos o mitigaciones.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- Fecha de creacion futura (2026-12-11) en los metadatos, lo que sugiere posible error de publicacion o manipulacion de metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sm0k3web/t-lite-htp-legal-lora
- Modelo base: https://huggingface.co/t-tech/T-lite-it-2.1
- Paper de referencia citado en la plantilla (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental ML: https://mlco2.github.io/impact
