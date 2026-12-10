# RicardoEstep/RPBizkit-v10-12B

## Resumen

RPBizkit-v10-12B es un modelo de lenguaje de 12.247.782.400 parámetros publicado por el usuario RicardoEstep en Hugging Face. Se trata de un merge experimental de doce modelos derivados de Mistral Nemo, orientados a roleplay (RP) y a generación de texto sin censura. No es un modelo entrenado desde cero, sino una combinación de pesos existentes mediante la técnica Model Stock implementada en Mergekit, tomando como base TheDrummer/UnslopNemo-12B-v4.1.

El modelo hereda la arquitectura transformer de Mistral Nemo, con un tokenizador de 131.072 entradas y una ventana de contexto que el autor declara de 128K tokens, aunque no aporta verificación independiente de ese extremo. Su propósito declarado es ofrecer "creatividad estable" en escenarios de roleplay oscuro, corrigiendo problemas de merges anteriores (versiones V6 y V9) y eliminando la necesidad del parche fix_mistral_regex.

Es relevante ahora únicamente dentro del ecosistema de modelos comunitarios para roleplay: no cuenta con benchmarks estándar de razonamiento o código, tiene 14 descargas y 0 likes en el momento de la consulta, y su licencia no está especificada. La model card advierte explícitamente de contenido no apto para todas las audiencias y remite a una versión posterior (RPBizkit-v11-12B-Base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral Nemo) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens declarados por el autor (no verificado) |
| Tipos de cuantizacion | GGUF Q8_0 publicado por el autor; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (la model card no especifica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 24,5 GB); GGUF en repo separado |
| Tamano del vocabulario | 131.072 tokens |
| Metodo de creacion | Merge Model Stock con Mergekit |
| Modelo base del merge | TheDrummer/UnslopNemo-12B-v4.1 |
| dtype del merge | bfloat16 |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado: es el resultado de un merge de pesos con el método Model Stock (arXiv:2403.19522) ejecutado con Mergekit. La configuración publicada especifica merge_method: model_stock, base_model TheDrummer/UnslopNemo-12B-v4.1, tokenizer_source: base, normalize: true, int8_mask: false, filter_wise: true y dtype: bfloat16. Se combinan once modelos adicionales sobre la base: anthracite-org/magnum-v2-12b, LatitudeGames/Muse-12B, Gryphe/Pantheon-RP-1.6.1-12b-Nemo, allura-org/MN-12b-RP-Ink, MuXodious/Wayfarer-2-12B-absolute-heresy, SicariusSicariiStuff/Impish_Bloodmoon_12B, NeverSleep/Lumimaid-v0.2-12B, Lambent/arsenic-nemo-unleashed-12B, ReadyArt/Omega-Darker_The-Final-Directive-12B, HumanLLMs/Human-Like-Mistral-Nemo-Instruct-2407 y ArliAI/Mistral-Nemo-12B-ArliAI-RPMax-v1.2.

Todos los modelos de origen descienden de Mistral Nemo, por lo que comparten arquitectura, tokenizador y dimensionalidad, lo que hace viable la fusión directa de tensores. El autor afirma que los pesos fueron "podados" para retener creatividad estable y que el tokenizador y los embeddings (131.072 entradas) están limpios, sin el problema que requería el parche fix_mistral_regex. No se documenta ningún proceso de RLHF, DPO ni fine-tuning posterior al merge, ni se detalla la composición de datos de los modelos de origen más allá de su orientación a roleplay.

## Capacidades

- Generacion de texto narrativo y dialogo multi-turno orientado a roleplay, con enfasis declarado en escenarios "oscuros" o sin censura.
- Escritura creativa y continuacion de ficcion con consistencia de personaje a lo largo de contextos largos (hasta 128K tokens declarados).
- Roleplay conversacional con plantilla Alpaca (con entradas RAW) recomendada por el autor; el modelo tambien admite la plantilla opcional Mistral V3 en formato jinja si se descomprime.
- Generacion de texto general, heredada de los modelos Nemo subyacentes.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta capacidad de vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles (la model card no las especifica; Mistral Nemo soporta varios idiomas, pero no hay confirmacion para este merge).

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo mantiene personajes y tramas a lo largo de sesiones extensas gracias a la ventana de contexto declarada de 128K tokens, lo que permite conservar el historial completo sin resumir.
- Escritura de ficcion interactiva: adecuado para generar narrativa ramificada o aventuras de texto donde el usuario dirige la historia y el modelo responde en personaje.
- Prototipado de chatbots de personaje: util para desarrolladores que quieran probar rapidamente un asistente con personalidad definida antes de invertir en fine-tuning propio, dado que el merge ya incorpora estilos de doce modelos RP.
- Generacion de dialogos para guiones o videojuegos: puede producir variantes de dialogo con tono consistente para personajes no jugadores en prototipos.
- Investigacion sobre merges de modelos: sirve como caso de estudio reproducible de la tecnica Model Stock con Mergekit, ya que la configuracion YAML completa esta publicada.
- Experimentacion con cuantizacion en hardware modesto: al existir una version GGUF Q8_0 y ser un modelo de 12B, permite desplegar en GPU de consumo para pruebas de inferencia local.
- Generacion de contenido creativo sin filtros para entornos controlados: util en investigacion sobre comportamiento de modelos sin alineacion, siempre que se respeten las advertencias de contenido.

## Benchmarks y rendimiento

El autor publica una evaluacion rapida con lm-evaluation-harness sobre el modelo cuantizado Q8_0, con ventana de 8K y ejecutada en una instancia gratuita de Google Colab con GPU T4. La model card la etiqueta como "64-Shot + 5318008 Seed", aunque la tabla muestra n-shot 0.

