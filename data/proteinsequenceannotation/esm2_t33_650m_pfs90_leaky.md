# ProteinSequenceAnnotation/esm2_t33_650M_PFS90_leaky

## Resumen

ProteinSequenceAnnotation/esm2_t33_650M_PFS90_leaky es un modelo de lenguaje de proteinas derivado de la familia ESM-2 de Meta AI, concretamente del checkpoint esm2_t33_650M_UR50D, adaptado por el usuario ProteinSequenceAnnotation para tareas de anotacion de secuencias proteicas. El modelo conserva la arquitectura transformer encoder de ESM-2 con 33 capas y aproximadamente 652 millones de parametros, entrenada originalmente sobre UniRef50 y posteriormente ajustada sobre un conjunto de datos denominado PFS90, segun indica el identificador del repositorio.

La relevancia del modelo radica en su uso previsto: la anotacion automatica de secuencias de proteinas, una tarea central en bioinformatica estructural y funcional. Al partir de un backbone ESM-2 preentrenado, el modelo aprovecha representaciones contextuales de aminoacidos que capturan informacion evolutiva y estructural, y el ajuste adicional sobre PFS90 sugiere una especializacion hacia un esquema concreto de anotacion. El sufijo "leaky" en el nombre del repositorio podria indicar una variante con alguna modificacion en la arquitectura o en el entrenamiento, aunque no se documenta en la informacion disponible.

