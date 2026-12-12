# schift-io/HYMTPruned-KOENJA-16B

## Resumen

HYMTPruned-KOENJA-16B es un modelo de traduccion especializado en coreano, ingles y japones, desarrollado por schift-io mediante poda estructural del modelo MoE tencent/Hy-MT3-30B-A3B de Tencent Hunyuan. El modelo base cuenta con 30,50 mil millones de parametros totales y 128 expertos por capa, lo que se traduce en una huella BF16 de 61 GB que no cabe en una sola GPU de 48 GB. La poda reduce los expertos enrutados de 128 a 64 por capa, eliminando los especializados en idiomas fuera del ambito KO/EN/JA, y da como resultado 15,87 mil millones de parametros totales con solo 2,95 mil millones activos por token.

La propuesta de valor es doble: por un lado, reduce el peso BF16 a 31,7 GB (aproximadamente 16 GB en FP8 y 8,5 GB en Q4), lo que permite desplegarlo en una unica GPU de 48 GB en BF16 o en tarjetas de 24 GB en cuantizacion; por otro, segun los datos del autor, supera al modelo base sin podar en las seis direcciones de traduccion KO-EN-JA evaluadas con chrF sobre FLEURS. Mantiene intactas las 48 capas transformer y el vocabulario completo de 120.832 tokens, sin reindexado del tokenizer.

Es relevante para equipos que necesitan traduccion de alta calidad entre coreano, ingles y japones en produccion con restricciones de VRAM, y que no pueden asumir el coste de un modelo de 61 GB. La licencia Apache-2.0 del modelo base se conserva, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hy_v3 / HYV3ForCausalLM), 48 capas, 64 expertos por capa (top_k=8, 1 compartido) |
| Parametros totales | 15.865.034.752 (15,87B) |
| Parametros activos | 2,95B (nucleo, excluyendo embed/lm_head); 3,45B contando todos los pesos activos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (nativo), FP8/INT8 (estimado ~16 GB), 4-bit (~8,5 GB) |
| Idiomas soportados | Coreano (ko), ingles (en), japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (7 shards de ~5 GB), transformers |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 48 capas derivado de Hy-MT3-30B-A3B. La intervencion principal es una seleccion de expertos dirigida a los idiomas objetivo: de los 128 expertos enrutados por capa del modelo base se conservan 64, descartando los especializados en idiomas fuera de KO/EN/JA. Se mantienen intactos el vocabulario de 120.832 tokens, el tokenizer y las 48 capas, de modo que no hay reindexado ni cambios en la interfaz de inferencia. El numero de parametros activos por token (2,95B de nucleo) se mantiene identico al del modelo base, ya que la poda reduce capacidad total pero no el conjunto de expertos activados en cada paso.

Tras la poda, el autor aplica una fase de recuperacion de calidad: realineamiento del MoE podado sobre datos balanceados de traduccion en las seis direcciones KO-EN-JA, y exportacion a safetensors BF16 estandar sin adaptadores ni sobrecarga en tiempo de ejecucion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La decodificacion verificada es greedy (do_sample=False, temperature=0.0, repetition_penalty=1.0).

## Capacidades

- Traduccion bidireccional completa en las seis direcciones: ko<->en, ko<->ja, en<->ja.
- Cobertura de dominios general, noticias, textos tecnicos, transcripciones de habla y contenido mixto CJK/latino/simbolos.
- Conservacion del vocabulario completo de 120.832 tokens, sin perdida de cobertura lexica por reindexado.
- Generacion de texto condicionada por plantilla de chat (apply_chat_template).
- Decodificacion greedy verificada; no se documentan modos de muestreo avanzados.
- Soporte nativo en transformers mediante HYV3ForCausalLM con trust_remote_code.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de documentacion tecnica KO/EN/JA: el modelo cubre las seis direcciones y mantiene el vocabulario tecnico completo, por lo que puede integrarse en pipelines de localizacion de manuales y articulos sin cambiar de modelo por par de idiomas.
- Localizacion de productos para el mercado este asiatico: un unico checkpoint cubre coreano, ingles y japones, lo que simplifica el mantenimiento frente a desplegar tres modelos separados.
- Subtitulado y transcripcion multilingue: la model card declara cobertura de transcripciones de habla, adecuada para traducir subtitulos entre los tres idiomas en flujos de postproduccion.
- Atencion al cliente en e-commerce transfronterizo: traduccion de conversaciones multi-turno entre clientes coreanos, japoneses y angloparlantes; el modelo se sirve en una GPU de 24 GB en FP8, lo que abarata el coste por instancia.
- Traduccion de noticias y contenidos editoriales: el dominio de noticias esta declarado en el alcance, con chrF competitivo en las seis direcciones segun el autor.
- Procesamiento por lotes en infraestructura limitada: con ~8,5 GB en Q4 cabe en GPUs de 12-16 GB, lo que permite ejecutar traduccion masiva en hardware consumer o instancias pequenas de cloud.
- Traduccion de contenido mixto CJK/latino: util para textos con nombres propios, codigo o simbolos intercalados, gracias a la conservacion integra del vocabulario base.

