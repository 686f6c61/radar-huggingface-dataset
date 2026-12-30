# silly-kicks/xcross-attempt-v1

## Resumen
xCrossAttempt v1 (`sc_extended`) es un clasificador tabular XGBoost determinista desarrollado por silly-kicks dentro de su librería de analítica deportiva homónima. Estima la probabilidad de que el equipo en posesión intente un centro en aproximadamente un segundo alrededor de un fotograma de tracking, un planteamiento anclado al estado y reformulado respecto al tratamiento a nivel de emisor de Cao et al. (arXiv:2505.11841).

El modelo incluye 7 de los 8 factores de confusión del artículo (se omite la posición del centrador, sin proxy fiable solo con tracking) y añade un bloque aislable de posición del portero, que era el hueco principal del trabajo original. Se entrenó con 16 características con velocidad sobre coordenadas relativas a portería, con 115 partidos (7 IDSSE y 108 SkillCorner), de los cuales 98 no son redistribuibles: solo se publican los parámetros aprendidos.

Su relevancia es metodológica y de reproducibilidad: demuestra un flujo de publicación de pesos que no filtra datos de proveedor y aplica controles de integridad en carga (SHA256 y huella de quiralidad). No obstante, la sonda GK de TF-19 no supera su puerta de validación (`tf19_ready: false`), por lo que el componente de portero no debe usarse como base de consumidores aguas abajo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost determinista (clasificador de árboles reforzados) sobre características tabulares |
| Parametros totales | No disponible en número de parámetros; solo se publican umbrales de partición, índices de características y valores de hoja |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; el modelo opera sobre fotogramas de tracking individuales (contexto temporal de ~1 s alrededor del fotograma) |
| Tipos de cuantizacion | No aplica (modelo de árboles; no hay cuantización de pesos) |
| Idiomas soportados | Inglés (etiqueta `language: en`); el modelo no procesa texto libre |
| Licencia | MIT |
| Formato de pesos | `model.json` (serialización XGBoost) y `metrics.json`; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento
`XCrossAttemptModel` es un clasificador tabular XGBoost con decisión determinista. Trabaja con 16 características (variante `faithful`, con velocidad) en coordenadas relativas a portería obtenidas mediante el ayudante `_geometry`, y aplica un filtro de dominio de balón vivo y área amplia. La variante `position_only` del repositorio hermano elimina las características de velocidad y queda en 15 características, pensada para fotogramas sin velocidad (por ejemplo, freeze frames de StatsBomb-360); la librería la selecciona automáticamente.

El entrenamiento cubre 115 partidos (7 IDSSE y 108 SkillCorner), con 407.058 filas y 17.918 positivos (tasa base del 4,4 %). No se redistribuye ningún dato crudo de proveedor: solo parámetros aprendidos, de modo que no es posible reajustar el modelo únicamente con datos públicos. La carga es fail-closed con dos comprobaciones independientes: verificación SHA256 antes de parsear y huella de quiralidad sobre un fotograma sonda asimétrico en el eje y, que lanza error tanto en caso de discrepancia como de ausencia. Un guard de `base_score` corrige la serialización con cadenas entre corchetes de xgboost 3.x que 2.x descarta silenciosamente a 0,5. Los pesos aprenden la puntuación por periodo (ADR-138).

## Capacidades
- Clasificación binaria tabular: estima P(el equipo en posesión intenta un centro en ~1 s alrededor del fotograma de tracking).
- Puntuación por periodo adaptada a los pesos publicados (ADR-138).
- Selección automática de variante con y sin velocidad (`default`/`sc_extended` frente a `position_only`).
- Verificación de integridad en carga mediante SHA256 y huella de quiralidad.
- No dispone de generación de texto, razonamiento en lenguaje natural, código, matemáticas, visión, audio, tool calling ni capacidades de agente.
- No es multilingüe: el único idioma declarado es inglés y no hay procesamiento lingüístico.

## Casos de uso
- Investigación causal sobre centros en fútbol: usar la puntuación como control de confusión en estudios que intenten aislar el efecto de la posición del portero, siempre que se acepte que la puerta TF-19 aún no se supera.
- Análisis táctico de posesión amplia: alimentar pipelines de videoanálisis con fotogramas de tracking con velocidad para identificar ventanas de ~1 s con mayor propensión a centros.
- Monitorización de proveedores de tracking: comparar las salidas del modelo entre lotes de datos (IDSSE frente a SkillCorner) para detectar deriva en la estimación de velocidades del balón, como el incidente de las 2.672 filas con dígitos distintos.
- Evaluación de calidad de datos sin velocidad: emplear la variante `position_only` sobre freeze frames de StatsBomb-360 cuando no se dispone de velocidad y se necesita una señal tabular consistente.
- Banco de pruebas de reproducibilidad: servir como ejemplo de publicación de modelos entrenados con datos restringidos, verificando en carga el hash de pesos y la huella de quiralidad en entornos de CI.
- Docencia y auditoría metodológica: ilustrar el diseño de bloques de confusión aislables y su validación con pruebas de sustitución de portero frente a un control de defensa más cercano.

## Benchmarks y rendimiento
Validación cruzada de 5 pliegues fuera de pliegue (out-of-fold):

