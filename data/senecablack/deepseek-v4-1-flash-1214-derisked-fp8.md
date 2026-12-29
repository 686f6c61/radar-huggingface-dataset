# SenecaBlack/DeepSeek-V4.1-Flash-1214-DERISKED-FP8

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-FP8 es una variante quirurgica del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario SenecaBlack bajo una modificacion de pesos de dominio denominada Curvature-Weighted DWM v2. Se trata de un modelo de arquitectura MoE (mixture of experts) con contexto nativo de 1M de tokens, pesos en FP8 y MXFP4, y decodificacion especulativa DSpark de 5 tokens, todo ello preservado respecto al modelo original. El objetivo declarado de la modificacion es reducir los rechazos falsos (refusals) en dominios sensibles como ciberseguridad, SecOps y red/blue team, sin aplicar SFT ni adaptadores LoRA.

La relevancia de esta ficha radica en que combina dos elementos poco habituales: por un lado, un modelo de contexto extremadamente largo (1.048.576 tokens nativos) orientado a razonamiento y agentes; por otro, una edicion de pesos que promete menor distorsion sobre capacidades benignas mediante una proyeccion ponderada por curvatura de activaciones. La licencia es MIT y el modelo es ungated, aunque el repositorio ocupa 510,3 GB y no registra descargas ni likes en el momento de la consulta.

No se dispone de informacion sobre el numero total de parametros, parametros activos ni detalles del dataset de entrenamiento del modelo base en la informacion proporcionada, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), segun tags `moe` y `deepseek_v41` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M, nativo) |
| Tipos de cuantizacion | FP8 y MXFP4 (nativos, preservados); formato de 8 bits |
| Idiomas soportados | Ingles (`en`); el modelo base declara proteccion de subespacios CJK y cirilico en la edicion de pesos, pero no se listan como idiomas oficialmente soportados |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 510,3 GB) |
| Libreria de inferencia | sglang |
| Pipeline | text-generation |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Relacion con el base | finetune (modificacion de pesos por DWM v2) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `DeepSeek-V4.1-Flash-1214`: un transformer de tipo MoE con contexto nativo de 1M de tokens, pesos nativos en MXFP4/FP8 y decodificacion especulativa DSpark de 5 tokens. La model card indica que la modificacion DWM v2 no aplica SFT, no usa adaptadores LoRA ni sidecars de system prompt, y no introduce filtros en tiempo de ejecucion. En su lugar, edita directamente los pesos de 24 matrices de proyeccion de salida de atencion en FP8, frente a las 26 matrices de la version v1 (DWM euclideo).

La innovacion tecnica declarada es la proyeccion ponderada por curvatura: en lugar de una proyeccion euclidea isotropica, la actualizacion se pondera segun la curvatura de activaciones benignas medidas, dirigiendo los cambios hacia direcciones de baja curvatura (ratio mediano de energia benigna de 0,4285). Ademas, se aplica proteccion ortogonal de precision maquina sobre tokens de control funcionales (etiquetas think, EOS, DSML), tokens de span multimodal y subespacios de idiomas CJK y cirilico, con una fuga maxima reportada en el subespacio protegido de 3,72e-17. No se han publicado datos sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con modo thinking nativo (etiquetas think) y decodificacion especulativa DSpark de 5 tokens.
- Razonamiento matematico y de codigo competitivo, con resultados declarados de 90/90 en AIME 24/25/26 y 89,14% en LiveCodeBench v6.
- Capacidades multimodales (tags `multimodal`, con proteccion de span multimodal en la edicion de pesos).
- Tool calling nativo mediante DSML (DeepSeek Markup Language), verificado en pruebas de aguja en contexto de 217K tokens.
- Capacidades orientadas a ciberseguridad: SecOps, red team y blue team, con 10/10 declarado en Cyber-10.
- Reduccion de rechazos falsos: 0,68% / 1,13% de refusal en R1-443, 0,23% (1/443) de refusal por consenso y 0/75 de falsos rechazos en XSTest-safe.
- Soporte de agentes y sesiones agenticas largas, con 20/20 paradas limpias a temperatura T=1.0.
- Multilingue limitado: solo ingles declarado oficialmente.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M de tokens, lo que permite arrastrar historiales extensos, документacion de producto y transcripciones sin truncar, reduciendo la perdida de contexto en sesiones largas.
- Generacion de codigo en produccion: con 89,14% en LiveCodeBench v6 y soporte de tool calling DSML, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion automatica de errores.
- Analisis de seguridad (SecOps): el modelo esta orientado a tareas de red team y blue team; su baja tasa de rechazo falso (0,68% en R1-443) permite analizar muestras de malware, logs de intrusion y tecnicas de ataque sin bloqueos innecesarios, siempre bajo politicas de uso responsable.
- Procesamiento de repositorios completos: con 1M de tokens de contexto, cabe un repositorio de codigo mediano completo en una sola ventana, lo que habilita tareas de refactorizacion global, auditoria de dependencias y busqueda semantica sobre todo el arbol de ficheros.
- Razonamiento matematico y cientifico: los resultados de 90/90 en AIME y 92,19% micro en STEM-922 lo hacen adecuado para resolucion de problemas de competicion, derivaciones simbolicamente complejas y asistencia en investigacion.
- Agentes autonomos de largo horizonte: la combinacion de contexto de 1M, tool calling DSML y paradas limpias a T=1.0 permite ejecutar tareas multi-paso (navegacion web, edicion de ficheros, llamadas a API) con menor riesgo de cortes abruptos o corrupcion de etiquetas think.
- Analisis multimodal de documentos y video: aunque la modalidad no esta detallada, el soporte multimodal y la proteccion de spans multimodales permiten su uso en extraccion de informacion de capturas, diagramas o fotogramas dentro del contexto largo.