| Tarea | Metrica | n-shot | Puntuacion |
|---|---|---|---|
| Hellaswag | acc | 0 | 54,69% |
| Hellaswag | acc_norm | 0 | 76,56% |
| ifeval v4 | inst_level_loose_acc | 0 | 26,26% |
| ifeval v4 | inst_level_strict_acc | 0 | 22,22% |
| ifeval v4 | prompt_level_loose_acc | 0 | 17,19% |
| ifeval v4 | prompt_level_strict_acc | 0 | 15,62% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas de razonamiento o codigo en la informacion disponible. Los resultados de ifeval son bajos, lo que sugiere poca adherencia a instrucciones estrictas, coherente con un modelo orientado a roleplay.

## Requisitos de hardware

- VRAM estimada en bfloat16: unos 24,5 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 32 GB para contexto corto y bastante mas para contextos largos.
- VRAM estimada en Q8_0: aproximadamente 13 GB de pesos, viable en GPUs de 16 GB o mas.
- VRAM estimada en Q4_K_M (si se genera la cuantizacion): en torno a 7-8 GB, viable en GPUs de consumo de 8-12 GB.
- GPU recomendadas: A100 40/80 GB o H100 para bfloat16 con contexto largo; RTX 4090 (24 GB) para bfloat16 con contexto moderado o Q8_0 con contexto amplio; RTX 3090, 4080 o 4070 Ti para cuantizaciones Q8_0 y Q6.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores usando GGUF Q4/Q5.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors en bfloat16; transformers directamente con la libreria indicada en la model card.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| RPBizkit-v10-12B | 12,25B | 128K declarados | Merge RP (Model Stock) | no disponible | 14 descargas, 0 likes |
| TheDrummer/UnslopNemo-12B-v4.1 | 12B aprox. | no disponible | Fine-tune RP | no disponible | Modelo base del merge |
| NeverSleep/Lumimaid-v0.2-12B | 12B aprox. | no disponible | Fine-tune RP | no disponible | Uno de los doce componentes |
| anthracite-org/magnum-v2-12b | 12B aprox. | no disponible | Fine-tune RP | no disponible | Uno de los doce componentes |

La comparativa se limita a los modelos de origen porque no se dispone de datos verificables de benchmarks ni de licencia para alternativas externas. Todos comparten la base Mistral Nemo de 12B y estan orientados a roleplay; la diferencia principal de RPBizkit-v10 es su naturaleza de merge multiple, no un entrenamiento adicional.

## Limitaciones y advertencias

- Contenido no apto para todas las audiencias: la model card incluye la etiqueta not-for-all-audiences y el autor declara que el modelo esta orientado a roleplay oscuro y sin censura.
- Licencia no especificada: no se indica licencia en la model card ni en los metadatos, lo que impide determinar si el uso comercial esta permitido. Conviene contactar con el autor o asumir riesgo legal antes de usarlo en produccion.
- Riesgo de alucinacion elevado: al ser un merge sin entrenamiento adicional ni alineacion documentada, no hay garantias de veracidad factual.
- Baja adherencia a instrucciones: los resultados de ifeval (15,62%-26,26%) indican que el modelo puede ignorar instrucciones estrictas, lo que lo hace poco adecuado para tareas de produccion que requieran formato o cumplimiento preciso.
- Contexto de 128K no verificado: el autor afirma que "se supone" que soporta 128K, pero no aporta pruebas; los benchmarks se ejecutaron con 8K.
- Idiomas no documentados: no hay confirmacion de calidad multilingue para este merge concreto.
- Sin soporte documentado de tool calling ni agentes: no es adecuado para pipelines de automatizacion que requieran function calling.
- Modelo experimental y obsoleto: el autor remite a RPBizkit-v11-12B-Base como nueva version, por lo que v10 no recibira mantenimiento.
- Requiere plantilla de chat especifica: el autor recomienda Alpaca con entradas RAW y advierte que la configuracion por defecto esta ajustada para no usar plantilla; usarlo con la plantilla equivocada degrada la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RicardoEstep/RPBizkit-v10-12B
- Version GGUF: https://huggingface.co/RicardoEstep/RPBizkit-v10-12B-GGUF
- Version posterior: https://huggingface.co/RicardoEstep/RPBizkit-v11-12B-Base
- Plantilla de chat opcional (Mistral V3): https://huggingface.co/RicardoEstep/RPBizkit-v10-12B/resolve/main/optional_chat_template.jinja.7z
- Paper Model Stock: https://arxiv.org/abs/2403.19522
- Repositorio Mergekit: https://github.com/cg123/mergekit
- Modelo base del merge: https://huggingface.co/TheDrummer/UnslopNemo-12B-v4.1
- Componentes del merge: https://huggingface.co/NeverSleep/Lumimaid-v0.2-12B, https://huggingface.co/Lambent/arsenic-nemo-unleashed-12B, https://huggingface.co/allura-org/MN-12b-RP-Ink, https://huggingface.co/LatitudeGames/Muse-12B, https://huggingface.co/SicariusSicariiStuff/Impish_Bloodmoon_12B, https://huggingface.co/ReadyArt/Omega-Darker_The-Final-Directive-12B, https://huggingface.co/HumanLLMs/Human-Like-Mistral-Nemo-Instruct-2407, https://huggingface.co/anthracite-org/magnum-v2-12b, https://huggingface.co/Gryphe/Pantheon-RP-1.6.1-12b-Nemo, https://huggingface.co/ArliAI/Mistral-Nemo-12B-ArliAI-RPMax-v1.2, https://huggingface.co/MuXodious/Wayfarer-2-12B-absolute-heresy