## Benchmarks y rendimiento

Evaluacion del autor sobre 40 segmentos alineados de google/fleurs en las seis direcciones KO-EN-JA (240 traducciones por modelo), decodificacion greedy, metrica chrF a nivel de caracter (n=1..6, beta=2).

| Modelo | Parametros totales | Activos nucleo | Tamano BF16 | chrF medio | ko->en | ko->ja | en->ko | en->ja | ja->ko | ja->en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tencent/Hy-MT3-1.8B | 1,79B | 1,79B | 3,6 GB | 42,08 | 58,51 | 29,84 | 39,47 | 32,77 | 34,38 | 57,53 |
| tencent/Hy-MT3-30B-A3B (base) | 30,50B | 2,95B | 61,0 GB | 45,21 | 60,57 | 32,15 | 44,39 | 37,09 | 38,08 | 58,97 |
| HYMTPruned-KOENJA-16B | 15,87B | 2,95B | 31,7 GB | 46,88 | 60,90 | 35,01 | 44,72 | 39,24 | 37,94 | 63,46 |

El modelo podado supera al base en cinco de las seis direcciones; la unica excepcion es ja->ko (37,94 frente a 38,08). El autor advierte que los valores chrF en japones son estructuralmente mas bajos por la ausencia de separadores de palabra y la alta densidad de kanji, y que ambos modelos se evaluan con la misma metrica.

## Requisitos de hardware

- VRAM en BF16: 31,7 GB, cabe en una GPU de 48 GB (A6000, L40S, A100 80 GB, H100).
- VRAM en FP8/INT8: aproximadamente 16 GB, viable en GPUs de 24 GB (RTX 4090, L4, A10G).
- VRAM en 4-bit: aproximadamente 8,5 GB, cabe en GPUs consumer de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4060 Ti 16 GB).
- Despliegue: transformers con HYV3ForCausalLM y trust_remote_code; la model card solo verifica este camino. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: repo de 31,7 GB en safetensors (7 shards de ~5 GB).

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | chrF medio KO-EN-JA | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| HYMTPruned-KOENJA-16B | 15,87B | 2,95B | no disponible | 46,88 | Apache-2.0 | Hugging Face |
| tencent/Hy-MT3-30B-A3B | 30,50B | 2,95B | no disponible | 45,21 | Apache-2.0 | Hugging Face |
| tencent/Hy-MT3-1.8B | 1,79B | 1,79B | no disponible | 42,08 | Apache-2.0 | Hugging Face |

Los tres modelos comparten familia y licencia; la diferencia practica esta en el coste de VRAM (31,7 GB frente a 61 GB frente a 3,6 GB en BF16) y en la calidad medida sobre FLEURS. No se dispone de comparaciones con modelos de traduccion de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito restringido a KO, EN y JA: los expertos de otros idiomas fueron podados, por lo que el modelo no es adecuado para traduccion fuera de esos tres idiomas; para ello debe usarse el modelo base de 30B.
- Los benchmarks proceden del propio autor, con 40 segmentos por direccion de FLEURS; el tamano de muestra es reducido y no hay validacion independiente.
- La unica metrica publicada es chrF a nivel de caracter; no hay datos de BLEU, COMET, METEOR ni evaluaciones humanas.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de documentos largos.
- Riesgo de alucinacion y de deriva en textos muy especializados no representados en los datos de recuperacion; no se detalla la composicion del dataset de realineamiento.
- Solo se verifica decodificacion greedy; el comportamiento con muestreo, beam search o decodificacion especulativa no esta documentado.
- Requiere trust_remote_code con codigo de modelado personalizado (HYV3ForCausalLM), lo que implica revisar el codigo antes de desplegar en produccion.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base de Tencent Hunyuan antes de un uso comercial a gran escala.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schift-io/HYMTPruned-KOENJA-16B
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Dataset de evaluacion: https://huggingface.co/datasets/google/fleurs
