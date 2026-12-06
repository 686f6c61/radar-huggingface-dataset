# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5b

## Resumen

`halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5b` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario roger33303 en Hugging Face. Por el nombre se infiere que se construye sobre el modelo base `gpt-oss-20b` de OpenAI (arquitectura MoE de pesos abiertos), aunque la model card no declara explicitamente el modelo base: el campo de origen aparece como `None` y no se especifica la procedencia de los pesos preentrenados. El ajuste se ha realizado con la libreria TRL (version 1.14.2) sobre Transformers 5.24.1 y PyTorch 2.11.0.

El nombre sugiere que el objetivo del ajuste es cubrir carencias ("gap") en materia del Reglamento Europeo de Inteligencia Artificial (EU AI Act), es decir, alinear el comportamiento del modelo con requisitos de transparencia, documentacion y uso responsable exigidos por dicha normativa. Se trata, por tanto, de un experimento de alineacion normativa mas que de un modelo generalista listo para produccion. No hay publicados datos de evaluacion, benchmarks ni detalles del dataset de entrenamiento.

El repositorio pesa 38,8 GB, lo que es coherente con pesos en precision completa (bf16/fp16) de un modelo de aproximadamente 20 mil millones de parametros totales. El modelo no registra descargas ni "likes" en el momento de la consulta y su licencia no esta declarada, lo que limita seriamente su uso comercial sin aclaracion previa por parte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por nombre, derivada de `gpt-oss-20b`; presumiblemente transformer MoE, sin confirmar) |
| Parametros totales | no disponible (por nombre, ~20B; sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card contiene el literal `licence: license`, sin especificar terminos) |
| Formato de pesos | safetensors (adaptador LoRA y/o pesos fusionados; no se detalla) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni el proceso de entrenamiento mas alla de indicar que se trata de un ajuste SFT con TRL. El identificador del repositorio apunta a `gpt-oss-20b`, un modelo de pesos abiertos de OpenAI con arquitectura de mezcla de expertos (MoE) y contexto largo, pero esta informacion no esta confirmada en la documentacion proporcionada. Tampoco se detalla si el resultado publicado contiene unicamente los pesos del adaptador LoRA o pesos fusionados con el modelo base; el tamano del repositorio (38,8 GB) sugiere pesos completos en bf16.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF/DPO posteriores ni hiperparametros relevantes (rango del LoRA, alpha, learning rate, epocas). La unica informacion tecnica verificable es el stack de entrenamiento: TRL 1.14.2, Transformers 5.24.1, PyTorch 2.11.0+cu130, Datasets 5.0.1 y Tokenizers 0.23.1. Se incluyen tags `hf_jobs`, lo que indica que el entrenamiento se ejecuto en la infraestructura de trabajos gestionados de Hugging Face.

## Capacidades

- Generacion de texto conversacional multi-turno mediante el pipeline `text-generation` de Transformers, tal como muestra el ejemplo de la model card.
- Ajuste orientado, segun el nombre del repositorio, a cubrir requisitos del EU AI Act: posible mejora en respuestas sobre cumplimiento normativo, transparencia y documentacion de sistemas de IA.
- Capacidades heredadas del modelo base (razonamiento, codigo, matematicas, tool calling, modo de razonamiento con etiquetas think) presumiblemente presentes, pero no verificadas ni documentadas en esta ficha.
- Soporte multilingue: no disponible; no se declara que idiomas cubre el ajuste.
- No se documentan capacidades de vision, audio ni agentes multi-paso para este adaptador concreto.

## Casos de uso

- Asistente interno de cumplimiento normativo: el modelo puede emplearse para responder consultas de equipos juridicos y de producto sobre obligaciones del EU AI Act, dado que el ajuste se ha orientado explicitamente a cubrir carencias en esa materia. Requiere validacion humana por la ausencia de evaluaciones publicadas.
- Generacion de borradores de documentacion tecnica de sistemas de IA: fichas de modelo, evaluaciones de riesgo y declaraciones de conformidad, aprovechando el ajuste SFT sobre el dominio regulatorio.
- Prototipado de chatbots de atencion al ciudadano sobre normativa europea de IA: util para demos y pruebas de concepto, no para produccion sin auditoria previa.
- Investigacion en alineacion normativa: el adaptador sirve como punto de partida para estudiar como el SFT sobre datos regulatorios modifica el comportamiento de un modelo base de ~20B.
- Evaluacion comparativa de tecnicas de SFT con TRL: el repositorio documenta versiones del stack, lo que facilita reproducir el pipeline en entornos de investigacion.
- Filtrado y clasificacion de textos regulatorios: posible uso como componente en pipelines de revision documental, siempre con supervision y sin depender de sus salidas como fuente de verdad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 40-45 GB para pesos de ~20B, mas overhead de KV cache; el repositorio de 38,8 GB es consistente con este orden de magnitud.
- GPU recomendadas para precision completa: A100 80 GB, H100 80 GB o dos GPU de 24 GB en paralelo con `device_map="auto"`.
- Cuantizacion a 8 bits: viable en una RTX 4090 (24 GB) o A6000 (48 GB) con margen limitado; a 4 bits, potencialmente en GPU de 16-24 GB, aunque no se publican pesos cuantizados oficiales.
- Despliegue: Transformers con `device_map="auto"` (unico metodo documentado); vLLM, llama.cpp, Ollama y TGI no estan verificados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5b | ~20B (por nombre, sin confirmar) | no disponible | no disponible | Hugging Face, 0 descargas |
| gpt-oss-20b (OpenAI, base presumible) | ~20B | no disponible en esta ficha | pesos abiertos (segun OpenAI) | Hugging Face, ampliamente distribuido |
| Alternativas de ~20B con ajuste normativo | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo ajustado que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia no declarada: el campo aparece como `licence: license`, lo que impide determinar si el uso comercial esta permitido. No debe usarse en produccion sin aclaracion del autor.
- Modelo base no identificado en la model card (`None`), lo que impide verificar la procedencia de los pesos y las obligaciones de la licencia original.
- Ausencia total de evaluaciones: no hay benchmarks, evaluaciones de seguridad ni analisis de sesgos publicados.
- Riesgo elevado de alucinacion en materia regulatoria: un modelo ajustado con SFT sobre normativa puede generar referencias inexactas a articulos del EU AI Act; requiere verificacion humana.
- Sin informacion sobre el dataset de entrenamiento: no se puede evaluar la cobertura, calidad ni posibles sesgos del ajuste.
- Idiomas no declarados: no se garantiza un comportamiento correcto en castellano ni en otras lenguas.
- Repositorio sin traccion (0 descargas, 0 likes) y creado recientemente: no hay evidencia de uso ni validacion por parte de la comunidad.
- No se documenta si el repositorio contiene el adaptador LoRA o pesos fusionados, lo que complica la integracion en pipelines estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5b
- Repositorio de TRL: https://github.com/huggingface/trl
- Documentacion de TRL (SFTTrainer): https://huggingface.co/docs/trl
- Reglamento Europeo de Inteligencia Artificial (EU AI Act): https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- Perfil del autor en Hugging Face: https://huggingface.co/roger33303
