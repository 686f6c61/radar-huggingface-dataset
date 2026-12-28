# SuvenduK/asdkg-biolinkbert-biored-re

## Resumen

`SuvenduK/asdkg-biolinkbert-biored-re` es un modelo de extraccion de relaciones biomedicas a nivel de documento, afinado desde `michiyasunaga/BioLinkBERT-large` sobre el conjunto de entrenamiento de BioRED. Su proposito es clasificar la relacion existente entre dos entidades biomedicas anotadas en un parrafo (por ejemplo, un gen y una enfermedad) en una de las ocho categorias de BioRED o en la clase "sin relacion". Forma parte del paquete Python `asdkg`, orientado a la construccion de grafos de conocimiento en el ambito del autismo.

El modelo emplea una arquitectura encoder tipo BERT en su variante large, con 337.707.017 parametros y marcadores de entidad tipados en la entrada (`[E1:GeneOrGeneProduct] ... [/E1:GeneOrGeneProduct]` y equivalentes para `E2`). La salida consiste en puntuaciones sigmoideas por tipo de relacion, aplicando un umbral de 0,5 para emitir una prediccion positiva. Es relevante para quienes necesitan extraer relaciones biomedicas de forma local y reproducible, aunque su alcance queda limitado al dominio de resumenes de BioRED.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BioLinkBERT-large) |
| Parametros totales | 337.707.017 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`, state dict para `asdkg.extract.re_model`, no checkpoint estandar de `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `michiyasunaga/BioLinkBERT-large`, un encoder basado en BERT-large preentrenado con enlaces de documentos biomedicos (PubMed), y se afina sobre el split de entrenamiento de BioRED para la tarea de extraccion de relaciones entre pares de entidades. La entrada incluye titulo y pasaje con marcadores de entidad tipados para `E1` y `E2`, lo que permite al modelo condicionar la representacion a los tipos de entidad anotados.

El autor selecciono la mejor epoca segun el rendimiento en el split de desarrollo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (poco habituales en este tipo de encoder). Tampoco se detallan innovaciones tecnicas adicionales mas alla del uso de marcadores de entidad y la salida multi-etiqueta con sigmoide a umbral 0,5 sobre las ocho clases de BioRED (Association, Positive_Correlation, Negative_Correlation, Bind, Drug_Interaction, Cotreatment, Comparison, Conversion) mas la clase "sin relacion".

## Capacidades

- Extraccion de relaciones biomedicas entre pares de entidades anotadas a nivel de documento (titulo y pasaje).
- Clasificacion multi-etiqueta sobre ocho tipos de relacion de BioRED mas la clase "sin relacion", con umbral sigmoide de 0,5.
- Manejo de entidades tipadas mediante marcadores explicitos en el texto de entrada (`E1` y `E2`).
- Procesamiento en ingles exclusivamente.
- Integracion directa con el paquete `asdkg` (clase `asdkg.extract.re_model`).
- No dispone de soporte de tool calling, agentes, vision ni audio segun la informacion disponible.

## Casos de uso

- Construccion de grafos de conocimiento biomedicos en el ambito del autismo: el paquete `asdkg` puede usar el modelo para enlazar genes, enfermedades y farmacos detectados en resumenes cientificos y poblar un grafo con relaciones tipadas.
- Extraccion de relaciones gen-enfermedad a partir de literatura: dado un parrafo con entidades ya identificadas, el modelo predice si existe asociacion, correlacion positiva o negativa, etc., lo que permite automatizar revisiones de literatura.
- Analisis de interacciones farmaco-farmaco en resumenes: la clase `Drug_Interaction` y `Cotreatment` permiten detectar coadministraciones e interacciones en textos de PubMed.
- Enriquecimiento de pipelines de mineria de texto biomedico: combinado con un NER previo (el autor reporta resultados con AIObioEnts), el modelo completa la fase de relation extraction en un flujo end-to-end.
- Investigacion reproducible en NLP biomedico: al ser un checkpoint abierto con pesos safetensors, sirve como linea base para comparar tecnicas de extraccion de relaciones a nivel de documento.
- Generacion de candidatos para curacion manual: las predicciones pueden usarse como filtro previo para que anotadores humanos revisen pares entidad-relacion con probabilidad alta, reduciendo el coste de anotacion.
- Analisis de coocurrencia genetica en estudios de autismo: los marcadores de entidad permiten focalizar la extraccion en pares gen-gen o gen-fenotipo relevantes para el dominio del proyecto.

## Benchmarks y rendimiento

Resultados reportados por el autor en el split de test de BioRED (100 resumenes):

| BioRED test (100 abstracts) | Pair F1 | Pair + type F1 |
|---|---|---|
| Entidades gold | 0,782 | 0,640 |
| Entidades detectadas por AIObioEnts | 0,753 | 0,603 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,35 GB solo para pesos, mas activaciones; en fp16/bf16 se reduce a unos 0,7 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 en inferencia por lotes pequenos; A100, H100 o RTX 4090 sobran para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores con al menos 4 GB de VRAM.
- Opciones de despliegue: al no ser un checkpoint estandar de `transformers`, la carga debe hacerse con la clase `asdkg.extract.re_model` del paquete `asdkg`; no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuvenduK/asdkg-biolinkbert-biored-re | 337,7 M | No disponible | RE biomedica BioRED | No disponible | Hugging Face |
| michiyasunaga/BioLinkBERT-large | ~340 M | No disponible | Modelo base biomedico | No disponible | Hugging Face |
| Modelos RE biomedicos tipo PubMedBERT/BioBERT afinados | No disponible | No disponible | RE biomedica | No disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- BioRED anota resumenes (abstracts); los pasajes de texto completo quedan fuera de dominio y el rendimiento puede degradarse.
- Las predicciones no constituyen evidencia medica y requieren revision humana.
- El checkpoint es un state dict para `asdkg.extract.re_model`, no un modelo `transformers` estandar; no se puede cargar con `AutoModel` sin adaptacion.
- Licencia no especificada en la informacion disponible: verificar antes de uso comercial o redistribucion.
- Solo ingles; no hay soporte multilingue.
- Tamano de contexto no documentado; textos muy largos pueden requerir truncado.
- Riesgo de alucinacion en relaciones: el umbral 0,5 sobre sigmoide puede producir falsos positivos en pares poco representados en BioRED.
- Sesgos derivados del dominio de entrenamiento (literatura biomedica de PubMed y anotaciones de BioRED), con posible menor cobertura en entidades y relaciones del ambito del autismo no presentes en el corpus.

## Enlaces

- Hugging Face: https://huggingface.co/SuvenduK/asdkg-biolinkbert-biored-re
- Modelo base: https://huggingface.co/michiyasunaga/BioLinkBERT-large
- Paper BioLinkBERT: no disponible en la informacion proporcionada
- Paper BioRED: no disponible en la informacion proporcionada
- Repositorio del paquete `asdkg`: no disponible en la informacion proporcionada
- Demos: no disponibles
