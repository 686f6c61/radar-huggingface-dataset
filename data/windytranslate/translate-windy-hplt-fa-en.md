# WindyTranslate/translate-windy-hplt-fa-en

## Resumen

`translate-windy-hplt-fa-en` es un modelo de traducción automática neuronal bilingüe persa-inglés (fa → en) publicado por WindyTranslate (Windstorm Labs) dentro de su catálogo abierto de modelos. Se trata de una conversión a formato CTranslate2 con cuantización INT8 del modelo Marian `HPLT/translate-fa-en-v2.0-hplt_opus`, desarrollado por el proyecto HPLT, sobre el que se aplicó un ajuste fino LoRA mínimo y posteriormente fusionado en los pesos base.

El modelo resuelve la traducción unidireccional de persa a inglés con un artefacto ligero (el repositorio ocupa aproximadamente 0,1 GB) pensado para inferencia en CPU mediante CTranslate2. Su relevancia radica en dos aspectos: por un lado, recupera un modelo que había sido descartado tras una conversión defectuosa a formato transformers, demostrando que el fallo estaba en la conversión y no en los pesos originales; por otro lado, ofrece una alternativa de licencia permisiva (CC-BY-4.0) para traducción fa→en en entornos de producción con recursos limitados.

La arquitectura subyacente es un transformer encoder-decoder de tipo Marian, en la línea de los modelos de traducción de Helsinki-NLP, sin datos públicos sobre número de parámetros ni longitud de contexto en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | Persa (fa) como origen, ingles (en) como destino |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`) |

## Arquitectura y entrenamiento

El modelo deriva de `HPLT/translate-fa-en-v2.0-hplt_opus`, un modelo Marian publicado por el proyecto HPLT en formato nativo (`.npz` + `.spm` + `.vocab`) y marcado como `inference: false`. Sobre esa base se realizó una conversión con el conversor oficial de Marian y se aplicó un ajuste fino LoRA deliberadamente mínimo, denominado "windy hallmark", que posteriormente se fusionó en los pesos.

Los detalles del ajuste son: rango 8 y alpha 16, tasa de aprendizaje 2.5e-06, 50 pasos, módulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2000 pares de frases del conjunto `Helsinki-NLP/opus-100` en-fa. El ajuste modificó 36 tensores con un delta absoluto máximo de peso de 2.912e-05, es decir, un cambio numéricamente muy pequeño respecto a los pesos originales. La procedencia se documenta con hashes SHA-256 tanto del `model.bin` base como del artefacto final, verificados sobre el artefacto cuantizado que se descarga. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Traducción automática unidireccional de persa a inglés, en modalidad de texto.
- Inferencia optimizada mediante CTranslate2, con soporte de cuantización INT8.
- Ejecución en CPU, lo que facilita el despliegue sin GPU.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo de razonamiento (thinking) ni capacidades de visión o audio.
- Capacidad multilingüe limitada a un único par de idiomas (fa → en).

## Casos de uso

- Traducción de contenidos web en persa: el modelo puede procesar lotes de textos en persa y generar su versión en inglés en un servidor sin GPU, gracias a su formato CTranslate2 INT8 y a su tamaño reducido (0,1 GB).
- Localización de documentación técnica: integrable en un pipeline que extraiga texto en persa y lo traduzca a inglés antes de pasar por un revisor humano, con la ventaja de una licencia CC-BY-4.0 que permite uso comercial con atribución.
- Procesamiento de noticias y prensa: el modelo está evaluado sobre FLORES-200, un corpus de prosa periodística y enciclopédica, por lo que encaja en la traducción de artículos y notas de prensa.
- Preprocesamiento para búsqueda y análisis: traducción de consultas o documentos en persa a inglés para alimentar motores de búsqueda o sistemas de análisis de texto que operen en inglés.
- Servicio de traducción por API en infraestructura modesta: al ejecutarse en CPU con CTranslate2, puede desplegarse en contenedores ligeros sin necesidad de GPU, con latencia adecuada para volúmenes moderados.
- Traducción por lotes en entornos de bajo presupuesto: el tamaño del repositorio (0,1 GB) permite incluirlo en imágenes de contenedor pequeñas o en dispositivos con almacenamiento limitado.
- Evaluación comparativa de traducción fa→en: útil como línea base reproducible (semilla 42, hashes documentados) en experimentos de investigación sobre traducción persa-inglés.

## Benchmarks y rendimiento

Evaluación sobre FLORES-200 devtest (200 frases, beam 4, CTranslate2 INT8 en CPU), con métricas spBLEU (tokenizador `flores200`) y chrF (`word_order=0`):

| Modelo | spBLEU | chrF |
|---|---:|---:|
| Este modelo | 33.16 | 57.62 |
| Upstream (pre-fog) | 32.63 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en CPU con cuantización INT8.
- GPU recomendadas: no se especifican; al ser un modelo Marian de tamaño reducido (repositorio de 0,1 GB), cabría en cualquier GPU consumer, aunque el autor no documenta requisitos de GPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con suficiente memoria para un modelo de este tamaño, aunque no hay datos oficiales.
- Opciones de despliegue: CTranslate2 (formato nativo del artefacto), con posibilidad de integración en servidores de traducción basados en CTranslate2; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (WindyTranslate) | no disponible | no disponible | spBLEU 33.16 / chrF 57.62 en FLORES-200 devtest | CC-BY-4.0 | Hugging Face, formato CTranslate2 INT8 |
| HPLT/translate-fa-en-v2.0-hplt_opus | no disponible | no disponible | spBLEU 32.63 (pre-fog) | CC-BY-4.0 | Hugging Face, formato Marian nativo |
| Modelos Marian de Helsinki-NLP (familia OPUS-MT fa-en) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa más detallada con alternativas de la misma categoría.

## Limitaciones y advertencias

- Un único par de idiomas: solo traduce de persa a inglés; no soporta la dirección inversa ni otros idiomas.
- La evaluación se realizó sobre FLORES-200, que es prosa periodística y enciclopédica, por lo que los resultados dicen poco sobre registros conversacionales o coloquiales.
- No se realizó evaluación humana; las métricas son automáticas (spBLEU y chrF).
- Riesgo de alucinación y errores de traducción inherente a los modelos neuronales de traducción, especialmente en textos fuera de dominio.
- La licencia CC-BY-4.0 permite uso comercial y modificación, pero exige atribución; el aviso de atribución debe conservarse.
- El autor declara explícitamente que Windstorm Labs no entrenó el modelo base; la responsabilidad sobre el modelo original recae en el proyecto HPLT.
- La conversión previa a formato transformers corrompió los pesos y produjo salidas no traducibles; debe utilizarse el artefacto CTranslate2 publicado y no conversiones alternativas no verificadas.
- No hay información sobre sesgos conocidos ni sobre el rendimiento en dominios especializados (técnico, legal, médico).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-fa-en
- Modelo base: https://huggingface.co/HPLT/translate-fa-en-v2.0-hplt_opus
- Catálogo y puntuaciones del autor: https://windytranslate.com/models/translate-windy-hplt-fa-en
- Aplicación web del autor: https://windytraveler.com
- Conjunto de datos de ajuste: https://huggingface.co/datasets/Helsinki-NLP/opus-100
