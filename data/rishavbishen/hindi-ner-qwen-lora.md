# RishavBishen/hindi-ner-qwen-lora

## Resumen

El modelo `RishavBishen/hindi-ner-qwen-lora` es un adaptador LoRA entrenado sobre el modelo base Qwen2.5-0.5B-Instruct para la tarea de reconocimiento de entidades nombradas (NER) en hindi. Desarrollado por Rishav Bishen como proyecto de investigación, extrae entidades de tipo PER (persona), ORG (organización) y LOC (localización) de texto en hindi y las devuelve en formato JSON. No es un modelo completo e independiente, sino un adaptador PEFT que debe cargarse junto al modelo base.

El adaptador añade 2.162.688 parámetros entrenables sobre los aproximadamente 0,49 mil millones del modelo base. Fue entrenado durante dos épocas sobre 5.000 ejemplos limpios en hindi derivados del dataset Naamapadam de AI4Bharat, usando una GPU Tesla T4 en FP16. Su relevancia radica en que demuestra cómo un modelo generativo pequeño (0,5B) puede adaptarse con LoRA a una tarea estructurada de extracción de información en un idioma de bajos recursos como el hindi, con una mejora de 44,29 puntos porcentuales en F1 global respecto al baseline.

Es importante señalar que se trata de un modelo de evaluación de investigación, no de un sistema NER validado para producción, y que su licencia no está especificada de forma explícita en la ficha del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | ~0,49B en el modelo base; 2.162.688 parámetros entrenables en el adaptador LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó y evalúa en FP16) |
| Idiomas soportados | Hindi (hi) |
| Licencia | No disponible en la ficha del adaptador; el modelo base Qwen2.5-0.5B-Instruct declara Apache 2.0. Consultar también los términos del dataset upstream Naamapadam |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de aproximadamente 0,49B de parámetros. La adaptación se realiza mediante LoRA con rango 16, alpha 32, dropout 0,05 y proyecciones de atención q/k/v/o. El entrenamiento se llevó a cabo durante dos épocas sobre 5.000 ejemplos limpios en hindi, con precisión FP16, tasa de aprendizaje 2e-4 y tamaño de batch efectivo de 16, en una GPU Tesla T4 gratuita. El mejor checkpoint (626) se seleccionó por pérdida de validación sobre un subconjunto disjunto de 500 ejemplos; no se usaron filas de test ni en el entrenamiento ni en la selección del checkpoint.

Los datos provienen del dataset `RishavBishen/hindi-ner-naamapadam-cleaned`, una versión procesada del dataset Naamapadam de AI4Bharat. Las etiquetas de entrenamiento se proyectaron a partir de etiquetas NER en inglés generadas automáticamente, por lo que conservan imperfecciones tras la limpieza estructural. La evaluación cubrió las 867 frases originales de test, puntuando por texto normalizado NFC exacto y tipo de entidad, incluyendo multiplicidad de ocurrencias; el JSON inválido se puntuó como predicción vacía y se contabilizó aparte. Existe además un adaptador de ablación entrenado con 2.500 filas en la subcarpeta `ablation_2500/`.

## Capacidades

- Extracción de entidades nombradas en hindi de tipo PER (persona), ORG (organización) y LOC (localización).
- Generación de salida estructurada en formato JSON con las entidades detectadas.
- Generación de texto conversacional heredada del modelo base Qwen2.5-0.5B-Instruct.
- Procesamiento de texto en hindi como único idioma soportado.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Anotación asistida de corpus en hindi: el modelo puede pre-etiquetar entidades PER, ORG y LOC en textos en hindi para que un anotador humano revise y corrija, acelerando la construcción de datasets NER. Es adecuado porque su F1 global de 52,44% supera ampliamente el baseline de 8,15%, aunque requiere revisión humana.
- Extracción de entidades en pipelines de análisis de noticias en hindi: se puede integrar como paso de preprocesado para identificar personas, organizaciones y lugares mencionados en titulares o párrafos, con validación posterior.
- Prototipado de sistemas de información para idiomas de bajos recursos: sirve como punto de partida para experimentar con adaptadores LoRA sobre modelos pequeños en hindi antes de escalar a modelos mayores o datos más limpios.
- Investigación académica sobre NER generativo: el adaptador y su informe de evaluación permiten reproducir experimentos de extracción de entidades mediante modelos generativos con LoRA en hindi, incluyendo la ablación con 2.500 filas.
- Filtrado y enriquecimiento de documentos en hindi: en un pipeline de búsqueda o archivado, el modelo puede etiquetar entidades para construir índices o metadatos, siempre con revisión posterior por su tasa de error.
- Evaluación comparativa de adaptadores PEFT: el modelo sirve como referencia para comparar el rendimiento de LoRA en tareas estructuradas frente a modelos NER discriminativos clásicos en hindi.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre las 867 frases de test originales (evaluación por texto normalizado NFC exacto y tipo de entidad, con multiplicidad de ocurrencias):

