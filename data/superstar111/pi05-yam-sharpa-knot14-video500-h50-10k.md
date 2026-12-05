# Superstar111/pi05-yam-sharpa-knot14-video500-h50-10k

## Resumen

π0.5 two-arm knot student es una política de visión-lenguaje-acción (VLA) obtenida mediante fine-tuning del modelo base π0.5 de Physical Intelligence con la librería openpi. El autor del repositorio es Superstar111 y el modelo está especializado en una única tarea robótica: anudar un nudo corredizo (overhand knot) con una cuerda que parte en forma de arco sobre una mesa de laboratorio, usando dos brazos YAM, cada uno equipado con una mano Sharpa Wave (56 articulaciones en total).

El checkpoint corresponde al paso 10.000 de un entrenamiento de 15.000 pasos, por lo que la tasa de aprendizaje aún no había decaído a su valor final. Se entrenó con 500 trayectorias simuladas exitosas y 439.708 filas de entrenamiento, cada una con un bloque de 50 filas de objetivos articulares a 10 Hz. El resultado declarado en simulación es de 0 nudos reales de 16 intentos evaluados, lo que lo sitúa como un modelo experimental de investigación más que como una política lista para producción.

Es relevante ahora porque forma parte del ecosistema abierto de openpi para VLA en robótica, y porque documenta de forma transparente un caso de fine-tuning fallido o en curso sobre π0.5, con protocolo de evaluación cerrado en MuJoCo-Warp y datos de entrenamiento generados por un agente autónomo de programación. El repositorio ocupa 12,4 GB e incluye los pesos en formato openpi (EMA) junto con las estadísticas de normalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de π0.5, transformer con entrada de estado discreta y horizonte de acción de 50 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens máximos para la entrada de estado discreta (no se especifica contexto de texto adicional) |
| Tipos de cuantizacion | no disponible (pesos en formato openpi, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible; el comando de la tarea está en inglés ("tie an overhand knot in the rope") |
| Licencia | no disponible |
| Formato de pesos | parámetros openpi (EMA) en `checkpoint/params/`, más `norm_stats.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` de openpi y se entrena con la configuración `pi05_knot_h50`: π0.5 con entrada de estado discreta (máximo 512 tokens), horizonte de acción de 50 a 10 Hz y anchura de acción de 56 (las proyecciones de acción del modelo base se ampliaron de 32 a 56 conservando sus valores). El entrenamiento usa AdamW con recorte de gradiente a 1.0, EMA 0.999, aumento de imagen por defecto de openpi, batch de 64 y una única planificación de 15.000 pasos con tasa de aprendizaje de 5e-5 a 5e-6 (coseno) y 500 pasos de calentamiento, sobre 4 GPU H200. Este checkpoint es el paso 10.000.

Los datos de entrenamiento son 500 trayectorias simuladas exitosas de la tarea. 300 fueron generadas por un agente autónomo de programación que construyó y ajustó un controlador a partir de una descripción de tarea de una frase, trabajando con vídeos humanos de anudado para los datos "video"; las otras 200 se recogieron después con el controlador final del agente desde nuevos arranques de cuerda y se aceptaron con la misma comprobación de nudo. Cada trayectoria se re-renderizó desde sus articulaciones y cuerda registradas: ambos robots y la cuerda con path tracing sobre fotografías de la mesa de laboratorio, en tres vistas (cámara de cabeza y una cámara en cada muñeca; la cámara de la muñeca izquierda está en la imagen especular del asiento de la derecha y no se ha medido en un robot real). Las imágenes son de 284 x 160, en JPEG calidad 95.

## Capacidades

- Ejecución de una única tarea de manipulación bimanual: anudar un nudo corredizo en una cuerda bajo el comando fijo "tie an overhand knot in the rope".
- Control de dos brazos YAM con dos manos Sharpa Wave, con 56 articulaciones en total y salida de 50 filas de objetivos articulares por consulta a 10 Hz.
- Percepción visual desde tres cámaras (cabeza y dos muñecas) renderizadas en simulación.
- Entrada de estado discreta tokenizada (máximo 512 tokens).
- No se declaran capacidades de tool calling, function calling, agentes multi-paso, razonamiento general, código, matemáticas, visión general ni audio.
- Capacidad multilingüe no disponible; el comando de la tarea está en inglés.
- No dispone de modo de pensamiento (thinking mode) documentado.

## Casos de uso

- Investigación en VLA bimanual: servir como punto de partida o referencia para estudiar el fine-tuning de π0.5 con openpi en tareas de manipulación con dos brazos y manos diestras, dado que el checkpoint y las estadísticas de normalización están publicados.
- Reproducción de experimentos de anudado en simulación: permite replicar el protocolo cerrado en MuJoCo-Warp con 50 arranques de cuerda fijos y comparar curvas de aprendizaje en pasos intermedios.
- Estudio de generación de datos sintéticos: los datos provienen de un agente autónomo que ajustó un controlador desde una descripción de una frase, por lo que el modelo sirve para analizar la calidad y los sesgos de ese pipeline de recogida automática.
- Análisis de fallos en políticas VLA: con 0 nudos reales de 16 en la evaluación declarada, es un caso útil para diagnosticar por qué una política con pérdida de entrenamiento decreciente no generaliza a la tarea física.
- Benchmark de infraestructura de entrenamiento: la configuración con 4 GPU H200, batch 64 y 15.000 pasos sirve para estimar costes y tiempos de fine-tuning de π0.5 en tareas estrechas.
- Base para ablaciones de horizonte de acción: al fijar `h50` (horizonte 50), permite comparar con variantes de otro horizonte o con los modelos "clean" entrenados con las trayectorias del otro ejecución del agente.
- Docencia y divulgación: ejemplo transparente de model card que documenta un resultado negativo en robótica simulada, útil para enseñar protocolos de evaluación y trazabilidad de checkpoints.

## Benchmarks y rendimiento

El único resultado publicado en la información disponible es el de la evaluación en simulación del propio autor, no comparable con benchmarks estándar de NLP:

| Metrica | Resultado |
|---|---|
| Nudos reales en evaluacion cerrada (16 arranques) | 0 de 16 |
| Protocolo | MuJoCo-Warp, 50 arranques fijos, consulta cada 50 pasos, 50 filas ejecutadas sin recorte, maximo 2.000 pasos (200 s) |
| Criterio de exito | Nudo corredizo en cada uno de los ultimos 10 pasos, al menos 3 cruces vistos desde arriba al final, ninguna mano sujetando la cuerda al final y arranque no anudado |
| MMLU, HumanEval, GSM8K | no disponibles |

No se han publicado resultados de benchmarks de NLP en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio en disco necesario para los pesos.
- GPU de entrenamiento declaradas: 4 GPU H200 para el entrenamiento completo de 15.000 pasos.
- GPU recomendadas para inferencia: no disponibles; por el tamaño del checkpoint es plausible que quepa en GPU de consumo de gama alta con 24 GB o más, pero no se confirma en la información.
- Cabe en GPU de consumo: no confirmado; requiere verificar el tamaño exacto de los parámetros en `checkpoint/params`.
- Opciones de despliegue: openpi (librería de Physical Intelligence); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para una política VLA con salida de acciones.
- Latencia y throughput: la política se consulta cada 50 pasos y ejecuta 50 filas a 10 Hz en el protocolo de evaluación; no se publican latencias de inferencia por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 two-arm knot student (este) | no disponible | 512 tokens de estado | Anudado bimanual simulado | no disponible | Hugging Face, 12,4 GB |
| π0.5 base (openpi) | no disponible | no disponible | VLA generalista | no disponible en la informacion | Repositorio openpi de Physical Intelligence |
| Modelos "clean" del mismo autor | no disponible | 512 tokens de estado | Anudado bimanual simulado | no disponible | Entrenados con las trayectorias del otro ejecución del agente, no se confirma su publicacion |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Resultado declarado de 0 nudos reales de 16 en la evaluación cerrada: el modelo no completa la tarea en la mayoría de intentos, y el checkpoint es intermedio (paso 10.000 de 15.000, con la tasa de aprendizaje aún sin decaer al valor final).
- Entrenado y evaluado únicamente en simulación; no se ha ejecutado en un robot real.
- La cámara de la muñeca izquierda está en la imagen especular del asiento de la derecha y no se ha medido en un robot, lo que introduce un desajuste simulación-real no cuantificado.
- Sesgos conocidos: no documentados; los datos provienen de un controlador autónomo, por lo que pueden heredar los sesgos y limitaciones de ese controlador.
- Riesgo de alucinación: no aplica en el sentido de NLP, pero la política puede generar trayectorias de acción no válidas o inseguras fuera de la distribución de arranques de cuerda.
- Limitaciones de contexto e idioma: comando fijo en inglés; no se documenta soporte multilingüe ni generalización a otras instrucciones.
- Restricciones de licencia: licencia no disponible, por lo que no se puede confirmar el uso comercial.
- Caveat para producción: el modelo está pensado para investigación en simulación; no debe desplegarse en entornos físicos sin una validación exhaustiva y sin resolver el desajuste entre cámaras simuladas y reales.
- El archivo `RUN_INFO.txt` contiene rutas del clúster de entrenamiento, lo que puede exponer información interna si se publica sin sanear.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video500-h50-10k
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
