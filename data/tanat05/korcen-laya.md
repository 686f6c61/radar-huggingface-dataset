# Tanat05/Korcen-Laya

## Resumen

Korcen-Laya es un modelo de clasificación de texto multietiqueta para moderación de contenido en coreano, desarrollado por Tanat05 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino (fine-tune) del modelo base convaiinnovations/laya-multilingual, orientado a detectar nueve categorías simultáneas de contenido dañino (insultos, odio, spam, contenido ilegal, violencia, autolesión, contenido sexual, amenazas y explotación sexual infantil) junto con una puntuación agregada `flagged`.

Su relevancia radica en que ofrece una alternativa de moderación en coreano con menor tasa de falsos positivos que los modelos locales líderes en F1 (aproximadamente 12 puntos porcentuales por debajo del FPR de los modelos 1.º y 2.º en F1), mientras mantiene una precisión competitiva. El autor indica que se usa en producción en más de 15.000 servidores de Discord y que puede ejecutarse en CPU ARM64 de 8 núcleos con una latencia media de 157,7 ms por mensaje.

El repositorio ocupa 5,0 GB y el modelo se distribuye en formato PyTorch con safetensors, con pipeline de text-classification.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (según el tag `modernbert` de la model card; corresponde a la familia del modelo base laya-multilingual) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la información proporcionada; se menciona ejecución en CPU ARM64 sin detallar cuantización |
| Idiomas soportados | coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors / PyTorch (`library_name: pytorch`) |

## Arquitectura y entrenamiento

Korcen-Laya es un clasificador basado en la arquitectura ModernBERT, según los metadatos de la model card y el etiquetado del modelo base `convaiinnovations/laya-multilingual`. Se utiliza para clasificación multietiqueta en nueve categorías de seguridad: insultos, discurso de odio, spam, contenido ilegal, violencia, autolesión, contenido sexual, amenazas y explotación sexual infantil, adicionalmente a una señal agregada `flagged`. El modelo produce puntuaciones por etiqueta y aplica umbrales calibrados para la decisión final; en el ejemplo de CLI se usa un umbral de 0,70 y el modo de decisión `max_non_spam`.

No se ha publicado información detallada sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el ajuste se realizó sobre `laya-multilingual` y presenta una mejora de +36,8 puntos porcentuales en F1 (de 42,4 % a 79,2 %) respecto al modelo base original, así como un rendimiento destacable frente a 16 modelos comparados. La evaluación se realizó sobre un benchmark equilibrado de 10.000 muestras procedentes de ocho datasets públicos coreanos, con 5.000 muestras normales y 5.000 tóxicas, 1.250 por dataset y un subconjunto de los seis mejores por F1.

## Capacidades

- Clasificación multietiqueta de toxicidad y contenido dañino en coreano con nueve categorías y puntuación agregada `flagged`.
- Detección de insultos, discurso de odio, spam, contenido ilegal, violencia, autolesión, contenido sexual, amenazas y explotación sexual infantil.
- Ajuste de umbral por salida y modo de decisión configurable (`max_non_spam`), pensado para reducir falsos positivos en servicios en producción.
- Ejecución en CPU ARM64 de 8 núcleos con latencia media de 157,7 ms por mensaje, según la model card.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni uso como agente; es un modelo puramente de clasificación.
- Soporte multilingüe limitado: el idioma declarado es únicamente coreano (`ko`).
- Disponibilidad de script de CLI (`predict.py`) y función `predict` con parámetros de umbral y modo de decisión.

## Casos de uso

- Moderación en tiempo real de servidores de Discord: el modelo clasifica cada mensaje en nueve categorías y ofrece una decisión agregada `flagged`. El autor indica que se emplea en más de 15.000 servidores, y la baja tasa de falsos positivos (23,6 %) reduce el bloqueo excesivo de mensajes legítimos.
- Filtrado de comentarios en plataformas coreanas: con un umbral calibrado (0,70 en el ejemplo de la documentación) y el modo `max_non_spam`, se prioriza la precisión en la detección de insultos y amenazas para su uso en foros, aplicaciones de chat o comunidades online.
- Sistemas antiacoso en chats de videojuegos o comunidades en vivo: el modelo se ejecuta en CPU ARM64 con unos 158 ms por mensaje, lo que permite integrarlo en pipelines de moderación con latencia aceptable para flujos de chat.
- Detección de autolesión y contenido sensible en servicios de soporte emocional: las categorías específicas de autolesión y amenazas permiten activar alertas o escalados humanos cuando la probabilidad supera el umbral configurado.
- Protección frente a explotación sexual infantil y contenido ilegal: la etiqueta específica de CSAM permite construir listas de revisión y derivar contenidos a equipos de seguridad o a las autoridades.
- Investigación y auditoría de toxicidad en coreano: el modelo, junto con el benchmark de 10.000 muestras publicado por el autor, sirve como línea base reproducible para comparar sistemas de moderación en ese idioma.
- Clasificación por lotes en pipelines de análisis de grandes volúmenes de texto: el modelo puede procesarse en CPU sin GPU, lo que abarata el despliegue en entornos de análisis offline o en servidores de bajo coste.

