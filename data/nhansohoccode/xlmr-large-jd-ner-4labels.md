# NhanSoHocCode/xlmr-large-jd-ner-4labels

## Resumen

`NhanSoHocCode/xlmr-large-jd-ner-4labels` es un modelo de reconocimiento de entidades nombradas (NER) para token-classification, afinado sobre el checkpoint base `FacebookAI/xlm-roberta-large` (558,85 millones de parametros) por el usuario NhanSoHocCode. Su proposito es extraer cuatro tipos de entidades de descripciones de puesto de trabajo (job descriptions) del sector de tecnologias de la informacion en vietnamita e ingles: `HARD_SKILL`, `SOFT_SKILL`, `EDUCATION` y `MAJOR`.

El modelo resuelve la tarea de estructurar texto no estructurado de ofertas de empleo, un paso habitual en pipelines de reclutamiento, matching de candidatos y analisis de mercado laboral. Al estar construido sobre XLM-RoBERTa Large, hereda la representacion multilingue del encoder y la capacidad de manejar contextos de hasta 512 tokens, lo que permite procesar descripciones de puesto completas en una sola pasada.

Es relevante como pieza especializada y ligera para tareas de extraccion de informacion en RRHH, aunque su adopcion publica es practicamente nula (0 descargas, 0 likes) y la licencia no esta declarada, lo que exige cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa Large) |
| Parametros totales | 558.850.057 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (arquitectura base XLM-RoBERTa: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | token-classification (NER) |
| Tamano del repositorio | 2.3 GB |
| Etiquetas de entidad | HARD_SKILL, SOFT_SKILL, EDUCATION, MAJOR |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `FacebookAI/xlm-roberta-large`, un encoder Transformer de tipo RoBERTa entrenado de forma multilingue con 558,85 millones de parametros. La cabeza de clasificacion es de token-classification con cuatro etiquetas de entidad, orientada a la extraccion de habilidades duras, habilidades blandas, formacion academica y especialidad o titulacion.

La model card indica que el mejor checkpoint se obtuvo en la epoca 7,0, con Micro-F1 de 0,7789 y Macro-F1 de 0,7835 en validacion, y Micro-F1 de 0,7804 y Macro-F1 de 0,7987 en test. No se detallan el numero de tokens de entrenamiento, la composicion del dataset, el regimen de hiperparametros ni si se aplico algun ajuste posterior como RLHF o DPO. Tampoco se especifica el esquema de etiquetado (por ejemplo, BIO o BIOES) ni el preprocesado aplicado a las descripciones de puesto.

## Capacidades

- Extraccion de entidades nombradas en descripciones de puesto de trabajo con cuatro clases: `HARD_SKILL`, `SOFT_SKILL`, `EDUCATION` y `MAJOR`.
- Clasificacion a nivel de token con salida compatible con el pipeline `token-classification` de Hugging Face.
- Procesamiento de texto en vietnamita e ingles, segun los idiomas declarados en la model card.
- Rendimiento especialmente alto en `MAJOR` (F1 = 0,8960) y `EDUCATION` (F1 = 0,8536), y mas moderado en `SOFT_SKILL` (F1 = 0,6447).
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Estructuracion de ofertas de empleo en portales de RRHH: el modelo permite convertir descripciones de puesto en campos estructurados (habilidades tecnicas, competencias blandas, titulacion requerida y especialidad) para indexarlas en bases de datos y motores de busqueda.
- Matching de candidatos y vacantes: al extraer `HARD_SKILL` y `MAJOR` de las ofertas, un sistema de recomendacion puede comparar las entidades contra el perfil del candidato y calcular afinidad de forma automatica.
- Analisis de mercado laboral en el sector TI vietnamita: agregando las entidades extraidas de miles de ofertas se pueden construir informes de demanda de tecnologias, titulaciones y competencias por region o periodo.
- Enriquecimiento de bases de datos de empleo: el modelo puede preanotar descripciones de puesto para que revisores humanos validen las etiquetas, reduciendo el coste de anotacion manual.
- Filtrado y clasificacion de ofertas en agregadores: la presencia de entidades como `EDUCATION` o `HARD_SKILL` especificas permite clasificar ofertas por nivel (junior, senior) o por familia profesional.
- Extraccion de requisitos en procesos de seleccion automatizados: el modelo puede alimentar un pipeline que resuma los requisitos de una oferta antes de pasarlos a un sistema de evaluacion de candidatos.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Validacion | Micro-F1 | 0,7789 |
| Validacion | Macro-F1 | 0,7835 |
| Validacion | Mejor epoca | 7,0 |
| Test | Micro-F1 | 0,7804 |
| Test | Macro-F1 | 0,7987 |
| Test | F1 `HARD_SKILL` | 0,8005 |
| Test | F1 `SOFT_SKILL` | 0,6447 |
| Test | F1 `EDUCATION` | 0,8536 |
| Test | F1 `MAJOR` | 0,8960 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2,2 GB solo para pesos, mas el overhead de activaciones y del tokenizador; en la practica, entre 3 y 4 GB para lotes pequenos.
- En fp16 o bf16: aproximadamente 1,1 GB de pesos, con un consumo total estimado de 2 a 3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. El modelo cabe con holgura en GPUs de consumo.
- Despliegue: compatible con `transformers` (pipeline `token-classification`), y con servidores de inferencia como TGI o vLLM si se exporta a un formato soportado; tambien es posible la inferencia en CPU, aunque con mayor latencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `NhanSoHocCode/xlmr-large-jd-ner-4labels` | 558,85 M | no disponible (base: 512) | NER de job descriptions (4 entidades) | no disponible | Hugging Face, 0 descargas |
| `FacebookAI/xlm-roberta-large` | 558,85 M | 512 | Encoder multilingue base | MIT (segun el repositorio original) | Hugging Face, ampliamente usado |
| `xlm-roberta-base` | 278 M | 512 | Encoder multilingue base | MIT (segun el repositorio original) | Hugging Face, ampliamente usado |

No se dispone de informacion sobre otros modelos NER especificos de descripciones de puesto con los que comparar directamente.

## Limitaciones y advertencias

- La licencia no esta declarada en la model card ni en los metadatos del Hub, por lo que no se puede asumir su uso comercial sin consultar al autor.
- El modelo tiene 0 descargas y 0 likes, sin evidencia publica de uso en produccion ni de validacion externa.
- El rendimiento en `SOFT_SKILL` es notablemente inferior (F1 = 0,6447) frente al resto de entidades, lo que puede generar falsos negativos y falsos positivos en esa categoria.
- Los datos de entrenamiento no estan documentados: se desconoce su tamano, procedencia, posibles sesgos y cobertura geografica o sectorial.
- El modelo esta orientado a vietnamita e ingles; no hay evidencia de su comportamiento en castellano u otros idiomas.
- Al ser un encoder de 512 tokens de contexto (segun la arquitectura base), las descripciones de puesto muy largas requeriran truncado o segmentacion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de etiquetado incorrecto en texto fuera de dominio.
- No se especifica el esquema de etiquetado ni el formato exacto de salida, lo que exige revisar la configuracion del modelo antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/NhanSoHocCode/xlmr-large-jd-ner-4labels
- Checkpoint base: https://huggingface.co/FacebookAI/xlm-roberta-large
