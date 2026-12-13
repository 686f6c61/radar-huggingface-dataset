# sayed125/LHC-0-W4

## Resumen

LHC-0 W4 es un sistema de recuperación semántica bilingüe árabe-inglés publicado por el usuario sayed125 en Hugging Face. No es un modelo generativo al uso: no produce texto, sino que devuelve la entrada de memoria más próxima a una consulta mediante similitud coseno sobre un codificador contrastivo entrenado. Su arquitectura se presenta como una "arquitectura cognitiva" inspirada en el lóbulo izquierdo, con cero capas apiladas (la profundidad se obtiene solo por iteración temporal), un codificador contrastivo, una memoria de conocimiento, una calculadora simbólica y un módulo de confianza metacognitiva.

El codificador es una matriz de pesos de 32768×128 (aproximadamente 4,2 millones de parámetros) sobre características de slots con hashing, entrenada con InfoNCE y "repulsión de hermanos" sobre 300.000 ejemplos muestreados con semilla fija de un corpus agregado de 3.605.197 pares. La memoria contiene 243 hechos (151 KB) y la calculadora es un analizador BODMAS simbólico escrito a mano, no aprendido.

El modelo es relevante ahora únicamente en el nicho de búsqueda semántica bilingüe sobre bases de conocimiento privadas, y su propio autor lo etiqueta explícitamente como un sistema de recuperación, no como traductor automático ni generador de texto. El repositorio tiene 0 descargas y 0 likes, tamaño de 0,0 GB y licencia de uso exclusivamente de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recuperación contrastiva con cero capas apiladas; codificador matricial 32768×128 sobre features hasheadas, memoria de conocimiento y calculadora simbólica |
| Parametros totales | Aproximadamente 4,2 millones (solo el codificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el sistema opera sobre una memoria de 243 hechos y recuperación top-1, no sobre ventanas de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe (ar) e inglés (en) |
| Licencia | mixed-sources-research-use (uso exclusivamente de investigación) |
| Formato de pesos | No disponible (tamaño del repositorio: 0,0 GB) |

## Arquitectura y entrenamiento

El sistema se compone de cuatro piezas funcionales: un codificador contrastivo, una memoria de conocimiento con recuperación por similitud coseno, una calculadora simbólica BODMAS escrita a mano (no aprendida) y un módulo de confianza que combina la puntuación top-1 y el margen entre top-1 y top-2 (`conf = ½·top1 + ½·gap`, umbral 0,45) o un camino calibrado con Platt si se pasa un calibrador. La respuesta se obtiene por recuperación top-1, sin generación de texto. Los nombres de componentes (Broca, Wernicke, hipocampo) son metáforas funcionales, no afirmaciones biológicas, según aclara el autor.

El codificador es una matriz W de 32768×128 sobre features de slots hasheadas, entrenada con InfoNCE y repulsión de hermanos sobre 300.000 ejemplos muestreados con semilla fija de un agregado de 3.605.197 pares procedente de 16 conjuntos de datos. La distribución de muestreo es 40% pares paralelos reales, 25% aislados reforzados, 20% slot-aware y 15% de protección industrial, con 40.000 pasos y batch de 128 (aproximadamente 5,12 millones de exposiciones). Los conjuntos Tanzil, bible-uedin y NeuLab-TedTalks se reservan exclusivamente para evaluación mediante un guardián automático. El corpus incluye ATHAR (30.000 pares de árabe clásico) y fuentes generales como NLLB, UNPC, CCMatrix, CCAligned, MultiUN, wikimedia, XLEnt, TED2020, QED, News-Commentary, Wikipedia, GlobalVoices, TED2013, KDE4 y WikiMatrix.

El autor documenta una auditoría de filtración (v8) que distingue entre disponibilidad, exposición real y memorización: la exposición efectiva de filas del corpus a los ejemplos de entrenamiento es del 3,32%, y la coincidencia literal con elementos de evaluación es del 0,04% en Tanzil, 0,03% en Bible, 7,2% en TED y 0% en FLORES. La brecha de resultado entre elementos enmascarados y limpios se atribuye principalmente a selección de elementos, no a memorización, tras un control con e5-small no entrenado en esos conjuntos.

## Capacidades

- Recuperación semántica bilingüe árabe-inglés: dada una consulta, devuelve la entrada de memoria más próxima por similitud coseno (top-1).
- Búsqueda sobre bases de conocimiento privadas: la memoria es una base de 243 hechos (151 KB) consultable por similitud.
- Cálculo aritmético simbólico con precedencia BODMAS mediante un analizador escrito a mano, con presupuesto de pasos.
- Estimación de confianza por consulta: puntuación combinada top-1 y margen, con umbral de 0,45, o calibración Platt opcional.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como tal; el único "multi-paso" es la ejecución secuencial de la calculadora simbólica.
- Capacidades multilingües: limitadas a árabe e inglés.
- Modo thinking, visión o audio: no disponible.
- Generación de texto: no soportada por diseño; el autor lo indica explícitamente.

## Casos de uso

- Búsqueda semántica sobre documentación interna bilingüe: el sistema indexa pares de frases árabe-inglés en su memoria y devuelve la coincidencia más próxima a una consulta, adecuado para equipos con documentación en ambos idiomas y volúmenes pequeños de hechos curados.
- Recuperación de preguntas frecuentes en atención al cliente: con una base de 243 hechos, se puede construir un buscador de respuestas frecuentes en árabe e inglés que devuelve la entrada más similar y una puntuación de confianza para decidir si escalar a un humano.
- Enriquecimiento de pipelines de traducción asistida: el codificador puede usarse para recuperar la frase paralela más próxima en una memoria de traducción, como paso previo a un sistema de traducción neuronal.
- Filtrado y deduplicación de corpus paralelos: la similitud coseno permite detectar pares casi duplicados o mal alineados en corpus árabe-inglés antes de entrenar otros modelos.
- Evaluación de calidad de memorias de traducción: la puntuación de confianza (top-1 más margen, umbral 0,45) sirve para marcar recuperaciones dudosas y priorizar la revisión humana.
- Cálculo simbólico acotado en asistentes de dominio: la calculadora BODMAS integrada resuelve expresiones aritméticas con precedencia sin depender de un modelo generativo, útil en flujos donde la aritmética debe ser determinista.
- Investigación en arquitecturas cognitivas: el sistema sirve como banco de pruebas reproducible para estudiar recuperación contrastiva sin capas apiladas y calibración de confianza.

## Benchmarks y rendimiento

Resultados de recuperación twin-retrieval (n=300, 300 candidatos, semilla 41) sobre conjuntos completos, antes de la limpieza:

| Conjunto | W4 ar→en / en→ar | IC 95% (ar→en / en→ar) | W4.1-Robust |
|---|---|---|---|
| Tanzil | 0,230 / 0,247 | [0,186–0,281] / [0,201–0,298] | 0,240 / 0,243 |
| Bible | 0,497 / 0,477 | [0,440–0,553] / [0,421–0,533] | 0,560 / 0,520 |
| NeuLab-TED | 0,917 / 0,903 | [0,889–0,939] / [0,871–0,929] | 0,913 / 0,910 |
| ALL (triple, incluye TED) | 0,590 / 0,610 | [0,534–0,644] / [0,554–0,663] | 0,623 / 0,597 |

El autor advierte que los resultados de NeuLab-TED no deben considerarse generalización (disponibilidad 99,2%, exposición real 7,2%) y que el número de generalización alternativo, sin TED y limpio, es 0,393 / 0,367.

FLORES-101 devtest (n=1.012; fuga verificada: lado árabe 0/1012, lado inglés 2 frases idénticas, 0,2%):

| Sistema | ar→en R@1 / R@5 / MRR | en→ar R@1 / R@5 / MRR |
|---|---|---|
| LHC-0 W4 | 0,9358 / 0,9802 / 0,9561 | 0,9338 / 0,9832 / 0,9549 |
| LHC-0 W4.1 | 0,9348 / 0,9802 / 0,9545 | 0,9476 / 0,9792 / 0,9636 |
| LaBSE (referencia) | 0,9980 / 0,9990 / 0,9985 | 0,9990 / 0,9990 / 0,9990 |
| multilingual-e5-small (referencia) | 0,9417 / 0,9921 / 0,9637 | 0,9684 / 0,9970 / 0,9802 |
| fastText+Procrustes (entrenado en los mismos 3,6M) | 0,9101 / 0,9704 / 0,9379 | 0,6818 / 0,8498 / 0,7599 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el codificador es una matriz de aproximadamente 4,2 millones de parámetros, pero el repositorio tiene 0,0 GB y no se publican pesos en formato utilizable documentado.
- GPU recomendadas: no disponible. Por tamaño del codificador, cualquier GPU consumer podría albergarlo, pero no hay artefactos publicados que permitan confirmarlo.
- Cabe en GPU consumer: previsiblemente sí por el tamaño del codificador, aunque no se documenta ningún formato de pesos ni script de carga.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el sistema no es un modelo generativo y no se documenta integración con estos servidores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FLORES ar→en R@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LHC-0 W4 | ~4,2 M (codificador) | No disponible | 0,9358 | mixed-sources-research-use (solo investigación) | Repositorio de 0,0 GB, 0 descargas |
| LaBSE | No disponible en la información | No disponible | 0,9980 | No disponible en la información | Referencia usada por el autor |
| multilingual-e5-small | No disponible en la información | No disponible | 0,9417 | No disponible en la información | Referencia usada por el autor |
| fastText+Procrustes | No disponible en la información | No disponible | 0,9101 | No disponible en la información | Entrenado en los mismos 3,6M de pares |

LHC-0 W4 queda por debajo de LaBSE y de multilingual-e5-small en FLORES ar→en, y por encima de fastText+Procrustes en en→ar (0,9338 frente a 0,6818). No se dispone de datos de parámetros ni de licencia de los modelos de referencia en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no traduce y no mantiene conversaciones; cualquier uso que requiera generación queda fuera de su diseño.
- Licencia mixed-sources-research-use: restringida a investigación; no se autoriza el uso comercial según la información disponible.
- Memoria de conocimiento muy pequeña (243 hechos, 151 KB): la cobertura factual es mínima y no escala a dominios amplios sin reconstruir la memoria.
- Idiomas limitados a árabe e inglés; no hay soporte documentado de otras lenguas.
- Riesgo de recuperación incorrecta: al devolver siempre la entrada top-1, una consulta fuera de la memoria produce una coincidencia espuria; el umbral de confianza de 0,45 mitiga pero no elimina este riesgo.
- Riesgo de sesgo y alucinación: no se documentan análisis de sesgo; la "alucinación" en este contexto equivale a recuperaciones irrelevantes presentadas con confianza alta.
- Advertencia de filtración: los resultados de NeuLab-TED no son generalizables (exposición real del 7,2%); deben usarse las cifras limpias de Tanzil, Bible y FLORES.
- La calculadora simbólica es determinista pero no aprendida; su cobertura se limita a expresiones BODMAS dentro de un presupuesto de pasos.
- Repositorio sin descargas ni likes y con tamaño de 0,0 GB: no hay evidencia de pesos publicados ni de mantenimiento activo.
- Los nombres de componentes (Broca, Wernicke, hipocampo) son metáforas funcionales; no deben interpretarse como afirmaciones biológicas ni de experiencia subjetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sayed125/LHC-0-W4
- Licencia: https://huggingface.co/sayed125/lhc-0-w4/blob/main/LICENSE.txt
- Dataset ATHAR: https://huggingface.co/datasets/mohamed-khalil/ATHAR
- Paper, blog, repositorio o demo adicionales: no disponible
