# shad0wse/kanana-1.5-8b-instruct-2505-Persona-LORA

## Resumen

kanana-1.5-8b-instruct-2505-Persona-LORA es un ajuste fino mediante LoRA del modelo kakaocorp/kanana-1.5-8b-instruct-2505, publicado por el usuario shad0wse en Hugging Face. Se trata de un adaptador de bajo rango entrenado con la libreria Unsloth sobre un modelo base de 8.000 millones de parametros de la familia Kanana, desarrollada por Kakao Corp. El objetivo declarado en el nombre del repositorio es dotar al modelo de una personalidad o persona concreta (Persona), aunque la model card no detalla que persona ni con que datos se entreno.

El modelo base Kanana 1.5 es un transformer decoder-only de 8B parametros orientado a generacion de texto e instrucciones, con soporte nativo de coreano e ingles. Este adaptador hereda la arquitectura y la ventana de contexto del modelo base, pero solo publica los pesos del LoRA, no los pesos fusionados. El repositorio ocupa 0,1 GB, lo que confirma que se trata de un adaptador y no de un modelo completo.

La relevancia de esta ficha es limitada: se trata de un experimento de la comunidad sin descargas ni likes, sin benchmarks publicados y con documentacion minima. Resulta util como ejemplo de flujo de trabajo de ajuste fino con Unsloth sobre un modelo coreano, pero no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Kanana 1.5 8B) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA publica solo los pesos de bajo rango |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | en (segun la model card; el modelo base soporta coreano e ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre kakaocorp/kanana-1.5-8b-instruct-2505, un transformer decoder-only de 8B parametros. El ajuste se realizo con Unsloth, una libreria que optimiza el entrenamiento de LoRA y QLoRA reduciendo el uso de memoria y acelerando el proceso (el autor afirma un entrenamiento 2x mas rapido). La model card no especifica el rango del LoRA, el alpha, la tasa de aprendizaje, el numero de pasos ni la composicion del dataset de entrenamiento.

No se documenta si hubo RLHF, DPO ni ninguna fase de alineacion adicional sobre el adaptador. Tampoco se detalla el dataset de "persona" utilizado, por lo que se desconoce si se trata de datos sinteticos, conversacionales o de rol. No hay informacion sobre innovaciones tecnicas mas alla del uso de Unsloth.

## Capacidades

- Generacion de texto e instrucciones heredadas del modelo base Kanana 1.5 8B.
- Ajuste de personalidad o rol (persona) segun el nombre del repositorio, sin especificar cual.
- Soporte multilingue limitado a lo declarado en la model card (en); el modelo base soporta coreano e ingles.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo thinking, vision ni audio.
- No se documentan capacidades especificas de codigo o matematicas mas alla de las del modelo base.

## Casos de uso

- Experimentacion con personalidad conversacional: el adaptador permite probar como un LoRA de bajo rango modifica el tono y el estilo de un modelo 8B sin reentrenar el modelo completo, util para prototipos de asistentes con voz propia.
- Investigacion sobre ajuste fino eficiente: sirve como referencia practica de un pipeline Unsloth sobre un modelo coreano, replicable para otros dominios.
- Chatbots de rol o entretenimiento: si la persona entrenada es consistente, puede emplearse en demos de personajes conversacionales, siempre con supervision humana.
- Evaluacion de transferencia de idioma: permite estudiar como un adaptador entrenado en ingles se comporta sobre un modelo base bilingue coreano-ingles.
- Base para nuevos adaptadores: al ser un LoRA apilable, puede combinarse o sustituirse en experimentos de composicion de adaptadores.
- Docencia y talleres: ejemplo minimo (0,1 GB) para explicar LoRA, safetensors y despliegue con transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB, pero requiere cargar el modelo base de 8B para inferencia.
- VRAM estimada en fp16 para el modelo base: aproximadamente 16 GB; en cuantizacion 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 40GB o H100 para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 ajustado o 8 bits; RTX 3090/4080 (16-24 GB) para cuantizacion.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4060 Ti 16 GB) usando cuantizacion 4 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM (fusionando previamente el LoRA), llama.cpp u Ollama tras convertir a GGUF, y TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kanana-1.5-8b-instruct-2505-Persona-LORA | 8B (base) + LoRA | no disponible | apache-2.0 | Hugging Face, 0 descargas | Adaptador de persona, documentacion minima |
| kakaocorp/kanana-1.5-8b-instruct-2505 | 8B | no disponible | no disponible en esta ficha | Hugging Face | Modelo base oficial de Kakao |
| Meta Llama 3.1 8B Instruct | 8B | 128k | Llama 3.1 Community License | Hugging Face, amplia adopcion | Referencia generalista con tool calling |
| Mistral 7B Instruct | 7B | 32k | Apache 2.0 | Hugging Face, amplia adopcion | Alternativa ligera con licencia permisiva |

## Limitaciones y advertencias

- Documentacion practicamente inexistente: no se especifican datos de entrenamiento, hiperparametros ni la persona objetivo.
- Sin benchmarks ni evaluaciones publicadas; el rendimiento real es desconocido.
- Riesgo de alucinacion y de deriva de personalidad no evaluado.
- Solo se declara idioma ingles en la model card, aunque el modelo base es bilingue coreano-ingles.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad.
- Al ser un adaptador, requiere cargar el modelo base; no es un modelo autonomo.
- Aunque la licencia es apache-2.0, conviene verificar la licencia del modelo base Kanana antes de uso comercial.
- No apto para produccion sin evaluacion previa y sin datos sobre sesgos.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/shad0wse/kanana-1.5-8b-instruct-2505-Persona-LORA
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505
- Unsloth: https://github.com/unslothai/unsloth
