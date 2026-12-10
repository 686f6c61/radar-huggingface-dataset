# OneScience-Group/SaProt

## Resumen

SaProt (Protein Language Modeling with Structure-aware Vocabulary) es un modelo de lenguaje de proteinas desarrollado por el grupo Westlake-Repl (publicado en ICLR 2024 como Spotlight, con trabajo posterior en Nature Biotechnology en 2025). Su innovacion central consiste en combinar cada aminoacido con el alfabeto estructural 3Di generado por Foldseek, formando tokens conscientes de la estructura que permiten modelar conjuntamente secuencia y contexto estructural de la proteina.

El modelo resuelve el problema de que los modelos de lenguaje de proteinas clasicos (tipo ESM) solo ven secuencias de aminoacidos y pierden la informacion geometrica tridimensional. SaProt la incorpora directamente en el vocabulario, de modo que la representacion resultante captura ambas dimensiones. Se distribuye en varias escalas: 35M, 650M y 1.3B parametros, entrenadas sobre 40M estructuras AF2, con variantes que anaden PDB, AFDB, OMG_prot50 y NCBI.

Esta ficha corresponde a la publicacion `OneScience-Group/SaProt` en Hugging Face, una adaptacion del modelo oficial para el ecosistema OneScience, con licencia MIT y soporte de inferencia en CPU y GPU/DCU. Es relevante para investigadores que necesitan embeddings de proteinas, prediccion zero-shot de efectos de mutacion o diseno inverso de secuencias sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (protein language model) con vocabulario structure-aware (AA + 3Di de Foldseek) |
| Parametros totales | 35M, 650M y 1.3B segun variante |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (etiquetas de la model card; el modelo opera sobre secuencias de proteinas, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos PyTorch; la model card referencia `frameworks: PyTorch`) |

## Arquitectura y entrenamiento

SaProt emplea una arquitectura transformer sobre un vocabulario ampliado: cada token se forma concatenando un aminoacido (AA) con su estado estructural 3Di derivado de Foldseek. Por ejemplo, la secuencia structure-aware `M#EvVpQpL#VyQdYaKv` codifica pares AA-3Di, donde `#` marca regiones estructurales de baja confianza. Este diseno permite que el modelo aprenda representaciones que integran informacion de secuencia y de estructura en un unico espacio.

Los datos de entrenamiento varian por variante: `SaProt_35M_AF2` y `SaProt_650M_AF2` y `SaProt_1.3B_AF2` se entrenan sobre 40M estructuras AF2; `SaProt_650M_PDB` anade 60K estructuras PDB a las 40M AF2; y `SaProt_1.3B_AFDB_OMG_NCBI` combina AFDB, OMG_prot50 y NCBI. La model card no detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Para los modelos de 35M y 650M se recomienda usar entradas SA-token con informacion estructural; la variante de 1.3B maneja razonablemente tanto secuencias structure-aware como secuencias solo de aminoacidos.

## Capacidades

- Extraccion de representaciones de proteinas a nivel de residuo y a nivel de proteina completa (embeddings).
- Prediccion zero-shot de efectos de mutacion, simple o multiple, sin fine-tuning especifico de tarea.
- Modelado de proteinas consciente de estructura mediante tokens AA + 3Di.
- Diseno inverso de proteinas (inverse folding): generar secuencias a partir de informacion estructural.
- Fine-tuning para tareas downstream como EC (clasificacion enzimatica), GO (ontologia genica), estabilidad, PPI (interacciones proteina-proteina), Contact y DeepLoc.
- Soporte multilingue limitado a las etiquetas en/zh de la model card; el dominio real es secuencial/estructural, no lenguaje natural.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento explicito.

## Casos de uso

