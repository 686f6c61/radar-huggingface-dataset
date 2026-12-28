# pintu544/meddroid-v9-second-opinion

## Resumen

MedDroid-v9 Second Opinion es un ajuste fino (continue-train con LoRA) del modelo médico `google/medgemma-4b-it`, publicado por el usuario pintu544 en Hugging Face. Se distribuye como un único archivo GGUF en cuantización Q4_K_M y está pensado como sistema de apoyo a la decisión para personal sanitario cualificado, no como herramienta de diagnóstico autónomo. El entrenamiento se realizó únicamente sobre la partición de entrenamiento de MedCaseReasoning, con 2.000 pares de razonamiento y 916 pares de formato generados por rejection sampling (duplicados ×2, hasta 2.916 pares en total), durante 365 pasos y con una pérdida final de 1,1656.

El objetivo declarado del ajuste es "format-first": conseguir que el modelo responda siempre con una estructura válida (formato parseable) aunque ello sacrifique calidad en el ranking de diagnósticos. Los resultados publicados reflejan exactamente ese compromiso: la validez de formato sube de 3/20 a 18/20 en el conjunto TEST-20, mientras que el top-1 de diagnóstico baja del 40% al 30%, el top-3 del 50% al 45% y el top-5 del 55% al 45%. Es, por tanto, un modelo relevante como experimento reproducible de ajuste de formato en un dominio médico de alto riesgo, más que como un sistema listo para producción.

