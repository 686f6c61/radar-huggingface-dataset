# OliviaRossi/Arete-27B-Unlocked-Uncensored-Heretic-RCO-GGUF

## Resumen

Arete-27B-Unlocked-Uncensored-Heretic-RCO-GGUF es una distribucion de cuantizaciones GGUF de precision mixta del modelo SolsticeAI/Arete-27B-Unlocked-Uncensored-Heretic, un modelo multimodal de 27B de parametros basado en la arquitectura Qwen3_5 (clase `Qwen3_5ForConditionalGeneration`). Lo publica el usuario OliviaRossi en Hugging Face y esta pensado para su uso con llama.cpp, con soporte de entrada de imagen y texto.

El paquete aplica una asignacion de precision por tensor denominada RCO (`ista_guarded`), guiada por el trabajo de ISTA-DASLab sobre Qwen3.8-27B-GSQ-RCO-GGUF, y calibrada con una importance matrix nativa del modelo objetivo de 55 fragmentos que cubre WikiText-2, FineWeb-Edu, codigo Python, matematicas de GSM8K y prompts del dominio de Arete. El modelo conserva intacto el codificador de vision y los 851 tensores de texto no-MTP.

Su relevancia practica es que ofrece una via de ejecucion local de un modelo de 27B con vision en un unico archivo de 11,78 GB (nivel IQ3_S, 3,499 bits por peso), lo que reduce los requisitos de VRAM frente al BF16 original. No obstante, el proyecto se presenta como una variante "uncensored" y "heretic", sin licencia declarada y con cero descargas en el momento de la consulta, por lo que debe tratarse con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3_5 (`Qwen3_5ForConditionalGeneration`), con capas GDN (recurrentes) y encoder de vision |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de inferencia usa `-c 32768` |
| Tipos de cuantizacion | GGUF de precision mixta con asignacion RCO por tensor; unica variante publicada: IQ3_S (3,499 BPW) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); incluye proyector de vision BF16 separado (`mmproj-...-BF16.gguf`) e importance matrix (`imatrix-...gguf`) |

## Arquitectura y entrenamiento

El modelo base es `Qwen3_5ForConditionalGeneration` de 27B, con 851 tensores de texto no-MTP y un codificador de vision intacto. La model card menciona capas GDN (recurrentes) propias de la familia Qwen 3.5/3.8, lo que implica un estado recurrente que conviene mantener en precision alta durante la inferencia. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

La innovacion tecnica de esta publicacion reside en la cuantizacion: se transfiere la asignacion de precision por tensor de ISTA-DASLab (`tensor-allocation/*.rco-allocation.txt`) combinada con una importance matrix nativa del modelo objetivo (`--process-output`), verificacion de tipos de tensor y validacion por divergencia KL frente a los logits BF16 de Arete-27B con llama.cpp `b12973`. La model card advierte que el empaquetador GSQ nativo de ISTA-DASLab (`IST-DASLab/GSQ#9`) no es publico, por lo que la metodologia es una aproximacion documentada, no una replica exacta.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 27B de la familia Qwen3_5.
- Procesamiento multimodal de imagen y texto (`pipeline_tag: image-text-to-text`), con proyector de vision BF16 separado.
- Soporte de contexto largo mediante llama.cpp, con ejemplo de 32.768 tokens y KV cache en bf16.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades de codigo y matematicas inferidas de la calibracion (Python y GSM8K), aunque no se documentan benchmarks propios.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede recibir capturas, diagramas o paginas escaneadas junto a texto y generar descripciones o extraccion estructurada gracias al proyector de vision BF16 incluido.
- Asistente de codigo local: con 27B de parametros y calibracion sobre codigo Python, es adecuado para autocompletado, revision y generacion de scripts en un entorno sin conexion usando llama-server.
- Razonamiento matematico asistido: la importance matrix incluye GSM8K, por lo que el modelo mantiene capacidad aritmetica razonable en tareas de varios pasos, util para tutoria o resolucion de problemas.
- Procesamiento de conversaciones largas: con contexto de 32.768 tokens y KV cache en bf16, sirve para resumir hilos extensos o mantener dialogos multi-turno con historial amplio.
- Prototipado de agentes multimodales: al ser compatible con endpoints, puede integrarse en pipelines que combinen texto e imagen antes de escalar a un despliegue mayor.
- Investigacion sobre cuantizacion: el paquete incluye auditorias de asignacion por tensor y un informe KLD (`evaluation/kld-report.json`), lo que lo convierte en material de estudio para evaluar tecnicas RCO e imatrix.
- Generacion de contenido sin restricciones de filtrado: el caracter "uncensored" del modelo base lo hace apto para experimentacion creativa, aunque con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion con una unica variante publicada (IQ3_S) en la que las columnas de KLD, acuerdo Top-1 y perplejidad en WikiText-2 aparecen vacias ("—"). No se han publicado resultados de benchmarks en la informacion disponible.

