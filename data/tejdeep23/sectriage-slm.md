# TejDeep23/SecTriage-SLM

## Resumen

SecTriage-SLM es un adaptador LoRA sobre Qwen3-4B-Base, desarrollado por TejDeep23, especializado en la triaje de hallazgos de seguridad de aplicaciones (AppSec). El modelo recibe una vulnerabilidad detectada por escáneres como Snyk, Black Duck, Qualys o RHACS —con su contexto de despliegue— y devuelve un veredicto JSON estricto con la prioridad, si es explotable, la justificación, la remediación concreta y un título de PR listo para usar.

El problema que resuelve es la priorización ciega por CVSS: un CVSS 10.0 en una dependencia de test o en `log4j-api` sin `log4j-core` en el classpath se marca como crítico aunque no sea explotable. SecTriage-SLM aprende a decidir la prioridad a partir del contexto (alcance, exposición, alcanzabilidad, backports de distro y precondiciones de explotación). Fue entrenado en la plataforma Adaption para el Adaptive Intelligence Challenge de diciembre de 2026, con 1.200 ejemplos sintéticos de triaje más 1.800 filas de aumento de dominio, y evaluado sobre 173 hallazgos retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con adaptador LoRA sobre Qwen3-4B-Base |
| Parametros totales | No disponible (adaptador LoRA sobre base de 4B; rango 32, alpha 64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion GGUF no documentada) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64, con dropout 0, aplicado a todas las proyecciones de atención y MLP de Qwen3-4B-Base. El entrenamiento usó learning rate 1e-4 con scheduler coseno y 5% de warmup, 3 épocas, pérdida solo sobre las completions y una GPU H100. La pérdida de entrenamiento bajó de aproximadamente 1,45 a 0,9, y la de validación de 1,17 a 1,02; el log completo está en `trainer_state.json` del repositorio.

Los datos de entrenamiento se generaron sintéticamente a partir de una especificación detallada: esquema fijo de entrada/salida, reglas de prioridad aplicadas en orden (False-Positive → Low → Critical → High → Medium), una lista ancla de CVE y "pares de contraste" donde el mismo CVE recibe prioridades distintas según el contexto. Se generaron 1.200 ejemplos de triaje y se añadieron 1.800 filas de aumento de dominio con AutoScientist (3.000 filas totales), manteniendo los datos de triaje en torno al 40% del entrenamiento. Un control automatizado detectó que solo el 41% de las filas generadas estaban limpias (364 entradas con texto de persona irrelevante, 278 CVE fuera de la lista ancla, versiones de corrección inventadas); `clean_dataset.py` reparó o descartó esas filas, dejando 1.031 limpias. El conjunto de test se limpió igual, de 205 a 173 filas.

## Capacidades

- Triaje estructurado de hallazgos de seguridad: devuelve JSON estricto con `priority`, `is_exploitable`, `rationale`, `remediation` y `pr_title`.
- Priorización contextual: distingue alcance (runtime/test), exposición (internet-facing/interna), alcanzabilidad y backports de distro.
- Tipos de hallazgo cubiertos: CVE de dependencias Maven, npm y PyPI, CVE de imágenes de contenedor, secretos filtrados y malconfiguraciones de infraestructura.
- Soporte de pares de contraste: el mismo CVE puede recibir prioridades distintas según el contexto de despliegue.
- Generación de títulos de PR en formato Conventional Commits (máximo 72 caracteres).
- Remediación con versión concreta: usa la versión `fixed_in` del input; 0,0% de versiones inventadas en la evaluación.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje automático en pipelines de DevSecOps: el modelo se integra entre el escáner (Snyk, Black Duck, Qualys, RHACS) y el sistema de tickets para asignar prioridad real en lugar de la puntuación CVSS bruta, reduciendo el ruido de alertas críticas no explotables.
- Supresión justificada de falsos positivos: en el ejemplo de la model card, detecta que `log4j-api` sin `log4j-core` en el classpath no es explotable y genera una entrada de ignore con justificación y revisión a 90 días.
- Generación de PRs de remediación: el campo `pr_title` en Conventional Commits permite abrir automáticamente pull requests con la versión corregida indicada en el hallazgo.
- Gestión de secretos filtrados y malconfiguraciones de infraestructura: el modelo cubre también estos tipos de hallazgo, no solo CVE de dependencias, por lo que sirve como capa única de triaje para distintos escáneres.
- Enriquecimiento de alertas en plataformas de seguridad: el JSON estructurado (con `rationale` de 1-2 frases que nombra el hecho contextual decisivo) se puede volcar directamente en dashboards o sistemas de ticketing para que el ingeniero entienda la decisión sin abrir el hallazgo.
- Evaluación comparativa de riesgo en auditorías: al aplicar reglas de prioridad consistentes y reproducibles, el modelo puede usarse para clasificar de forma homogénea hallazgos históricos de distintos equipos.

