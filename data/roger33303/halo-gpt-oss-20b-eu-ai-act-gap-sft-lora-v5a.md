# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5a

## Resumen

`halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5a` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario roger33303 en Hugging Face. El nombre indica que se trata de un fine-tuning sobre el modelo base gpt-oss-20b de OpenAI, orientado a cubrir carencias ("gap") relacionadas con el Reglamento Europeo de Inteligencia Artificial (EU AI Act). El modelo se ha entrenado con la libreria TRL (version 1.14.2) y se distribuye en formato safetensors con un tamano de repositorio de 1,7 GB, coherente con un adaptador LoRA y no con un modelo completo de 20 000 millones de parametros.

La relevancia de esta publicacion es limitada y fundamentalmente experimental: no cuenta con descargas ni likes, la model card es practicamente la plantilla por defecto de TRL (sin descripcion del dataset, del objetivo ni de los resultados), el campo del modelo base aparece como "None" y no se declara licencia, idiomas ni pipeline. Por tanto, debe tratarse como un artefacto de investigacion preliminar, no como un modelo listo para produccion.

A efectos practicos, toda la informacion tecnica verificable procede del nombre del modelo, de las etiquetas y del contenido minimo de la model card. Cualquier dato no confirmado se marca explicitamente como "no disponible" a lo largo de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre un modelo base denominado gpt-oss-20b; la arquitectura del base no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible para el adaptador; el nombre sugiere un base de 20 000 millones de parametros, sin confirmar |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (la etiqueta `region:us` hace referencia a la region del hub, no a idiomas) |
| Licencia | no disponible (la model card incluye `licence: license`, un marcador sin contenido) |
| Formato de pesos | safetensors (adaptador LoRA); el repo pesa 1,7 GB |

## Arquitectura y entrenamiento

La informacion disponible solo confirma que se trata de un ajuste por SFT (supervised fine-tuning) realizado con TRL 1.14.2 sobre Transformers 5.24.1, PyTorch 2.11.0+cu130, Datasets 5.0.1 y Tokenizers 0.23.1. El sufijo "lora" del identificador y el tamano del repositorio (1,7 GB) apuntan a un adaptador de bajo rango en lugar de una copia completa de los pesos del modelo base; sin embargo, la model card no especifica el rango, el alpha, los modulos objetivo ni si el adaptador se ha fusionado con el base.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF o DPO posteriores, ni ninguna innovacion tecnica (atencion lineal, decodificacion especulativa, modos de razonamiento, etc.). El unico indicio tematico es el fragmento "eu-ai-act-gap" del nombre, que sugiere un corpus orientado a cumplimiento normativo europeo, pero no hay evidencia en la model card que lo confirme.

## Capacidades

- Generacion de texto conversacional: la model card incluye un ejemplo de `pipeline("text-generation")` con formato de mensajes de chat, lo que indica soporte del formato de roles usuario/asistente.
- Ajuste por instrucciones (SFT): el entrenamiento supervisado implica cierta capacidad de seguir instrucciones, aunque no se documenta su alcance.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Alineamiento con el EU AI Act: el nombre del modelo lo sugiere, pero no hay evaluacion ni descripcion que lo respalde.

## Casos de uso

- Evaluacion de adaptadores LoRA para cumplimiento normativo: el modelo puede cargarse con `PeftModel` sobre el base gpt-oss-20b para inspeccionar como responde a preguntas sobre obligaciones del EU AI Act, siempre que se valide contra un conjunto de referencia propio.
- Prototipado rapido de asistentes conversacionales: al ser un adaptador ligero (1,7 GB), permite experimentar con el pipeline de Transformers en entornos de desarrollo sin replicar el modelo completo.
- Investigacion sobre SFT con TRL: sirve como ejemplo reproducible de un entrenamiento SFT con las versiones de framework documentadas, util para comparar hiperparametros y pipelines.
- Generacion de borradores de documentacion regulatoria: puede emplearse como generador de primeros borradores de fichas tecnicas o evaluaciones de riesgo, con revision humana obligatoria dado el riesgo de alucinacion.
- Base para experimentos de evaluacion comparativa: util para medir el efecto de un adaptador pequeno frente al modelo base en tareas de clasificacion de requisitos normativos.
- Pruebas de integracion en pipelines de Hugging Face Endpoints: la etiqueta `endpoints_compatible` sugiere que el autor lo preparo para despliegue en Inference Endpoints, aunque no hay validacion publica de latencia ni throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador: el repositorio ocupa 1,7 GB en disco; la VRAM necesaria depende del modelo base, que no se detalla. Como referencia orientativa no confirmada, un base de 20 000 millones de parametros en bf16 requiere del orden de 40 GB de VRAM solo para pesos, y en cuantizacion de 4 bits alrededor de 12-14 GB, mas overhead de activaciones y cache KV.
- GPU recomendadas: no disponible en la informacion proporcionada. Para el base de 20B, en terminos generales, se necesitarian A100 80 GB, H100 o varias RTX 4090/3090 en bf16; una unica RTX 4090 de 24 GB solo seria viable con cuantizacion agresiva.
- Viabilidad en GPU de consumo: no confirmada; probablemente solo con cuantizacion de 4 bits y contexto reducido, sujeto a verificacion.
- Opciones de despliegue: Transformers con `device_map="auto"` (documentado en la model card) y, previsiblemente, vLLM, TGI o llama.cpp si se genera una version compatible del base fusionado; no hay artefactos publicados para estas herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA orientados a cumplimiento del EU AI Act), y el modelo base no esta identificado con suficiente precision como para establecer una comparacion fiable de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Model card practicamente vacia: sin descripcion del dataset, del objetivo de entrenamiento ni de los resultados; no es posible evaluar la calidad del ajuste.
- Modelo base sin identificar: el campo enlaza a "None" y el nombre "gpt-oss-20b" no se corresponde con ningun identificador oficial verificado en la informacion disponible.
- Licencia no declarada: no se puede asumir uso comercial; la etiqueta `licence: license` es un marcador sin contenido y la licencia del base tampoco se especifica.
- Riesgo elevado de alucinacion: sin evaluacion publicada ni datos de alineamiento, no hay garantia de fidelidad factual, especialmente en un dominio regulatorio donde los errores tienen consecuencias.
- Sin datos de sesgos: no se ha publicado ninguna evaluacion de sesgo, toxicidad ni robustez.
- Idiomas y contexto desconocidos: no se puede garantizar soporte del castellano ni de conversaciones de contexto largo.
- Madurez nula: cero descargas y cero likes en el momento de la consulta; sin mantenimiento ni comunidad que valide el artefacto.
- Advertencia de produccion: no debe desplegarse en entornos reales sin una evaluacion propia exhaustiva, revision humana y verificacion juridica independiente de cualquier afirmacion normativa que genere.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5a
- Repositorio de TRL: https://github.com/huggingface/trl
- Documentacion de TRL: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible
- Demo: no disponible
