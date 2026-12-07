# RJaat/gemma-4-26b-a4b-financial-extract-lora

## Resumen

El modelo `gemma-4-26b-a4b-financial-extract-lora` es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el usuario RJaat sobre el modelo base `google/gemma-4-26B-A4B-it` de Google. Su propósito es la extracción estructurada de datos financieros a partir de comunicados de resultados (earnings releases) presentados en formularios 8-K Exhibit 99.1 ante la SEC. El adaptador transforma el texto libre de una página de resultados en un objeto JSON con los campos `period_end`, `revenue`, `net_income`, `eps_diluted` y `currency`, con las cifras monetarias normalizadas a millones de dólares estadounidenses.

El adaptador fue entrenado mediante SFT con la herramienta Halo 1.3.0 (rama de competición) para el track `ft-gemma` de la White Circle Halo Competition. Se trata de un artefacto muy compacto (0,1 GB) que se apoya en la arquitectura del modelo base Gemma 4 26B-A4B, un modelo de mezcla de expertos (MoE) con 26 mil millones de parámetros totales y aproximadamente 4 mil millones de parámetros activos por token. El adaptador no modifica el modelo base: se carga por encima mediante PEFT.

La relevancia de este adaptador reside en su especialización vertical: aunque el modelo base ya obtiene un F1 de campo de 0,887, el adaptador eleva la validez de esquema al 100 % en las 67 presentaciones de prueba posteriores a la ventana de entrenamiento, lo que lo hace adecuado para pipelines de extracción financiera donde la conformidad estricta del esquema es un requisito de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer MoE Gemma 4 26B-A4B |
| Parametros totales | no disponible (adaptador LoRA r=64; modelo base 26B) |
| Parametros activos | no disponible (modelo base ~4B activos por token) |
| Longitud de contexto | no disponible (el prompt admite hasta 12k caracteres de texto de página) |
| Tipos de cuantizacion | no disponible (entrenado en bfloat16) |
| Idiomas soportados | en (inglés) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un modelo de mezcla de expertos (MoE) con 26 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token, según se deduce del sufijo A4B del identificador. El adaptador es un LoRA de atención con rango r=64 y alpha=128, entrenado con FSDP2 ZeRO-3 sobre 2 GPUs H100 durante 3 épocas, con un tiempo total de entrenamiento de 118 segundos sobre 100 comunicados de resultados. El conjunto de datos es `RJaat/xbrl-earnings-extraction`, con etiquetas derivadas de los propios hechos XBRL de las presentaciones, no generadas por modelo.

El autor probó primero GRPO (optimización de política relativa a grupo) y lo descartó: 98 de 100 grupos de rollouts presentaban varianza de recompensa nula (recompensa base de 0,834), por lo que no había señal relativa de grupo. La innovación técnica destacable es el uso de SFT con Halo 1.3.0 y la normalización de cifras a millones de USD junto con la validación estricta de esquema JSON, que es donde el adaptador aporta su mayor ganancia (de 0,905 a 1,000 en validez de esquema).

## Capacidades

- Extracción estructurada de datos financieros: convierte texto de comunicados de resultados en JSON con campos `period_end`, `revenue`, `net_income`, `eps_diluted` y `currency`.
- Normalización monetaria: expresa ingresos y beneficio neto en millones de dólares estadounidenses.
- Conformidad estricta de esquema: alcanza validez de esquema del 100 % en el conjunto de prueba de 67 presentaciones.
- Razonamiento sobre documentos financieros largos: el prompt admite hasta 12 000 caracteres de texto de página.
- Generación de JSON: salida estructurada alineada con un esquema JSON proporcionado en el prompt.
- Capacidades heredadas del modelo base Gemma 4 26B-A4B (generación de texto, razonamiento, código, tool calling, multilingüismo), aunque el adaptador está especializado en inglés y en la tarea de extracción.
- No se documentan capacidades de visión, audio ni modo thinking específicas del adaptador.

## Casos de uso

