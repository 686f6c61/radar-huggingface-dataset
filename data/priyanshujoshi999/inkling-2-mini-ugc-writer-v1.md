# priyanshujoshi999/Inkling-2-Mini-ugc-writer-v1

## Resumen

Inkling-2-Mini-ugc-writer-v1 es un adaptador LoRA sobre el modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario priyanshujoshi999 (el repositorio hace referencia al perfil swunicorn en la metodología). El adaptador está especializado en la generación de guiones publicitarios UGC (user-generated content) para TikTok, es decir, textos de anuncios con formato de testimonio o creación de contenido nativo de la plataforma. El problema que aborda es concreto: producir guiones que maximicen la probabilidad de retención y visualizaciones frente a guiones reales ya publicados.

El proyecto incluye, además del adaptador, un juez de visualizaciones (Views Judge) entrenado con 4.000 pares reales de recuentos de visualizaciones, un filtro de texto sin sentido (gibberish filter) y una compuerta lógica (logic gate), junto con scripts de entrenamiento y una metodología completa. El adaptador se entrenó sobre 397 guiones reales de anuncios UGC de TikTok con 680 millones de visualizaciones combinadas, extraídos de un análisis de 2.958 anuncios de 332 marcas, con 26 marcas reservadas para prueba.

La relevancia del modelo es metodológica más que de escala: demuestra que con entrenamiento de coste cero en la capa gratuita de Tinker y un pipeline de rejection sampling se puede superar (según las métricas del autor) a un modelo frontera como Claude Opus 5.5 en una tarea creativa acotada. No se dispone de información sobre la arquitectura interna ni el tamaño del modelo base Inkling-2-Mini en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre thinkingmachines/Inkling-2-Mini (arquitectura del modelo base no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 0,0 GB; adaptador LoRA para Tinker) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante la plataforma Tinker sobre el modelo base thinkingmachines/Inkling-2-Mini. No se especifica en la información disponible la arquitectura del modelo base (transformer, MoE, híbrido), su número de parámetros ni su ventana de contexto. El entrenamiento se realizó en la capa gratuita de Tinker, con coste de cómputo declarado de 0 dólares.

El dataset de entrenamiento consta de 397 guiones reales de anuncios UGC de TikTok con 680 millones de visualizaciones combinadas (mediana de 788.000 visualizaciones por guion), seleccionados a partir de un análisis de 2.958 anuncios de 332 marcas. Se reservaron 26 marcas completas para evaluación, evitando fuga de información entre entrenamiento y prueba. El pipeline incorpora rejection sampling con una ronda de auto-mejora: se generaron 1.999 borradores, de los cuales 130 se descartaron por gibberish, 160 fallaron la compuerta lógica y 168 ganadores se conservaron para reentrenamiento. También se entrenó un juez de visualizaciones (Views Judge) sobre 4.000 pares reales de recuentos de visualizaciones, que actúa como señal de recompensa para seleccionar borradores.

## Capacidades

- Generación de guiones publicitarios UGC para TikTok en inglés, con estructura de gancho, desarrollo y llamada a la acción propia del formato.
- Escritura de texto creativo orientado a marketing y contenido de marca.
- Evaluación comparativa de guiones mediante el Views Judge asociado, que predice qué guion obtendrá más visualizaciones (64,1% de precisión en pares de marcas no vistas).
- Filtrado de texto sin sentido (gibberish filter) y verificación lógica (logic gate) integrados en el pipeline de generación.
- Generación multi-borrador con selección por rejection sampling.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Generación de guiones para anuncios de TikTok: el adaptador produce borradores de guiones UGC a partir de un brief de marca, con estructura y tono calibrados sobre guiones reales de alto rendimiento; es adecuado porque el entrenamiento se hizo sobre 397 guiones con 680 millones de visualizaciones.
- Priorización de creatividades en un equipo de marketing: dado un conjunto de guiones candidatos para una misma marca, el Views Judge asociado ordena cuáles tienen mayor probabilidad de retención, permitiendo asignar presupuesto de producción a los mejores.
- Escalado de producción de contenido para agencias: con generación multi-borrador y filtros automáticos (gibberish y lógica), un equipo pequeño puede generar y descartar borradores de forma automatizada antes de la revisión humana.
- Investigación sobre alineación creativa: el pipeline de rejection sampling con juez de recompensa sirve como caso de estudio reproducible de entrenamiento con señal débil (visualizaciones) en tareas subjetivas.
- Prototipado rápido de campañas para marcas nuevas: al haberse evaluado con marcas no vistas, el modelo generaliza a briefs de marcas fuera del conjunto de entrenamiento, lo que permite usarlo en fases de pitch.
- Formación de redactores publicitarios: el modelo puede generar variantes de un mismo brief para que un equipo humano compare enfoques y aprenda patrones de estructura viral.
- Automatización de pruebas A/B creativas: la combinación de generador y juez permite pre-filtrar variantes antes de lanzar pruebas pagadas en la plataforma.

## Benchmarks y rendimiento

| Benchmark | Inkling-2-Mini-ugc-writer-v1 | Claude Opus 5.5 | Referencia sin entrenar |
|---|---|---|---|
| Probabilidad media de superar al guion viral real (59 briefs retenidos) | 68,0% | 53,5% | no disponible |
| Victorias cara a cara en el mismo brief | 53/59 | no disponible | no disponible |
| Precisión del Views Judge en pares de marcas no vistas (326 pares) | 64,1% (Brier 0,237) | no disponible | 53,4% (Brier 0,398) |

Los datos provienen de la model card y de METHODOLOGY.md del autor. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Inkling-2-Mini, cuyo tamaño no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador está entrenado para Tinker; no se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-ugc-writer-v1 | no disponible (LoRA) | no disponible | 68,0% de probabilidad de superar al guion viral real; 53/59 victorias | MIT | Hugging Face |
| Claude Opus 5.5 | no disponible | no disponible | 53,5% de probabilidad; sin datos de victorias cara a cara | propietaria | API |
| Inkling-2-Mini (base) | no disponible | no disponible | no disponible en esta tarea | no disponible | Hugging Face |

No se dispone de información sobre otros adaptadores o modelos especializados en guiones UGC con los que comparar de forma directa.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en inglés; no se garantiza calidad en otros idiomas.
- El tamaño del dataset de entrenamiento es reducido (397 guiones de 332 marcas), lo que puede limitar la generalización a nichos muy distintos de los representados.
- La métrica principal (visualizaciones) es una señal ruidosa y correlacionada con factores externos a la calidad del guion (algoritmo, presupuesto de promoción, cuenta que publica); el propio autor reporta un Brier de 0,237 en el juez, lejos de una predicción fiable.
- Los resultados comparativos con Claude Opus 5.5 provienen del autor y no han sido replicados de forma independiente.
- Riesgo de alucinación y de afirmaciones no verificables sobre productos o marcas en los guiones generados; requiere revisión humana antes de publicar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación por parte de la comunidad.
- Aunque la licencia es MIT, el uso comercial del adaptador puede estar condicionado por la licencia del modelo base thinkingmachines/Inkling-2-Mini, que no se detalla en la información disponible.
- No se documentan formatos de pesos ni procedimientos de despliegue fuera de Tinker, lo que dificulta la integración en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/priyanshujoshi999/Inkling-2-Mini-ugc-writer-v1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Metodología y benchmarks: https://huggingface.co/swunicorn/Inkling-2-Mini-ugc-writer-v1/blob/main/METHODOLOGY.md
- Dataset de evaluación y salidas: https://huggingface.co/datasets/swunicorn/ugc-script-arena-v1
