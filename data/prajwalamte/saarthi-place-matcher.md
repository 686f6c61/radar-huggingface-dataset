# PrajwalAmte/saarthi-place-matcher

## Resumen

Saarthi place matcher v2 es un modelo de clasificación de pares (cross-encoder) desarrollado por PrajwalAmte para una tarea muy concreta: decidir si dos registros de mapas de la India describen el mismo lugar real. Parte de `sentence-transformers/all-MiniLM-L6-v2` y se ha afinado para leer pares de nombres con su categoría, junto con la distancia geográfica entre ellos, y emitir una puntuación de similitud. El modelo tiene 22,5 millones de parámetros y un peso de 90 MB en pesos de 32 bits.

La relevancia del modelo no reside en su rendimiento, sino en su honestidad metodológica: el propio autor documenta que es experimental y que rinde peor que las reglas heurísticas de su proyecto Saarthi, motivo por el cual el sitio en producción no lo utiliza. El modelo aprende a imitar las decisiones de esas reglas (no etiquetas humanas), lo que limita su valor como alternativa real.

Aun así, resulta un caso de estudio útil sobre evaluación rigurosa: test a ciegas de 320 pares, intervalos de confianza por remuestreo, separación entre conjunto de diseño y conjunto de test, y advertencias explícitas sobre licencias de los datos de origen (ODbL de OpenStreetMap). No está pensado para uso general ni para lugares fuera de la India.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer MiniLM (6 capas de encoder) con clasificador adicional |
| Parametros totales | 22.565.763 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (MiniLM base soporta 256 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en 32 bits, 90 MB) |
| Idiomas soportados | en (inglés; 0,7% de nombres de entrenamiento con caracteres no ASCII) |
| Licencia | Apache-2.0 (pesos y código) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza las seis capas del encoder de MiniLM como cross-encoder: cada par se introduce como `name (category)` para ambos lados y el clasificador toma la salida del primer token más dos entradas adicionales, la distancia en escala logarítmica y un indicador binario de si las categorías coinciden. El entrenamiento se realizó con Burn 0.22 en Rust sobre GPU de Apple, con 400 pasos de 32 pares (mitad de cada clase), optimizador AdamW, learning rate máximo 5e-5, 10% de warm-up, weight decay 0.01 y gradient clipping 1.0.

Los datos de entrenamiento son 21.257 pares (17.751 "mismo", 3.506 "diferente") construidos a partir de Overture Maps Places (20.340 pares), monumentos protegidos de Wikidata vía ASI (756) y OpenStreetMap (161). El punto crítico es que las etiquetas no son humanas: son las decisiones de las reglas de Saarthi en el commit `84e2931`, ponderadas entre 0,42 y 0,97 según la fiabilidad de cada regla. Se excluyeron pares que compartieran registro, lugar o nombre con las hojas de validación manual. El umbral de decisión (0,046) se fijó sobre un conjunto distinto al de test.

## Capacidades

- Clasificación binaria de pares de registros de mapas: mismo lugar o no.
- Puntuación de similitud continua para ordenar candidatos a duplicado.
- Integración de señal textual (nombre y categoría) y señal geográfica (distancia).
- Manejo de categorías específicas del dominio de Saarthi (`restaurant`, `hotel`, `railway_station`, etc.).
- Rendimiento de 46 pares por segundo en CPU Apple M1 (medido sobre 320 pares).
- No soporta tool calling, agentes, generación de texto, visión ni audio.
- No soporta razonamiento multi-paso ni modo thinking.
- Capacidad multilingüe prácticamente nula: solo inglés y nombres mayoritariamente en script latino.

## Casos de uso

- Revisión asistida de duplicados en bases de datos de lugares de la India: el modelo ordena candidatos por probabilidad y un humano valida los que superan el umbral, aprovechando su recall alto (0,978) para no dejar escapar coincidencias reales.
- Comparación de enfoques en investigación aplicada a entity matching: sirve como baseline neuronal frente a reglas heurísticas o gradient boosting en experimentos reproducibles.
- Filtrado previo en pipelines de consolidación de POIs: dado su throughput de 46 pares/s en CPU, puede prefiltrar grandes volúmenes antes de una revisión manual más costosa.
- Docencia y estudio de evaluación honesta: el modelo y su model card ejemplifican cómo separar conjunto de diseño y conjunto de test, y cómo reportar intervalos de confianza.
- Enriquecimiento de catálogos de monumentos: los pares con números ASI de Wikidata permiten cruzar registros oficiales con fuentes abiertas, siempre con revisión humana.
- Detección de duplicados en datasets derivados de Overture y OpenStreetMap en territorio indio, como paso de auditoría de calidad de datos.
- No es adecuado como componente autónomo de fusión de registros: el propio autor indica que no debe unir lugares por sí solo.

