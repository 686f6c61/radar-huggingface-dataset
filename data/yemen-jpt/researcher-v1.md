# Yemen-JPT/Researcher-v1

## Resumen

Researcher-v1 es un modelo de generacion de texto de 4.022 millones de parametros (4,02B) publicado por Yemen-JPT, un ecosistema orientado a periodismo, verificacion y research de codigo abierto. El modelo esta construido sobre la arquitectura Qwen3 y declara como modelo base a `tomvaillant/qwen3.5-researcher-v1`, del que hereda la orientacion a tareas de investigacion y analisis. Se distribuye en formato safetensors dentro de un repositorio de 8,1 GB y su licencia es Apache-2.0.

Su proposito declarado es la investigacion de fondo, la recopilacion de informacion y el analisis, con enfasis en el ambito periodistico y de OSINT (inteligencia de fuentes abiertas), y soporte declarado para arabe e ingles. Es relevante por su nicho: un modelo de 4B afinado para flujos de verificacion y research en arabe, un idioma con relativamente poca oferta de modelos abiertos especificos, y publicado bajo una licencia permisiva que facilita su integracion en herramientas editoriales y de analisis.

La model card no publica detalles de contexto, cuantizacion ni resultados de benchmarks; las descripciones de uso son intenciones declaradas por el autor, no rendimiento medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, segun metadatos del autor) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; existe release relacionada en Ollama) |
| Idiomas soportados | Arabe e ingles (declarados) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repositorio de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo usa la arquitectura Qwen3, un transformer decoder-only con atencion estandar, segun los metadatos declarados en la model card. El tamano de pesos (4,02B parametros, 8,04 GB en archivos) es coherente con pesos en precision de 16 bits. El modelo base declarado es `tomvaillant/qwen3.5-researcher-v1`, del que Researcher-v1 deriva; no se especifica en la informacion disponible si el ajuste fue mediante fine-tuning supervisado, RLHF, DPO u otra tecnica, ni se detallan el numero de tokens de entrenamiento ni la composicion del dataset.

La model card no describe innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de razonamiento explicitos, etc.). La informacion disponible se limita a los metadatos de arquitectura, tamano y modelo base.

## Capacidades

- Generacion de texto en arabe e ingles, orientada a tareas de research y analisis.
- Recopilacion y sintesis de informacion para investigacion de fondo (background research).
- Soporte declarado para flujos de periodismo, verificacion de hechos y OSINT.
- Conversacion multi-turno (tag `conversational` en los metadatos).
- Compatibilidad con text-generation-inference y endpoints compatibles (tags `text-generation-inference` y `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Redaccion de borradores de investigacion periodistica: el modelo puede sintetizar material de fondo y estructurar notas previas a una pieza, aprovechando su ajuste declarado para tareas de research en arabe e ingles.
- Verificacion de afirmaciones (fact-checking): como asistente de primera pasada para contrastar datos y fuentes antes de la revision humana, tal como recomienda la propia model card.
- Analisis OSINT en arabe: procesamiento y resumen de fuentes abiertas en arabe, un idioma con poca oferta de modelos abiertos especificos de 4B.
- Asistente editorial bilingue: generacion de resumenes y borradores en arabe e ingles para redacciones que trabajan con fuentes en ambos idiomas.
- Integracion en pipelines de investigacion automatizada: su compatibilidad con text-generation-inference y endpoints permite desplegarlo como servicio de generacion dentro de flujos de recopilacion y analisis.
- Despliegue local en estaciones de trabajo: con 4,02B parametros y formato safetensors, es viable en GPUs de consumo mediante cuantizacion, aunque el autor no publica cuantizaciones oficiales en este repositorio (existe una release relacionada en Ollama).
- Clasificacion y etiquetado de material documental: organizacion de notas de prensa o informes en categorias tematicas como paso previo al analisis humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las descripciones de uso representan intenciones declaradas, no rendimiento medido en pruebas estandar.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB para los pesos, mas overhead de KV cache; con cuantizacion a 8 bits, en torno a 4-5 GB, y a 4 bits, en torno a 2,5-3 GB (estimaciones derivadas del tamano de 4,02B parametros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con throughput alto; RTX 4090, RTX 3090 o RTX A6000 para inferencia local en precision completa.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 (por ejemplo RTX 3070/4060 Ti) y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles, y Ollama mediante la release relacionada publicada por el autor.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Yemen-JPT/Researcher-v1 | 4,02B | no disponible | Apache-2.0 | Hugging Face, Ollama (release relacionada) | Ajustado para research, periodismo y OSINT en arabe e ingles |
| tomvaillant/qwen3.5-researcher-v1 | no disponible | no disponible | no disponible | Hugging Face | Modelo base declarado de Researcher-v1 |
| Qwen3 4B (familia base) | ~4B | no disponible en esta ficha | Apache-2.0 (familia Qwen) | Hugging Face | Arquitectura base sobre la que se construye; rendimiento generalista, sin ajuste especifico de research |

La comparativa se limita a los datos disponibles en la informacion proporcionada; no se dispone de benchmarks que permitan comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- Riesgo de alucinacion: el modelo esta orientado a research y verificacion, por lo que sus salidas deben validarse de forma independiente; la propia model card exige revision humana y verificacion de fuentes y hechos.
- Sesgos conocidos: no disponible en la informacion proporcionada; el ajuste a un dominio concreto (periodismo y OSINT en contexto yemeni) puede introducir sesgos de dominio no documentados.
- Limitaciones de idioma: solo se declaran arabe e ingles; el rendimiento fuera de esos idiomas no esta documentado.
- Longitud de contexto: no disponible; no se puede garantizar el manejo de documentos largos sin verificar el limite real del modelo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no se declaran restricciones adicionales.
- Caveat para produccion: no hay benchmarks publicados ni cuantizaciones oficiales en el repositorio; el despliegue en produccion requiere evaluacion propia de calidad y latencia.
- El modelo tiene un volumen de descargas muy bajo (31 descargas, 0 likes en el momento de la consulta), lo que reduce la evidencia comunitaria sobre su comportamiento real.

## Enlaces

- Hugging Face: https://huggingface.co/Yemen-JPT/Researcher-v1
- Archivos del repositorio: https://huggingface.co/Yemen-JPT/Researcher-v1/tree/main
- Modelo base: https://huggingface.co/tomvaillant/qwen3.5-researcher-v1
- Catalogo de modelos YemenJPT: https://huggingface.co/Yemen-JPT/models
- Datasets YemenJPT: https://huggingface.co/Yemen-JPT/datasets
- Release en Ollama: https://ollama.com/YemenJPT/OSINT-Researcher
- Repositorio GitHub: https://github.com/YemenJPT
- AI Skills: https://github.com/YemenJPT/YemenJPT-AI-Skills
- Web del proyecto: http://yemenjpt.raidan.pro
- Press House: https://ph-ye.org
- RaidanPro: https://raidan.pro
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Facebook: https://facebook.com/YemenJPT
- LinkedIn: https://linkedin.com/YemenJPT
- YouTube: https://youtube.com/YemenJPT