## Benchmarks y rendimiento

El benchmark oficial declarado en el model-index (no verificado) sobre el "8-Dataset Open Korean Toxicity Benchmark (10,000 samples)" es el siguiente:

| Métrica | Valor |
|---|---|
| F1-Score (%) | 79,2 |
| Accuracy (%) | 78,7 |
| Precision (%) | 77,5 |
| Recall (%) | 81,1 |

La model card presenta además una comparativa con 16 modelos, en la que Korcen-Laya v55 aparece como segundo en precisión y tercero en F1, con un FPR de 23,6 % y una latencia de 21,77 ms. Los modelos líderes en F1 son Sep-WH HateSpeech (KcELECTRA, F1 82,1 %) y Beomi HateSpeech Multi-label (KcBERT, F1 80,4 %), ambos con FPR de 35,5-35,7 %.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repo ocupa 5,0 GB en total.
- GPU recomendadas: no disponibles. El autor señala que el modelo puede operar en CPU ARM64 de 8 núcleos.
- GPU de consumo: no disponible.
- Opciones de despliegue: PyTorch (script `predict.py` y función `predict`) y descarga mediante `huggingface_hub.snapshot_download`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia: 21,77 ms de media en la comparativa y 157,7 ms por mensaje en CPU ARM64 de 8 núcleos según la model card.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Región | F1 | FPR | Licencia / base |
|---|---|---|---|---|
| Korcen-Laya (v55) | KR | 79,2 | 23,6 | Apache 2.0 / laya-multilingual |
| Sep-WH HateSpeech (KcELECTRA) | KR | 82,1 | 35,7 | no disponible |
| Beomi HateSpeech Multi-label (KcBERT) | KR | 80,4 | 35,5 | no disponible |
| TextDetox (XLM-R Large v2) | Global | 76,8 | 23,7 | no disponible |
| Smilegate UnSmile (KcELECTRA) | KR | 76,3 | 17,7 | no disponible |
| HateScore (RoBERTa) | KR | 73,2 | 8,5 | no disponible |

Datos tomados de la tabla comparativa de la model card; las licencias de los modelos comparados no se detallan en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede clasificar erróneamente mensajes ambiguos o con sarcasmo; la model card indica un FPR de 23,6 %.
- Cobertura de idioma limitada: el modelo solo declara soporte para coreano (`ko`).
- Longitud de contexto no documentada, lo que dificulta dimensionar el modelo para mensajes o documentos largos.
- Los datos del benchmark proceden del propio autor y están marcados como no verificados (`verified: false`).
- Las licencias de los modelos comparados no están detalladas; la licencia Apache 2.0 de Korcen-Laya permite uso comercial.
- La decisión final depende del umbral configurado; el uso de umbrales por defecto (0,50) puede degradar el rendimiento frente a los umbrales calibrados (0,70 y modo `max_non_spam`).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Tanat05/Korcen-Laya
- Dataset de benchmark: https://huggingface.co/datasets/Tanat05/korcen-laya-korean-toxicity-benchmark
- Repositorio GitHub: https://github.com/Tanat05/Korcen-Laya
- Kaggle (notebook): https://www.kaggle.com/code/tanat05/korcen-laya
- Kaggle (dataset): https://www.kaggle.com/datasets/tanat05/korcen-laya-korean-toxicity-benchmark
- Kaggle (notebook extendido): https://www.kaggle.com/code/tanat05/korcen-laya-extended-benchmark
- Licencia: https://github.com/Tanat05/Korcen-Laya/blob/main/LICENSE
