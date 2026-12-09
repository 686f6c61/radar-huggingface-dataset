# sduhoulab/ProtSolo-BERT-Mem

## Resumen

ProtSolo-BERT-Mem es un modelo de clasificación de tokens (token classification) especializado en la predicción de interacciones proteína-proteína (PPI) a nivel de residuo. Lo desarrolla el grupo sduhoulab y se construye mediante fine-tuning del modelo base Rostlab/prot_bert_bfd_membrane, un BERT adaptado al dominio de proteínas y entrenado sobre secuencias de proteínas de membrana. El modelo recibe una secuencia de aminoácidos y devuelve, para cada residuo, una probabilidad de pertenecer a una interfaz de interacción proteína-proteína.

La relevancia del modelo es acotada pero concreta: se trata de una herramienta de investigación para anotar regiones de contacto en proteínas, útil en pipelines de biología computacional estructural y funcional. No es un modelo generativo ni conversacional, sino un clasificador discriminativo de 418,9 millones de parámetros con arquitectura BERT y una ventana de contexto limitada a la longitud máxima de secuencia que admite el tokenizador de proteínas (habitualmente 512 tokens, aunque este dato no se confirma en la información disponible).

El modelo tiene un uso muy escaso en la plataforma (24 descargas, 0 likes) y no publica licencia, idiomas ni resultados de benchmarks, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) para clasificación de tokens, fine-tune de Rostlab/prot_bert_bfd_membrane |
| Parametros totales | 418.883.586 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por el tokenizador de proteínas del modelo base, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio: secuencias de aminoácidos, no lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 1,7 GB) |

## Arquitectura y entrenamiento

El modelo es un BERT encoder de tipo transformer con cabeza de clasificación de tokens (`AutoModelForTokenClassification`). Parte del checkpoint Rostlab/prot_bert_bfd_membrane, que a su vez deriva de ProtBert-BFD, un BERT entrenado sobre la base de datos BFD (Big Fantastic Database) de secuencias proteicas y adaptado específicamente a proteínas de membrana. El fine-tuning se orienta a una tarea binaria por residuo: la clase 0 corresponde a residuo no implicado en PPI y la clase 1 a residuo implicado en PPI.

No se dispone de información sobre el conjunto de datos de fine-tuning, el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El tokenizador debe configurarse con `do_lower_case=False`, tal como indica la model card, para preservar la distinción de mayúsculas en la representación de aminoácidos.

## Capacidades

- Predicción de interacciones proteína-proteína a nivel de residuo (clasificación binaria por token).
- Salida de probabilidades por residuo mediante softmax sobre los logits, tal como muestra el ejemplo de la model card.
- Procesamiento de secuencias de aminoácidos en formato de cadena de texto (una letra por residuo).
- Integración con la librería `transformers` de Hugging Face (compatible con endpoints).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües en el sentido de lenguaje natural.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Anotación de interfaces de interacción en proteínas: dado un par o una secuencia proteica, el modelo marca los residuos con alta probabilidad de participar en una interfaz PPI, lo que permite priorizar regiones para estudios estructurales o mutagénesis dirigida.
- Filtrado previo en pipelines de docking proteína-proteína: las predicciones por residuo pueden usarse para restringir las superficies de búsqueda en herramientas de acoplamiento molecular, reduciendo el espacio de conformaciones a explorar.
- Enriquecimiento de anotaciones funcionales: integrar las predicciones en bases de datos de proteínas para añadir una capa de información sobre posibles sitios de contacto, complementaria a anotaciones de dominios y motivos.
- Análisis de variantes y mutaciones: evaluar si una mutación cae en un residuo predicho como interfaz, lo que ayuda a priorizar variantes de interés en estudios de patogenicidad.
- Investigación en proteínas de membrana: al derivar de un modelo base especializado en proteínas de membrana, es adecuado para estudiar interacciones en receptores y canales de membrana.
- Docencia y prototipado en bioinformática: servir como ejemplo práctico de fine-tuning de modelos de lenguaje proteico para clasificación de tokens en cursos y proyectos de investigación.
- Generación de características para modelos aguas abajo: usar las probabilidades por residuo como features de entrada en clasificadores o modelos de estructura secundaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,7 GB para los pesos (418,9 M de parámetros), más memoria para activaciones y secuencias; en la práctica, unos 2-3 GB para secuencias cortas.
- En fp16/bf16: alrededor de 0,85 GB para los pesos, con menor huella de activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para secuencias cortas; A100, H100, RTX 4090, RTX 3090, RTX 2080 Ti o superiores funcionan sin problema.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 o superiores; también en GPUs integradas con suficiente memoria compartida para secuencias cortas.
- Opciones de despliegue: `transformers` con PyTorch, Hugging Face Inference Endpoints (el tag `endpoints_compatible` lo indica), y potencialmente `vLLM` o `TGI` aunque no se documenta soporte específico; `llama.cpp` y `Ollama` no están orientados a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sduhoulab/ProtSolo-BERT-Mem | 418,9 M | no disponible | PPI por residuo | no disponible | Hugging Face |
| Rostlab/prot_bert_bfd_membrane | ~420 M (estimado) | no disponible | Representaciones de proteínas de membrana | no disponible | Hugging Face |
| Rostlab/prot_bert_bfd | ~420 M (estimado) | no disponible | Representaciones de proteínas generales | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No se publica licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier uso en producción.
- El modelo tiene un uso muy bajo en la plataforma (24 descargas) y no cuenta con validación comunitaria ni benchmarks publicados.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos en la predicción de residuos de interfaz; no se documentan métricas de precisión, recall ni F1.
- La longitud de contexto efectiva está limitada por el tokenizador del modelo base (típicamente 512 tokens), lo que restringe el análisis a proteínas de tamaño moderado o requiere segmentación.
- El modelo está especializado en proteínas de membrana por su base, por lo que su rendimiento en proteínas solubles o de otro tipo puede degradarse.
- No es un modelo generativo ni conversacional; no debe usarse para tareas de lenguaje natural.
- No se documentan sesgos conocidos, pero al ser un modelo de dominio biológico, los sesgos provienen de la composición del dataset de entrenamiento (BFD y datos de membrana), no disponibles.
- La fecha de creación del repositorio (2026-12-05) es posterior a la fecha actual en muchos contextos; verificar la vigencia y autenticidad del checkpoint antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/sduhoulab/ProtSolo-BERT-Mem
- Modelo base: https://huggingface.co/Rostlab/prot_bert_bfd_membrane
- Modelo antecesor (ProtBert-BFD): https://huggingface.co/Rostlab/prot_bert_bfd
