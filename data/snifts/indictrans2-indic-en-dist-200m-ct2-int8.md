# Snifts/indictrans2-indic-en-dist-200M-ct2-int8

## Resumen

`Snifts/indictrans2-indic-en-dist-200M-ct2-int8` es una conversión a CTranslate2 con cuantización int8 del checkpoint oficial `indic-en-dist` de IndicTrans2, desarrollado por AI4Bharat (IIT Madras). El modelo original es un transformer de traducción automática de 200 millones de parámetros, destilado a partir de modelos mayores de IndicTrans2, especializado en traducir desde 12 lenguas indias programadas hacia el inglés.

La relevancia de esta ficha concreta radica en que se trata de una réplica sin modificaciones de la carpeta `ct2_int8_model` del tarball oficial `indic-en-dist.tar.gz` (dataset `ai4bharat/BPCC`, revisión `5bde309374f21c39e7c3d505f28ae11f58f2a220`), con el sentencepiece de origen (`vocab/model.SRC`) reubicado junto a `model.bin`. El formato CTranslate2 int8 reduce drásticamente los requisitos de memoria y latencia frente al checkpoint original de PyTorch, lo que facilita desplegar traducción de calidad en CPU o GPUs modestas.

Al estar bajo licencia MIT y mantener el pipeline estándar de IndicTrans2 (normalización, unificación de escritura a devanagari, tokenización con sentencepiece y etiquetas de idioma como `hin_Deva eng_Latn`), resulta directamente utilizable en producción sin dependencias pesadas de frameworks de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (IndicTrans2, variante destilada de 200M) |
| Parámetros totales | 200M (según nombre del checkpoint) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (CTranslate2) |
| Idiomas soportados | as, bn, gu, hi, kn, ml, mr, ne, or, pa, ta, te (origen) → en (destino) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`) + sentencepiece (`vocab/model.SRC`) |

## Arquitectura y entrenamiento

IndicTrans2 es un modelo de traducción neuronal basado en transformer encoder-decoder con atención estándar, entrenado por AI4Bharat sobre el corpus BPCC (Bharat Parallel Corpus Collection) y otros conjuntos paralelos para las 22 lenguas programadas de India. La variante `indic-en-dist` de 200M es un modelo destilado, diseñado para reducir el coste de inferencia manteniendo calidad cercana a los modelos grandes.

El entrenamiento de IndicTrans2 incluye preprocesamiento específico: normalización Unicode, unificación de escritura a devanagari para lenguas que usan distintos alfabetos, tokenización con sentencepiece y prefijos de idioma en el formato `<src_lang> <tgt_lang>` (por ejemplo `hin_Deva eng_Latn`). Esta ficha concreta no aporta información adicional sobre número de tokens de entrenamiento, composición exacta del dataset ni técnicas de alineación como RLHF o DPO; esos detalles deben consultarse en el paper de Gala et al. (TMLR 2023).

La conversión a CTranslate2 int8 es obra del usuario Snifts y no modifica los pesos originales, solo los reempaqueta para inferencia optimizada. No hay innovaciones técnicas adicionales documentadas en la model card.

## Capacidades

- Traducción automática desde 12 lenguas indias (asamés, bengalí, guyaratí, hindi, canarés, malabar, maratí, nepalí, oriya, panyabí, tamil y telugu) hacia inglés.
- Preprocesamiento integrado mediante sentencepiece (`model.SRC`) y etiquetas de idioma origen/destino.
- Inferencia optimizada con CTranslate2 int8, adecuada para CPU y GPUs de baja capacidad.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento (no es un modelo generativo de propósito general).
- No tiene capacidades de visión, audio ni generación de código.

## Casos de uso

- Traducción de contenido editorial y noticias: el modelo traduce artículos de lenguas indias a inglés con preprocesamiento estándar (normalización + sentencepiece + etiquetas de idioma), adecuado para pipelines de medios que publican en varios idiomas.
- Localización de documentación técnica: integrado en un servicio CTranslate2, permite traducir manuales y guías desde hindi, tamil o bengalí al inglés para equipos internacionales.
- Atención al cliente multilingüe: como paso previo a un clasificador o LLM en inglés, el modelo convierte consultas de usuarios en lenguas indias a inglés para su análisis posterior.
- Moderación de contenido: traducción previa de mensajes en lenguas indias a inglés para aplicar clasificadores de toxicidad o políticas entrenados en inglés.
- Procesamiento de corpus de investigación: traducción masiva de datasets paralelos o monolingües en lenguas indias para estudios lingüísticos o entrenamiento de otros modelos.
- Subtitulado y transcripción: traducción de transcripciones en lenguas indias a inglés para generar subtítulos en inglés en plataformas de vídeo.
- Búsqueda cross-lingual: normalización de consultas en lenguas indias a inglés para indexar y recuperar documentos en un motor de búsqueda único.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas BLEU, chrF ni comparativas numéricas; para evaluaciones de referencia debe consultarse el paper de IndicTrans2 (Gala et al., TMLR 2023) y los resultados publicados por AI4Bharat para el checkpoint `indic-en-dist`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en int8 para los pesos (200M parámetros × 1 byte), más overhead de CTranslate2 y buffers de atención; en la práctica cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona bien en GTX 1650, RTX 3060, RTX 4090, A100 o H100, aunque el modelo es lo bastante pequeño para que la GPU no sea el cuello de botella.
- Cabe en GPU de consumo y también en CPU: CTranslate2 int8 está optimizado para CPU con instrucciones AVX2/AVX-512, por lo que es viable en servidores sin GPU.
- Opciones de despliegue: CTranslate2 (Python, C++ o servidor HTTP propio de CTranslate2), integrable en servicios REST o gRPC; no se distribuye en GGUF ni en formato Ollama/vLLM nativo, aunque puede envolverse en un servidor propio.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tamaño de 0,2 GB del repo sugiere tiempos de carga muy bajos y throughput alto en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Snifts/indictrans2-indic-en-dist-200M-ct2-int8 | 200M | no disponible | 12 indias → en | MIT | CTranslate2 int8 |
| AI4Bharat indic-en-dist (original) | 200M | no disponible | 12 indias → en | MIT | PyTorch / safetensors |
| IndicTrans2 indic-en (modelo grande) | no disponible | no disponible | 22 indias → en | MIT | PyTorch |
| Helsinki-NLP opus-mt-* (por par) | variable (~70-300M) | no disponible | pares individuales | MIT/CC-BY | PyTorch / Marian |

La ventaja de esta ficha frente al checkpoint original de AI4Bharat es el formato CTranslate2 int8, que reduce memoria y latencia sin cambiar los pesos. Frente a modelos por par como los de Helsinki-NLP, IndicTrans2 cubre 12 lenguas origen con un único modelo y ofrece calidad superior en lenguas indias según la literatura de AI4Bharat, aunque no hay cifras en esta ficha para verificarlo.

## Limitaciones y advertencias

- Solo traduce hacia inglés; no soporta inglés → lenguas indias ni traducción entre lenguas indias.
- Requiere preprocesamiento estricto (normalización, unificación de escritura a devanagari, sentencepiece con `model.SRC` y etiquetas `<src_lang> eng_Latn`); usarlo sin ese pipeline degrada la calidad.
- Riesgo de alucinación y errores en nombres propios, terminología técnica y contextos culturales específicos, como cualquier modelo de traducción neuronal.
- Sesgos potenciales heredados del corpus BPCC y de los datos de entrenamiento de IndicTrans2.
- No es un modelo generativo: no admite instrucciones, tool calling ni razonamiento; su única tarea es la traducción.
- Licencia MIT: permite uso comercial, pero se recomienda conservar la atribución a AI4Bharat y revisar la licencia del dataset BPCC si se redistribuyen datos derivados.
- La model card no documenta límites de longitud de secuencia; conviene validar con frases largas antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Snifts/indictrans2-indic-en-dist-200M-ct2-int8
- Repositorio oficial IndicTrans2: https://github.com/AI4Bharat/IndicTrans2
- Dataset BPCC: https://huggingface.co/datasets/ai4bharat/BPCC
- Paper IndicTrans2 (Gala et al., TMLR 2023): https://arxiv.org/abs/2305.16307
- Documentación de CTranslate2: https://opennmt.net/CTranslate2/
