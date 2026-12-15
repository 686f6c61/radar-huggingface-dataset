# Neurips-2026-MLIntern-Repro/rcaux-door-budget-policy

## Resumen

`rcaux-door-budget-policy` es una política simbólica de seis parámetros publicada por la organización Neurips-2026-MLIntern-Repro como artefacto de reproducción para el artículo arXiv 2605.07278 (RC-aux). No es un modelo de lenguaje: es un clasificador Bernoulli factorizado que, a partir de ocho prefijos candidatos de un entorno de rejilla, predice una máscara de factibilidad de ocho bits indicando qué movimientos son viables dentro de un presupuesto de pasos. Se entrenó con aprendizaje por refuerzo (REINFORCE con línea base leave-one-out) sobre un dataset propio de layouts generados y verificados con BFS.

El interés del artefacto es metodológico: documenta de forma exhaustiva el protocolo de entrenamiento, los resultados held-out, los límites de generalización fuera de la distribución de tamaños de rejilla y las comprobaciones numéricas. El modelo alcanza recompensa exacta de 1.000 en 1.000 tareas held-out de lados 17 y 19, pero el propio autor advierte que ese resultado tiene alcance estrecho y que aparecen fallos en rejillas de lado 43 o mayores.

El repositorio pesa 0,0 GB y contiene pesos en JSON (no safetensors ni GGUF), código de inferencia en NumPy y registros de entrenamiento. No está pensado para despliegue en producción ni para tareas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador Bernoulli factorizado lineal (regresión logística sobre 6 coeficientes compartidos) |
| Parametros totales | 6 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada fija: 8 prefijos candidatos con 5 características cada uno) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en JSON y existe una variante de control con pesos redondeados a enteros |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | JSON (`base.json`, `trained.json`) |

## Arquitectura y entrenamiento

La política es un modelo lineal de seis coeficientes compartidos que recibe, para cada prefijo candidato, cinco características: movimientos restantes, hueco horizontal, hueco vertical directo, distancia vertical a la puerta y distancia vertical del objetivo a la puerta. Las cinco distancias se dividen por 10 y la decisión es "sí" cuando el logit es mayor o igual que 0. Las características están diseñadas deliberadamente para que exista una solución lineal exacta en esta tarea simbólica.

El entrenamiento tiene dos fases. La base se obtiene con 300 pasos de gradiente imitando factibilidad en rejilla abierta con las características de puerta enmascaradas. La política final parte de esa base y se ajusta con REINFORCE y línea base leave-one-out, ascendiendo con Adam durante 1.600 actualizaciones; cada actualización usa 32 layouts nuevos y 64 máscaras muestreadas por layout, con recompensa binaria de máscara completa emitida por el verificador BFS. Los lados de entrenamiento son 11, 13 y 15; los de test, 17 y 19. Se usó una única semilla y CPU. El optimizador solo ve recompensas escalares y se fija el último checkpoint sin selección sobre test.

## Capacidades

- Predicción de máscaras de factibilidad de 8 bits para prefijos candidatos en un entorno de rejilla con puerta y presupuesto de movimientos.
- Verificación de rutas: el entorno incluye un verificador de camino más corto (BFS) que emite la recompensa binaria.
- Clasificación por prefijo mediante un logit lineal interpretable (se pueden inspeccionar los seis coeficientes).
- Variante de control con pesos redondeados a enteros para estudiar sensibilidad numérica.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Reproducción de experimentos de RL simbólico: el repositorio incluye generador de tareas, verificador de camino más corto y registros completos, lo que permite replicar el entrenamiento y comparar curvas de recompensa sin infraestructura GPU.
- Estudio de generalización fuera de distribución: los scripts de `scope/` permiten construir casos límite en lados 43, 67, 71 o 101 para medir dónde falla la política lineal y compararla con el control redondeado.
- Análisis de sensibilidad numérica: la comparación entre pesos en coma flotante y pesos redondeados a enteros sirve para ilustrar cómo errores de coeficientes se acumulan con la distancia en tareas de planificación.
- Docencia en aprendizaje por refuerzo: el ejemplo es lo bastante pequeño (6 parámetros, NumPy 2.2.6) para mostrar REINFORCE con línea base leave-one-out en una práctica de laboratorio.
- Evaluación de agentes externos: el servidor de OpenEnv rechaza cadenas de bits mal formadas y consume una respuesta por reset, por lo que puede usarse como banco de pruebas para medir si un agente memoriza soluciones públicas.
- Auditoría de protocolos de evaluación: los ficheros `metrics.json`, `training.log`, `numerics.log` y `boundary.log` documentan intervalos de Wilson, advertencias numéricas de NumPy y casos límite, útiles como plantilla de trazabilidad para otros experimentos.

## Benchmarks y rendimiento

Resultados held-out sobre 1.000 tareas (lados 17 y 19), según la model card:

