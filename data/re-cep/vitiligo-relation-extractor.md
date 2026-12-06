# re-cep/vitiligo-relation-extractor

## Resumen

El Vitiligo Relation Extractor es un modelo de extraccion de relaciones biomedicas desarrollado por el proyecto re-cep en el marco de la Vitiligo Initiative, una plataforma de investigacion abierta y sin animo de lucro. Dado un pasaje de literatura biomedica en el que ya se han anotado las entidades (quimicos, enfermedades, genes y variantes), el modelo clasifica la relacion entre cada par de entidades en una de las ocho categorias de BioRED (Association, Positive_Correlation, Negative_Correlation, Bind, Cotreatment, Comparison, Drug_Interaction, Conversion) o en la clase "ninguna". Su proposito es leer relaciones en texto que PubTator 3.0 no cubre: cuerpos completos de articulos y abstracts fuera de PubMed.

Arquitectonicamente es un encoder BiomedBERT base (uncased, preentrenado sobre abstracts y texto completo de PubMed) de 113 millones de parametros, aumentado con pooling de contexto localizado ATLOP, pooling entre spans por mencion mas cercana, embeddings de distancia entre tokens y co-ocurrencia en frase, y enmascaramiento por tipo de entidad. Codifica cada pasaje una sola vez y puntua todos los pares de entidades en esa unica pasada, lo que lo hace practico para procesar volumenes grandes de texto.

Es relevante porque demuestra que un modelo de 113M bien disenado puede superar a PubMedBERT en BioRED (F1 par+type de 0,602 frente a 0,589) con una sola codificacion por pasaje, y porque se publica con licencia Apache-2.0 junto con el codigo de entrenamiento y evaluacion, algo poco habitual en extraccion de relaciones biomedicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiomedBERT encoder + ATLOP localized context pooling + closest-mention between-span pooling + token-distance/co-sentence embeddings + entity-type domain masking |
| Parametros totales | 113.587.954 (113M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la configuracion de BiomedBERT base; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en precision original) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors); config.json, tokenizer.json, tokenizer_config.json, relations.json |

## Arquitectura y entrenamiento

El modelo parte de BiomedBERT base (microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext), un transformer encoder de 113M parametros preentrenado sobre abstracts y texto completo de PubMed. Sobre esa base se anaden varias capas de interaccion entre pares de entidades: pooling de contexto localizado ATLOP (self-attention conjunta de pares), pooling entre spans basado en la mencion mas cercana, embeddings que codifican la distancia entre tokens y si ambas entidades aparecen en la misma frase, y un enmascaramiento por tipo de entidad que restringe que tipos pueden relacionarse. El pasaje se codifica una sola vez y todos los pares de entidades se puntuan a partir de esa unica pasada, lo que reduce el coste computacional frente a enfoques que codifican cada par por separado.

El entrenamiento es en dos fases. Primero una fase "silver" con las relaciones de PubTator 3.0 en 11.106 abstracts del corpus de la Vitiligo Initiative, excluyendo todos los abstracts de BioRED y un conjunto fijo de retencion de 1 de cada 20. Despues una fase "gold" con los 400 abstracts de entrenamiento de BioRED, partiendo del modelo silver. La epoca (5 de 10) y el umbral de decision (bias = 0,4) se eligieron sobre el split de desarrollo de BioRED (F1 0,603). El historial de entrenamiento por epoca esta en relations.json.

## Capacidades

- Extraccion de relaciones entre pares de entidades biomedicas ya anotadas, clasificando en ocho tipos de BioRED mas la clase "ninguna".
- Procesamiento de los cuatro tipos de entidad soportados: Chemical, Disease, Gene y Variant.
- Lectura de texto completo de articulos y abstracts fuera de PubMed (el nicho que PubTator 3.0 no cubre).
- Codificacion unica por pasaje con puntuacion de todos los pares en una sola pasada, lo que permite procesar grandes volumenes (821.413 pares candidatos en textos completos segun la model card).
- No realiza reconocimiento de entidades (NER): requiere que las entidades esten previamente anotadas, por ejemplo con PubTator 3.0.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de relaciones, no un modelo generativo.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Construccion de grafos de conocimiento biomedicos: el modelo lee relaciones de la literatura y las convierte en aristas del grafo, manteniendo la frase de origen para verificar cada relacion. Es adecuado porque su salida incluye la procedencia textual y el proyecto lo integra con menor confianza que fuentes curadas.
- Extraccion de relaciones en texto completo de articulos: a diferencia de PubTator 3.0, procesa cuerpos completos y abstracts fuera de PubMed, lo que amplia la cobertura de literatura revisada.
- Analisis de literatura especifica de vitiligo: entrenado sobre el corpus de la Vitiligo Initiative, es adecuado para estudios de esta enfermedad, con reglas de filtrado (probabilidad >= 0,8, exclusion de tablas y figuras, aceptacion de "treats" solo si la enfermedad es vitiligo).
- Enriquecimiento de bases de datos de interacciones farmacologicas: clasifica relaciones de tipo Drug_Interaction, Cotreatment y Bind entre quimicos y enfermedades, util para pipelines de farmacovigilancia que requieran revision humana.
- Apoyo a revision sistematica asistida: el modelo preclasifica pares de entidades en abstracts y texto completo, reduciendo el trabajo manual de cribado, aunque cada relacion debe leerse con su frase de origen.
- Investigacion en NLP biomedico: sirve como baseline reproducible (codigo y pesos Apache-2.0) para experimentos de extraccion de relaciones sobre BioRED y como punto de partida para fine-tuning en otros dominios.
- Deteccion de asociaciones gen-enfermedad: clasifica relaciones entre genes, variantes y enfermedades (Association, Positive_Correlation, Negative_Correlation) para priorizar hipotesis en estudios geneticos.

