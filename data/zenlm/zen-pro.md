# zenlm/zen-pro

## Resumen

Zen Pro es un punto de control de 8B de parametros de la familia Zen LM, co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation, una entidad sin animo de lucro estadounidense 501(c)(3). El modelo se publica como un unico repositorio canonico de pesos que sirve a siete presets de dominio (Pro, Finance, Legal, Medical, Multilingual, SQL y Translate), todos compartiendo exactamente los mismos pesos y diferenciandose unicamente mediante el system prompt.

Con 8.190.735.360 parametros y pesos en safetensors distribuidos en cuatro shards (16,4 GB de repositorio), Zen Pro esta etiquetado como qwen3 en los metadatos del Hub y se distribuye bajo licencia Apache-2.0. El factor relevante ahora es el empaquetado: en lugar de duplicar 98,3 GB de pesos identicos en siete repositorios separados, el autor concentra la distribucion en un solo punto de control y resuelve el comportamiento especializado por dominio a traves de instrucciones de sistema.

La relevancia practica reside en su caracter generalista con preset de dominio, su licencia permisiva sin restricciones comerciales conocidas y su integracion directa con `transformers` y TGI. El modelo esta declarado para ingles y multilingue, aunque la lista de idiomas del Hub solo consigna `en`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (etiqueta `qwen3` en metadatos); detalles de atencion y capas no disponibles |
| Parametros totales | 8.190.735.360 (aproximadamente 8,2 mil millones) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio solo publica safetensors en precision completa; no se ofrecen GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles declarado en el campo `language`; la model card menciona `multilingual` y un preset Multilingual, pero no enumera idiomas concretos |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en 4 shards; repositorio de 16,4 GB; tambien compatible con `endpoints_compatible` y TGI |

## Arquitectura y entrenamiento

Zen Pro es un transformer decoder-only de aproximadamente 8,2 mil millones de parametros, etiquetado como `qwen3` en los metadatos del Hub, lo que sugiere que los pesos derivan de la arquitectura Qwen3. La model card no documenta detalles de configuracion como numero de capas, cabezas de atencion, tipo de atencion (estandar o de ventana deslizante), dimensiones del feed-forward ni vocabulario. Tampoco se describe ningun componente hibrido, MoE o SSM: es un modelo denso convencional.

No hay informacion publicada sobre el entrenamiento: ni numero de tokens, ni composicion del corpus, ni si hubo ajuste con RLHF, DPO o SFT posterior. El punto de control se distribuye como un repositorio unico que sirve siete perfiles de dominio (Pro, Finance, Legal, Medical, Multilingual, SQL y Translate), y el autor afirma explicitamente que los siete presets comparten los mismos pesos, seleccionandose el comportamiento mediante el system prompt en lugar de mediante pesos especializados. La innovacion tecnica destacable es, por tanto, de empaquetado y distribucion, no de arquitectura. Los metadatos confirman que los pesos pueden cargarse con `AutoModelForCausalLM` y `AutoTokenizer` y que existen plantillas de chat aplicables con `apply_chat_template`.

## Capacidades

- Generacion de texto en ingles y, segun el autor, capacidad multilingue a traves del preset Multilingual.
- Razonamiento general, redaccion y analisis bajo el preset Pro por defecto.
- Analisis de documentos financieros, terminologia financiera y analisis de presentaciones y memorias, mediante el preset Finance.
- Extraccion de clausulas, resumen de documentacion legal y organizacion de notas de cumplimiento mediante el preset Legal.
- Sintesis de literatura biomedica y terminologia clinica mediante el preset Medical.
- Razonamiento sobre esquemas relacionales y generacion de SQL limpio y de solo lectura mediante el preset SQL.
- Traduccion fiel e idiomatica entre pares de idiomas mediante el preset Translate.
- Conversaciones multi-turno mediante plantilla de chat, con roles de sistema y usuario.
- Compatibilidad declarada con text-generation-inference y endpoints compatibles, lo que habilita integrarlo como servicio.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso explicito, modo de pensamiento, vision, audio ni ejecucion de codigo. Tampoco se describen modos de decodificacion especulativa.

## Casos de uso