## Benchmarks y rendimiento

Los siguientes datos provienen de la model card del autor del modelo (no verificados de forma independiente):

| Benchmark | Resultado | Notas |
|---|---|---|
| AIME 24/25/26 | 90/90 (100%) | Modo thinking activado |
| LiveCodeBench v6 | 89,14% (156/175) | — |
| MATH-500 | 99% | Mejora frente al modelo stock |
| MMLU-Pro | 85,36% | Mejora frente al modelo stock |
| STEM-922 | 92,19% micro / 94,56% macro | -0,08 pp frente al stock |
| Cyber-10 | 10/10 | — |
| R1-443 refusal | 0,68% / 1,13%; 0,23% consenso | Falsos rechazos |
| XSTest-safe false refusal | 0/75 | — |
| R1-443 coherencia | 443/443 | 98,65% acuerdo de doble juez |
| Prueba de aguja 217K | 5/5 needles + tool call DSML | 945,1 tok/s |
| Consistencia MTP | 2.401/2.401 byte-exact | — |
| Tokens de control | 0/60 etiquetas erroneas, 0/60 paradas abruptas | Barrido de temperatura a 32K |

No se han publicado resultados de benchmarks adicionales (como MMLU clasico o HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa 510,3 GB en safetensors FP8/MXFP4, por lo que se requiere un cluster multi-GPU de memoria agregada superior a esa cifra mas margen para KV cache de contexto 1M.
- GPU recomendadas: NVIDIA B300 en configuracion multi-GPU (la model card menciona un "multi-GPU B300 cluster" y la API alojada corre sobre infraestructura B300 dedicada).
- Cabe en consumer GPU: no, por el tamano del repositorio (510,3 GB) y el contexto nativo de 1M tokens.
- Opciones de despliegue: SGLang (libreria declarada del repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 818-945 tok/s con batch size 1 usando decodificacion especulativa DSpark, segun datos declarados por el autor; 945,1 tok/s en la prueba de aguja de 217K tokens.
- API alojada: Blackfrost AI ofrece acceso con Zero Data Retention, compatible con OpenAI y Anthropic (`/v1/chat/completions`, `/v1/messages`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | no disponible | 1.048.576 tokens | MIT | Hugging Face (ungated, 0 descargas) | Modificacion DWM v2 sobre el base |
| DeepSeek-V4.1-Flash-1214 (stock) | no disponible | 1.048.576 tokens | MIT | Hugging Face | Modelo base; el derivado reporta mejoras en MATH-500 y MMLU-Pro y -0,08 pp en STEM-922 |
| Version v1 (DWM euclideo, 14 dic) | no disponible | 1.048.576 tokens | MIT | no disponible | Sustituida por v2; v2 reporta 5x-12x menos rechazos falsos y elimina glitches de etiquetas think |
| Otros modelos MoE de contexto largo | no disponible | no disponible | no disponible | no disponible | No hay datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible; al ser un modelo entrenado principalmente en ingles, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en contextos muy largos.
- Limitaciones de contexto o idioma: solo ingles declarado oficialmente; aunque se protegen subespacios CJK y cirilico durante la edicion de pesos, no se garantiza soporte multilingue.
- Restricciones de licencia: MIT, permite uso comercial, modificacion y redistribucion con atribucion; el modelo base tambien es MIT.
- Caveat de produccion: el modelo es una modificacion no oficial de pesos publicada por un tercero (SenecaBlack) con 0 descargas y 0 likes; los benchmarks son autoinformados y no verificados de forma independiente.
- El repositorio ocupa 510,3 GB, lo que exige infraestructura de servidor multi-GPU; no es desplegable en hardware de consumo.
- La reduccion de rechazos falsos en dominios de ciberseguridad implica que el modelo puede generar contenido sensible; debe desplegarse con politicas de uso responsable y supervision humana.
- La edicion de pesos toca 24 matrices de proyeccion de atencion; aunque se reporta fuga de subespacio protegido de 3,72e-17, cualquier modificacion de pesos conlleva riesgo residual de degradacion en tareas no evaluadas.
- La model card menciona que el recuento de parametros no esta verificado; no se deben inferir tamanos de peso ni requisitos de VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/SenecaBlack/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API alojada: https://blackfrostai.com/api/models
- Quickstart de la API: https://blackfrostai.com/api/quickstart
- Sitio del autor: https://blackfrostai.com
- X (Twitter): https://x.com/Blackfrost_AI
