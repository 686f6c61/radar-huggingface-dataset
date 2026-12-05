# Rishabh157/multiconer-multilingual-ner-mdeberta

## Resumen

El modelo `Rishabh157/multiconer-multilingual-ner-mdeberta` es un sistema de reconocimiento de entidades nombradas (NER) multilingüe y de grano fino, desarrollado por Rishabh Kumar. Se construye sobre el encoder `microsoft/mdeberta-v3-base` (278 millones de parámetros, 12 capas, dimensión oculta 768 y vocabulario multilingüe de 250 000 tokens) y se afina mediante LoRA sobre el corpus del benchmark MultiCoNER v2 (SemEval-2023 Task 2). El resultado es un modelo de token classification que distingue 33 categorías de entidad fina, mapeadas a 67 etiquetas BIO en la salida.

El problema que aborda es la extracción de entidades en textos cortos, ruidosos y con poco contexto (titulares, tuits, consultas de búsqueda), un escenario donde los NER clásicos de grano grueso fallan con frecuencia. Frente a un esquema genérico de persona/organización/lugar, este modelo separa subtipos como `Politician`, `Scientist`, `AerospaceManufacturer`, `MusicalWork` o `Medication/Vaccine`, lo que resulta útil para enriquecimiento semántico y analítica de dominio.

Es relevante por su cobertura idiomática (12 idiomas: inglés, español, francés, alemán, italiano, portugués, sueco, ucraniano, chino, bengalí, hindi y persa, además del conjunto mixto multilingüe) y por su licencia MIT, que permite uso comercial sin restricciones adicionales. No obstante, sus métricas de validación publicadas son moderadas (F1 de entidad en torno a 0,48), por lo que conviene evaluarlo en el dominio concreto antes de llevarlo a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2 mejorado, mDeBERTa-v3), 12 capas, hidden 768 |
| Parámetros totales | 278 270 275 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base mDeBERTa-v3-base admite hasta 512 tokens; el autor no especifica la ventana usada en el fine-tuning) |
| Tipos de cuantización | FP16 en el repo; cuantización int8/4-bit no documentada por el autor |
| Idiomas soportados | en, es, fr, de, it, pt, sv, uk, zh, bn, hi, fa y conjunto mixto multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); repo de 0,6 GB |
| Etiquetas de salida | 67 etiquetas BIO sobre 33 clases de entidad fina |
| Método de ajuste | LoRA (r=32, alpha=32) fusionado en los pesos base |

## Arquitectura y entrenamiento

La base es mDeBERTa-v3, un encoder transformer con atención desacoplada y un vocabulario SentencePiece multilingüe de 250 000 piezas. Sobre él se aplicó un ajuste LoRA con rango 32 y alpha 32 sobre los módulos `query_proj`, `key_proj`, `value_proj`, `intermediate.dense` y `output.dense`; los adaptadores se fusionaron posteriormente en los pesos base, de modo que el artefacto publicado es un modelo autónomo en FP16 (unos 530 MB). La cabeza de clasificación emite 67 logits BIO correspondientes a 33 clases de entidad agrupadas en seis supertipos (PER, ORG, LOC, PROD y MED, con sus subtipos).

El entrenamiento se realizó sobre MultiCoNER v2 con 170 824 frases de entrenamiento, 13 598 de validación y 1 991 359 de test, durante 5 épocas (aproximadamente 53 300 pasos) con AdamW, tasa de aprendizaje 2e-5, scheduler lineal y batch efectivo de 16. El preprocesamiento estandariza el formato CoNLL de dos columnas, alinea las etiquetas con el primer subtoken de cada palabra mediante tokenización SentencePiece con `add_prefix_space=True` y enmascara los subtokens restantes con -100 para que la función de pérdida opere a nivel de entidad. No se documenta en la información disponible el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Reconocimiento de entidades nombradas de grano fino en 33 clases, con distinción de subtipos de persona, organización, localización, producto y ámbito médico.
- Clasificación de tokens con etiquetado BIO (67 etiquetas), apta para extracción de entidades a nivel de span.
- Cobertura multilingüe en 12 idiomas, incluyendo lenguajes de bajos recursos como bengalí, hindi, persa y ucraniano.
- Procesamiento de textos cortos y ruidosos: titulares, publicaciones en redes sociales y consultas de búsqueda.
- Extracción de entidades en dominios especializados: aeroespacial, automoción, música, obras creativas, medicina y salud.
- Integración con la librería `transformers` mediante el pipeline `token-classification`.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido; es exclusivamente un modelo de etiquetado de secuencias.

## Casos de uso

