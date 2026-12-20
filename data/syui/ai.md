# syui/ai

## Resumen

`syui/ai` es un modelo de generacion de texto en formato GGUF derivado de `google/gemma-4-E2B-it`, publicado por el usuario syui. Se trata de un ajuste fino mediante LoRA (posteriormente fusionado y cuantizado) cuyo objetivo es replicar el estilo de habla de un personaje llamado "ai", utilizado como modelo local dentro del framework aios del propio autor. No es un modelo de proposito general, sino una personalizacion concreta de un modelo base pequeno orientada a conversacion en japones e ingles.

El repositorio ocupa 3,4 GB y contiene un unico archivo `ai.gguf` cuantizado en Q4_K_M. El modelo base es Gemma 4 E2B en su variante instruct, por lo que hereda la arquitectura y las capacidades del modelo original, aunque la informacion disponible no detalla parametros, contexto ni datos de entrenamiento del base.

Su relevancia es limitada fuera de su ecosistema: se distribuye bajo licencia Apache 2.0, con 457 descargas y 0 likes en el momento de la consulta, y esta pensado para ejecucion local con llama.cpp en el contexto del proyecto aios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de google/gemma-4-E2B-it) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y se ha personalizado mediante un ajuste fino con LoRA, que posteriormente se fusiono en los pesos del modelo base y se cuantizo a Q4_K_M para su distribucion en GGUF. El objetivo del ajuste es dotar al modelo de un estilo conversacional asociado al personaje "ai", no mejorar capacidades generales de razonamiento o codigo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla del propio proceso de LoRA y cuantizacion. La model card indica que el modelo puede seguir presentandose como Gemma ante ciertas formulaciones de pregunta y que conoce poco sobre el mundo del personaje, por lo que recomienda incluir esos hechos en el system prompt.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Estilo de habla personalizado para el personaje "ai" (v5).
- Compatible con llama.cpp y con endpoints compatibles.
- Soporte de etiquetas think, segun se desprende de la opcion `--reasoning off` en el comando de uso.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Capacidades multilingues limitadas a japones e ingles.

## Casos de uso

- Personaje conversacional local: el modelo esta disenado para ejecutarse en local con llama.cpp y responder con el estilo del personaje "ai", integrado en el framework aios.
- Chat personal en japones: adecuado para conversaciones en japones con una voz consistente gracias al ajuste LoRA sobre el modelo base.
- Integracion en el flujo aios: el autor lo distribuye como modelo local del framework aios, por lo que su uso principal es servir de motor de conversacion dentro de ese ecosistema.
- Prototipado de personajes: sirve como ejemplo de como personalizar un modelo base pequeno con LoRA y publicarlo en GGUF para pruebas de personajes.
- Ejecucion en equipos con recursos limitados: al ser un GGUF Q4_K_M de 3,4 GB, puede ejecutarse en portatiles o equipos sin GPU dedicada mediante llama.cpp.
- Experimentacion con cuantizacion: util para evaluar el impacto de Q4_K_M sobre un modelo ajustado con LoRA en tareas de estilo conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El archivo GGUF Q4_K_M ocupa 3,4 GB, por lo que la VRAM estimada para inferencia es de aproximadamente 4 GB, aunque no se proporciona una cifra oficial.
- Puede ejecutarse en CPU mediante llama.cpp sin GPU dedicada.
- Cabe en GPUs de consumo con al menos 4-6 GB de VRAM, como GTX 1650, RTX 3050 o superiores; no se especifican modelos recomendados por el autor.
- Despliegue mediante llama.cpp (`llama cli -hf syui/ai --reasoning off`) y a traves del framework aios.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| syui/ai | No disponible | No disponible | Apache 2.0 | GGUF Q4_K_M | Ajuste LoRA de Gemma 4 E2B para personaje "ai" |
| google/gemma-4-E2B-it | No disponible | No disponible | Apache 2.0 | No disponible | Modelo base instruct |
| Otras personalizaciones LoRA de Gemma 4 E2B | No disponible | No disponible | Variable | GGUF | No disponible |

No se dispone de informacion suficiente para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- El modelo puede presentarse como Gemma si la pregunta se formula de manera distinta, segun advierte la model card.
- Conoce poco sobre el mundo del personaje; los hechos relevantes deben incluirse en el system prompt.
- Uso principal en japones e ingles; no se documenta soporte para otros idiomas.
- Riesgo de alucinacion inherente a un modelo pequeno ajustado con LoRA, sin datos de evaluacion que lo cuantifiquen.
- Licencia Apache 2.0, la misma que el modelo base, con permisos de uso comercial segun dicha licencia.
- No se dispone de informacion sobre sesgos, contexto maximo ni requisitos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/syui/ai
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Framework aios: https://github.com/syui/aios
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