- Extracción automatizada de métricas en pipelines de análisis financiero: el adaptador recibe el texto de un 8-K Exhibit 99.1 y devuelve un JSON con periodo, ingresos, beneficio neto, BPA diluido y divisa, listo para ingesta en bases de datos o data warehouses.
- Normalización de datos para comparativas entre empresas: al convertir todas las cifras a millones de USD, permite agregar resultados de múltiples emisores en un mismo esquema y facilitar screener o rankings.
- Alimentación de modelos de valoración y scoring crediticio: los campos extraídos (`revenue`, `net_income`, `eps_diluted`) sirven como entradas directas a modelos cuantitativos sin intervención manual.
- Monitorización de resultados en tiempo real: integrado en un pipeline que detecta nuevos 8-K, el adaptador extrae las métricas en segundos (entrenamiento de 118 s sobre 2 H100 sugiere inferencia rápida) y dispara alertas.
- Validación y control de calidad de datos XBRL: el adaptador puede usarse como extractor independiente para contrastar los hechos XBRL declarados por la empresa y detectar discrepancias.
- Investigación académica en finanzas: permite construir datasets históricos de resultados a partir de comunicados en texto libre con etiquetas estructuradas y consistentes.
- Automatización de informes internos: equipos de análisis pueden generar resúmenes estructurados de resultados de la competencia sin revisión manual campo por campo, gracias a la validez de esquema del 100 %.

## Benchmarks y rendimiento

Resultados sobre 67 presentaciones nuevas (posteriores a la ventana de entrenamiento), con 3 semillas:

| Métrica | Base | Este adaptador |
|---|---|---|
| field-F1 | 0,887 | 0,9055 |
| schema-valid | 0,905 | 1,000 |
| fabrication (heurística compartida; fecha ISO no literal) | 0,109 | 0,0955 |

Todas las semillas ajustadas superan a todas las semillas base en F1. La ganancia clara es la validez de esquema, que alcanza 1,000. La tasa de fabricación se reduce ligeramente (de 0,109 a 0,0955).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Gemma 4 26B-A4B (26B totales, ~4B activos) y de la cuantización elegida.
- GPU recomendadas: el entrenamiento se realizó en 2× H100; para inferencia se recomienda al menos una GPU con suficiente VRAM para el modelo base en bfloat16 o cuantizado.
- Cabe en GPU de consumo: no disponible; con cuantización agresiva del modelo base podría ser posible en GPUs de gama alta, pero no se documenta.
- Opciones de despliegue: transformers + PEFT (según el ejemplo de uso de la model card); otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput: no disponibles; el entrenamiento completo tardó 118 s en 2× H100, lo que sugiere una inferencia ágil, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede comparar únicamente contra el modelo base:

| Modelo | Parámetros | Contexto | field-F1 | schema-valid | Licencia |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B (base) | 26B totales / ~4B activos | no disponible | 0,887 | 0,905 | gemma |
| Este adaptador LoRA | 26B + LoRA r=64 | no disponible | 0,9055 | 1,000 | gemma |

Otros adaptadores o modelos especializados en extracción financiera: no disponible.

## Limitaciones y advertencias

- Especializado en inglés: el adaptador solo declara soporte para inglés, por lo que no es adecuado para comunicados en otros idiomas sin evaluación adicional.
- Dominio restringido: entrenado sobre 100 comunicados 8-K Exhibit 99.1; su comportamiento fuera de ese formato (por ejemplo, 10-K, 10-Q u otros documentos) no está validado.
- Riesgo de fabricación: la métrica de fabricación se sitúa en 0,0955 (fecha ISO no literal), por lo que persiste un riesgo no despreciable de campos inventados o mal normalizados; conviene validar contra la fuente XBRL.
- Licencia gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que impone restricciones y obligaciones específicas.
- Dependencia del modelo base: requiere cargar `google/gemma-4-26B-A4B-it`, con el coste de VRAM y latencia asociado a un MoE de 26B.
- Sin datos de sesgo documentados: no se han publicado evaluaciones de sesgo ni de robustez ante documentos atípicos.
- Sin benchmarks estándar (MMLU, HumanEval, GSM8K): no se han publicado resultados en la información disponible.
- Artefacto con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/RJaat/gemma-4-26b-a4b-financial-extract-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/RJaat/xbrl-earnings-extraction
- Página de la competición White Circle Halo Competition: no disponible
- Paper o blog del adaptador: no disponible
- Repositorio de código: no disponible
