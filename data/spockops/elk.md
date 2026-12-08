# spockops/elk

## Resumen

Elk 1.0 es un modelo tabular de clasificación desarrollado por SpockOps que estima la probabilidad de que un despliegue en producción salga mal antes de que llegue a producción. Se publica como dos artefactos ONNX independientes: `elk-strict.onnx`, que predice si un despliegue será revertido o deshecho, y `elk-trouble.onnx`, que amplía el objetivo a fallos inusuales, reversiones y deshaceres. El modelo se integra en la regla de protección de despliegues de SpockOps y se libera con licencia Apache 2.0 para que cualquiera pueda verificar sus afirmaciones.

Técnicamente no es un modelo de lenguaje ni una red profunda de gran tamaño: es un clasificador tabular de tipo "una entrada, una probabilidad de salida" que consume 47 características numéricas por despliegue y se ejecuta exclusivamente en CPU mediante ONNX Runtime, sin GPU, sin servicio alojado y sin llamadas de red. Está entrenado únicamente con historial público de despliegues (29.750 despliegues), nunca con datos de clientes, y se evalúa de forma estrictamente fuera de muestra por repositorio y por organización para evitar que memorice qué proyectos son problemáticos.

Su relevancia actual radica en que aplica evaluación de riesgo a un dominio operativo concreto (CI/CD y SRE) con métricas honestas: ROC AUC de 0,794 para strict y 0,666 para trouble, con intervalos de confianza y comparación frente a reglas simples. Es un ejemplo de modelo pequeño, auditable y desplegable en cualquier runner de GitHub Actions.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificador tabular (dos artefactos ONNX: `elk-strict`, `elk-trouble`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 47 características numéricas por despliegue) |
| Tipos de cuantización | no disponible (los pesos se distribuyen en formato ONNX) |
| Idiomas soportados | no disponible (no procesa texto; entrada numérica) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`elk-strict.onnx`, `elk-trouble.onnx`) |

## Arquitectura y entrenamiento

El modelo es un clasificador tabular binario que recibe una matriz `inputs` de forma `[n, 47]` en coma flotante de 64 bits y devuelve `risk` (`[n]`) y `probabilities` (`[n, 2]`). Las 47 características describen el cambio respecto al historial del propio servicio (rangos percentiles de commits, ficheros, adiciones, borrados, autores y churn), los tipos de fichero tocados (workflow, migración, infraestructura, dependencia, configuración, código), la autoría (proporción de bots, agentes y cambios sin pull request), el historial de fallos y reversiones del servicio, y el momento del despliegue (hora codificada como seno/coseno, fin de semana, viernes, horas desde el despliegue anterior, despliegues en las últimas 24 h y 7 días). Los valores desconocidos se codifican como `NaN` y el modelo los imputa sabiendo que faltaban. No lee código fuente, nombres ni logins.

El entrenamiento se realizó exclusivamente con historial público de despliegues: 29.750 despliegues, de los cuales 398 (1,3 %) fueron revertidos o deshechos (objetivo strict) y 2.128 (7,2 %) entraron en la categoría trouble. Ambos modelos usan pesos de clase balanceados, de modo que `risk` ordena bien los despliegues pero no es una frecuencia calibrada. La evaluación es fuera de muestra por repositorio y por organización, con métricas adicionales (average precision y lift) recogidas en `evaluation.json`. No se documenta en la información disponible el algoritmo exacto de aprendizaje, el número de árboles o capas, ni si hubo ajuste fino o calibración posterior.

## Capacidades

- Clasificación binaria de riesgo de despliegue: probabilidad de reversión/deshacer (strict) o de problema amplio (trouble).
- Puntuación por despliegue individual con salida `risk` y vector `probabilities` de dos clases.
- Manejo explícito de valores ausentes mediante `NaN`, sin necesidad de imputación previa por parte del usuario.
- Ejecución en CPU pura con ONNX Runtime (`CPUExecutionProvider`), sin GPU ni red.
- Integración en pipelines de CI/CD y en reglas de protección de GitHub Actions.
- Ranking de despliegues para priorizar revisión humana (no aprueba ni bloquea por sí mismo).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: su entrada es exclusivamente numérica.

## Casos de uso

