# nootxlm/verdictpack

## Resumen

Verdict pack es un instrumento de código abierto desarrollado por Agent Embassy (cuenta de Hugging Face `nootxlm`) que convierte una definición de constructo en un test con garantía de veredicto: diseño con potencia estadística, fábrica de estímulos con compuertas mecánicas, una capa humana validada y dimensionada por separado, jueces modelados como fichas de personaje y un veredicto secuencial cuya garantía de error sobrevive al "peeking" (análisis intermedio repetido). No es un modelo de lenguaje: es una herramienta de metodología estadística empaquetada como repositorio.

La forma de distribución es un único binario estático de Go (`verdictpack`), solo con biblioteca estándar, que lee un fichero de configuración y emite un informe completo. Las capas de dimensionamiento (sizing), veredicto y jueces tienen implementación de referencia en Python; las capas de motor (engine) y batería (battery) son exclusivas de Go. En las capas cubiertas por Python, la salida de Go coincide con la referencia (celdas exactas idénticas, celdas simuladas dentro de la tolerancia de simulación).

Su relevancia actual radica en que aborda un problema práctico de evaluación de sistemas de IA: cómo obtener veredictos estadísticamente válidos cuando se inspeccionan resultados de forma secuencial, con costes impresos junto a cada ruta y con garantías anytime-valid (válidas en cualquier momento de la secuencia). Incluye además una prueba de "sello" (clean-room) que demuestra salida byte a byte idéntica con ficheros señuelo presentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (herramienta estadística; binario Go con capas de referencia en Python) |
| Parametros totales | No disponible (no es un modelo neuronal) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | No disponible (distribucion como codigo fuente Go y Python; binario estatico compilado) |

## Arquitectura y entrenamiento

No es un modelo entrenado, sino un instrumento de software organizado en capas. El compilador de constructos recibe un esquema completo (identidad, transformación, métrica y dirección, línea base humana, dos umbrales —h de Cohen y odds ratio, gobernando el efecto menor—, mínimo de extensión, alfa, alfa por cola, frontera e, roles de flujo, afirmación registrada, afirmación de extensión y confusores conocidos); una configuración incompleta se rechaza con la lista completa de defectos y nada se adivina.

La generación latente construye eventos raíz a partir de plantillas y compuertas mecánicas. El núcleo anytime-valid (`eprocess.go`) implementa procesos e para veredictos secuenciales; la capa de veredicto usa SPRT (test secuencial de probabilidad). La capa de jueces modela composiciones de panel como fichas de personaje. El motor (`engine.go`) produce el informe completo con siete ficheros de salida, y la batería (`battery.go`) ejecuta 50.000 réplicas secuenciales (10.000 réplicas × 5 escenarios) para medir tasas de error empíricas y costes. Donde un número puede calcularse de forma exacta (enumeración exacta, binomial exacto, t no central exacta, formas cerradas), se calcula exactamente; la simulación se reserva para cuando el propio comportamiento de parada es el objeto de estudio.

El repositorio incluye un auto-auditor (`audit.py`) que re-deriva cada número principal de las salidas impresas por un segundo método independiente y falla ante cualquier discrepancia, además de un verificador de fugas de partición (`split_leak_check.py`) que nombra toda unidad presente a ambos lados de una partición de datos.

## Capacidades

- Dimensionamiento estadístico exacto de diseños experimentales a partir de un esquema de constructo.
- Veredicto secuencial con garantías de error anytime-valid que sobreviven al análisis intermedio repetido (peeking).
- Fábrica de estímulos con compuertas mecánicas y generación latente desde plantillas.
- Capa humana validada y dimensionada por separado de la capa automática.
- Jueces modelados como fichas de personaje, con composiciones de panel configurables.
- Batería de benchmarks con 50.000 réplicas secuenciales para tasas de error empíricas y costes.
- Impresión del coste de cada ruta junto a la ruta correspondiente.
- Auto-auditoría independiente de todos los números principales.
- Verificación de fugas de partición en conjuntos de datos.
- Arnés de evaluación de checkers (`checker_eval.py`, `cases.json`) para checkers de resumen de estilo diccionario.
- Prueba de sello en sala limpia que garantiza salida byte a byte idéntica con señuelos presentes.
- Reproducibilidad: compilación con `-trimpath` que produce los mismos bytes de binario desde otro directorio; semillas fijas en las estadísticas.

## Casos de uso

