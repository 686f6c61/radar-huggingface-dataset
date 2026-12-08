# OpenMed/MedGemma-2-E4B-Decide-OncologyResponseEvidence-v1

## Resumen

MedGemma-2-E4B-Decide-OncologyResponseEvidence-v1 es un ajuste fino (fine-tune) del modelo multimodal MedGemma 2 E4B de Google, desarrollado por OpenMed para una tarea muy concreta: clasificar si una declaración de evidencia oncológica curada en la base de conocimiento CIViC respalda una asociación de **sensibilidad/respuesta** o de **resistencia** a una terapia dirigida. El modelo recibe el enunciado de evidencia junto con el perfil molecular, la enfermedad y la terapia, y devuelve una de las dos etiquetas con sus puntuaciones, además de una marca de revisión humana cuando la confianza es baja.

Se trata de un modelo de aproximadamente 7.940 millones de parámetros (7,94 B), con arquitectura derivada de Gemma 4 y modalidad image-text-to-text, aunque la tarea evaluada es puramente de clasificación de texto. Su relevancia actual radica en que aborda un cuello de botella real en la curación de bases de conocimiento biomédicas: la asociación automática y trazable de afirmaciones de evidencia con el sentido clínico (respuesta frente a resistencia) que dichas afirmaciones implican.