| Archivo | Nivel | Tamano | BPW | Mean KLD | Top-1 Agreement | WikiText-2 PPL |
|---|---|---|---|---|---|---|
| `...-RCO-IQ3_S.gguf` | IQ3_S | 11,78 GB (10,97 GiB) | 3,499 | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 12 GB para los pesos IQ3_S, mas el proyector de vision BF16 y el KV cache. Con contexto de 32.768 tokens y KV cache en bf16, la huella total puede superar los 16 GB.
- GPU recomendadas: tarjetas con 24 GB o mas (RTX 4090, RTX 3090, A6000) para contexto largo; A100 o H100 para despliegues con concurrencia.
- Cabe en GPU de consumo: si, en GPUs de 16-24 GB con contexto moderado; en GPUs de 12 GB solo con contexto reducido y sin vision.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 -fa on`), y por extension cualquier runtime compatible con GGUF; no se documentan recetas para vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.
- Nota de la model card: mantener el KV cache en bf16 o f16 en las capas GDN recurrentes de Qwen 3.5/3.8 para preservar el comportamiento en contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-Unlocked-Uncensored-Heretic-RCO-GGUF (esta ficha) | 27B | no disponible (ejemplo 32K) | GGUF IQ3_S | no disponible | Publico en HF, 0 descargas |
| SolsticeAI/Arete-27B-Unlocked-Uncensored-Heretic | 27B | no disponible | pesos originales | no disponible | Publico en HF (modelo base) |
| ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF | 27B | no disponible | GGUF RCO | no disponible | Publico en HF (referencia de metodologia) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no hay informacion sobre permisos de uso comercial, por lo que no debe asumirse que sea apto para produccion sin verificacion legal.
- El modelo base esta etiquetado como "uncensored" y "heretic": puede generar contenido sensible o inapropiado y requiere filtros adicionales en aplicaciones publicas.
- Riesgo de alucinacion inherente a los modelos de 27B cuantizados a 3,499 BPW; la cuantizacion agresiva puede degradar tareas de razonamiento fino.
- No se publican resultados de KLD, acuerdo Top-1 ni perplejidad para la variante IQ3_S, por lo que la perdida de calidad frente al BF16 no esta cuantificada.
- El paquete solo incluye IQ3_S; no hay variantes de mayor precision (Q4, Q5, Q8) para usuarios que necesiten mas fidelidad.
- La metodologia RCO es una aproximacion documentada, no una replica del empaquetador GSQ original, lo que limita la comparabilidad directa con los GGUF de ISTA-DASLab.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue fuera de los idiomas presentes en los datos de calibracion.
- El KV cache debe mantenerse en bf16/f16 en las capas GDN para contexto largo, lo que incrementa los requisitos de memoria.
- Cero descargas y un solo "like" en el Hub: el modelo carece de validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OliviaRossi/Arete-27B-Unlocked-Uncensored-Heretic-RCO-GGUF
- Modelo base: https://huggingface.co/SolsticeAI/Arete-27B-Unlocked-Uncensored-Heretic
- Referencia de metodologia RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Repositorio GSQ de ISTA-DASLab (issue #9): https://github.com/IST-DASLab/GSQ/issues/9
