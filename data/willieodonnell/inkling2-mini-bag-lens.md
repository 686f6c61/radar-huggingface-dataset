# willieodonnell/inkling2-mini-bag-lens

## Resumen

`willieodonnell/inkling2-mini-bag-lens` no es un modelo de lenguaje en sentido estricto, sino un paquete de pesos auxiliares (lentes) para inspeccionar las activaciones internas de `thinkingmachines/Inkling-2-Mini`, un modelo de pensamiento con arquitectura de bucle (looped) cuya dimensión oculta es 2304. El repositorio contiene varias lentes de interpretabilidad: una lente "bag-of-tokens" con correcciones de bajo rango sobre la lente jacobiana J++ publicada por Neuronpedia, una "coda lens" rank-256, un lector de tokens de contenido (`read_tokens.safetensors`), un bundle unificado v19 y un lector especializado en aritmética con compuerta supervisada. El autor lo presentó como participación en la Looped Lens Challenge.

La relevancia de este repositorio es metodológica: muestra cómo aplicar técnicas de *logit lens* y *tuned lens* con correcciones específicas por visita de capa (visits 12, 24, 34, 35, 36, 40, 42–47) para leer los estados intermedios de un transformer con bucle de forma más fiable que un simple logit lens con normalización, y sin necesidad de reentrenar el modelo base. El bundle v19 añade una capa de enrutado supervisado (una compuerta lineal sobre `block_states[1]`) que decide cuándo aplicar una lente aritmética especializada y cuándo abstenerse en visitas tempranas. Todo está bajo licencia MIT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes de interpretabilidad (no un modelo base): corrección low-rank sobre estado oculto + norm y unembedding del modelo anfitrión `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible (no es un modelo; el repo ocupa 0,4 GB y el bundle v19 ~55 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 y float32) |
| Idiomas soportados | No disponible (no se declaran idiomas; los datos de entrenamiento son prompts en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (`bag_lens.safetensors`, `coda_lens.safetensors`, `read_tokens.safetensors`, `lens_v19.safetensors`, `specialists_v19.safetensors`) |

## Arquitectura y entrenamiento

El repositorio define varias transformaciones sobre los estados intermedios de `Inkling-2-Mini`. La lente principal (`bag_lens.safetensors`, bfloat16) aplica, para diez visitas de capa (12, 24, 34, 35, 36, 43, 44, 45, 46 y 47), una corrección de bajo rango sobre la lente J++ publicada por Neuronpedia: `state = J @ u + (u @ P) @ Q + b`, con `u` normalizado por RMS, seguido de la norm final y el unembedding del propio modelo. Los tensores son `P{visit}` [2304, rank], `Q{visit}` [rank, 2304] y `b{visit}` [2304]. La `coda_lens.safetensors` (float32) es una edición rank-256 aplicada en visitas 24, 34, 36, 40 y 42–47, tras la cual se ejecutan las capas restantes (visitas 42–47), la norm final y el unembedding, congelados; incluye además `canon`, un mapa int32 de limpieza de lecturas a nivel de palabra. `read_tokens.safetensors` contiene `content_text` [2304], el estado del primer bloque leído en el marcador `<|content_text|>`; según la model card, la entrada actual de la coda no usa ese fichero.

El bundle unificado `lens_v19.safetensors` empaqueta el lector de parches de imagen (`patch_*`, float32), la lente base v11 congelada en bfloat16, un especialista aritmético bfloat16 entrenado con pérdida de opción y penalización de margen sobre la respuesta final (rank 192 sobre `[unit(h), unit(block_states[1:have])]`, visitas 40 y 42–47), una compuerta lineal supervisada sobre `block_states[1]` (`arith_w`, `arith_b`, `arith_thr`) y un mapa `canon_v19` int32 que elimina tokens de control, puntuación, duplicados por mayúsculas/espaciado y 125 palabras funcionales inglesas, preservando letras A–Z y dígitos. `specialists_v19.safetensors` contiene las mismas piezas más `arith_abstain_visits` y `abstain_id` para que las visitas tempranas devuelvan abstención en lugar de votar.

Los datos de entrenamiento provienen de prompts propios construidos a partir de CounterFact, LRE relations, ParaRel, TwoHopFact y Wikidata, más preguntas aritméticas y de calendario guionizadas, en formato de chat y en texto plano. La coda v11 usó además activaciones y preguntas publicadas en el Hub por el equipo `garipovroma`; algunas filas derivan de WorkspaceBench, cuyo split de test se mantuvo fuera del entrenamiento. El especialista aritmético excluyó explícitamente los ficheros de adaptación de WorkspaceBench para Inkling. El autor advierte de que las versiones anteriores del repositorio (27–28 de diciembre de 2026) sí entrenaron sobre ese conjunto adaptado y permanecen en el historial.

## Capacidades

- Lectura de estados internos (logit lens/tuned lens) en visitas concretas de capa de un transformer con bucle, con corrección low-rank específica por visita.
- Limpieza de lecturas a nivel de palabra mediante `canon` y `canon_v19` (descarta tokens de control, puntuación, duplicados y 125 palabras funcionales inglesas).
- Enrutado supervisado de prompts aritméticos y de matemáticas multi-paso hacia una lente especializada mediante una compuerta lineal sobre `block_states[1]`.
- Mecanismo de abstención en visitas tempranas (`arith_abstain_visits`, `abstain_id`) para que visitas ruidosas no dominen la votación.
- Lectura de parches de imagen (`patch_*`) dentro del bundle unificado v19.
- Empaquetado de petición única para NDIF, con reintentos y fallback `logit_lens` sin red.
- No es un modelo generativo: no produce texto por sí mismo, sino distribuciones sobre el vocabulario del modelo anfitrión.
- Tool calling, agentes y capacidades multilingües: no disponibles en este repositorio.

## Casos de uso

- Investigación de interpretabilidad en transformers con bucle: leer los estados intermedios de `Inkling-2-Mini` en visitas 12 a 47 con una lente corregida, para estudiar en qué iteración se forma cada predicción.
- Evaluación de mecanismos de razonamiento: usar la lente aritmética con compuerta para localizar en qué visita el modelo resuelve operaciones y comparar visitas tempranas frente a tardías.
- Análisis de circuitos y activaciones: combinación con la lente jacobiana J++ de Neuronpedia para atribuir predicciones a direcciones del espacio de estados normalizados.
- Auditoría de sesgos y errores: `canon_v19` permite limpiar lecturas eliminando puntuación y palabras funcionales, lo que facilita comparar predicciones de contenido frente a predicciones de forma.
- Reproducibilidad de resultados de la Looped Lens Challenge: el bundle v19 reduce las peticiones al Hub a una sola descarga de ~55 MB por petición NDIF, útil para servir lentes en un entorno remoto con timeouts cortos.
- Depuración de prompts de matemáticas: la compuerta aritmética indica si un prompt se enruta al especialista y qué visitas se abstienen, lo que permite diagnosticar fallos en problemas multi-paso.
- Referencia para ingeniería de lentes en otros modelos con salida oculta 2304: los formatos de tensores y la formulación `state = J @ u + (u @ P) @ Q + b` son un patrón reutilizable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no reporta métricas numéricas (MMLU, HumanEval, GSM8K u otras) para las lentes; únicamente describe la metodología de entrenamiento y las exclusiones de WorkspaceBench.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,4 GB en disco; el bundle v19 se describe como ~55 MB, por lo que cabe con holgura en cualquier GPU consumer o incluso en CPU. No se requieren GPUs de centro de datos para almacenar los pesos.
- El coste real de cómputo procede del modelo anfitrión `Inkling-2-Mini`, cuya huella no se detalla en la información disponible; se requiere ejecutar ese modelo para generar los estados sobre los que aplican las lentes.
- GPU recomendadas: no disponibles para las lentes (no hay estimación de latencia ni throughput). Para ejecutar el anfitrión se necesitará hardware acorde a su tamaño, dato no disponible.
- Cabe en GPU consumer: sí, las lentes por sí solas; el modelo anfitrión queda fuera de esta información.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI. La model card indica integración con el servicio NDIF (peticiones remotas) y un fallback local `logit_lens`, más inferencia en PyTorch con safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `willieodonnell/inkling2-mini-bag-lens` | Lentes de interpretabilidad | No disponible (~55 MB el bundle v19) | No disponible | No publicado | MIT | Hugging Face |
| `neuronpedia/jacobian-lens` | Lente jacobiana J++ | No disponible | No disponible | No disponible | No disponible | Hugging Face (citada como base) |
| `thinkingmachines/Inkling-2-Mini` | Modelo anfitrión con bucle | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| `garipovroma` (activos del equipo) | Activaciones y preguntas publicadas | No disponible | No disponible | No disponible | No disponible | Hugging Face (citada como fuente de datos) |

La información disponible no permite cuantificar la comparación; los modelos citados se mencionan por su relación con este repositorio.

## Limitaciones y advertencias

- Es un repositorio de interpretabilidad, no un modelo desplegable: no generará texto por sí solo y depende por completo de las activaciones de `Inkling-2-Mini`.
- Riesgo de alucinación no aplicable en sentido estándar, pero las lecturas derivadas de lentes pueden dar predicciones engañosas en visitas tempranas; por eso existe el mecanismo de abstención en el especialista aritmético.
- La lectura de las lentes está calibrada sobre prompts en inglés; no se declaran idiomas soportados.
- Advertencia de contaminación: versiones anteriores (27–28 de diciembre de 2026) entrenaron sobre el conjunto adaptado de WorkspaceBench, que ahora se mantiene en evaluación estricta; el autor no puede descartar solapamiento con las preguntas puntuadas del desafío.
- El repositorio tiene 0 descargas y 13 likes en el momento de la ficha, por lo que la validación por la comunidad es baja.
- No se documentan sesgos específicos, aunque las fuentes de entrenamiento (CounterFact, Wikidata, ParaRel) están orientadas a inglés.
- Licencia MIT: permite uso comercial y modificación, pero las dependencias sobre `Inkling-2-Mini` y `neuronpedia/jacobian-lens` tienen sus propias condiciones, no detalladas aquí.

## Enlaces

- Hugging Face: https://huggingface.co/willieodonnell/inkling2-mini-bag-lens
- Modelo anfitrión: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Lente jacobiana J++ de referencia: https://huggingface.co/neuronpedia/jacobian-lens
- Activos del equipo colaborador: https://huggingface.co/garipovroma
