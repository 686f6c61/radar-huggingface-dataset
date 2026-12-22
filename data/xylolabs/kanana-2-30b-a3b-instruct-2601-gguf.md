# Xylolabs/kanana-2-30b-a3b-instruct-2601-GGUF

## Resumen

`Xylolabs/kanana-2-30b-a3b-instruct-2601-GGUF` es la version cuantizada en formato GGUF del modelo `kakaocorp/kanana-2-30b-a3b-instruct-2601`, publicado por Xylolabs. Se trata de un MoE (Mixture of Experts) de 30.670.815.104 parametros totales con aproximadamente 3B de parametros activos por token, disenado por Kakao Corp. especificamente para cargas de trabajo de IA agentica: tool calling, seguimiento de instrucciones complejas y razonamiento logico.

El modelo base emplea Multi-head Latent Attention (MLA) y una arquitectura MoE de 48 capas (1 densa), 128 expertos, 6 expertos seleccionados y 2 expertos compartidos, con un vocabulario de 128.256 tokens y una ventana de contexto nativa de 32.768 tokens. Soporta seis idiomas (coreano, ingles, japones, chino, tailandes y vietnamita) y su tokenizer fue reentrenado para mejorar la eficiencia en esos idiomas, con una mejora superior al 30% en coreano.

La relevancia de esta ficha radica en que Xylolabs publica cuantizaciones con matrices de importancia (imatrix) y una tabla de degradacion medida frente a BF16 en WikiText-2, chat y texto reservado, lo que permite elegir el nivel de cuantizacion en funcion del presupuesto de memoria con datos objetivos de divergencia KL y acuerdo Top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Multi-head Latent Attention (MLA) |
| Parametros totales | 30.670.815.104 (30B) |
| Parametros activos | 3B (aproximadamente) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_M, Q2_K (imatrix) |
| Idiomas soportados | Coreano, ingles, japones, chino, tailandes y vietnamita |
| Licencia | Kanana License (other) |
| Formato de pesos | GGUF |
| Numero de capas | 48 (1 capa densa) |
| Numero de expertos | 128 (6 seleccionados, 2 compartidos) |
| Tamano del vocabulario | 128.256 |
| Tamano del repositorio | 159,7 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con Multi-head Latent Attention. La configuracion publicada indica 48 capas, de las cuales solo 1 es densa, 128 expertos totales con 6 seleccionados por token y 2 expertos compartidos, lo que da lugar a unos 3B de parametros activos sobre un total de 30B. MLA reduce el coste de la cache KV en comparacion con atencion estandar, algo relevante para despliegues con contexto largo (hasta 32.768 tokens).

La model card del modelo base menciona que Kanana-2 fue entrenado con un tokenizer nuevo orientado a los seis idiomas soportados, con mas de un 30% de mejora en eficiencia de tokenizacion para coreano. Tambien indica que no se utilizaron datos de usuarios de Kakao ni en pre-entrenamiento ni en post-entrenamiento. Los detalles concretos sobre numero de tokens de entrenamiento, composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada. La model card de Xylolabs no anade informacion sobre el entrenamiento: solo documenta el proceso de cuantizacion con imatrix y las mediciones de fidelidad frente a BF16.

## Capacidades

- Generacion de texto conversacional en seis idiomas (coreano, ingles, japones, chino, tailandes y vietnamita).
- Tool calling y function calling, segun la model card del modelo base, que lo describe como orientado a IA agentica.
- Seguimiento de instrucciones complejas y razonamiento logico multi-paso.
- Modo de razonamiento deliberado (modelos de razonamiento de la familia Kanana-2), segun la model card del modelo base.
- Procesamiento de contexto largo de hasta 32.768 tokens para documentos extensos y conversaciones multi-turno.
- Capacidad de cuantizacion a multiples niveles (8 niveles GGUF) para adaptarse a distintos presupuestos de memoria.
- No se mencionan capacidades de vision, audio ni generacion de codigo especificas en la informacion disponible.

## Casos de uso

- Agentes con tool calling en produccion: el modelo esta disenado explicitamente para IA agentica y function calling, por lo que puede integrarse como planificador en pipelines que invocan APIs externas, con la ventaja de que solo 3B de parametros activos reducen el coste por token frente a un modelo denso de 30B.
- Atencion al cliente multilingue en el sudeste asiatico y Asia oriental: al cubrir coreano, japones, chino, tailandes y vietnamita, es adecuado para despliegues regionales con conversaciones multi-turno de hasta 32.768 tokens.
- Asistentes sobre documentos largos: la ventana de 32.768 tokens permite resumir, extraer y responder preguntas sobre informes o contratos sin troceado agresivo.
- Despliegue en hardware con memoria limitada: las cuantizaciones Q4_K_M (18,60 GB) e IQ4_XS (16,42 GB) permiten ejecutar el modelo en GPUs de 24 GB o en configuraciones con memoria unificada, manteniendo un acuerdo Top-1 del 88,91% y 87,59% frente a BF16 respectivamente.
- Evaluacion comparativa de cuantizaciones: la tabla de divergencia KL publicada permite a un equipo de infraestructura elegir el nivel de cuantizacion segun el presupuesto de VRAM sin tener que medir manualmente la degradacion.
- Razonamiento en tareas dificiles: la variante de razonamiento de Kanana-2 esta orientada a problemas que requieren pensamiento deliberado, segun la model card del modelo base.
- Integracion en entornos con llama.cpp u Ollama: el formato GGUF y la disponibilidad de imatrix facilitan el despliegue en local y en servidores sin GPU de datacenter.

