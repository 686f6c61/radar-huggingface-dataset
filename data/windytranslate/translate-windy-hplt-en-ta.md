# WindyTranslate/translate-windy-hplt-en-ta

## Resumen

`translate-windy-hplt-en-ta` es un modelo de traducción automática neuronal bilingüe inglés-tamil (en→ta) publicado por WindyTranslate como parte del catálogo Windstorm Labs. Deriva del modelo Marian del proyecto HPLT, `HPLT/translate-en-ta-v2.0-hplt_opus`, y se distribuye en formato CTranslate2 cuantizado a INT8, con un tamaño de repositorio de 0,1 GB. Su pipeline es exclusivamente de traducción.

El modelo no fue entrenado desde cero: se obtuvo convirtiendo los pesos nativos de Marian (`.npz`) con el conversor oficial y aplicando un ajuste fino LoRA deliberadamente mínimo, bautizado como "windy hallmark", que se fusionó en los pesos base. El autor documenta un incidente de recuperación: una conversión previa a formato transformers corrompió los pesos y produjo salidas intraducibles; la recuperación se realizó el 26 de julio de 2026.

Su relevancia práctica es acotada pero concreta: ofrece un artefacto CTranslate2 INT8 listo para inferencia en CPU, con hashes SHA-256 verificados sobre el binario cuantizado descargable y una evaluación reproducible en FLORES-200 (spBLEU 29,55 y chrF 54,46). Está pensado para despliegues ligeros de traducción en→ta donde el coste de GPU no está justificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Marian (modelo base HPLT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | inglés (en) y tamil (ta), direccion en→ta |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de `.npz` nativo de Marian |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de los modelos Marian de traducción del proyecto HPLT: un transformer encoder-decoder secuencial para traducción neuronal, con tokenizador SentencePiece (`.spm`) y vocabulario (`.vocab`) en el repositorio original. El artefacto publicado es la conversión a CTranslate2 en INT8, orientada a inferencia eficiente en CPU.

Sobre el modelo base se aplicó un ajuste fino LoRA con rango 8 y alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, módulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2.000 pares de frases de `opus100_en-ta`. El impacto del ajuste es mínimo y está documentado: 36 tensores modificados y una delta máxima absoluta de peso de 4,194e-05. No consta entrenamiento adicional con RLHF ni DPO, ni datos de preentrenamiento propios del autor.

## Capacidades

- Traducción automática bilingüe de inglés a tamil (en→ta), único par soportado.
- Inferencia en CPU mediante CTranslate2 con cuantización INT8.
- Decodificación con búsqueda por haz (beam 4 en la evaluación publicada).
- Reproducibilidad verificable: hashes SHA-256 del `model.bin` base y del artefacto publicado.
- No soporta tool calling ni function calling.
- No soporta uso como agente ni razonamiento multi-paso.
- No dispone de capacidades multimodales (visión, audio) ni modo de razonamiento explícito.
- No hay soporte multilingüe más allá del par en→ta.

## Casos de uso

- Traducción de documentación técnica en inglés a tamil en pipelines de integración continua: el artefacto CTranslate2 INT8 puede ejecutarse en CPU dentro de un contenedor sin GPU, traduciendo ficheros Markdown o cadenas de recursos antes del empaquetado.
- Localización de interfaces y catálogos de producto: al ser un modelo pequeño (repositorio de 0,1 GB) y con inferencia en CPU, permite procesar lotes de cadenas cortas en servidores modestos, con la salvedad de que la evaluación se hizo sobre prosa periodística y enciclopédica.
- Traducción de titulares y resúmenes de noticias: el modelo se evaluó en FLORES-200, cuyo dominio es prensa y prosa enciclopédica, por lo que encaja mejor en este registro que en conversacional.
- Servicio de traducción bajo demanda con presupuesto de cómputo restringido: al no requerir GPU, puede desplegarse en instancias pequeñas para picos de tráfico moderados, aceptando la latencia de decodificación con beam 4.
- Generación de corpus paralelos sintéticos en→ta para entrenar o evaluar otros sistemas: el modelo puede producir traducciones de referencia a escala sobre textos en inglés ya disponibles.
- Prototipado e investigación en traducción de bajo recurso: la licencia CC-BY-4.0 permite modificar y redistribuir con atribución, lo que facilita experimentos académicos con el par en→ta.
- Verificación de pipelines de conversión Marian a CTranslate2: el repositorio documenta el fallo de una conversión previa a transformers y su recuperación, por lo que sirve como caso de referencia para validar conversiones propias.

## Benchmarks y rendimiento

Evaluación publicada por el autor en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Métricas: spBLEU con tokenizador `flores200` y chrF con `word_order=0`.

| Modelo | spBLEU | chrF |
|---|---:|---:|
| Este modelo | 29,55 | 54,46 |
| Upstream, pre-fog | 25,72 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni evaluación humana.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el artefacto publicado, que está cuantizado a INT8 para CTranslate2 y se evaluó en CPU; el repositorio ocupa 0,1 GB.
- GPU recomendadas: no disponibles; el modelo está orientado a inferencia en CPU.
- Cabe en GPU consumer: sí, por tamaño (0,1 GB en INT8), aunque no hay datos publicados de rendimiento en GPU.
- Opciones de despliegue: CTranslate2 (librería nativa del artefacto); no se documentan conversiones a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. La evaluación se realizó con beam 4 sobre 200 frases en CPU, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-en-ta | no disponible | no disponible | spBLEU 29,55 / chrF 54,46 en FLORES-200 devtest | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-en-ta-v2.0-hplt_opus (upstream) | no disponible | no disponible | spBLEU 25,72 (pre-fog) | CC-BY-4.0 | Hugging Face, Marian nativo (`.npz`), marcado `inference: false` |
| Otros modelos de traducción en→ta | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos es frente al modelo base del que deriva. No se dispone de información sobre alternativas de la misma categoría para el par en→ta.

## Limitaciones y advertencias

- Un solo par de idiomas: inglés a tamil. No traduce en sentido inverso ni otros pares.
- La evaluación se limita a FLORES-200 (prensa y prosa enciclopédica, 200 frases); no dice nada sobre registro conversacional, textos técnicos ni dominios especializados.
- No se realizó evaluación humana; las métricas son automáticas (spBLEU y chrF).
- Riesgo de alucinación y de errores de fidelidad en segmentos largos: no hay datos publicados sobre comportamiento fuera de la longitud de entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial y modificación, pero exige atribución. El aviso del repositorio cubre la atribución al proyecto HPLT, que no entrenó el modelo base.
- El autor advierte de que una conversión previa a formato transformers corrompió los pesos; conviene usar el artefacto CTranslate2 publicado y verificar su SHA-256 (`3c838dbf820273e30214f529543f69c29bc6eb858eefe6894550a6ea8997095b`).
- El ajuste LoRA es mínimo (36 tensores, delta máxima 4,194e-05): la mejora de spBLEU respecto al upstream debe interpretarse con cautela y no atribuirse a un entrenamiento sustancial.
- El modelo tiene 1 descarga y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-ta
- Modelo base: https://huggingface.co/HPLT/translate-en-ta-v2.0-hplt_opus
- Ficha del catálogo Windstorm Labs: https://windytranslate.com/models/translate-windy-hplt-en-ta
- Aplicación web Windy Traveler: https://windytraveler.com