- Enriquecimiento de noticias: procesar titulares y entradillas para etiquetar automáticamente políticos, científicos, organizaciones y obras culturales, aprovechando la taxonomía fina para alimentar sistemas de recomendación o de análisis de medios.
- Monitorización de marcas y reputación: detectar menciones de empresas privadas y públicas (`PrivateCorp`, `PublicCorp`), productos y localizaciones en publicaciones sociales multilingües, con cobertura en 12 idiomas sin necesidad de modelos separados por lengua.
- Análisis de literatura científica y médica: extraer enfermedades, síntomas, procedimientos, medicamentos y estructuras anatómicas de resúmenes y notas clínicas cortas, útil para construir grafos de conocimiento biomédicos.
- Indexación semántica de catálogos culturales: identificar obras musicales, visuales y escritas, así como artistas, en fichas de museos, catálogos editoriales o bases de datos de discográficas.
- Búsqueda empresarial y due diligence: extraer fabricantes aeroespaciales, fabricantes de automóviles y corporaciones de documentos financieros y registros mercantiles multilingües para poblar bases de datos de entidades.
- Procesamiento de consultas en motores de búsqueda: etiquetar entidades en queries cortas y ambiguas para mejorar la desambiguación y el enrutado hacia resultados verticales (deportes, música, medicina).
- Moderación y análisis de contenido en redes: identificar personas, organizaciones y localizaciones en publicaciones breves para políticas de contenido y análisis de tendencias geográficas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a la validación del propio autor:

| Métrica | Valor |
|---|---|
| F1 de entidad en validación (mejor checkpoint, época 5) | 0,4839 |
| Precisión en validación | 0,47 (cifra truncada en la model card) |
| Conjunto de evaluación | MultiCoNER v2, split de validación (13 598 frases) |

El autor indica que una variante con SpanMarker alcanza 66,97 % de F1 en MultiCoNER 2023 (+18,6 % relativo) y que `Rishabh157/unified-multilingual-ner-mdeberta` cubre 47 clases en 15 idiomas con 76,93 % de F1. No se han publicado en la información disponible resultados desglosados por idioma, por clase de entidad ni comparaciones con otros sistemas en el split de test.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,6-1,2 GB, incluyendo pesos y activaciones para secuencias de hasta 512 tokens.
- En cuantización int8: en torno a 0,3-0,5 GB; en 4-bit, por debajo de 0,3 GB (no verificada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. Funciona en RTX 3060, RTX 4060, RTX 4090, T4, L4, A10, A100 y H100.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650, RTX 3050 y superiores; también puede ejecutarse en CPU para cargas por lotes moderadas.
- Opciones de despliegue: `transformers` con pipeline `token-classification`, TorchScript/ONNX Runtime, Text Embeddings Inference para servir embeddings, y exportación a GGUF para llama.cpp aunque el soporte de arquitectura DeBERTa en llama.cpp es limitado. vLLM y TGI no están optimizados para modelos encoder de clasificación de tokens.
- Throughput estimado: no disponible en la información proporcionada. La latencia será del orden de milisegundos por frase corta en GPU moderna, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Clases de entidad | F1 reportado | Licencia |
|---|---|---|---|---|---|
| Rishabh157/multiconer-multilingual-ner-mdeberta | 278 M | 12 | 33 (67 BIO) | 0,4839 en validación | MIT |
| Rishabh157/spanmarker-multiconer-mdeberta | No disponible | No disponible | No disponible | 66,97 % en MultiCoNER 2023 | No disponible |
| Rishabh157/unified-multilingual-ner-mdeberta | No disponible | 15 | 47 | 76,93 % | No disponible |
| microsoft/mdeberta-v3-base | 278 M | Multilingüe (amplio) | No aplica (modelo base) | No aplica | MIT |

Las dos alternativas del mismo autor ofrecen mejor F1 declarado, pero con menos detalle publicado sobre arquitectura, licencia y requisitos. Cualquier comparación con sistemas externos (por ejemplo, XLM-R large afinado en MultiCoNER o GLiNER) requeriría datos que no figuran en la información disponible.

## Limitaciones y advertencias

- El F1 de entidad en validación (0,4839) es bajo para producción; implica que más de la mitad de las entidades se pierden o se etiquetan mal en el conjunto de evaluación original.
- La precisión de validación aparece truncada en la model card (0,47), lo que impide calcular con exactitud el equilibrio precisión-exhaustividad.
- Riesgo de alucinación de spans: el modelo puede asignar etiquetas de entidad a tokens que no son entidades, especialmente en textos cortos o dominios alejados de MultiCoNER.
- Sesgos heredados del corpus MultiCoNER v2, que sobrerrepresenta entidades de países occidentales y dominios como el deporte, la música y la política; la cobertura de entidades médicas o de obras creativas en otras regiones puede ser desigual.
- Cobertura idiomática desigual: aunque declara 12 idiomas, el rendimiento por lengua no se publica y es probable que bengalí, hindi, persa y ucraniano rindan por debajo del inglés.
- Ventana de contexto limitada por la arquitectura DeBERTa (512 tokens); no apto para documentos largos sin segmentación previa.
- El modelo no genera texto, no razona de forma multi-paso y no soporta tool calling; cualquier flujo de agente requiere orquestación externa.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y verificar las condiciones del corpus MultiCoNER v2 para usos derivados.
- No se documentan evaluaciones de robustez ante texto adversarial, errores ortográficos o jerga; en dominios muy específicos se recomienda reentrenar o afinar con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rishabh157/multiconer-multilingual-ner-mdeberta
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Dataset MultiCoNER v2: https://huggingface.co/datasets/MultiCoNER/multiconer_v2
- Variante SpanMarker: https://huggingface.co/Rishabh157/spanmarker-multiconer-mdeberta
- Variante unificada: https://huggingface.co/Rishabh157/unified-multilingual-ner-mdeberta
- Perfil del autor: https://www.linkedin.com/in/rishabh-kumar-922072195/
