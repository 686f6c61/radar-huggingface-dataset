# WindyTranslate/translate-windy-hplt-vi-en

## Resumen

`translate-windy-hplt-vi-en` es un modelo de traducción automática neuronal bilingüe vietnamita-inglés (vi→en) desarrollado por Windstorm Labs (bajo el paraguas WindyTranslate). Se trata de un fine-tuning mediante LoRA del modelo Marian `HPLT/translate-vi-en-v2.0-hplt_opus` del proyecto HPLT, convertido posteriormente a CTranslate2 y cuantizado a INT8 para maximizar la velocidad de inferencia en CPU.

El modelo está orientado a despliegues ligeros: el repositorio ocupa aproximadamente 0,1 GB, lo que permite ejecutarlo en entornos sin GPU y con requisitos de memoria muy reducidos. Es relevante para pipelines de traducción de alto volumen donde la latencia y el coste por token importan más que la calidad absoluta de un modelo de traducción de gran tamaño.

La ficha se basa únicamente en la información publicada en la model card del autor; los datos no presentes se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | vietnamita (vi) → inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), con hash SHA-256 publicado |

## Arquitectura y entrenamiento

El modelo parte de `HPLT/translate-vi-en-v2.0-hplt_opus`, un modelo Marian de traducción neuronal del proyecto HPLT. Sobre esa base se aplicó un fine-tuning con LoRA de rango 8 y alpha 16, con tasa de aprendizaje 2.5e-06 durante 50 pasos, apuntando a los módulos `q_proj` y `v_proj`, con semilla 42. Los adaptadores se fusionaron en los pesos base y se modificaron 36 tensores.

Los datos de entrenamiento consistieron en 2.000 pares de frases de `opus100_vi-en`. Posteriormente, el modelo se convirtió a CTranslate2 y se cuantizó a INT8. La model card publica hashes SHA-256 tanto del `model.bin` base como del artefacto resultante, verificados tras la cuantización. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Traducción automática bilingüe de vietnamita a inglés (dirección única vi→en).
- Inferencia optimizada en CPU gracias a la cuantización INT8 en CTranslate2.
- Decodificación con beam search (la evaluación se realizó con beam 4).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Traducción de documentación técnica de vietnamita a inglés en pipelines batch: el modelo puede procesar lotes de frases en CPU con bajo consumo de memoria (0,1 GB de artefacto), adecuado para servidores sin GPU.
- Localización de contenido web a gran escala: al ser un modelo bilingüe especializado y ligero, se puede desplegar en contenedores pequeños para traducir artículos, fichas de producto o reseñas antes de su publicación en inglés.
- Procesamiento de reseñas y comentarios de usuarios vietnamitas: útil para analítica de sentimiento o moderación donde primero se necesita normalizar el texto a inglés.
- Traducción en tiempo real en aplicaciones de atención al cliente: la latencia reducida en CPU permite integrar el modelo en servicios de chat para traducir mensajes entrantes de usuarios vietnamitas.
- Enriquecimiento de datasets multilingües: generación de pares vi-en para entrenar o evaluar otros modelos de NLP.
- Traducción de subtítulos y transcripciones: el bajo coste por frase permite procesar volúmenes grandes de texto corto de forma económica.
- Preprocesado en pipelines de búsqueda o RAG: traducción de consultas vietnamitas a inglés para consultar índices o bases de conocimiento en inglés.

## Benchmarks y rendimiento

Evaluación publicada en FLORES-200 devtest (200 frases, beam 4, CTranslate2 INT8 en CPU):

| Metrica | Valor |
|---|---:|
| spBLEU | 37.55 |
| chrF | 60.39 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. No se realizó evaluación humana.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el artefacto ocupa aproximadamente 0,1 GB en disco y puede ejecutarse íntegramente en CPU.
- GPU recomendadas: no aplica; el modelo está optimizado para CPU mediante CTranslate2 INT8. Cualquier GPU con soporte CUDA podría ejecutarlo, pero no es el escenario previsto.
- Cabe en cualquier equipo consumer, incluidos portátiles y contenedores con poca RAM.
- Opciones de despliegue: CTranslate2 (librería nativa), con bindings para Python; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| translate-windy-hplt-vi-en | no disponible | no disponible | vi→en | CC-BY-4.0 | CTranslate2 INT8 |
| HPLT/translate-vi-en-v2.0-hplt_opus | no disponible | no disponible | vi→en | CC-BY-4.0 | Marian (original) |
| Otros modelos vi-en de Marian/Helsinki | no disponible | no disponible | vi→en | variable | safetensors/CTranslate2 |

La comparativa detallada con alternativas concretas no está disponible en la información proporcionada. El modelo base HPLT es la referencia directa más cercana, del que este artefacto deriva mediante fine-tuning LoRA y cuantización.

## Limitaciones y advertencias

- Dirección única: solo traduce de vietnamita a inglés; no soporta en→vi.
- Dominio de evaluación limitado: FLORES-200 contiene prosa periodística y enciclopédica; el rendimiento en otros dominios (conversacional, técnico, jurídico) no está medido.
- Sin evaluación humana: las métricas spBLEU y chrF no garantizan calidad percibida por hablantes nativos.
- Riesgo de alucinación y errores de traducción inherente a modelos Marian pequeños, especialmente en frases largas o ambiguas.
- Dataset de fine-tuning muy reducido (2.000 pares), lo que limita la magnitud de la mejora respecto al modelo base.
- Licencia CC-BY-4.0: permite uso comercial con atribución obligatoria a HPLT y a Windstorm Labs; es necesario conservar la atribución y el aviso de modificación.
- Longitud de contexto no documentada: no se especifica el límite de tokens por segmento, relevante para documentos largos.
- El hash SHA-256 publicado permite verificar integridad, pero no hay garantía de mantenimiento futuro del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-vi-en
- Modelo base: https://huggingface.co/HPLT/translate-vi-en-v2.0-hplt_opus
- Ficha del catálogo WindyTranslate: https://windytranslate.com/models/translate-windy-hplt-vi-en
- Aplicación Windy Traveler: https://windytraveler.com
