# Pavank-AI-Solutions/raitha-scheme-navigator-kn

## Resumen

Raitha Scheme Navigator es un adaptador LoRA para el modelo base Qwen/Qwen3.5-4B, desarrollado por Pavank-AI-Solutions, que responde en kannada o inglés a preguntas de agricultores de Karnataka sobre elegibilidad, documentos necesarios y procedimiento de solicitud de ocho programas gubernamentales (PM-KISAN, PMFBY, Kisan Credit Card, Soil Health Card, PMKSY Per Drop More Crop, PM-KUSUM, Krishi Bhagya y Raitha Siri). El problema que resuelve es concreto: el modelo base, sin adaptación, responde "necesita verificación" a 146 de 200 preguntas de evaluación y solo acierta el 45 % de las decisiones de elegibilidad.

El adaptador se entrenó con AutoScientist de Adaption para el HackCulture × Adaption Adaptive Intelligence Challenge (diciembre de 2026). La innovación operativa no está en la arquitectura —es un LoRA r32/α64 sobre las proyecciones de atención y MLP de un transformer de 4B— sino en el protocolo de inferencia: el sistema inyecta en el prompt de sistema la "rule card" oficial del esquema consultado, y el modelo devuelve siempre una respuesta de siete líneas con esquema, estado, motivo, documentos, punto de solicitud y una nota de advertencia antifraude.