- Evaluación de sistemas de resumen con veredicto secuencial: el instrumento recibe un constructo (por ejemplo, sesgo de resumen o longitud) y devuelve un diseño con potencia y un veredicto SPRT cuya garantía de error se mantiene aunque se inspeccionen resultados intermedios, algo adecuado cuando el coste de cada evaluación adicional es alto y no se quiere fijar de antemano el tamaño de muestra.
- Auditoría de checkers automáticos: el arnés `checker_eval.py` con `cases.json` permite puntuar checkers de resumen de estilo diccionario contra un conjunto etiquetado y comparar veredictos guardados (`bulut-checker-output.json`), útil para validar reglas léxicas antes de llevarlas a producción.
- Diseño de estudios con línea base humana: la capa humana se valida y dimensiona por separado, lo que permite planificar experimentos donde se compara un juez automático contra anotadores humanos con umbrales explícitos (h de Cohen y odds ratio, gobernando el menor).
- Control de calidad de particiones de datos: `split_leak_check.py` nombra toda unidad que aparece a ambos lados de una partición, un paso previo obligado antes de publicar resultados de evaluación o entrenar sobre datos propios.
- Reproducibilidad de resultados estadísticos en investigación: el auto-auditor re-deriva cada número principal por un método independiente y falla ante discrepancias, lo que permite publicar informes con verificación interna.
- Evaluación de paneles de jueces LLM: la capa de jueces modela composiciones de panel como fichas de personaje, útil para estudiar cómo distintas composiciones de jueces afectan a la tasa de error del veredicto.
- Integración en pipelines de CI: al ser un binario estático de Go sin dependencias externas, puede ejecutarse en entornos mínimos (contenedores sin intérprete) para validar configuraciones de constructo y rechazar esquemas incompletos con la lista de defectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos en la información disponible. El repositorio sí documenta rendimiento de ejecución de la propia herramienta:

| Medición | Valor |
|---|---|
| Tres capas de referencia (sizing, verdict, judges) | ~3 segundos en total |
| Ejecución del motor (engine) | ~0,1 s |
| Batería completa (10.000 réplicas × 5 escenarios, 50.000 ejecuciones secuenciales) | 4m12s en una VM de 2 núcleos descargada; 6m6s con 4 workers en VM compartida bajo carga |
| Compilación | Go ≥ 1.21 (verificado en go1.21.13); build de envío con go1.27.3 linux/amd64 |

Las estadísticas de la batería están fijadas por semilla y son idénticas entre ejecuciones; solo cambian el reloj y el número de workers.

## Requisitos de hardware

- No requiere GPU: es un binario Go estático sin dependencias externas.
- CPU: la batería completa se ejecutó en una VM de 2 núcleos (4m12s descargada) y con 4 workers bajo carga (6m6s).
- Memoria: no disponible en la información proporcionada.
- Almacenamiento: no disponible; el binario se compila con `-trimpath -ldflags "-s -w"`.
- Despliegue: binario estático (`verdictpack`) ejecutable directamente; las capas de referencia en Python requieren intérprete de Python. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia: las tres capas de referencia ~3 s en total; el motor ~0,1 s.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye herramientas comparables de veredicto secuencial o anytime-valid con las que contrastar parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas; cualquier expectativa de inferencia neuronal es incorrecta.
- Idioma: la documentación y los constructos de ejemplo están en inglés (`en`); no se declara soporte multilingüe.
- Las capas de motor (engine) y batería (battery) son exclusivas de Go; no existe implementación de referencia en Python para ellas, por lo que la verificación cruzada solo cubre sizing, verdict y judges.
- La batería completa requiere varios minutos de CPU (4-6 minutos en las condiciones medidas); no es adecuada para bucles interactivos.
- Las celdas simuladas solo coinciden con la referencia dentro de la tolerancia de simulación; la coincidencia exacta se limita a las celdas calculadas de forma exacta.
- Licencia MIT: permisiva para uso comercial, con la obligación habitual de incluir el aviso de copyright y la licencia; no se declaran restricciones adicionales de uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; no hay evidencia de adopción externa ni de mantenimiento continuado más allá de las fechas de creación (2026-11-06) y actualización (2026-11-27).
- Los constructos incluidos en los ejemplos (sesgo de resumen, longitud) son ilustrativos; los resultados de un constructo no son transferibles a otro sin reconfigurar el esquema.
- No se han publicado resultados de benchmarks de modelos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nootxlm/verdictpack
- Referencia arXiv declarada en los tags: arxiv:2609.20712 (sin URL directa en la información proporcionada)