El repositorio tiene 16 descargas y 0 likes, fue creado en enero de 2026 y actualizado en diciembre de 2026. No se proporciona model card, pipeline declarado, licencia ni idiomas soportados en la informacion disponible. El peso del repositorio es de 5,2 GB en formato safetensors, coherente con los 652 millones de parametros en precision de 16 o 32 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia ESM-2, t33) |
| Parametros totales | 652.357.590 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ESM-2 soporta secuencias de hasta 1024 residuos en la configuracion original, no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | no aplica (modelo de secuencias de proteinas, no de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ESM-2 (Evolutionary Scale Modeling v2) de Meta AI: un transformer encoder con atencion bidireccional, 33 capas y aproximadamente 650 millones de parametros, disenado para producir representaciones contextuales de secuencias de aminoacidos. El preentrenamiento original de ESM-2 se realizo sobre UniRef50 con enmascaramiento de tokens (masked language modeling), lo que permite al modelo capturar dependencias evolutivas entre residuos y generar embeddings utiles para tareas downstream como prediccion de estructura, contacto o funcion.

El ajuste especifico de este checkpoint se realizo, segun el identificador, sobre un conjunto llamado PFS90, del que no se dispone de informacion en la documentacion proporcionada. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, si hubo fine-tuning supervisado, RLHF o DPO, ni detalles sobre la innovacion que justifica el sufijo "leaky". Tampoco se documenta si se modifico la cabeza de salida o si se anadio una capa de clasificacion especifica para anotacion. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de representaciones contextuales de secuencias de proteinas (embeddings por residuo y por secuencia).
- Anotacion de secuencias proteicas, presumiblemente mediante una cabeza de clasificacion ajustada sobre PFS90 (no confirmado en la informacion disponible).
- Extraccion de caracteristicas para tareas downstream: prediccion de estructura secundaria, contactos, sitios funcionales o clasificacion de familias proteicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No es un modelo multilingue en sentido de lenguaje natural; opera sobre alfabeto de aminoacidos.
- No se documentan capacidades especiales como modo thinking, vision o audio.

## Casos de uso

- Anotacion funcional de proteinas: el modelo puede procesar secuencias de aminoacidos y producir etiquetas o representaciones que ayuden a inferir funcion biologica, aprovechando el ajuste sobre PFS90.
- Prediccion de estructura secundaria: a partir de los embeddings por residuo, se puede entrenar una cabeza ligera para predecir helices, laminas y bucles en proteinas nuevas.
- Clasificacion de familias proteicas: los embeddings de secuencia completa sirven como entrada a clasificadores para asignar proteinas a familias o superfamilias.
- Deteccion de sitios funcionales: el modelo puede emplearse para localizar residuos implicados en sitios activos, uniones a ligandos o modificaciones postraduccionales mediante fine-tuning especifico.
- Filtrado y curacion de datasets proteicos: usar las representaciones para detectar secuencias anomalas, duplicadas o mal anotadas en pipelines de bioinformatica.
- Investigacion en proteinas de diseno: emplear el modelo como extractor de caracteristicas para evaluar la plausibilidad de secuencias generadas por modelos generativos de proteinas.
- Analisis de variantes: comparar embeddings de secuencias wild-type y mutantes para priorizar variantes de interes en estudios geneticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,3 GB solo para pesos (652 M parametros x 2 bytes), mas overhead de activaciones y memoria de atencion que depende de la longitud de secuencia.
- VRAM estimada en FP32: aproximadamente 2,6 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM puede ejecutar el modelo en FP16 para secuencias de longitud moderada (por ejemplo, RTX 3060, RTX 4060, RTX 4090). Para lotes grandes o secuencias cercanas a 1024 residuos se recomienda A100 o H100.
- Cabe en GPU consumer: si, en la mayoria de GPUs con 6 GB o mas, especialmente en FP16.
- Opciones de despliegue: al ser un modelo ESM-2, es compatible con la libreria transformers de Hugging Face (AutoModel, AutoTokenizer con el tokenizador ESM), y con ONNX Runtime si se exporta. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientadas a modelos de lenguaje generativo y no a encoders de proteinas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProteinSequenceAnnotation/esm2_t33_650M_PFS90_leaky | 652 M | no disponible | Anotacion de proteinas (fine-tune) | no disponible | Hugging Face |
| facebook/esm2_t33_650M_UR50D | 650 M | 1024 residuos | Representaciones generales de proteinas | MIT (segun model card original de ESM-2) | Hugging Face |
| facebook/esm2_t36_3B_UR50D | 3 B | 1024 residuos | Representaciones generales de proteinas | MIT (segun model card original) | Hugging Face |
| Rostlab/prot_bert_bfd | 420 M | 1024 residuos | Representaciones de proteinas (BERT) | no disponible | Hugging Face |

La comparativa se basa en la familia ESM-2 y en ProtBERT como alternativas de la misma categoria. Los datos de licencia y contexto de los modelos de referencia provienen de sus model cards publicas; para el modelo objeto de esta ficha no se dispone de esa informacion.

## Limitaciones y advertencias

- No se dispone de model card, por lo que se desconoce el proposito exacto del ajuste, la composicion de PFS90 y el significado de "leaky".
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; se recomienda contactar con el autor antes de usarlo en produccion.
- Riesgo de alucinacion y de falsos positivos en anotacion: al ser un modelo ajustado sobre un dataset no documentado, sus predicciones pueden no generalizar a familias proteicas ausentes en PFS90.
- Sesgos potenciales derivados del preentrenamiento sobre UniRef50, que sobrerrepresenta proteinas bien estudiadas y organismos modelo.
- Limitacion de longitud de contexto: ESM-2 original maneja hasta 1024 residuos; proteinas mas largas requieren truncamiento o estrategias de ventana, con perdida de informacion contextual.
- No apto para generacion de texto en lenguaje natural ni para tareas conversacionales.
- El reducido numero de descargas (16) y la ausencia de validacion externa sugieren que el modelo no ha sido ampliamente evaluado por la comunidad.
- La fecha de actualizacion (diciembre de 2026) es posterior a la de creacion (enero de 2026), pero no se documentan los cambios realizados.

## Enlaces

- Hugging Face: https://huggingface.co/ProteinSequenceAnnotation/esm2_t33_650M_PFS90_leaky
- Modelo base ESM-2 (referencia): https://huggingface.co/facebook/esm2_t33_650M_UR50D
- Paper ESM-2 / ESMFold (Lin et al., 2022): https://www.biorxiv.org/content/10.1101/2022.07.20.500902v1
- Repositorio oficial ESM de Meta AI: https://github.com/facebookresearch/esm
- UniRef50 (dataset de preentrenamiento): https://www.uniprot.org/help/uniref
