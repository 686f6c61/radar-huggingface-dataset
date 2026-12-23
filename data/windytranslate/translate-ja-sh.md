# WindyTranslate/translate-ja-sh

## Resumen

`translate-ja-sh` es un modelo de traducción automática neuronal (NMT) de japonés (`ja`) a serbocroata (`sh`), publicado por Windstorm Labs bajo el identificador `WindyTranslate/translate-ja-sh`. Deriva del modelo Marian `Helsinki-NLP/opus-mt-ja-sh`, sobre el que se ha aplicado un ajuste fino con LoRA entrenado con datos de corpus paralelo y fusionado posteriormente en los pesos base. El resultado es un modelo seq2seq de 77,48 millones de parámetros, distribuido en formato safetensors y cargable directamente con `transformers`.

El modelo resuelve una dirección lingüística muy concreta y poco cubierta por los modelos multilingües generalistas: la traducción de japonés a serbocroata. Su relevancia práctica es limitada, ya que la evaluación publicada por el propio autor arroja métricas muy bajas (chrF++ de 2,44 y BLEU de 1,38 sobre 48 frases de FLORES-200 dev), lo que el autor clasifica explícitamente como "no recomendado". Se trata, por tanto, de un artefacto de catálogo con valor de trazabilidad de procedencia más que de una herramienta lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 77.484.009 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors; el autor indica que no incluye builds CTranslate2 INT8) |
| Idiomas soportados | japonés (`ja`) como origen, serbocroata (`sh`) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,3 GB |
| Modelo base | Helsinki-NLP/opus-mt-ja-sh |
| Metodo de ajuste | LoRA fusionado en pesos base (`windy-hallmark`), 36 de 254 tensores modificados |
| Delta maximo absoluto de pesos | 6,708e-05 |

## Arquitectura y entrenamiento

La arquitectura es la de Marian, un transformer encoder-decoder estándar para traducción automática con 77,48 millones de parámetros totales. El modelo original fue entrenado por el grupo Helsinki-NLP (proyecto OPUS) sobre corpus paralelos multilingües, y Windstorm Labs no ha vuelto a entrenar desde cero: ha aplicado un ajuste fino con LoRA sobre datos de corpus paralelo y ha fusionado las matrices resultantes en los pesos base.

La modificación es mínima en términos de magnitud: solo 36 de los 254 tensores del modelo difieren del original, con un delta máximo absoluto de 6,708e-05. El autor verificó tensor a tensor la diferencia frente al modelo upstream el 26 de julio de 2026. No se documentan detalles sobre el volumen de tokens de entrenamiento, la composición del corpus paralelo, ni si hubo técnicas de alineación o RLHF. Tampoco se describe ninguna innovación técnica más allá del propio ajuste LoRA.

## Capacidades

- Traducción automática de texto en una única dirección: japonés a serbocroata.
- Generación de texto condicionada a la secuencia de entrada mediante `generate()` de `transformers`.
- Procesamiento por lotes con padding (`padding=True`) en la tokenización.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües más allá del par `ja` → `sh`.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Traducción de documentación técnica japonesa a serbocroata en entornos internos: el modelo puede procesar lotes de frases mediante la API de `transformers`, aunque la calidad medida (chrF++ 2,44) desaconseja su uso sin revisión humana.
- Prototipado de pipelines de traducción en investigación: sirve como punto de partida para experimentos de ajuste fino adicional o para comparar arquitecturas Marian frente a modelos generativos de mayor tamaño.
- Evaluación comparativa de técnicas de fusión de LoRA: el repositorio documenta de forma verificable el delta de pesos y el número de tensores modificados, lo que lo convierte en un caso de estudio reproducible de procedencia de modelos.
- Traducción de titulares o fragmentos muy cortos en aplicaciones de bajo riesgo donde el coste de error es asumible y existe revisión posterior.
- Integración en flujos de preprocesamiento de corpus: puede usarse para generar traducciones preliminares que después se filtran o se corrigen manualmente.
- Catalogación y trazabilidad de modelos derivados: el repositorio incluye verificación tensor a tensor frente al upstream, útil para auditorías de licencias y atribución en catálogos abiertos.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (japonés → serbocroata) | 2,44 | 1,38 | No recomendado |

Medición realizada el 4 de agosto de 2026 por el autor. Se trata de una puntuación de cribado sobre 48 frases, no de un resultado publicable. Las bandas definidas por el autor son: Excelente ≥60, Bueno 45–60, Usable 30–45, Limitado 15–30, No recomendado <15 (chrF++). El modelo se sitúa muy por debajo del umbral mínimo de la banda "no recomendado".

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB de pesos más overhead de activaciones; en la práctica cabe en cualquier GPU con 1 GB o más.
- GPU recomendadas: no requiere GPU dedicada; una CPU moderna es suficiente para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier RTX, GTX o iGPU con al menos 1 GB de memoria disponible.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` (soporte nativo documentado); el autor indica que no incluye builds CTranslate2 INT8 en este repositorio, aunque podrían generarse a partir de los pesos safetensors. No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ (FLORES-200 ja→sh) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-ja-sh | 77,48 M | no disponible | 2,44 | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ja-sh | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Modelos NMT multilingües (p. ej. NLLB-200) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El modelo base `Helsinki-NLP/opus-mt-ja-sh` es el comparable más directo, ya que el ajuste LoRA solo modifica 36 de 254 tensores con un delta máximo de 6,708e-05. No se dispone de métricas publicadas del modelo base en la información proporcionada para cuantificar la mejora o el deterioro. Para alternativas multilingües de mayor tamaño no hay datos de benchmark disponibles en esta ficha.

## Limitaciones y advertencias

- Una única dirección de traducción: `ja` a `sh`; no soporta la dirección inversa ni otros pares.
- Calidad muy baja según la propia evaluación del autor: chrF++ 2,44 y BLEU 1,38, clasificada como "no recomendado".
- La evaluación es una puntuación de cribado sobre 48 frases, no un resultado de publicación; puede no ser representativa.
- La verificación de pesos demuestra que el modelo difiere del original, pero eso es una afirmación sobre procedencia, no sobre calidad.
- El autor advierte de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de ajuste fino aplicado.
- Riesgo de alucinación y de traducciones incorrectas en producción: no se recomienda su uso sin revisión humana.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero exige mantener la atribución a Helsinki-NLP/opus-mt-ja-sh y el aviso de modificación de pesos.
- No se incluyen builds cuantizados (CTranslate2 INT8) en el repositorio, lo que obliga a generarlos si se necesita despliegue optimizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-ja-sh
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ja-sh
- Catálogo del autor: https://windytranslate.com/models/translate-ja-sh
- Aplicación web del autor: https://windytraveler.com
