# srish327/deberta-v3-skillspan-crf

## Resumen

deberta-v3-skillspan-crf es un modelo de extracción de habilidades (skill extraction) en ofertas de empleo en inglés, desarrollado por el usuario srish327 y publicado en Hugging Face. Se trata de un ajuste fino de microsoft/deberta-v3-base como clasificador de tokens (token classification) con dos cabezas BIO —una para SKILL y otra para KNOWLEDGE— y una capa CRF de cadena lineal por cabeza, lo que permite manejar solapamientos entre spans de habilidad y de conocimiento. El modelo resuelve un problema concreto del ámbito de RR. HH. y la analítica de mercado laboral: identificar automáticamente qué habilidades blandas (por ejemplo, "mentor junior engineers") y qué conocimientos técnicos (por ejemplo, "Python", "AWS") se mencionan en una oferta de trabajo.

La relevancia actual del modelo reside en su enfoque de dos cabezas con CRF, que aborda un caso difícil en NER: el 4,4 % de los spans de conocimiento están contenidos dentro de un span de habilidad, algo que una única cabeza BIO no puede representar. Con 183,8 millones de parámetros, el modelo es lo bastante pequeño para ejecutarse en una GPU de consumo (T4, RTX 4090) y para desplegarse en el navegador mediante una versión ONNX cuantizada de 271 MB.

El checkpoint publicado corresponde a la semilla 43, seleccionada como la mejor en validación, y reporta un F1 de span exacto de 0,6316 en el conjunto de test de SkillSpan (0,5371 en skill y 0,7178 en knowledge). La licencia es Apache 2.0 y el modelo está entrenado únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3-base con dos cabezas lineales BIO (SKILL y KNOWLEDGE) y CRF de cadena lineal por cabeza |
| Parametros totales | 183.836.190 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | ONNX cuantizado (model_quantized.onnx, 271 MB); pesos fp32 con autocast fp16 en entrenamiento |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte del encoder DeBERTa-v3-base y añade dos cabezas lineales BIO independientes, una para SKILL y otra para KNOWLEDGE, cada una con 3 etiquetas (O, B, I). Sobre cada cabeza se aplica un CRF de cadena lineal restringido a las posiciones del primer subword de cada token, con la transición `O → I` prohibida de forma dura. La función de pérdida es la suma de las log-verosimilitudes negativas de ambos CRF. La razón de usar dos cabezas es que el 4,4 % de los spans de conocimiento aparecen dentro de un span de habilidad, solapamiento que una única secuencia BIO no puede codificar.

El entrenamiento se realizó sobre el dataset SkillSpan (jjzha/skillspan), compuesto por ofertas de empleo en inglés del sector tecnológico y de tareas domésticas. Se usaron 5 épocas, learning rate 3e-5, batch de 32, warmup del 10 %, weight decay 0,01, longitud máxima de 256 y pesos fp32 con autocast fp16. La mejor época se eligió por F1 de validación con decodificación CRF. El entrenamiento completo requirió una única GPU Kaggle T4 y aproximadamente 8 minutos. Las transiciones CRF aprendidas se almacenan en `skillex_crf.json`, por lo que es necesario usar el decodificador `skillex` en lugar del `pipeline` estándar de transformers.

## Capacidades

- Extracción de spans de habilidad (SKILL) en ofertas de empleo en inglés, incluidas habilidades blandas de límites difusos como "mentor junior engineers".
- Extracción de spans de conocimiento (KNOWLEDGE), como tecnologías, herramientas y lenguajes ("Python", "AWS", "SQL").
- Manejo de solapamientos entre spans de habilidad y de conocimiento gracias a las dos cabezas independientes.
- Decodificación CRF con Viterbi restringido, que impide transiciones BIO inválidas.
- Clasificación de tokens a nivel de primer subword, con etiquetado BIO.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo discriminativo de etiquetado.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Análisis de mercado laboral: procesar grandes volúmenes de ofertas de empleo para cuantificar qué habilidades técnicas y blandas se demandan por sector, rol y geografía. El modelo es adecuado porque su salida estructurada (spans etiquetados) se agrega directamente en tablas de frecuencias.
- Enriquecimiento de bolsas de empleo: etiquetar automáticamente cada oferta con sus habilidades para mejorar la búsqueda y el filtrado por parte de candidatos. La ventana de 256 tokens cubre la mayoría de descripciones de puesto y el modelo cabe en una T4.
- Sistemas de recomendación de candidatos: extraer las habilidades requeridas de una oferta y compararlas con las declaradas en currículos, siempre como señal auxiliar y no como decisión automatizada de contratación.
- Construcción de taxonomías de skills: usar los spans extraídos como semilla para agrupar y normalizar habilidades en una ontología interna de RR. HH.
- Investigación en NLP aplicado: reproducir y comparar resultados sobre SkillSpan con un baseline DeBERTa-v3 + CRF documentado, con código y CI públicos en el repositorio del autor.
- Despliegue en el navegador o en entornos sin GPU: la versión ONNX cuantizada de 271 MB permite ejecutar la extracción en cliente con una pérdida mínima de F1 (0,6309 frente a 0,6318 en fp32).
- Moderación y auditoría de ofertas: detectar ofertas que no declaran habilidades relevantes o que usan lenguaje ambiguo, como paso previo a revisión humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de SkillSpan (F1 de span con coincidencia exacta):