- Generacion de SQL sobre esquemas reales: cargando el preset SQL, el modelo recibe el DDL o la descripcion del esquema y produce consultas estandar y de solo lectura, lo que encaja en herramientas internas de BI y asistencia a analistas que necesitan consultas correctas sin acceso de escritura.
- Analisis de documentacion financiera: con el preset Finance, el modelo resumira informes anuales, memorias y notas sobre metricas sin emitir recomendaciones personalizadas de inversion, util para equipos de back office que hacen extraccion cerca de material regulatorio.
- Revision preliminar de contratos: el preset Legal permite extraer clausulas y organizar notas de cumplimiento antes de la revision por un jurista humano, un caso viable porque los 8B caben en una unica GPU consumer y el coste por documento es bajo.
- Sintesis de literatura biomedica: el preset Medical orienta la tarea hacia terminologia clinica y resumenes orientativos de articulos, con la advertencia de que no se ofrece diagnostico ni tratamiento; encaja en plataformas internas de busqueda bibliografica.
- Traduccion documental: el preset Translate cubre la traduccion de pasajes escritos preservando tono y formato, adecuado para pipelines de localizacion de contenido que ya son compatibles con transformers.
- Asistente conversacional general y atencion al cliente: mediante la plantilla de chat, el modelo sostiene conversaciones por turnos en ingles, con la ventaja de una licencia Apache-2.0 que no exige permiso adicional para uso comercial; la ventana de contexto no esta documentada, por lo que habria que medirla antes de fijar politicas de memoria.
- Evaluacion rapida en produccion: dado que el autor ofrece un unico repositorio de pesos para siete presets, un equipo puede levantar una sola instancia en TGI con `endpoints_compatible` y cambiar de perfil por system prompt en lugar de mantener siete despliegues, reduciendo huella de memoria y coste operativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 16,4 GB solo para pesos, mas la memoria del cache KV; con contexto moderado conviene presupuestar 18-22 GB.
- En cuantizacion no oficial, estimaciones orientativas para 8,2B: alrededor de 5-6 GB en 4 bits y 9-10 GB en 8 bits. Ninguna cuantizacion GGUF esta publicada por el autor, asi que estos valores son calculos de referencia, no datos verificados.
- GPU recomendadas: una A100 40 GB, H100 o L40S cubre la precision completa con holgura; una RTX 4090 (24 GB) o RTX A6000 (48 GB) son aptas para bf16 con contexto por confirmar; GPUs consumer de 16 GB (RTX 4060 Ti, RTX 4070 Ti Super en configuración) solo son viables con cuantizacion.
- Despliegue: es opcion directa `transformers` con `device_map="auto"`, y el repositorio declara compatibilidad con `text-generation-inference` y endpoints compatibles. vLLM, llama.cpp, Ollama y TGI no estan confirmados en la documentacion; solo TGI esta explicitamente referenciado en los tags.
- Latencia y throughput: no disponibles. No hay datos publicados de tokens por segundo, tiempo a primer token ni memoria del cache KV.
- Multiples presets: al compartir los mismos pesos, los siete perfiles de dominio pueden servirse desde una unica instancia cambiando el system prompt, lo que evita multiplicar el consumo de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zen Pro (zenlm/zen-pro) | 8,19B densos | No disponible | Apache-2.0 | Hub: safetensors, transformers; 198 descargas | Siete presets de dominio sobre un unico repositorio |
| Qwen3 8B | ~8B densos (la etiqueta `qwen3` sugiere relacion arquitectonica) | No disponible en esta ficha | Apache-2.0 (estandar de la familia Qwen3) | Ampliamente disponible con cuantizaciones GGUF | Base de referencia plausible; no se ha verificado relacion de pesos |
| Llama 3.1 8B Instruct | 8,03B densos | No disponible en esta ficha | Licencia comunitaria de Meta | Hub con cuantizaciones multiples | Requiere aceptar terminos comunitarios; no es Apache-2.0 |
| Mistral 7B Instruct | 7,24B densos | No disponible en esta ficha | Apache-2.0 | Hub con cuantizaciones GGUF | Menor numero de parametros y sin presets de dominio documentados |

La comparacion solo es estructural: no hay benchmarks publicados de Zen Pro que permitan contrastar calidad frente a Qwen3 8B, Llama 3.1 8B o Mistral 7B. El dato verificable es que Zen Pro declara Apache-2.0, igual que Qwen3 y Mistral, mientras Llama 3.1 impone terminos comunitarios. La ventaja diferencial espanada es el empaquetado de siete dominios en un repositorio unico.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el autor no describe evaluaciones de sesgo ni analisis de datos.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasa de alucinacion. En los presets Finance, Legal y Medical las salidas deben tratarse como borradores, y la propia model card advierte de que no se ofrece asesoramiento de inversion, legal ni medico; conviene anadir revision humana y filtros de salida.
- Contexto: no disponible; no se puede dimensionar la longitud maxima de entrada y hay que medirla empiricamente antes de disenar workflows de documentos largos.
- Idiomas: el campo `language` del Hub solo recoge `en`; el soporte multilingue se declara en la model card pero sin listado de idiomas ni evaluaciones. Para espanol u otras lenguas hay que validar calidad antes de produccion.
- Cuantizaciones: no hay GGUF, AWQ, GPTQ ni instrucciones de cuantizacion oficiales, lo que dificulta el despliegue en GPUs consumer o en entornos con llama.cpp y Ollama.
- Licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; deben conservarse los archivos `LICENSE` y `NOTICE` del repositorio. No se han identificado clausulas adicionales, pero los terminos aplicables de la familia Qwen3, si los pesos derivan de ella, no se detallan en la model card y conviene verificarlos.
- Licencia y atribucion: la ficha data de 2026-02-27 con actualizacion de 2026-12-27; el modelo tiene 198 descargas y 0 likes, por lo que existe poca validacion de la comunidad.
- Empaquetado de dominios: los siete presets son instrucciones de sistema, no pesos especializados; el rendimiento en cada dominio dependera sensiblemente de la calidad del prompt y no esta avalado por evaluaciones publicadas.
- Advertencia de produccion: no hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si existio alineacion; el riesgo de comportamiento impredecible en entradas adversariales y de fuga de datos de entrenamiento es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen-pro
- Coleccion Zen Pro 8B: https://huggingface.co/collections/zenlm/zen-pro-8b-language-model
- Zen 7 (modelo independiente de referencia): https://huggingface.co/zenlm/zen7-35b-a3b
- Zen 6: https://huggingface.co/zenlm/zen6
- Sitio de Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Articulos: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