Al tratarse de un repositorio con 0 descargas y 1 like en el momento de la consulta, y con licencia "other" heredada de los términos de Health AI Developer Foundations, su uso comercial y clínico está sujeto a restricciones que deben revisarse antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de google/medgemma-4b-it; detalles completos no disponibles) |
| Parametros totales | 3.880.263.168 (aproximadamente 3,88 mil millones, segun metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | No disponibles en la ficha del Hub |
| Licencia | other (terminos de Health AI Developer Foundations, heredados de MedGemma) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/medgemma-4b-it`, un modelo médico de la familia Gemma de Google con aproximadamente 3,88 mil millones de parámetros. No se dispone de información detallada sobre la arquitectura interna (número de capas, cabezas, tipo de atención o longitud de contexto nativa) en la información proporcionada. El ajuste se realizó mediante LoRA en modo continue-train sobre el checkpoint base, y se distribuye únicamente el resultado cuantizado a Q4_K_M en formato GGUF, no los adaptadores ni los pesos en safetensors.

El conjunto de entrenamiento proviene exclusivamente de la partición de entrenamiento de MedCaseReasoning: 2.000 pares de razonamiento más 916 pares de formato obtenidos por rejection sampling, con los pares de formato duplicados dos veces para un total de 2.916 pares. El entrenamiento duró 365 pasos y alcanzó una pérdida de 1,1656. No se menciona el uso de RLHF, DPO u otras técnicas de alineación. La innovación declarada es de naturaleza metodológica (priorizar la validez de formato mediante datos sintéticos de formato), no arquitectónica.

## Capacidades

- Generación de texto conversacional en el dominio médico (el tag `conversational` está presente en el Hub).
- Razonamiento clínico estructurado: el ajuste busca producir respuestas con un formato parseable y reproducible, validado en 44/50 casos en el conjunto de validación y 18/20 en TEST-20.
- Apoyo a la decisión clínica para profesionales cualificados, con ranking de diagnósticos candidatos (top-1, top-3, top-5).
- Capacidad multilingüe: no disponible; la ficha del Hub no declara idiomas soportados.
- Soporte de tool calling / function calling: no disponible; no se menciona en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta.
- Capacidades de visión, audio o modo de razonamiento explícito (etiquetas think): no disponibles en la información proporcionada.

## Casos de uso

- Segunda opinión estructurada en consulta: el modelo puede generar una lista ordenada de diagnósticos diferenciales con formato fijo para que un médico la revise, aprovechando que la validez de formato alcanza el 90% en TEST-20 (18/20).
- Validación de pipelines de parseo clínico: al producir salidas con formato consistente, es útil como componente de pruebas para sistemas que extraen diagnósticos de texto estructurado antes de integrar un modelo mayor.
- Triage asistido con revisión humana: el ranking top-3 y top-5 (45% en TEST-20) permite presentar candidatos al clínico, siempre que se acepte que el modelo puede omitir el diagnóstico correcto en más de la mitad de los casos.
- Investigación sobre ajuste de formato: sirve como referencia reproducible (notebook de Kaggle incluido en créditos) para estudiar el compromiso entre validez de formato y precisión diagnóstica en modelos médicos pequeños.
- Despliegue en entornos con recursos limitados: al ser un GGUF Q4_K_M de unos 3,3 GB, puede ejecutarse en estaciones de trabajo con GPU de consumo para prototipos internos de apoyo a la decisión.
- Generación de borradores de informes clínicos estructurados: el modelo puede redactar secciones con plantilla fija (impresión diagnóstica, diferencial, siguiente paso) que el profesional edita y firma.
- Evaluación comparativa de técnicas de continue-train: los resultados publicados (top-1 30% frente al 40% del baseline en TEST-20) permiten replicar el experimento con otras configuraciones de datos y cuantización.

## Benchmarks y rendimiento

Los únicos datos disponibles son los de la evaluación interna del autor, sin comparación con modelos externos.

| Conjunto | Metrica | MedDroid-v9 Second Opinion | Baseline (MedGemma-4b-it) |
|---|---|---|---|
| VAL (50 casos) | Top-1 | 22,0% | No disponible |
| VAL (50 casos) | Top-3 | 38,0% | No disponible |
| VAL (50 casos) | Top-5 | 38,0% | No disponible |
| VAL (50 casos) | Formato valido | 44/50 | No disponible |
| VAL (50 casos) | Errores | 0 | No disponible |
| TEST-20 | Top-1 | 30,0% | 40% |
| TEST-20 | Top-3 | 45,0% | 50% |
| TEST-20 | Top-5 | 45,0% | 55% |
| TEST-20 | Formato valido | 18/20 | 3/20 |
| TEST-20 | Errores | 0 | No disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 3,3 GB, por lo que se necesita del orden de 4-6 GB de VRAM para cargar el modelo y mantener una ventana de contexto moderada (estimación orientativa; no publicada por el autor).
- GPU recomendadas: no hay recomendaciones oficiales. Por tamaño, el modelo cabe en GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, así como en A100 o H100 si se necesita servir varias instancias.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos 6-8 GB de VRAM en la práctica (no confirmado por el autor).
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints estándar, aunque no se especifica cuáles. vLLM y TGI no están confirmados para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pintu544/meddroid-v9-second-opinion | ~3,88 B | No disponible | Top-1 30% en TEST-20; formato valido 18/20 | other (HAI-DEF) | GGUF Q4_K_M |
| google/medgemma-4b-it | ~3,88 B | No disponible | Baseline: top-1 40%, top-3 50%, top-5 55%, formato valido 3/20 en TEST-20 | Términos HAI-DEF | Pesos oficiales en el Hub |
| Otros modelos médicos de ~4 B | No disponible | No disponible | No disponible | No disponible | No disponible |

La única alternativa documentada en la información proporcionada es el modelo base `google/medgemma-4b-it`, respecto al cual este ajuste pierde 10 puntos de top-1 y 10 puntos de top-5 en TEST-20 a cambio de multiplicar por 6 la validez de formato (de 3/20 a 18/20).

## Limitaciones y advertencias

- El propio autor declara que es un sistema de apoyo a la decisión para un médico cualificado y no un sistema de diagnóstico; no debe usarse de forma autónoma con pacientes.
- El ranking diagnóstico se degrada frente al baseline: top-1 cae del 40% al 30% en TEST-20, y top-5 del 55% al 45%. En más de la mitad de los casos de prueba el diagnóstico correcto no aparece entre los cinco primeros.
- Riesgo de alucinación en dominio clínico: no se han publicado métricas de calibración ni de detección de incertidumbre.
- La evaluación se realizó sobre conjuntos muy pequeños (50 casos de validación y 20 de test), lo que limita la significancia estadística de los resultados.
- Imperfecciones de formato: 6 de 50 salidas en validación no fueron válidas pese al ajuste, por lo que cualquier pipeline aguas abajo debe validar el formato de forma explícita.
- Licencia "other" sujeta a los términos de Health AI Developer Foundations de Google; el uso comercial y clínico requiere revisar dichas condiciones, y la redistribución puede estar restringida.
- No se declara la longitud de contexto, los idiomas soportados ni datos de sesgo; la comunidad de usuarios es prácticamente inexistente (0 descargas, 1 like), por lo que no ha habido validación independiente.
- Al ser una cuantización Q4_K_M de un ajuste LoRA, la precisión puede diferir respecto a los pesos originales en precisión completa, algo no evaluado por el autor.
- No hay información sobre soporte de tool calling ni sobre comportamiento en conversaciones multi-turno largas, lo que limita su integración en agentes clínicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pintu544/meddroid-v9-second-opinion
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Notebook de Kaggle (créditos del autor): pintukumars/meddroid-second-opinion
- MedCaseReasoning (conjunto de datos citado): no se proporciona enlace en la información disponible
- Paper, blog o demo oficial: no disponibles
