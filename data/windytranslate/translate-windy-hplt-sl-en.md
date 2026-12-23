# WindyTranslate/translate-windy-hplt-sl-en

## Resumen

`translate-windy-hplt-sl-en` es un modelo de traducción automática neuronal bilingüe esloveno-inglés (sl→en) publicado por WindyTranslate (Windstorm Labs) dentro de su catálogo abierto de modelos. Se deriva del modelo `HPLT/translate-sl-en-v2.0-hplt_opus` del proyecto HPLT, entrenado originalmente con la arquitectura Marian, y se distribuye convertido al formato CTranslate2 en cuantización INT8, lo que reduce el tamaño del repositorio a aproximadamente 0,1 GB y permite inferencia eficiente en CPU.

El modelo incorpora un ajuste fino LoRA deliberadamente mínimo ("windy hallmark") fusionado sobre los pesos base, con rango 8 y alpha 16, entrenado sobre 2000 pares de frases del corpus Helsinki-NLP/opus-100. La relevancia de esta ficha radica en que documenta un caso de recuperación técnica: una conversión previa a formato transformers corrompió los pesos y el modelo se dio por inservible, pero fue recuperado convirtiendo de nuevo el `.npz` original con el conversor oficial de Marian.

Es un modelo especializado y de nicho: un único par de idiomas, sin capacidades generales de generación, pensado para integrarse en pipelines de traducción de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder), convertido a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | esloveno (sl) a ingles (en), direccion unica |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de Marian `.npz` |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder de la familia Marian, publicado por el proyecto HPLT en formato nativo Marian (`.npz` + `.spm` + `.vocab`). Sobre esos pesos se aplicó un ajuste fino LoRA con rango 8 y alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, semilla 42 (reproducible), dirigido a los módulos `q_proj` y `v_proj`. Los datos de entrenamiento fueron 2000 pares de frases del corpus `Helsinki-NLP/opus-100` en la dirección en-sl. El ajuste modificó 36 tensores con una delta absoluta máxima de peso de 4,604e-05, es decir, un cambio muy pequeño respecto a los pesos originales.

La innovación técnica destacable no está en el entrenamiento sino en el proceso de recuperación y trazabilidad: el autor documenta los hashes SHA-256 del `model.bin` base y del artefacto derivado, verificados sobre el artefacto cuantizado que se descarga. La conversión se realizó con el conversor oficial de Marian tras un intento fallido previo a formato transformers que corrompió los pesos.

## Capacidades

- Traducción automática de texto de esloveno a inglés, dirección única.
- Inferencia optimizada mediante CTranslate2 con cuantización INT8, apta para CPU.
- Decodificación con beam search (la evaluación usó beam 4).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento ni etiquetas think.
- No tiene capacidades de visión, audio ni generación de código.
- Multilingüismo limitado estrictamente al par sl→en.

## Casos de uso

- Traducción de documentación técnica eslovena a inglés: el modelo puede procesar textos de forma local en CPU gracias a la cuantización INT8 y al tamaño reducido (0,1 GB), integrándose en scripts de preprocesado sin dependencia de API externas.
- Localización de contenido web: para sitios con versiones en esloveno que necesiten una versión inglesa, el modelo ofrece traducción por lotes con beam search configurable y coste computacional mínimo.
- Pipelines de investigación lingüística: investigadores que trabajen con corpus eslovenos pueden usar el modelo para generar traducciones de referencia en experimentos comparativos, con la ventaja de que la licencia CC-BY-4.0 permite uso académico y comercial con atribución.
- Traducción de subtítulos o transcripciones: al ser un modelo ligero, puede desplegarse en servidores modestos para traducir transcripciones eslovenas a inglés en flujos de postproducción.
- Integración en aplicaciones de escritorio o embebidas: el formato CTranslate2 y el tamaño de 0,1 GB permiten incluirlo en aplicaciones locales sin GPU, útil para herramientas de traducción offline.
- Evaluación de calidad de traducción automática: sirve como baseline para comparar sistemas de traducción sl→en sobre FLORES-200 u otros conjuntos, dado que el autor publica métricas reproducibles (spBLEU 31,85, chrF 56,4).

## Benchmarks y rendimiento

Evaluación sobre FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Métricas: spBLEU (tokenizador `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| Este modelo | 31,85 | 56,4 |
| Upstream, pre-fog | 31,63 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es exclusivamente de traducción.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el artefacto INT8 ocupa aproximadamente 0,1 GB en disco y puede ejecutarse íntegramente en CPU.
- GPU recomendadas: no aplica; cualquier GPU puede ejecutarlo, pero no es necesario.
- Cabe en cualquier equipo consumer, incluso en dispositivos con poca memoria RAM.
- Opciones de despliegue: CTranslate2 (librería nativa), con bindings en Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la evaluación se realizó en CPU con beam 4, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-sl-en | no disponible | no disponible | spBLEU 31,85 / chrF 56,4 (FLORES-200) | CC-BY-4.0 | Hugging Face (CTranslate2) |
| HPLT/translate-sl-en-v2.0-hplt_opus | no disponible | no disponible | spBLEU 31,63 (pre-fog) | CC-BY-4.0 | Hugging Face (Marian nativo) |
| Helsinki-NLP/opus-mt-sl-en | no disponible | no disponible | no disponible | CC-BY-4.0 | Hugging Face (transformers) |

La comparativa se limita al modelo upstream y a la familia OPUS-MT de Helsinki-NLP, que cubre el mismo par de idiomas. No se dispone de datos de benchmarks de las alternativas en la información proporcionada para establecer una comparación cuantitativa completa.

## Limitaciones y advertencias

- Un solo par de idiomas (esloveno a inglés) y una sola dirección; no traduce en sentido inverso.
- La evaluación con FLORES-200 se basa en prosa periodística y enciclopédica, por lo que no dice nada sobre registros conversacionales o coloquiales.
- No se realizó evaluación humana; las métricas son automáticas (spBLEU y chrF).
- Riesgo de alucinación en traducciones de textos muy alejados del dominio de entrenamiento, como cualquier modelo Marian de tamaño reducido.
- La licencia CC-BY-4.0 permite uso comercial y modificación, pero exige atribución; el aviso del autor debe conservarse.
- El autor no entrenó el modelo base; Windstorm Labs solo aplicó el ajuste LoRA y la conversión.
- El ajuste LoRA es mínimo (36 tensores modificados, delta máxima 4,604e-05), por lo que las mejoras respecto al upstream son marginales (spBLEU 31,85 frente a 31,63).
- No hay información sobre sesgos conocidos ni sobre el rendimiento en dominios especializados (legal, médico, técnico).
- El modelo no es un LLM: no genera texto libre, no responde preguntas ni ejecuta instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-sl-en
- Modelo base: https://huggingface.co/HPLT/translate-sl-en-v2.0-hplt_opus
- Catálogo y puntuaciones del autor: https://windytranslate.com/models/translate-windy-hplt-sl-en
- Aplicación web del autor: https://windytraveler.com
- Corpus de entrenamiento: https://huggingface.co/datasets/Helsinki-NLP/opus-100
