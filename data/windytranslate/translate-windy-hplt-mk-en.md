# WindyTranslate/translate-windy-hplt-mk-en

## Resumen

translate-windy-hplt-mk-en es un modelo de traducción automática neuronal bilingüe (macedonio a inglés) distribuido en formato CTranslate2 con cuantización INT8. Lo publica WindyTranslate (Windstorm Labs) como parte de su catálogo abierto de modelos, y deriva del modelo base HPLT/translate-mk-en-v2.0-hplt_opus del proyecto HPLT, con licencia CC-BY-4.0. La arquitectura subyacente es Marian, un transformer encoder-decoder clásico para traducción, y el repositorio ocupa aproximadamente 0,1 GB.

El modelo no fue entrenado desde cero: se obtuvo convirtiendo los pesos originales en formato Marian (`.npz` + `.spm` + `.vocab`) mediante el conversor oficial de Marian, tras un intento previo fallido de conversión a formato transformers que corrompió los pesos. Sobre esa base se aplicó un ajuste fino LoRA mínimo ("windy hallmark") fusionado en los pesos, con rango 8, alpha 16, 50 pasos y 2000 pares de frases de opus100_mk-en, que modificó 36 tensores con una delta máxima absoluta de 3,647e-05.

Su relevancia es práctica más que de investigación: ofrece una alternativa ligera y de bajo coste computacional para traducción mk→en en CPU, con artefacto cuantizado verificado por hash SHA-256 y evaluación reproducible en FLORES-200 (spBLEU 40,62; chrF 63,72).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | Macedonio (mk) como origen, inglés (en) como destino |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de Marian `.npz` |

## Arquitectura y entrenamiento

El modelo es un Marian de traducción bilingüe, es decir, un transformer encoder-decoder con atención estándar, pensado para traducción secuencia a secuencia. No se dispone de datos sobre número de capas, dimensión oculta, cabezas de atención ni número de parámetros totales. El contexto máximo tampoco está documentado en la información disponible.

El entrenamiento original corresponde al proyecto HPLT (modelo `HPLT/translate-mk-en-v2.0-hplt_opus`), que WindyTranslate no entrenó. Sobre esos pesos se aplicó un ajuste fino LoRA deliberadamente mínimo: rango 8, alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, módulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2000 pares de frases de opus100_mk-en. Se modificaron 36 tensores con una delta máxima absoluta de 3,647e-05, lo que indica un cambio muy conservador respecto al modelo base. La conversión a CTranslate2 se realizó desde el `.npz` original con el conversor oficial de Marian, y la procedencia se verifica mediante hashes SHA-256 del `model.bin` cuantizado descargado (base: `16ea7e1d...`, este modelo: `37b06acf...`).

## Capacidades

- Traducción automática bilingüe de macedonio a inglés, en un único par de idiomas.
- Inferencia en CPU gracias a la cuantización INT8 y al runtime CTranslate2.
- Decodificación con búsqueda por haz (beam search); la evaluación publicada usa beam 4.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multimodal (visión, audio) ni modo de razonamiento.
- No se documenta multilingüismo más allá del par mk→en.

## Casos de uso

- Traducción de contenido editorial y noticias mk→en: el modelo está evaluado en FLORES-200, un corpus de prosa periodística y enciclopédica, por lo que es adecuado para traducir artículos, notas de prensa y textos informativos con una calidad esperada de spBLEU ~40,6.
- Localización de documentación técnica y páginas web: al ser un artefacto de 0,1 GB con INT8, puede desplegarse en servidores sin GPU y procesar lotes de texto en pipelines de publicación.
- Traducción por lotes en entornos con recursos limitados: su tamaño reducido permite ejecutarlo en contenedores pequeños o en máquinas de desarrollo, integrándolo en scripts de procesamiento offline.
- Preprocesamiento para pipelines de datos: traducción masiva de corpus macedonios a inglés para alimentar sistemas de búsqueda, clasificación o análisis posteriores.
- Traducción integrada en aplicaciones de escritorio o móviles: CTranslate2 ofrece bindings para varios lenguajes y permite inferencia local sin conexión.
- Evaluación comparativa de sistemas de traducción: sirve como línea base ligera frente a modelos más grandes en experimentos de calidad/coste en el par mk→en.
- Traducción de soporte y atención al cliente en texto escrito: aunque no hay evaluación de registro conversacional, puede usarse para traducir tickets y mensajes, con revisión humana recomendada.

## Benchmarks y rendimiento

Evaluación publicada en FLORES-200 devtest (200 frases, beam 4, CTranslate2 INT8 en CPU), con métricas spBLEU (tokenizador `flores200`) y chrF (`word_order=0`):

| Modelo | spBLEU | chrF |
|---|---:|---:|
| Este modelo | 40,62 | 63,72 |
| Upstream, pre-fog | 40,22 | no disponible |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la configuración evaluada, que se ejecuta en CPU con INT8; el repositorio ocupa 0,1 GB, por lo que la memoria necesaria es muy reducida (del orden de cientos de MB).
- GPU recomendadas: no se especifican; el modelo está pensado para CPU y puede ejecutarse en cualquier GPU con soporte CUDA si se usa CTranslate2 con backend GPU.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño del artefacto (0,1 GB).
- Opciones de despliegue: CTranslate2 (runtime nativo), con bindings de Python y otros lenguajes; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluación se realizó en CPU con beam 4 sobre 200 frases, sin cifras de velocidad publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-mk-en | no disponible | no disponible | spBLEU 40,62 / chrF 63,72 en FLORES-200 | CC-BY-4.0 | Hugging Face (CTranslate2 INT8) |
| HPLT/translate-mk-en-v2.0-hplt_opus | no disponible | no disponible | spBLEU 40,22 (upstream, pre-fog) | CC-BY-4.0 | Hugging Face (Marian `.npz`, `inference: false`) |
| Otros modelos mk→en | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con su modelo base HPLT, sobre el que mejora ligeramente en spBLEU (40,62 frente a 40,22) con un ajuste LoRA mínimo.

## Limitaciones y advertencias

- Un solo par de idiomas: únicamente macedonio a inglés; no traduce en sentido inverso ni a otros idiomas.
- Evaluación limitada: FLORES-200 es prosa periodística y enciclopédica, por lo que los resultados dicen poco sobre registro conversacional, texto informal o dominios técnicos especializados.
- Sin evaluación humana: no se realizó ninguna valoración por anotadores humanos.
- Riesgo de alucinación y errores de traducción: como todo modelo neuronal de traducción, puede producir omisiones, adiciones o traducciones incorrectas en frases ambiguas o con terminología específica; se recomienda revisión humana en usos sensibles.
- Licencia CC-BY-4.0: permite uso comercial y modificación, pero exige atribución; el aviso de atribución debe conservarse.
- El ajuste LoRA es mínimo (delta máxima 3,647e-05), por lo que las mejoras respecto al modelo base son marginales y no debe esperarse un cambio de comportamiento sustancial.
- El modelo base fue publicado por HPLT con `inference: false`; la inferencia debe hacerse con el artefacto CTranslate2, no con el repositorio original en formato Marian sin conversión.
- No hay datos sobre sesgos lingüísticos o culturales específicos del par mk→en.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-mk-en
- Modelo base: https://huggingface.co/HPLT/translate-mk-en-v2.0-hplt_opus
- Ficha del catálogo WindyTranslate: https://windytranslate.com/models/translate-windy-hplt-mk-en
- Aplicación web Windy Traveler: https://windytraveler.com
