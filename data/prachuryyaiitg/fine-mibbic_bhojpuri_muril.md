# prachuryyaIITG/FiNE-MiBBiC_Bhojpuri_MuRIL

## Resumen

SampurNER Bhojpuri MuRIL es un modelo de reconocimiento de entidades nombradas (NER) de grano fino obtenido por ajuste fino (*fine-tuning*) de `google/muril-large-cased` sobre el conjunto de datos FiNE-MiBBiC para el idioma bhojpuri. Lo desarrollan Prachuryya Kaushik y el profesor Ashish Anand (IIT Guwahati), en el marco del ecosistema AWED-PIPER, y se publica bajo licencia MIT en el Hub de Hugging Face.

El modelo resuelve la etiquetación de entidades con un conjunto de etiquetas jerárquico de grano fino heredado de Few-NERD: 8 categorías generales (Location, Person, ORG, Building, Art, Product, Event, Misc) subdivididas en decenas de subtipos como GPE, Politician, Company o Disease. Es relevante porque la mayoría de los modelos NER multilingües solo cubren etiquetas generales y el bhojpuri es un idioma de bajos recursos con escasa cobertura en herramientas de PLN.

Técnicamente es un BERT encoder-only de 504.993.925 parámetros (unos 505 M), con clasificación por token y ventana de contexto limitada a la longitud de entrada de MuRIL (no especificada en la información disponible). El repositorio pesa 2,0 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder-only (familia MuRIL, `google/muril-large-cased`) |
| Parametros totales | 504.993.925 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (limitada por MuRIL) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bhojpuri (`bho`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER de grano fino) |
| Metricas de evaluacion | F1, precision, recall |
| Tamano del repositorio | 2,0 GB |
| Dataset de ajuste | `prachuryyaIITG/FiNE-MiBBiC` |

## Arquitectura y entrenamiento

El modelo parte de `google/muril-large-cased`, un transformer encoder-only de tipo BERT diseñado para lenguas indias, y se ajusta mediante clasificación de tokens para etiquetado secuencial de entidades. La cabeza de clasificación se entrena sobre el conjunto de etiquetas de grano fino de Few-NERD, con 8 grupos principales y subtipos por categoría (Location: GPE, Body of Water, Island, Mountain, Park, Road/Transit, Other; Person: Actor, Artist/Author, Athlete, Director, Politician, Scholar, Soldier, Other; ORG: Company, Education, Government, Media, Political Party, Religion, Sports League, Show Organization, Other; Building, Art, Product, Event y Misc con subetiquetas análogas).

El entrenamiento se realizó durante 6 épocas con el optimizador AdamW, tasa de aprendizaje 5e-5, weight decay 0,01 y tamaño de lote 64. El conjunto FiNE-MiBBiC es una extensión multilingüe del dataset SampurNER generada mediante el framework EaMaTa a partir de Few-NERD. No se informa de número de tokens de entrenamiento ni de técnicas de RLHF/DPO, que no aplican a un modelo encoder-only de NER. Tampoco se mencionan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de entidades nombradas de grano fino en bhojpuri con un conjunto de etiquetas jerárquico de 8 categorías y decenas de subtipos.
- Etiquetado por token (*token classification*) con scores de confianza por entidad.
- Detección de entidades de tipos concretos como cargos políticos, empresas, obras artísticas, enfermedades, monedas o eventos deportivos.
- Integración en el agente AWED-FiNER para interacción en lenguaje natural con modelos expertos.
- Participación en el ecosistema AWED-PIPER para enmascarado/protección de información personal identificable (PII).
- No es un modelo generativo: no produce texto, no razona paso a paso y no soporta tool calling ni agentes por sí mismo.
- Capacidades multilingües: solo bhojpuri declarado; no se documentan otros idiomas en el modelo ajustado.

## Casos de uso

- **Anonimización y protección de datos en bhojpuri**: el modelo identifica entidades como personas, lugares y organizaciones en texto bhojpuri, lo que permite enmascararlas antes de almacenar o compartir datos, integrándose en un pipeline de gestión de PII.
- **Extracción de información estructurada**: dado un corpus de noticias o documentos en bhojpuri, el modelo marca entidades y tipos (p. ej. GPE, Politician, Company) para poblar bases de datos o grafos de conocimiento.
- **Procesamiento de prensa regional**: para medios que publican en bhojpuri, se pueden etiquetar automáticamente menciones de personas, eventos y ubicaciones para clasificar y buscar artículos.
- **Gestión documental en administración pública**: el modelo puede localizar nombres de organismos oficiales, localidades y cargos en escritos administrativos bhojpuri para indexación o enrutamiento.
- **Anotación asistida para investigación en PLN**: como modelo base en pipelines de etiquetado semi-automático, genera preanotaciones que los anotadores humanos revisan en corpus de idiomas de bajos recursos.
- **Análisis de discurso y eventos**: gracias a los subtipos Event (protesta, elección, ataque, desastre natural), puede extraer eventos mencionados en redes o noticias para estudios sociales y de opinión.
- **Construcción de asistentes conversacionales especializados**: mediante el agente AWED-FiNER se puede invocar este modelo como herramienta experta desde una aplicación con interfaz Gradio para responder consultas sobre entidades bhojpuri.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision | 66,12 |
| Recall | 69,51 |
| F1 | 67,78 |