## Benchmarks y rendimiento

| Entrenamiento | Dev F1 | Test pair F1 | Test pair + type F1 |
|---|---|---|---|
| DeBERTa-v3-base on BioRED | 0,475 | 0,645 | 0,451 |
| BiomedBERT on BioRED | 0,499 | 0,642 | 0,459 |
| BiomedBERT on PubTator silver | 0,510 | 0,635 | 0,537 |
| BiomedBERT (no context pooling), silver then BioRED | 0,554 | 0,687 | 0,540 |
| BiomedBERT + ATLOP + Span, silver then BioRED (este modelo) | 0,603 | 0,730 | 0,602 |
| PubMedBERT (paper BioRED, codificacion por par) | no disponible | 0,729 | 0,589 |

En el split de test de BioRED (100 abstracts anotados por expertos), el modelo alcanza F1 par de 0,730 y F1 par+type de 0,602. La precision par+type es 0,624 y el recall 0,580; en modo solo par, precision 0,758 y recall 0,704. El acuerdo con PubTator 3.0 sobre 591 abstracts de vitiligo retenidos es de 0,748 (par) y 0,645 (par+type). En uso sobre texto completo, de 120 relaciones revisadas a mano, el 68% fueron correctas; con la regla de filtrado del proyecto (probabilidad >= 0,8, sin tablas ni figuras, sin co-administracion, "treats" solo para vitiligo), 45 de 60 (75%) fueron correctas, y 15 de 17 cuando vitiligo forma parte del par.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 para los 113M parametros, mas el overhead de activaciones segun la longitud del pasaje; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y el cuello de botella sera el throughput de procesamiento por lotes, no la memoria.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU para volumenes moderados.
- Opciones de despliegue: el modelo se ejecuta mediante el codigo del propio proyecto (`vitiligo.relations.train.load`), no mediante una clase de transformers estandar; la instalacion se hace con `pip install "vitiligo[train] @ git+https://github.com/recepsirin/vitiligo-initiative"`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la model card; la codificacion unica por pasaje es la innovacion que hace practico procesar 821.413 pares candidatos en texto completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 par+type (BioRED test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vitiligo Relation Extractor (este modelo) | 113M | no disponible | 0,602 | Apache-2.0 | Hugging Face + codigo en GitHub |
| PubMedBERT (paper BioRED) | no disponible | no disponible | 0,589 | no disponible | no disponible |
| BiomedBERT on BioRED | 113M | no disponible | 0,459 | MIT (BiomedBERT) | Hugging Face |
| DeBERTa-v3-base on BioRED | no disponible | no disponible | 0,451 | no disponible | no disponible |

La comparativa se limita a los baselines reportados en la propia model card; no se dispone de datos de otros extractores de relaciones BiomedBERT-based publicados de forma independiente.

## Limitaciones y advertencias

- Alrededor de una cuarta parte de las relaciones que el modelo carga en la practica son incorrectas; cada relacion debe leerse junto con la frase de la que procede.
- Las filas de tablas, los pies de figura y las listas de farmacos son fuentes frecuentes de error.
- Los datos de entrenamiento silver provienen de la literatura de una sola enfermedad (vitiligo); la precision en otros dominios no se ha probado mas alla de BioRED.
- No realiza reconocimiento de entidades: requiere anotaciones previas (por ejemplo, de PubTator 3.0).
- Solo soporta ingles.
- Fuera de alcance: decisiones clinicas o cualquier uso en el que una relacion no verificada se tome como hecho.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento (BioRED distribuido por NCBI y anotaciones de PubTator 3.0, obra del Gobierno de EE. UU.) deben tenerse en cuenta para la atribucion.
- El modelo no se carga con una clase estandar de transformers; depende del codigo del proyecto, lo que anade complejidad de integracion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/re-cep/vitiligo-relation-extractor
- Repositorio del proyecto (codigo de relaciones): https://github.com/recepsirin/vitiligo-initiative/tree/master/src/vitiligo/relations
- Vitiligo Initiative: https://github.com/recepsirin/vitiligo-initiative
- Modelo base BiomedBERT: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- Paper BioRED (Luo et al., Briefings in Bioinformatics 2022): no disponible como enlace directo en la informacion proporcionada
- Paper PubTator 3.0 (Wei et al., Nucleic Acids Research 2024): no disponible como enlace directo en la informacion proporcionada