## Benchmarks y rendimiento

La model card de Xylolabs publica mediciones de fidelidad frente a BF16 con llama.cpp (build b13270, `-ngl 99`) sobre WikiText-2, chat y texto reservado. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 34,31 GB | 0,00464 | 0,00679 | 0,00510 | 0,00551 | 97,40% | 7/7 |
| Q6_K | 25,23 GB | 0,01302 | 0,01438 | 0,01436 | 0,01392 | 95,55% | 7/7 |
| Q5_K_M | 21,80 GB | 0,03070 | 0,03198 | 0,03836 | 0,03368 | 93,18% | 7/7 |
| Q4_K_M | 18,60 GB | 0,08632 | 0,07605 | 0,10768 | 0,09002 | 88,91% | 7/7 |
| IQ4_NL | 17,37 GB | 0,10415 | 0,09182 | 0,13703 | 0,11100 | 87,83% | 7/7 |
| IQ4_XS | 16,42 GB | 0,10668 | 0,09037 | 0,13697 | 0,11134 | 87,59% | 7/7 |
| Q3_K_M | 14,73 GB | 0,26854 | 0,21832 | 0,32059 | 0,26915 | 80,09% | 6/7 |
| Q2_K | 11,29 GB | 0,98830 | 0,79626 | 1,03381 | 0,93946 | 62,28% | 5/7 |

Las cuantizaciones marcadas en la model card como inferiores a 4,5 bpw (IQ4_XS, Q3_K_M y Q2_K) estan pensadas para entornos con memoria muy limitada; la degradacion en Q2_K es sustancial (Mean KL 0,93946, Top-1 62,28%).

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,29 GB (Q2_K) y 34,31 GB (Q8_0), segun la tabla de la model card. Para Q4_K_M, el uso de memoria del archivo es de 18,60 GB, por lo que se necesita algo mas para la cache KV y overhead.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para Q8_0 y Q6_K; RTX 4090 (24 GB) o RTX 3090 para Q5_K_M, Q4_K_M e IQ4_XS con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o IQ4_XS, siempre que la ventana de contexto se mantenga acotada por el coste de la cache KV. En GPUs de 16 GB solo caben Q3_K_M y Q2_K, con degradacion notable.
- Opciones de despliegue: llama.cpp (comando documentado en la model card: `llama-cli -hf Xylolabs/kanana-2-30b-a3b-instruct-2601-GGUF:Q4_K_M -p "Hello"`), Ollama y cualquier runtime compatible con GGUF. La model card indica `endpoints_compatible` en los metadatos del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas. La model card menciona una "full rival table" en `BENCHMARKS.md`, pero su contenido no esta incluido en la informacion disponible.

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| kanana-2-30b-a3b-instruct-2601-GGUF (Xylolabs) | 30B | 3B | 32.768 | Kanana License | GGUF |
| kanana-2-30b-a3b-instruct-2601 (Kakao, base) | 30B | 3B | 32.768 | Kanana License | safetensors (no confirmado en la info) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia Kanana License es de tipo "other": antes de uso comercial es necesario revisar el archivo `LICENSE` del repositorio, ya que no se detallan los terminos en la informacion proporcionada.
- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, Q2_K) muestran degradacion significativa: Q3_K_M cae a 80,09% de Top-1 y Q2_K a 62,28%, con perdida de respuestas correctas (6/7 y 5/7 respectivamente).
- El modelo es una cuantizacion de terceros (Xylolabs), no una publicacion oficial de Kakao; la fidelidad frente al BF16 original esta medida solo con las metricas KL y Top-1 publicadas, no con benchmarks de tareas.
- No se dispone de informacion sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- La ventana de contexto es de 32.768 tokens; no se indica soporte de extension mediante RoPE scaling u otras tecnicas.
- El soporte idiomatico se limita a seis idiomas; el rendimiento en castellano no esta documentado.
- El repositorio ocupa 159,7 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-GGUF
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-instruct-2601
- Coleccion Kanana-2 en Hugging Face: https://huggingface.co/collections/kakaocorp/kanana-2
- Blog de pre-entrenamiento: https://tech.kakao.com/posts/807
- Blog de post-entrenamiento: https://tech.kakao.com/posts/808
- Blog teaser: https://tech.kakao.com/posts/804
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