No se han publicado resultados de benchmarks en la informacion disponible en comparación con modelos alternativos (MMLU, HumanEval, GSM8K y similares no son aplicables a un modelo NER encoder-only; solo se reportan las métricas anteriores).

## Requisitos de hardware

- **VRAM estimada en inferencia**: ~2 GB en FP16/BF16 para 505 M de parámetros; ~1 GB o menos en cuantización INT8; ~500 MB en INT4 aproximado (estimación basada en tamaño; el modelo no publica guía de cuantización).
- **GPU recomendadas**: GPU con al menos 4 GB de VRAM para FP16 holgado; cabe en RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- **Cabe en GPU de consumo**: sí, en cualquier GPU con 4 GB o más; incluso puede correr en CPU para lotes pequeños.
- **Opciones de despliegue**: `transformers` (librería nativa, pipeline `token-classification`), `vLLM` no es adecuado por ser encoder-only; `llama.cpp` u `Ollama` no tienen soporte documentado para BERT NER; se puede servir con TGI o TorchServe.
- **Latencia y throughput**: no disponibles en la información publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SampurNER Bhojpuri MuRIL (este) | 505 M | no disponible | NER grano fino | bhojpuri | MIT | Hugging Face |
| `google/muril-large-cased` (base) | ~505 M | no disponible | MLM genérico | 16 lenguas indias | Apache-2.0 | Hugging Face |
| Otros modelos SampurNER del mismo ecosistema | ~variados | no disponible | NER grano fino | otras lenguas indias | MIT | Hugging Face (organización prachuryyaIITG) |
| Modelos multilingües NER tipo mBERT/XLM-R | 178 M / 278 M | no disponible | NER grano grueso | multilingüe | varias | Hugging Face |

No se dispone de puntuaciones comparativas publicadas con estos modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- **Idioma único**: el modelo está ajustado exclusivamente para bhojpuri; su rendimiento en otros idiomas indios será previsiblemente bajo.
- **F1 moderado**: el F1 de 67,78 y la precisión de 66,12 indican un número considerable de falsos positivos y falsos negativos; en producción conviene aplicar umbrales y revisión humana.
- **Riesgo de alucinación**: aunque un NER encoder-only no genera texto, puede etiquetar entidades inexistentes o clasificarlas erróneamente, especialmente en dominios no vistos.
- **Sesgos**: heredados de MuRIL y del dataset Few-NERD traducido/generado; posibles sesgos de dominio (noticias, Wikipedia) y de cobertura de tipos de entidad.
- **Contexto**: no se documenta la longitud máxima soportada; para textos largos habrá que trocear.
- **Licencia**: MIT permite uso comercial, pero el modelo base MuRIL tiene su propia licencia y conviene verificar atribuciones.
- **Cuantización**: no se proporcionan pesos cuantizados; habría que generarlos por cuenta propia.
- **Documentación limitada**: no se detallan hiperparámetros del dataset ni evaluación por entidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prachuryyaIITG/FiNE-MiBBiC_Bhojpuri_MuRIL
- Modelo base: https://huggingface.co/google/muril-large-cased
- Dataset SampurNER: https://huggingface.co/datasets/prachuryyaIITG/SampurNER
- Dataset Few-NERD: https://huggingface.co/datasets/DFKI-SLT/few-nerd
- Paper Few-NERD: https://aclanthology.org/2021.acl-long.248.pdf
- Paper AAAI-2026 SampurNER: https://ojs.aaai.org/index.php/AAAI/article/view/40405 (DOI 10.1609/aaai.v40i37.40405)
- Paper AWED-PIPER (arXiv 2601.10161): https://arxiv.org/abs/2601.10161
- Repositorio AWED-FiNER: https://github.com/PrachuryyaKaushik/AWED-FiNER
- Repositorio AWED-PIPER: https://github.com/PrachuryyaKaushik/AWED-PIPER
- Demo AWED-FiNER: https://huggingface.co/spaces/prachuryyaIITG/AWED-FiNER
- Demo AWED PII Protector: https://huggingface.co/spaces/prachuryyaIITG/AWED_PII_Protector