Con ese protocolo, el adaptador alcanza un 90 % de precisión en la decisión de elegibilidad (frente al 78 % del modelo base con las mismas rule cards y sin adaptador) y un 96 % de respuestas en el idioma de la pregunta, con una mejora especialmente marcada en kannada (71,9 % → 88,5 %). El repositorio ocupa 0,2 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen/Qwen3.5-4B) con adaptador LoRA r32/α64 sobre proyecciones de atención y MLP |
| Parametros totales | 4B en el modelo base; adaptador LoRA de rango 32 (tamaño del repo: 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; la evaluacion se realizo en bf16 |
| Idiomas soportados | Kannada (kn) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Biblioteca | peft (transformers >= 5, accelerate, torch) |
| Modelo base | Qwen/Qwen3.5-4B |
| Modo de decodificacion | Greedy, con etiquetas think desactivadas (`enable_thinking=False`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alfa 64 aplicado sobre todas las proyecciones de atención y MLP del modelo base Qwen/Qwen3.5-4B. El ajuste se hizo mediante instruction tuning supervisado (SFT) con la pérdida calculada únicamente sobre las respuestas. La búsqueda de hiperparámetros de AutoScientist seleccionó 5 épocas, tasa de aprendizaje 2e-4, tamaño de lote 8 y planificador coseno.

El conjunto de entrenamiento `train_v1` tiene 1.270 filas: 644 preguntas construidas a mano a partir de 102 plantillas de reglas y 626 preguntas reformuladas por Adaption Adaptive Data, de las que solo se aceptaron aquellas que conservaban todos los números y el idioma. La composición es 56 % kannada y 44 % inglés. Todas las respuestas son la respuesta manual verificada de siete líneas; las respuestas regeneradas por Adaption no se usaron porque cambiaban la decisión de elegibilidad en el 15 % de las filas. En el entrenamiento el prompt consistía en un system prompt fijo más la pregunta del agricultor; en tiempo de inferencia, `infer.py` añade al system prompt la rule card oficial del esquema nombrado en la pregunta, que es exactamente el protocolo con el que se midió el 90 %.

Se entrenó una segunda ronda (v2) que no se publicó: incluía la rule card dentro de cada prompt de entrenamiento y 256 filas adicionales de refuerzo (`train_v2`, 1.526 filas). El juez de AutoScientist prefirió las respuestas largas basadas en la rule card del modelo base (58 frente a 42 del adaptado), por lo que la búsqueda se quedó en un ajuste muy ligero (1 época, lr 1e-5, LoRA r8) que apenas modificó el modelo (pérdida de 1,95 a 1,70). El equipo mantuvo el conjunto de test congelado como métrica decisoria y publicó v1 con rule cards.

## Capacidades

- Generación de texto conversacional en kannada e inglés, con salida en un formato fijo de siete líneas (SCHEME, STATUS, REASON, DOCUMENTS, APPLY AT, separador y NOTE).
- Clasificación de elegibilidad en tres estados: ELIGIBLE, NOT ELIGIBLE y NEEDS VERIFICATION.
- Explicación del motivo de la decisión citando la regla oficial del esquema.
- Listado de documentos requeridos y del organismo o portal donde presentar la solicitud, con números de teléfono de ayuda cuando aplica.
- Advertencias antifraude integradas en la línea NOTE (por ejemplo, no pagar tasas de registro en webs no oficiales de PM-KUSUM).
- Respuesta en el idioma de la pregunta: 96 % de las respuestas evaluadas salieron en el idioma correcto.
- Cobertura de ocho esquemas: PM-KISAN, PMFBY, Kisan Credit Card, Soil Health Card, PMKSY Per Drop More Crop, PM-KUSUM, Krishi Bhagya y Raitha Siri.
- No se documentan capacidades de tool calling, function calling, visión, audio ni razonamiento multi-paso con agentes; el modo de pensamiento se desactiva explícitamente en la inferencia.

## Casos de uso

- Atención al agricultor en mostrador o por teléfono: el modelo responde en kannada o inglés a la pregunta de elegibilidad y devuelve la regla exacta y el siguiente paso, lo que permite que un técnico de un Raitha Samparka Kendra contraste la respuesta con la rule card oficial y la comunique sin interpretación adicional.
- Primer filtro en una línea de ayuda telefónica: con un 85,3 % de recall en casos NOT ELIGIBLE, el modelo descarta solicitudes que no cumplen los requisitos antes de derivarlas a un agente humano, reduciendo el volumen de consultas que llegan a personal especializado.
- Autoservicio en portal o aplicación móvil: el formato fijo de siete líneas permite renderizar la respuesta en una plantilla estructurada (estado, motivo, documentos, punto de solicitud) sin postprocesado complejo, algo útil en entornos con poca conectividad donde el agricultor necesita una lista de documentos concreta.
- Detección de fraude en la solicitud: la línea NOTE incorpora avisos sobre webs no oficiales y tasas de registro; el modelo puede actuar como capa de aviso en cualquier canal donde se consulte por PM-KUSUM o PM-KISAN.
- Formación de extensionistas agrarios: el modelo sirve como material de estudio interactivo, ya que cada respuesta incluye el motivo basado en la regla y la referencia al organismo competente, lo que permite verificar por qué un caso es o no elegible.
- Traducción funcional de normativa a lenguaje de agricultor: a partir de la rule card oficial en inglés, el modelo genera la explicación en kannada con el mismo contenido, lo que reduce el trabajo de traducción manual de fichas de esquemas.
- Evaluación comparativa de políticas: el formato estructurado y la etiqueta de estado permiten agregar respuestas de forma automática para estimar qué proporción de perfiles de agricultores de una región queda fuera de los esquemas y por qué motivo.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente). Conjunto de test: 200 preguntas escritas por un generador separado, 25 por esquema, 104 en inglés y 96 en kannada, con distribución ELIGIBLE 73 / NOT ELIGIBLE 75 / NEEDS VERIFICATION 52, etiquetadas según las reglas oficiales, revisadas a mano y congeladas (SHA-256 `5554045e2da48b8017f5e4c26bb7caa5454e47d4b2f30df0c76288a7d0b7f2c8`) antes del entrenamiento. Ninguna fila de entrenamiento tiene una similitud Jaccard de 5-gramas de caracteres superior a 0,37 con ninguna pregunta de test. Mismo hardware (Kaggle T4 x2), bf16 y decodificación greedy para todos los modelos.

| Metrica | Base Qwen3.5-4B | Base + rule cards (control) | v1 | v1 + rule cards (esta release) |
|---|---|---|---|---|
| Precisión STATUS | 45,0 | 78,0 | 81,0 | 90,0 |
| Inglés / Kannada | 51,0 / 38,5 | 83,7 / 71,9 | 78,8 / 83,3 | 91,3 / 88,5 |
| Recall NOT ELIGIBLE | 21,3 | 65,3 | 78,7 | 85,3 |
| Recall NEEDS VERIFICATION | 90,4 | 76,9 | 71,2 | 84,6 |
| Falsos "elegible" | 8 | 8 | 17 | 8 |
| Formato respetado | 92,5 | 98,5 | 100 | 100 |
| Respuesta en el idioma de la pregunta | 67,5 | 79,5 | 97,5 | 96,0 |
| REASON correcto (comprobador automático) | – | 76,5 | 47,0 | 71,0 |
| Totalmente utilizable (STATUS + REASON correctos) | – | 58,5 | 42,0 | 65,0 |

El comprobador de REASON compara cada motivo con el motivo de referencia y marca afirmaciones erróneas conocidas por esquema; coincide con una revisión manual completa de las 200 respuestas de v1 en el 87 % de las filas. La revisión manual de v1 dio un 44 % de respuestas totalmente utilizables. Las rule cards por sí solas llevan al modelo base del 45 % al 78 %; el adaptador añade 12 puntos más (90 %), sobre todo en kannada (71,9 → 88,5), en la detección de casos NOT ELIGIBLE (65,3 → 85,3) y en responder en el idioma del agricultor (79,5 → 96,0). El control redacta motivos ligeramente mejores (76,5 % frente a 71,0 %), por lo que las respuestas totalmente utilizables pasan de 58,5 % a 65,0 %.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10 GB en bf16, según la model card.
- GPU recomendadas: no se especifican modelos concretos; la evaluación se ejecutó en Kaggle T4 x2.
- Cabe en GPU de consumo: sí, en tarjetas con 10 GB o más en bf16 (por ejemplo, RTX 3080, RTX 4080, RTX 4090). No hay datos publicados para cuantizaciones de 4 u 8 bits.
- Opciones de despliegue: el repositorio incluye `infer.py` para usar con `transformers>=5`, `peft`, `accelerate` y `torch`; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Configuración de inferencia: decodificación greedy y etiquetas think desactivadas (`enable_thinking=False`).

## Comparativa con modelos similares

No se han publicado comparativas frente a otros adaptadores o modelos especializados en esquemas agrarios de Karnataka. La única comparación disponible en la información es interna, entre el modelo base y las distintas variantes del propio adaptador:

| Modelo | Parámetros | Contexto | Precisión STATUS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 45,0 (sin rule cards) / 78,0 (con rule cards) | Apache 2.0 (según modelo base) | Hugging Face |
| raitha-scheme-navigator-kn v1 (sin rule cards) | 4B + LoRA r32 | no disponible | 81,0 | Apache 2.0 | Hugging Face |
| raitha-scheme-navigator-kn v1 + rule cards | 4B + LoRA r32 | no disponible | 90,0 | Apache 2.0 | Hugging Face |
| raitha-scheme-navigator-kn v2 | 4B + LoRA r8 | no disponible | no publicada (descartada) | no publicada | No publicada |

## Limitaciones y advertencias

- El adaptador depende del protocolo de inferencia: los 90 puntos de precisión se midieron inyectando la rule card oficial del esquema en el system prompt. Sin esa rule card, la precisión cae al 81 % (v1) y el formato de motivos empeora notablemente (REASON correcto del 47 % en v1 sin rule cards).
- Solo cubre ocho esquemas concretos de Karnataka; cualquier consulta sobre otros programas o sobre otros estados queda fuera del ámbito de entrenamiento.
- El 35 % de las respuestas no son totalmente utilizables (STATUS y REASON correctos simultáneamente) incluso en la mejor configuración, según el comprobador automático.
- El comprobador automático de REASON tiene una concordancia del 87 % con la revisión manual, por lo que las métricas de motivo y de "totalmente utilizable" tienen un margen de error no despreciable.
- Riesgo de alucinación en importes, fechas y números de teléfono: el modelo cita cifras y datos de contacto, y la propia model card recomienda confirmar importes y fechas vigentes en el Raitha Samparka Kendra.
- Sesgo de dominio: el conjunto de entrenamiento es pequeño (1.270 filas) y generado a partir de 102 plantillas, por lo que la cobertura de perfiles de agricultor y de formulaciones coloquiales en kannada puede ser limitada.
- La evaluación se hizo con decodificación greedy y en bf16 sobre T4; no hay datos de rendimiento con otras configuraciones de muestreo ni con cuantización.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse por separado antes de un despliegue en producción.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); conviene reproducirlos antes de usarlos como argumento comercial.
- El modelo no está pensado para dar asesoramiento legal ni para sustituir la decisión de la agencia estatal; la salida debe presentarse como orientación.

## Enlaces

- Hugging Face: https://huggingface.co/Pavank-AI-Solutions/raitha-scheme-navigator-kn
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Portal oficial de PM-KUSUM citado en las respuestas: https://pmkusum.mnre.gov.in
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código adicionales ni demos.