| Modelo | Decodificación | Semillas | F1 | F1 skill | F1 knowledge |
|---|---|---|---|---|---|
| bert-base-cased | Viterbi | 2 | 0,558 ± 0,004 | no disponible | no disponible |
| jobbert-base-cased | Viterbi | 3 | 0,598 ± 0,007 | no disponible | no disponible |
| deberta-v3-base | Viterbi | 3 | 0,625 ± 0,005 | 0,540 | 0,697 |
| deberta-v3-base + CRF (esta configuración) | CRF | 3 | 0,645 ± 0,005 | 0,565 | 0,713 |
| SkillSpan paper, JobBERT + CRF (Zhang et al., 2022) | CRF | 5 | 0,597 | 0,561 | 0,639 |

El checkpoint publicado (semilla 43) reporta F1 0,6316 en test (skill 0,5371, knowledge 0,7178). La media de las tres semillas de esta configuración es 0,645 ± 0,005. La métrica combinada del paper sigue Benikova et al. (2014), por lo que la comparación es cercana pero no idéntica. El autor indica que su ejecución de JobBERT reproduce el número del paper (0,598 frente a 0,597).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,7-1,0 GB para pesos (183,8 M de parámetros), más overhead de activaciones para secuencias de hasta 256 tokens; cabe holgadamente en cualquier GPU con 2 GB o más.
- VRAM estimada en ONNX cuantizado: menos de 0,5 GB para los pesos (271 MB), apta para CPU y para ejecución en navegador.
- GPU recomendadas: T4, RTX 3060, RTX 4090, A100 o H100; el modelo es lo bastante pequeño para que la latencia esté dominada por el preprocesado y no por el cómputo.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM; también en CPU con la versión ONNX cuantizada.
- Opciones de despliegue: transformers con el decodificador `skillex` del repositorio github.com/MSR327/skillspan-ner (obligatorio por el CRF), ONNX Runtime para la versión cuantizada, y Hugging Face Spaces para la demo. El `pipeline` estándar de token-classification no es compatible con la decodificación CRF.
- Latencia y throughput: no disponible de forma explícita; el entrenamiento completo en una T4 requirió unos 8 minutos, lo que sugiere una inferencia muy rápida por lote en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 SkillSpan (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deberta-v3-skillspan-crf (este) | 183,8 M | 256 | 0,6316 (checkpoint); 0,645 ± 0,005 (media 3 semillas) | Apache 2.0 | Hugging Face + ONNX + demo |
| deberta-v3-base (Viterbi) | ~184 M | 512 (arquitectura) | 0,625 ± 0,005 | MIT (modelo base) | Hugging Face |
| jobbert-base-cased | ~110 M | 512 (arquitectura) | 0,598 ± 0,007 | no disponible | Hugging Face |
| bert-base-cased | ~110 M | 512 (arquitectura) | 0,558 ± 0,004 | Apache 2.0 | Hugging Face |
| JobBERT + CRF (paper SkillSpan) | no disponible | no disponible | 0,597 | no disponible | paper NAACL 2022 |

## Limitaciones y advertencias

- Entrenado exclusivamente con ofertas de empleo en inglés del sector tecnológico y de tareas domésticas (SkillSpan); se espera una caída de recall en otros dominios o en otros idiomas.
- Los límites de los spans de habilidad son difusos: el F1 de skill (~0,54-0,57) es notablemente inferior al de knowledge (~0,71). El acuerdo entre anotadores humanos en este dataset es de κ ≈ 0,70-0,75, lo que marca un techo práctico.
- El modelo no debe usarse para decisiones automatizadas de contratación; el propio autor lo advierte de forma explícita.
- Riesgo de alucinación de spans: al ser un etiquetador, puede marcar como habilidad fragmentos que no lo son o partir mal expresiones compuestas; conviene validar la salida con reglas o con revisión humana.
- Limitación de contexto: la longitud máxima de entrenamiento es de 256 tokens; ofertas más largas deben truncarse o dividirse, con riesgo de perder spans relevantes.
- El uso del `pipeline` estándar de transformers no es correcto para este checkpoint: es necesario el decodificador `skillex` para aplicar las transiciones CRF almacenadas en `skillex_crf.json`.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base DeBERTa-v3-base tiene su propia licencia (MIT) que debe respetarse en la redistribución.
- Solo hay 98 descargas y 0 likes en el momento de la consulta; se trata de un modelo reciente y poco validado por la comunidad, por lo que conviene evaluarlo en el dominio objetivo antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/srish327/deberta-v3-skillspan-crf
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/srish327/skill-extractor
- Repositorio de código, entrenamiento, experimentos y CI: https://github.com/MSR327/skillspan-ner
- Dataset SkillSpan: https://huggingface.co/datasets/jjzha/skillspan
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper SkillSpan (Zhang, Jensen, Sonniks, Plank, NAACL 2022): no disponible en la información proporcionada