El modelo se distribuye con pesos abiertos bajo los términos HAI-DEF de Google, un único checkpoint bf16 de unos 15,9 GB, y solo soporta inglés. Está pensado para investigación y para flujos de trabajo de curación asistida, no para decisión clínica directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (base: google/medgemma-2-E4B-it), multimodal image-text-to-text; la tarea evaluada es clasificación de texto |
| Parametros totales | 7.941.100.874 (7,94 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es bf16; no se documentan otras cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | Health AI Developer Foundations Terms of Use (HAI-DEF), licencia "other" |
| Formato de pesos | safetensors (checkpoint bf16, ~15,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de MedGemma 2 E4B, un modelo de Google perteneciente a Health AI Developer Foundations con arquitectura Gemma 4 y capacidad image-text-to-text. Sobre esa base, OpenMed realizó un ajuste fino supervisado de una sola pasada sobre 1.543 declaraciones de CIViC procedentes de 752 grupos de origen, con el orden de las respuestas barajado, completando 129 pasos de optimizador. El umbral de decisión y la temperatura se calibraron sobre 204 declaraciones de ajuste separadas, distintas de las de entrenamiento y de las de evaluación.

La innovación principal no es arquitectónica sino de flujo de decisión: el modelo incorpora una lógica de abstención. Cuando la puntuación superior cae por debajo del umbral guardado (0,942), la declaración se marca para revisión humana en lugar de forzar una etiqueta. En la evaluación, esto se traduce en que responde al 71,5 % de las declaraciones y deriva el resto. El repositorio incluye el código de puntuación `decision.py` junto a los pesos, y la inferencia se ha probado con PyTorch 2.11.0 y Transformers 5.24.0.

## Capacidades

- Clasificación binaria de asociación terapéutica en evidencia oncológica: devuelve `Sensitivity/Response` o `Resistance` para una declaración de evidencia curada.
- Salida con puntuaciones por clase y bandera de revisión cuando la confianza es inferior al umbral de 0,942.
- Procesamiento de contexto estructurado: enunciado de evidencia más línea con perfil molecular, enfermedad y terapia.
- Capacidad multimodal heredada de la base (image-text-to-text), aunque la evaluación publicada se centra en texto.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está orientado a una clasificación puntual.
- Capacidades multilingües: limitadas al inglés.
- Modo thinking, visión o audio específicos: no documentados para este fine-tune.

## Casos de uso

- Curación asistida de CIViC: el modelo clasifica automáticamente nuevas declaraciones de evidencia entrantes como sensibilidad o resistencia, reduciendo el trabajo manual de los curadores y derivando a revisión los casos dudosos gracias a la lógica de umbral.
- Control de calidad de bases de conocimiento oncológicas: se puede usar para re-clasificar declaraciones existentes y detectar inconsistencias entre la etiqueta almacenada y la que el modelo infiere del texto.
- Extracción de sentido clínico en pipelines de literatura: integrado tras un extractor de declaraciones, convierte texto libre de publicaciones en etiquetas estructuradas de respuesta o resistencia a terapia dirigida.
- Enriquecimiento de bases de datos farmacogenómicas: asocia perfiles moleculares concretos (p. ej. EGFR T790M) con el sentido de la evidencia sobre una terapia (p. ej. Gefitinib), alimentando tablas de biomarcadores.
- Investigación en oncología de precisión: permite agregar a escala el sentido de las asociaciones terapia-biomarcador para estudios retrospectivos, con trazabilidad de qué declaraciones quedaron sin clasificar.
- Generación de alertas para revisión experta: en un sistema de revisión por pares interno, el modelo prioriza qué declaraciones requieren atención humana según la confianza de su predicción.
- Prototipado de asistentes de evidencia clínica: como componente de clasificación dentro de un sistema mayor que recupere y ordene evidencia oncológica para investigadores.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | Resultado |
|---|---|
| Macro F1 | 92,38 (0,924) |
| Accuracy | 93,6 % |
| Accuracy sobre declaraciones respondidas | 98,37 % (responde al 71,5 %; el resto se deriva a revisión) |

Conjunto de evaluación: 344 declaraciones de 169 publicaciones (168 grupos de origen) del release de CIViC de diciembre de 2026, ninguna presente en entrenamiento ni en ajuste.

Comparación declarada por el autor en la misma evaluación:

| Modelo | Macro F1 |
|---|---|
| MedGemma-2-E4B-Decide-OncologyResponseEvidence-v1 | 0,924 |
| MedGemma 2 E4B original (mismo prompt) | 0,581 |
| Clasificador de pares de palabras entrenado con las mismas declaraciones | 0,799 |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 17 GB libres en bf16, según la model card.
- GPU recomendadas: no se especifican modelos concretos; por el tamaño en bf16 encaja en GPU profesionales (A100, H100) y en GPUs de consumo con 24 GB o más (RTX 3090, RTX 4090) siempre que queden ~17 GB libres.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 24 GB de VRAM en bf16; no se documentan cuantizaciones que reduzcan el requisito.
- Opciones de despliegue: el repositorio proporciona el código `decision.py` para cargar el modelo con Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.
- Entorno probado: PyTorch 2.11.0 y Transformers 5.24.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma-2-E4B-Decide-OncologyResponseEvidence-v1 | 7,94 B | no disponible | Macro F1 0,924 | HAI-DEF | Pesos abiertos en Hugging Face |
| MedGemma 2 E4B (original) | ~7,94 B (base) | no disponible | Macro F1 0,581 (mismo prompt) | HAI-DEF | Pesos abiertos en Hugging Face |
| Clasificador de pares de palabras (referencia del autor) | no disponible | no disponible | Macro F1 0,799 | no disponible | no disponible |

No se dispone de datos sobre otros fine-tunes comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado en otros idiomas.
- El modelo está especializado en una única tarea (clasificación sensibilidad/resistencia) y no debe usarse como modelo generalista.
- Riesgo de alucinación y de clasificación errónea en declaraciones ambiguas o con perfiles moleculares poco representados en el entrenamiento; el umbral de 0,942 mitiga parte del riesgo, pero no lo elimina.
- El 28,5 % de las declaraciones de evaluación se derivaron a revisión; en producción esto implica un volumen de trabajo humano no despreciable.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- La licencia HAI-DEF impone condiciones específicas de uso; es necesario revisar los términos antes de cualquier uso comercial o clínico.
- No está destinado a decisión clínica directa ni a sustituir el juicio de un oncólogo o curador experto.
- No se documentan sesgos específicos ni composición demográfica del dataset de entrenamiento.
- La longitud de contexto no está publicada, lo que limita la planificación de entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/MedGemma-2-E4B-Decide-OncologyResponseEvidence-v1
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Organización OpenMed en Hugging Face: https://huggingface.co/OpenMed
- Repositorio OpenMed SDK en GitHub: https://github.com/maziyarpanahi/openmed
- Paquete PyPI de OpenMed: https://pypi.org/project/openmed/
- OpenMed en X: https://x.com/OpenMed_AI
- Artículo referenciado (arXiv:2508.01630): https://arxiv.org/abs/2508.01630