- Prediccion de efectos de mutacion en cribado preclinico: el modelo evalua mutaciones single y multiples de forma zero-shot, lo que permite priorizar variantes candidatas antes de validacion experimental y reducir coste de laboratorio.
- Extraccion de embeddings para busqueda y agrupamiento de proteinas: genera representaciones a nivel de residuo o de proteina que alimentan pipelines de similitud estructural y funcional, aprovechando la senal 3Di que los modelos solo-secuencia no capturan.
- Diseno inverso de secuencias: dado un esqueleto estructural, SaProt propone secuencias compatibles, util en ingenieria de proteinas y diseno de enzimas.
- Fine-tuning para clasificacion enzimatica (EC) y anotacion funcional (GO): sirve como backbone preentrenado que se adapta con pocos datos etiquetados a tareas de anotacion.
- Prediccion de estabilidad y de interacciones proteina-proteina: el modelo se ajusta para estimar cambios de estabilidad o identificar parejas de interaccion en estudios de biologia estructural.
- Analisis de regiones de baja confianza estructural: el token `#` permite enmascarar zonas de estructura incierta y centrar el analisis en regiones fiables, util en proteinas con regiones desordenadas.
- Integracion en entornos de investigacion con CPU o DCU: la variante de 35M permite pruebas ligeras en CPU y las de 650M/1.3B se ejecutan en GPU/DCU, facilitando prototipado en infraestructura limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el paper de ICLR 2024 y el trabajo posterior en Nature Biotechnology (2025), pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni metricas especificas de tareas de proteinas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numerica. La model card solo indica que el modelo soporta inferencia en CPU y GPU/DCU.
- GPU recomendadas: GPU/DCU para las variantes de 650M y 1.3B; la de 35M puede usarse para pruebas ligeras, presumiblemente en CPU.
- Cabe en GPU consumer: no se especifica; la variante de 35M es la mas viable para hardware modesto, pero no se confirma compatibilidad con GPU consumer concretas.
- Opciones de despliegue: el paquete `onescience[bio]` (pip) sobre PyTorch; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el embedding por lotes, el escaneo de mutaciones, el preentrenamiento y el fine-tuning incrementan sustancialmente los requisitos de memoria GPU y de host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SaProt (esta ficha) | 35M / 650M / 1.3B | no disponible | Secuencia + estructura (AA + 3Di) | MIT | Hugging Face (OneScience-Group y westlake-repl) |
| ESM-2 (facebook/esm2_t33_650M_UR50D) | 650M | no disponible | Solo secuencia de aminoacidos | MIT (segun repositorio oficial) | Hugging Face |
| ESMFold / ESM-2 variantes | no disponible | no disponible | Solo secuencia, prediccion de estructura | MIT | Hugging Face |

La comparativa se limita a ESM-2 650M, citado explicitamente en la model card como referencia para experimentos comparativos. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenar sobre AF2, PDB, AFDB, OMG y NCBI, puede heredar sesgos de composicion de esas bases de datos.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto libre; en prediccion de mutaciones o diseno inverso, las salidas deben validarse experimentalmente.
- Limitaciones de contexto o idioma: no se especifica longitud de contexto; las etiquetas de idioma en/zh son irrelevantes para el dominio proteico.
- Restricciones de licencia: licencia MIT, lo que permite uso comercial, pero conviene verificar las licencias de los datos de entrenamiento (AF2, PDB, AFDB, OMG, NCBI) y de Foldseek.
- Caveat para produccion: la model card recomienda SA-token con estructura para 35M y 650M; usar solo secuencia puede degradar el rendimiento. La variante de 1.3B es mas tolerante a entradas solo-AA.
- Dependencia de Foldseek: la generacion de entradas structure-aware requiere codificar estructuras PDB/CIF con Foldseek, lo que anade un paso de preprocesado y una dependencia externa.
- No se documentan cuantizaciones ni formatos GGUF, lo que limita el despliegue en entornos de inferencia ligera tipo llama.cpp.

## Enlaces

- Hugging Face (esta publicacion): https://huggingface.co/OneScience-Group/SaProt
- SaProt_35M_AF2: https://huggingface.co/westlake-repl/SaProt_35M_AF2
- SaProt_650M_PDB: https://huggingface.co/westlake-repl/SaProt_650M_PDB
- SaProt_650M_AF2: https://huggingface.co/westlake-repl/SaProt_650M_AF2
- SaProt_1.3B_AF2: https://huggingface.co/westlake-repl/SaProt_1.3B_AF2
- SaProt_1.3B_AFDB_OMG_NCBI: https://huggingface.co/westlake-repl/SaProt_1.3B_AFDB_OMG_NCBI
- ESM-2 650M (comparativa): https://huggingface.co/facebook/esm2_t33_650M_UR50D
- Foldseek (descarga indicada en la model card): https://drive.google.com/file/d/1B_9t3n_nlj8Y3Kpc_mMjtMdY0OPYa7Re/view
- Datasets de tareas downstream: https://drive.google.com/drive/folders/11dNGqPYfLE3M-Mbh4U7IQpuHxJpuRr4g?usp=sharing
- Entorno OneCode (AI4S): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Paper: SaProt: Protein Language Modeling with Structure-aware Vocabulary (ICLR 2024 Spotlight); trabajo posterior en Nature Biotechnology (2025). URL del paper no disponible en la informacion proporcionada.