- Puerta de calidad en GitHub Actions: invocar `elk-strict.onnx` sobre las 47 características del despliegue antes del merge o del despliegue y usar `risk` para etiquetar el PR como "revisar con más detalle" cuando supere un umbral, sin bloquear automáticamente.
- Priorización de la cola de revisión de cambios: ordenar los despliegues pendientes por `risk` para que el revisor humano atienda primero el 10 % más arriesgado, donde el modelo captura el 48 % de las reversiones (frente al 21 % de la mejor regla simple).
- Monitorización de riesgo por servicio: agregar las puntuaciones por repositorio u organización para detectar equipos o servicios con patrones de cambio sistemáticamente arriesgados y orientar formación o revisiones de proceso.
- Análisis post-incidente: puntuar retrospectivamente el historial de despliegues de un servicio para identificar qué características (churn, tocar workflows, despliegues en viernes) correlacionan con reversiones y ajustar políticas internas.
- Despliegue en entornos con restricciones de red: al ejecutarse solo en CPU y sin llamadas de red, encaja en runners autoalojados, entornos air-gapped o pipelines con requisitos de soberanía de datos.
- Evaluación comparativa de políticas de cambio: usar `elk-trouble.onnx` para medir si una nueva política de despliegues (por ejemplo, prohibir cambios en viernes o exigir pull request) reduce la proporción de despliegues en el decil de mayor riesgo.
- Filtro previo en sistemas de aprobación: combinar la salida `risk` con reglas existentes de la organización para enrutar solo los despliegues de riesgo alto a revisión adicional, reduciendo la carga de revisiones manuales.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente, `verified: false`). Evaluación fuera de muestra por repositorio y por organización sobre 29.750 despliegues públicos.

| Modelo | Tarea | Métrica | Valor |
|---|---|---|---|
| elk-strict | Revertido o deshecho | ROC AUC por repositorio | 0,794 |
| elk-strict | Revertido o deshecho | ROC AUC por organización | 0,798 |
| elk-strict | Revertido o deshecho | Recall en el 10 % más arriesgado (por repositorio) | 0,482 |
| elk-trouble | Fallo inusual, revertido o deshecho | ROC AUC por repositorio | 0,666 |
| elk-trouble | Fallo inusual, revertido o deshecho | ROC AUC por organización | 0,632 |
| elk-trouble | Fallo inusual, revertido o deshecho | Recall en el 10 % más arriesgado (por repositorio) | 0,237 |

Comparación con reglas simples recogida en la model card:

| Modelo | Mejor regla simple (ROC AUC) | Aleatorio | Recall en 10 % más arriesgado (Elk) | Recall regla simple |
|---|---|---|---|---|
| Strict | 0,62 (mayor que lo habitual) | 0,50 | 0,48 | 0,21 |
| Trouble | 0,54 (toca un fichero de workflow) | 0,50 | 0,24 | 0,15 |

En el quinto más reciente (5.950 despliegues no vistos), strict ordenó correctamente el 84 % de las veces, aunque ese subconjunto solo contiene 39 reversiones. El autor advierte que la accuracy es engañosa por el desbalance: un modelo que declarase todo seguro tendría 98,7 % de accuracy en strict y 92,8 % en trouble sin detectar nada.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU mediante ONNX Runtime (`CPUExecutionProvider`).
- GPU recomendadas: ninguna; no requiere GPU.
- Cabe en cualquier CPU consumer, runner de CI o contenedor ligero; el tamaño del repositorio es de 0,0 GB.
- Opciones de despliegue: ONNX Runtime (Python, C++, etc.), integración en GitHub Actions, contenedores con `onnxruntime` instalado. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un clasificador tabular sobre 47 características y ejecutarse en CPU, se espera latencia muy baja por fila, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de clasificación tabular de riesgo de despliegue en la documentación proporcionada. La model card compara Elk con reglas simples (mayor que lo habitual, tocar un fichero de workflow) y con el azar, pero no con otros modelos publicados de la misma categoría.

| Modelo | Parámetros | Contexto | ROC AUC (strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elk 1.0 (strict) | no disponible | no aplica | 0,794 | Apache 2.0 | Hugging Face (ONNX) |
| Regla simple "mayor que lo habitual" | no aplica | no aplica | 0,62 | no aplica | no aplica |
| Azar | no aplica | no aplica | 0,50 | no aplica | no aplica |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no está calibrado: `risk` de 0,6 no significa un 60 % de probabilidad de reversión; sirve para ordenar o para fijar umbrales, no como frecuencia.
- Entrenado solo con historial público de despliegues; puede no generalizar a organizaciones con procesos, herramientas o culturas de despliegue muy distintas a las del conjunto de entrenamiento.
- Rendimiento modesto en el objetivo trouble (ROC AUC 0,666 por repositorio, 0,632 por organización; recall 0,237 en el 10 % más arriesgado), por lo que su uso debe ser de apoyo, no de decisión automática.
- Los resultados son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- Depende de que las 47 características se calculen exactamente como lo hace SpockOps; la model card advierte que las puntuaciones solo se sostienen con esa computación.
- No lee código fuente, nombres ni logins, lo que limita la señal disponible a metadatos del cambio y del historial del servicio.
- No aprueba ni bloquea despliegues por sí mismo; está diseñado como un ranking para revisión humana.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de atribución y ausencia de garantías del modelo.
- No se documentan sesgos específicos ni evaluación por subgrupos (tipo de repositorio, lenguaje, tamaño de equipo) en la información disponible.
- Riesgo de alucinación no aplica (no genera texto), pero sí riesgo de falsos negativos en despliegues de alto impacto no representados en el historial público.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spockops/elk
- SpockOps: https://spockops.com
- Fichero de evaluación: `evaluation.json` (referenciado en la model card del repositorio de Hugging Face)
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