| Metrica | Valor | Referencia |
|---|---|---|
| PR-AUC | 0,1319 (± 0,0157) | tasa base 0,0440 |
| Brier | 0,0401 | Brier de tasa base 0,0421 |
| Log loss | 0,1594 | 0,1805 (tasa de los pliegues de entrenamiento) |

Habilidad de Brier: +0,046 en SkillCorner y +0,050 en IDSSE (7 partidos). Son estimaciones de validación cruzada, no del ajuste publicado. El ajuste de la versión 4.160.0 obtuvo PR-AUC de 0,1328 (± 0,0163) y habilidad de Brier de +0,048; este obtiene +0,047. Ambos se entrenaron con las mismas 407.058 filas y los mismos 17.918 positivos; 1.825 filas cambian de puntuación porque la puntuación DFL incluye los 3 goles de penalti desde 4.164.0 (ADR-137). No debe compararse con el 0,125 de 4.159.0, ya que las etiquetas de los 7 partidos de la DFL cambiaron en 4.160.0 (ADR-147).

Sonda de sustitución de portero TF-19 (200 fotogramas):

| Metrica | Valor | Resultado |
|---|---|---|
| `gk_median_abs_delta` | 0,00229 | — |
| `nearest_def_median_abs_delta` | 0,00227 | — |
| Ratio GK / control | 1,01× | No cumple (requiere ≥ 2,0) |
| Suelo absoluto | 0,00229 | No cumple (requiere ≥ 0,01) |
| `tf19_ready` | false | — |

Sin el bloque de portero, el PR-AUC fuera de pliegue es 0,0011 más alto, por lo que el bloque no ayuda a esta puntuación.

## Requisitos de hardware
- VRAM estimada: no aplica GPU; el modelo es un XGBoost tabular de tamaño reducido en `model.json` (no se indica el tamaño exacto del archivo).
- GPU recomendadas: ninguna en particular; la inferencia es viable en CPU.
- ¿Cabe en GPU de consumo? No es un criterio relevante: se ejecuta en CPU en portátiles y servidores modestos.
- Opciones de despliegue: librería `silly-kicks` con extra `xcross` (`pip install silly-kicks[xcross]`, versión >= 4.165.0). No hay soporte de vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explícita; el coste es el de una inferencia XGBoost sobre 16 características por fotograma, despreciable frente al acceso a disco o red.

## Comparativa con modelos similares
| Modelo | Tipo | Características / variante | Licencia | Disponibilidad |
|---|---|---|---|---|
| xCrossAttempt v1 `sc_extended` (este) | XGBoost tabular | 16 características con velocidad; 115 partidos | MIT | Hub y paquete `silly-kicks` |
| xCrossAttempt `position_only` | XGBoost tabular | 15 características sin velocidad | MIT | Hub (`silly-kicks/xcross-attempt-position-only-v1`) y paquete |
| Cao et al. (arXiv:2505.11841) | Enfoque a nivel de emisor | 8 factores de confusión | No disponible | Artículo; código no disponible en la información aportada |
| Variante `public` (17 partidos) | XGBoost tabular | Con velocidad, solo datos públicos | MIT | No publicada: no superó su puerta de aceptación |

## Limitaciones y advertencias
- El bloque de posición del portero no supera la puerta TF-19 (`tf19_ready: false`); no debe construirse ningún consumidor TF-19 sobre esta superficie. La variante `position_only` tampoco la supera.
- Posiciones estimadas por el proveedor: portero, jugadores de campo y balón se leen tal cual los entrega el proveedor, estén estimados o no.
- Reproducibilidad restringida: no es posible reajustar el modelo con partidos públicos, porque 98 de los 115 partidos pertenecen a SkillCorner y no son redistribuibles. `metrics.json` marca `restricted`.
- Dependencia estricta de la versión: requiere `silly-kicks >= 4.165.0`. Versiones anteriores a 4.159.0 cargan los pesos con aviso y aplican otra puntuación; `from_variant("public")` lanza `FileNotFoundError`.
- Deriva entre versiones: 1.825 filas cambian de puntuación por el tratamiento de penaltis en la DFL (ADR-137) y las etiquetas de los 7 partidos DFL cambiaron en 4.160.0 (ADR-147); no compare PR-AUC entre versiones.
- Alcance estrecho: no cubre generación de texto, visión, audio, tool calling ni agentes; solo puntuación tabular sobre fotogramas de tracking con filtro de balón vivo y área amplia.
- Licencia MIT: permite uso comercial, pero la restricción de redistribución afecta a los datos de origen, no a los pesos publicados.
- Riesgo de alucinación: no aplica en el sentido habitual de un modelo de lenguaje, pero sí existe riesgo de extrapolación fuera de la distribución de 115 partidos (ligas y competiciones no representadas).

## Enlaces
- Hugging Face: https://huggingface.co/silly-kicks/xcross-attempt-v1
- Variante sin velocidad: https://huggingface.co/silly-kicks/xcross-attempt-position-only-v1
- Artículo de referencia: https://arxiv.org/abs/2505.11841
- Repositorio y librería: `pip install silly-kicks[xcross]` (no se proporciona URL del repositorio en la información disponible)
