# noshin-nawar/policylens-classifier

## Resumen

PolicyLens classifier es un modelo de clasificación de texto basado en un cross-encoder RoBERTa de 6 capas, afinado por noshin-nawar a partir del checkpoint `cross-encoder/nli-MiniLM2-L6-H768`. El modelo recibe como entrada un requisito de seguridad (estilo PCI DSS) junto con los dos párrafos más cercanos de una política de seguridad, y devuelve una de tres etiquetas: `covered`, `partial` o `gap`. El objetivo es servir como ayuda de revisión para evaluar si una política corporativa cubre formalmente un requisito normativo concreto.

Se trata de un proyecto académico (parte del repositorio PolicyLens en GitHub) con un conjunto de entrenamiento muy reducido: 457 filas procedentes de 20 políticas generadas automáticamente, con etiquetas asignadas por código antes de redactar el texto. El modelo tiene 82.120.707 parámetros (unos 82 M), un repositorio de 0,3 GB y licencia MIT, lo que lo hace trivial de desplegar en CPU.

Su relevancia es limitada y muy acotada: es un ejemplo didáctico de clasificación de cobertura normativa, no una herramienta de auditoría. El propio autor advierte que no debe usarse para decisiones de cumplimiento, y los resultados en políticas escritas por humanos (37 % de accuracy, 19 % de macro-F1) confirman que la generalización es muy pobre fuera del dominio sintético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer RoBERTa (MiniLM, 6 capas, hidden 768) |
| Parametros totales | 82.120.707 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (heredada del checkpoint base; no confirmada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización posible vía herramientas externas, no documentada) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: un transformer encoder de 6 capas con dimensión oculta 768 que procesa conjuntamente el par (requisito, párrafos de política) y produce una representación que se clasifica en tres clases (`covered`, `partial`, `gap`). Parte del checkpoint `cross-encoder/nli-MiniLM2-L6-H768`, un modelo de inferencia de lenguaje natural de sentence-transformers, reutilizado aquí como base para clasificación de pares de texto.

El ajuste fino se realizó sobre 457 filas extraídas de 20 políticas generadas por máquina para requisitos estilo PCI DSS, con etiquetas determinadas por código antes de generar el texto (lo que introduce un sesgo estructural: las etiquetas reflejan la lógica del generador, no juicio humano). Hiperparámetros: 8 épocas, learning rate 3e-5, batch 8, semilla 7, entrenamiento solo en CPU. No se documenta uso de RLHF, DPO ni datos adicionales. No hay innovaciones técnicas destacables (ni decodificación especulativa, ni atención lineal, ni mezcla de expertos): es un fine-tuning estándar de clasificación.

## Capacidades

- Clasificación de pares texto-texto en tres clases: `covered`, `partial`, `gap`.
- Evaluación de cobertura de requisitos de seguridad (estilo PCI DSS) frente a fragmentos de política.
- Procesamiento de entradas en inglés exclusivamente.
- Salida de etiqueta única por par (no genera texto libre).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo thinking ni de capacidades de visión o audio.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Prototipado de asistentes de revisión de políticas: usar el modelo para preclasificar pares (requisito, fragmento de política) y priorizar qué secciones revisar manualmente, aceptando que es una ayuda y no un veredicto.
- Docencia e investigación en clasificación de pares: sirve como ejemplo reproducible de cross-encoder afinado con pocos datos y etiquetas programáticas, útil para comparar estrategias de anotación sintética.
- Filtrado preliminar en pipelines de cumplimiento internos: descartar pares claramente cubiertos antes de la revisión humana, siempre con validación previa en el dominio concreto de la organización.
- Generación de datasets de evaluación: el modelo y su conjunto sintético pueden usarse para construir benchmarks internos de cobertura normativa.
- Experimentación con modelos pequeños en CPU: 82 M de parámetros y 0,3 GB permiten integrarlo en entornos sin GPU para pruebas de concepto.
- Análisis de sensibilidad a la formulación: al ser un cross-encoder, permite estudiar cómo varía la predicción al reformular el requisito o el fragmento de política, como ejercicio de robustez.

## Benchmarks y rendimiento

| Conjunto de prueba | Filas | Accuracy | Macro-F1 |
|---|---|---|---|
| Test sintético | 132 | 0,78 | 0,73 |
| Test sintético con abundancia de `partial` | 68 | 0,72 | 0,60 |
| Política FinCo escrita a mano | 19 | 0,37 | 0,19 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (82 M de parámetros); inferior a 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona también en CPU sin problema.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) e incluso en Raspberry Pi para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), sentence-transformers para el pipeline de cross-encoder, ONNX Runtime, Text Embeddings Inference (TEI) y llama.cpp no aplica (no es un modelo generativo).
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera del orden de milisegundos por par en CPU moderna y decenas de miles de pares por segundo en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolicyLens classifier | 82 M | no disponible | Clasificación de cobertura normativa (3 clases) | MIT | Hugging Face |
| cross-encoder/nli-MiniLM2-L6-H768 (base) | ~82 M | 512 tokens (típico en MiniLM) | NLI / pares de texto | MIT / Apache-2.0 según checkpoint | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | ~22 M | 512 tokens | Ranking de pasajes | Apache-2.0 | Hugging Face |
| DeBERTa-v3-base fine-tuned para NLI | ~184 M | 512 tokens | NLI / clasificación de pares | MIT | Hugging Face |

La comparación con alternativas genéricas es limitada porque PolicyLens está especializado en una tarea muy concreta (cobertura de requisitos PCI) y no existen modelos públicos equivalentes en ese dominio. Los modelos de la tabla son referencias de arquitectura y tamaño, no sustitutos funcionales directos.

## Limitaciones y advertencias

- No generaliza a políticas escritas por humanos: accuracy de 0,37 y macro-F1 de 0,19 en la política FinCo, con predicción dominante de `gap`.
- La clase `partial` es la más débil; aproximadamente el 29 % de las etiquetas de entrenamiento de esa clase fueron juzgadas erróneas en una auditoría con IA.
- Entrenado solo con requisitos estilo PCI DSS; no validado en OWASP, la guía del Banco de Bangladesh ni otros marcos normativos.
- Etiquetas de entrenamiento generadas por código, no por expertos humanos: el modelo aprende los sesgos del generador sintético.
- Riesgo alto de alucinación de cobertura: puede clasificar como `covered` fragmentos que no cubren realmente el requisito, o al contrario.
- Solo inglés; no admite otros idiomas.
- El autor indica explícitamente que no debe usarse para decisiones de cumplimiento ni como herramienta de auditoría.
- Licencia MIT permite uso comercial, pero la falta de validación en dominios reales desaconseja cualquier uso en producción sin evaluación propia exhaustiva.
- Sin descargas ni likes en el momento de la consulta; sin mantenimiento ni comunidad documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noshin-nawar/policylens-classifier
- Repositorio del proyecto PolicyLens: https://github.com/noshin-nawar5/PolicyLens
- Modelo base: https://huggingface.co/cross-encoder/nli-MiniLM2-L6-H768