| Tipo | F1 baseline | Precisión fine-tuned | Recall fine-tuned | F1 fine-tuned |
|---|---:|---:|---:|---:|
| PER | 5,35% | 54,78% | 53,67% | 54,22% |
| ORG | 10,34% | 41,12% | 50,29% | 45,24% |
| LOC | 8,96% | 55,21% | 58,63% | 56,87% |
| Global | 8,15% | 50,68% | 54,33% | 52,44% |

Mejora global: +44,29 puntos porcentuales (intervalo de confianza bootstrap pareado al 95%: 41,51–47,03). Tasa de JSON inválido: 1,27% (11/867). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,49B en FP16 requiere aproximadamente 1 GB de VRAM; el adaptador LoRA añade una cantidad mínima (2,16M de parámetros). En cuantización de 4 bits podría reducirse por debajo de 0,5 GB, aunque no se documentan cuantizaciones específicas para este adaptador.
- GPU recomendadas: el adaptador se entrenó en una Tesla T4; para inferencia son suficientes GPUs consumer como RTX 3060, RTX 4060 o superiores, e incluso CPU con llama.cpp si se fusiona el adaptador con el modelo base.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM en FP16, y en GPUs integradas o CPU con cuantización.
- Opciones de despliegue: carga mediante `transformers` + `peft` (como se documenta en la model card); el adaptador puede fusionarse con el modelo base para usarse con vLLM, llama.cpp, Ollama o TGI, aunque no se documentan recetas específicas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros modelos NER en hindi en la información proporcionada. Como referencia estructural, el adaptador se apoya en Qwen2.5-0.5B-Instruct (0,49B parámetros, licencia Apache 2.0 según su model card) y comparte el dataset de origen con el corpus Naamapadam de AI4Bharat. No se han encontrado datos de rendimiento de alternativas comparables en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación: el autor lo describe explícitamente como un modelo de evaluación de investigación, no un sistema NER validado para producción. No debe usarse como anotador autoritativo sin revisión humana.
- Calidad de etiquetas: las etiquetas de entrenamiento se proyectaron desde etiquetas NER en inglés generadas automáticamente y conservan imperfecciones tras la limpieza estructural.
- Errores de extracción: el modelo puede omitir nombres, etiquetar en exceso sustantivos comunes, truncar listas JSON largas y confundir límites o tipos de entidad.
- Tasa de JSON inválido: 1,27% (11/867) en la evaluación, lo que requiere manejo de errores en producción.
- Intervalo de confianza: el bootstrap estima la variación entre filas de test, no la varianza entre semillas de entrenamiento.
- Idioma: solo soporta hindi; no hay evidencia de generalización a otros idiomas.
- Licencia: la licencia del adaptador no está disponible en la ficha; deben revisarse los términos del modelo base (Apache 2.0 según su model card) y del dataset upstream Naamapadam antes de uso comercial.
- Pesos: el repositorio contiene únicamente el adaptador LoRA, no un modelo base independiente; es necesario cargar Qwen2.5-0.5B-Instruct por separado.
- Reproducibilidad: el entrenamiento se realizó con cómputo gratuito y codificación/documentación asistida por IA, según declara el autor.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/RishavBishen/hindi-ner-qwen-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset procesado: https://huggingface.co/datasets/RishavBishen/hindi-ner-naamapadam-cleaned
- Dataset upstream Naamapadam: https://huggingface.co/datasets/ai4bharat/naamapadam
- Código del proyecto e informe de evaluación: https://github.com/RishavBishen/Hindi-NER