| Política | Máscaras exactas / 1.000 | Recompensa media | Precisión por bit |
|---|---:|---:|---:|
| Base, imitación en rejilla abierta | 198 | 0,198 | 73,08 % |
| Post-entrenada, greedy | 1.000 | 1,000 | 100 % |
| Ruta más corta analítica | 1.000 | 1,000 | 100 % |
| Analítica con un movimiento extra | 654 | 0,654 | 94,68 % |
| Ignorar muro | 308 | 0,308 | 78,48 % |
| Ignorar tiempo transcurrido | 4 | 0,004 | 43,8625 % |
| Máscara aleatoria | 6 | 0,006 | 48,90 % |
| Siempre "no" | 0 | 0 | 70,05 % |
| Siempre "sí" | 0 | 0 | 29,95 % |
| Primeros cuatro "sí" | 2 | 0,002 | 50,28 % |

Intervalos de Wilson al 95 % aproximados para recompensa exacta: [0,174; 0,224] para la base y [0,996; 1,000] para la post-entrenada. Sobre los mismos 1.000 layouts de mayor tamaño se observan 802 ganancias, 198 éxitos conjuntos y cero pérdidas.

Comparación fronteriza en un único lote de 32 layouts con hash fijo y respuesta sin herramientas: GPT-6.3 Astra vía Codex con razonamiento persistente y la política entrenada obtienen 32/32; la base, 5/32; la regla analítica, 32/32; y la regla con un movimiento extra, 18/32.

Pruebas exploratorias de contorno: en lado 67, la política entrenada obtiene 511/512 en tareas nuevas del generador y el control redondeado 469/512; en casos construidos deliberadamente a ese lado, 2/8 frente a 6/8. El primer fallo posible aparece en lado 43 para la política entrenada y en lado 23 para el control redondeado; la política entrenada puede aceptar por primera vez una ruta tardía en lado 67.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es una suma ponderada de seis coeficientes en CPU con NumPy 2.2.6.
- GPU recomendadas: ninguna; el entrenamiento original se ejecutó en CPU con una sola semilla.
- Cabe en cualquier equipo, incluidos portátiles sin GPU.
- Despliegue: no hay integración con vLLM, llama.cpp, Ollama ni TGI; la ejecución se hace importando `policy.action` desde la raíz del repositorio.
- Latencia y throughput: no disponibles de forma explícita; por la naturaleza del modelo (6 coeficientes, 8 prefijos) la inferencia es del orden de microsegundos por tarea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rcaux-door-budget-policy (post-entrenada) | 6 | no aplica | 1.000/1.000 exactas | MIT | Hugging Face |
| rcaux-door-budget-policy (base) | 6 | no aplica | 198/1.000 exactas | MIT | Hugging Face |
| Control con pesos redondeados | 6 | no aplica | 469/512 en lado 67 | MIT | Incluido en el repositorio |
| Regla analítica de ruta más corta | no aplica | no aplica | 1.000/1.000 exactas | no disponible | Incluida como referencia |

No se conocen otros modelos de la misma categoría (políticas simbólicas de 6 parámetros para este entorno) publicados en Hugging Face.

## Limitaciones y advertencias

- El resultado perfecto en test tiene alcance estrecho: solo cubre lados 17 y 19 del generador; en lados 43 o mayores aparecen fallos y en lado 67 la política acepta rutas un movimiento tarde.
- Los errores en los coeficientes lineales se acumulan con la distancia, por lo que la generalización a rejillas grandes no está garantizada.
- El control con pesos redondeados a enteros diverge de la política en coma flotante y presenta empates dependientes de la precisión.
- Los datos de test y la solución son públicos, de modo que agentes no confiables podrían memorizar respuestas; para evaluar agentes hay que generar tareas nuevas.
- El servidor ignora metadatos de recompensa del cliente y consume una respuesta por reset, pero no se ha validado en despliegues reales de agentes.
- Durante la multiplicación matricial base en macOS, NumPy emitió advertencias de división, desbordamiento y operación inválida; se verificó con una suma elemento a elemento independiente que los coeficientes coinciden dentro de 9×10⁻¹⁶.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe compararse con LLM.
- La licencia MIT permite uso comercial, pero el artefacto no está pensado para producción y no se ha evaluado en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/rcaux-door-budget-policy
- Dataset: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/rcaux-door-budget
- Protocolo de entrenamiento: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/rcaux-door-budget/blob/main/protocol.md
- Artículo RC-aux: https://arxiv.org/abs/2605.07278v2
- Ficheros de referencia en el repositorio: `metrics.json`, `training.log`, `boundary.log`, `numerics.log`, `heldout.jsonl`, `scope/PROOF.md`, `scope/README.md`, `scope/extended.jsonl.gz`, `frontier/README.md`, `frontier/questions.txt`, `frontier/answer.txt`, `frontier/grade_frontier.py`