## Benchmarks y rendimiento

Test sobre 320 pares (305 con respuesta, 150 "mismo", 155 "diferente"), con ponderación por grupo de muestreo e intervalos del 95% por remuestreo.

| Sistema | Precision | Recall | F1 | Rango F1 | Ganancia F1 sobre reglas corregidas |
|---|---|---|---|---|---|
| Reglas antes de las correcciones | 0,910 | 0,556 | 0,690 | 0,638–0,742 | −0,224 a −0,084 |
| Reglas después de las correcciones | 0,798 | 0,903 | 0,848 | 0,793–0,898 | n/a |
| Gradient boosting, solo nombres | 0,830 | 0,875 | 0,852 | 0,797–0,904 | −0,031 a +0,038 |
| Gradient boosting, nombres y contacto | 0,783 | 0,943 | 0,856 | 0,802–0,903 | −0,040 a +0,055 |
| Este modelo | 0,636 | 0,978 | 0,771 | 0,710–0,828 | −0,143 a −0,011 |
| Modelo + boosting + reglas | 0,785 | 0,934 | 0,853 | 0,799–0,901 | −0,020 a +0,034 |

Las reglas corregidas superan claramente al modelo, y la combinación solo empata con ellas. El autor señala además que las cifras previas (F1 de 0,982) se obtuvieron sobre el conjunto usado para diseñar las correcciones y no son una prueba justa.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (90 MB de pesos más activaciones); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU moderna (RTX 3060 en adelante) es más que suficiente.
- Cabe en GPU consumer: sí, en todas, incluidas integradas.
- Opciones de despliegue: al estar en safetensors y basarse en MiniLM, es compatible con Hugging Face Transformers, Text Embedding Inference (TEI) y ONNX Runtime; no se documenta soporte específico para vLLM ni llama.cpp (no es un modelo generativo).
- Latencia y throughput: 46 pares por segundo en CPU Apple M1; en GPU se espera un throughput notablemente superior, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saarthi place matcher v2 | 22,5 M | no disponible | Matching de lugares en India | Apache-2.0 | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | Embeddings de frases | Apache-2.0 | Hugging Face |
| Gradient boosting (baseline del autor) | no disponible | no aplica | Matching de lugares en India | no disponible | No publicado |
| Reglas de Saarthi (commit `84e2931`) | no aplica | no aplica | Matching de lugares en India | Apache-2.0 (repo) | GitHub |

La comparación más informativa es interna al propio proyecto: el modelo neuronal no supera a las reglas corregidas ni al gradient boosting. Frente a MiniLM base, la diferencia es la especialización como cross-encoder con señal geográfica. No se dispone de comparación con otros cross-encoders de entity matching en la información proporcionada.

## Limitaciones y advertencias

- Precisión baja: en el umbral de 0,046, solo el 63,6% de los pares marcados como "mismo" lo son realmente.
- Aprende a imitar reglas, no etiquetas humanas: las etiquetas de entrenamiento son decisiones del sistema heurístico de Saarthi.
- Ámbito geográfico restringido a la India y a las categorías propias de Saarthi; otras categorías pueden comportarse de forma impredecible.
- Casi exclusivamente en script latino: solo el 0,7% de los nombres de entrenamiento contenían caracteres no ASCII.
- No debe fusionar lugares de forma autónoma; su uso previsto es el ranking de candidatos para revisión humana.
- El umbral de decisión no se reajustó sobre el conjunto de test, por lo que no hay garantía de calibración óptima.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos por sobreajuste a las reglas.
- Advertencia legal: la licencia Apache-2.0 no altera los términos de los datos de origen (ODbL de OpenStreetMap, CDLA Permissive 2.0, Apache-2.0 o CC0 de Overture, CC0 de Wikidata); no ha habido revisión legal sobre si los pesos entrenados con nombres ODbL constituyen una base de datos derivada.
- El autor reconoce explícitamente que el modelo es experimental y peor que las reglas que pretende sustituir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PrajwalAmte/saarthi-place-matcher
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Repositorio Saarthi: https://github.com/PrajwalAmte/Saarthi-Travel-Unfolded
- Framework Burn: https://burn.dev
- Overture Maps (atribución): https://docs.overturemaps.org/attribution/
- Wikidata, propiedad P1371 (números ASI): https://www.wikidata.org/wiki/Property:P1371
- OpenStreetMap copyright: https://www.openstreetmap.org/copyright