## Benchmarks y rendimiento

Evaluación sobre 173 hallazgos retenidos de un conjunto de test generado por separado, sin solapamiento exacto ni casi duplicado con el entrenamiento. Mismo system prompt e inputs para ambos modelos, decodificación greedy.

| Metrica | Base (Qwen3-4B-Base) | SecTriage-SLM |
|---|---|---|
| Precision de prioridad | 34,1% | 59,0% |
| Macro-F1 de prioridad | 0,284 | 0,508 |
| F1 de explotabilidad | 0,735 | 0,818 |
| Remediacion con version correcta | 87,1% | 95,7% |
| Remediacion con version inventada (menor es mejor) | 0,0% | 0,0% |
| JSON valido (primer objeto JSON de la respuesta) | 100% | 100% |
| JSON valido (respuesta completa estricta) | 100% | 95,4% |

La evaluación propia de AutoScientist reporta una tasa de victoria del 90% para el modelo adaptado frente al 10% del base. Nota: el modelo ajustado a veces envuelve el JSON en tokens sobrantes de la plantilla de chat de Qwen3; las métricas de calidad se calculan sobre el primer objeto JSON de cada respuesta con la misma regla para ambos modelos. En producción conviene extraer el primer objeto JSON y validarlo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al ser un adaptador LoRA sobre Qwen3-4B-Base, los requisitos son los del modelo base de 4B más el adaptador (repositorio de 0,3 GB).
- GPU recomendadas: el entrenamiento se realizó en 1× H100; la evaluación se ejecutó en Google Colab con una T4, lo que indica que la inferencia cabe en GPUs de gama media.
- Cabe en GPU de consumo: sí, según la evaluación en T4; no se detallan otras GPUs concretas.
- Opciones de despliegue: `transformers` + `peft` + `accelerate` (según el snippet de uso de la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SecTriage-SLM | Adaptador LoRA sobre Qwen3-4B-Base | No disponible | Triaje de seguridad AppSec con salida JSON | Apache-2.0 | Hugging Face |
| Qwen3-4B-Base | 4B | No disponible | Modelo base generalista | Apache-2.0 | Hugging Face |
| Alternativas especializadas en triaje de vulnerabilidades | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (triaje de hallazgos de seguridad con salida estructurada). La comparación directa disponible es con su propio modelo base, Qwen3-4B-Base, sobre el que el adaptador mejora la precisión de prioridad de 34,1% a 59,0% y el macro-F1 de 0,284 a 0,508.

## Limitaciones y advertencias

- El modelo ajustado produce JSON estricto en el 95,4% de las respuestas completas (frente al 100% del base): a veces envuelve el JSON en tokens sobrantes de la plantilla de chat de Qwen3. En producción hay que extraer el primer objeto JSON y validarlo.
- La precisión de prioridad es del 59,0%: aunque mejora sustancialmente al base, sigue siendo insuficiente para automatizar decisiones sin revisión humana en casos críticos.
- Entrenado solo en inglés: no hay soporte multilingüe documentado.
- Los datos de entrenamiento son sintéticos (1.200 ejemplos generados más 1.800 de aumento); el control de calidad detectó que solo el 41% de las filas generadas estaban limpias, y el entrenamiento usó el dataset de Adaption tal como se generó, no la versión reparada.
- Riesgo de alucinación en versiones de corrección: aunque la evaluación reporta 0,0% de versiones inventadas en el conjunto de test, el proceso de generación sí produjo versiones inventadas en algunas filas, lo que indica que el riesgo existe fuera de la distribución evaluada.
- Licencia Apache-2.0: permite uso comercial, pero al ser un adaptador sobre Qwen3-4B-Base conviene verificar también los términos del modelo base.
- El repositorio tiene 42 descargas y 1 like: es un modelo reciente (creado en diciembre de 2026) con validación comunitaria mínima.
- No se documentan sesgos conocidos ni limitaciones de longitud de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TejDeep23/SecTriage-SLM
- Repositorio de código y scripts de evaluación: https://github.com/nani23-c/sectriage-slm
- Plataforma de entrenamiento Adaption: https://adaptionlabs.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
