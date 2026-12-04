# yixuanzheng/Thinking-Jev-Shapiro

## Resumen

Shapiro-Jev v0.1.0 es un checkpoint de investigación experimental publicado por el usuario yixuanzheng en Hugging Face, construido sobre Qwen/Qwen3.5-2B. Se trata de un transformer con bucle (looped transformer) en el que el bloque central (capas 4 a 15) se ejecuta repetidamente sobre la misma entrada, de modo que cada iteración del bucle calcula un paso de una cadena de reglas. No es un razonador latente de propósito general: el autor lo describe explícitamente como un modelo que computa un único tipo de tarea (cadenas de reglas sobre 16 nombres de un solo token) y que está en nivel de azar en todo lo demás que se probó.

La relevancia del checkpoint es metodológica, no de producto. Sirve como banco de pruebas controlado para investigación sobre parada adaptativa (adaptive stopping), donde un controlador decide entre responder ya o ejecutar otra iteración del bucle. Incorpora una técnica de anclaje RMS en inferencia que, sin reentrenamiento, extiende el seguimiento exacto por iteración hasta el bucle 64, ocho veces la profundidad entrenada (8 bucles). El modelo se distribuye con una interfaz tipo Jev que expone probabilidades de respuesta en cada profundidad, guardado y carga de estado, continuación y ramificación.

El repositorio es pequeño (0,1 GB), tiene 29 descargas y ningún "like" en el momento de la consulta, y se publicó el 30 de noviembre de 2026 bajo licencia Apache 2.0. Es un artefacto de investigación de un solo autor, con una sola semilla de entrenamiento, y debe tratarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer) sobre Qwen3.5-2B; capas 4-15 reejecutadas por iteración |
| Parametros totales | no disponible (heredados de Qwen3.5-2B; el autor no publica cifra propia) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los ejemplos usan prompts de ~130 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (entrenado sobre cadenas de reglas sintéticas con nombres en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (estado serializable en `.safetensors`; verificación SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B en una revisión fijada en `config.json`. El bloque intermedio (capas 4 a 15) se aplica repetidamente sobre la misma entrada, y el modelo se entrena para que la iteración t compute el paso t de una cadena de reglas. La respuesta se lee del estado de bucle del propio prompt mediante la LM head en el último token, a diferencia de Thinking-Jev-RMT, donde la respuesta se lee de un conjunto de 16 vectores de memoria y no del texto. En inferencia se aplica anclaje RMS: tras cada bucle t ≥ 2, el estado de cada token se reescala a su RMS del bucle 1. Esta técnica, aplicada sin entrenamiento adicional, es la que permite el seguimiento exacto por iteración hasta el bucle 64 en problemas retenidos, incluidas cadenas completas de 16 ciclos; sin anclaje, el seguimiento falla en los bucles 10-11.

El entrenamiento se realizó sobre cadenas de reglas P3a con 16 nombres de un solo token, con una única semilla. El autor informa de ablaciones: la reentrada (re-entry ablation) degrada las profundidades 3-8 a nivel de azar, y un estado trasplantado hace que el modelo siga la cadena del problema donante en el 100 % de los casos. No se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La decodificación es latente: el cómputo del bucle no genera tokens de razonamiento. El autor advierte que la eficiencia no está verificada: un bucle sobre un prompt de ~130 tokens tarda unos 0,041 s con batch 1 en una L40S, pero no se ha ejecutado ninguna comparación equiparada contra razonamiento escrito (precisión con los mismos FLOPs o el mismo tiempo de reloj).

## Capacidades

- Cómputo de cadenas de reglas sobre 16 nombres de un solo token en el formato P3a entrenado, con precisión por bucle de 1,00 en profundidades 1-8.
- Seguimiento exacto por iteración hasta el bucle 64 gracias al anclaje RMS en inferencia, sin reentrenamiento.
- Respuesta de tipo elección (choice) únicamente: los candidatos se puntúan por el logit de su primer token y deben empezar por tokens distintos.
- Interfaz compatible con Jev: probabilidades de respuesta en cada profundidad, guardado y carga de estado exacto, continuación y ramificación con prefijo compartido.
- Estado inmutable por paso, lo que permite ramificar sin recalcular el prefijo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso fuera de la cadena de reglas entrenada.
- Sin capacidades multilingües documentadas.
- Sin modo de visión ni audio.
- Transferencia cero a otros dominios: fallida (intercambios de cajas Track B, balances de Ledger, LevBench y JevBench, todos en nivel de azar).

## Casos de uso

- Investigación en parada adaptativa: el modelo expone la probabilidad de respuesta en cada profundidad, de modo que un controlador puede comparar políticas de "parar" frente a "pensar" sobre un banco con política óptima conocida (el piloto del autor usa 1.024 cadenas retenidas, profundidades 1-16, horizonte de 20 bucles y coste de 0,01 por bucle).
- Estudio de señales internas de confianza: el piloto muestra que la mejor regla interna (predictor de ganancia a un paso) alcanza utilidad 0,48 frente a 0,915 de parar en la profundidad declarada, lo que deja un margen amplio para investigar señales latentes de parada.
- Análisis de sobrepensamiento: como la respuesta sigue avanzando tras la profundidad necesaria, el modelo sirve para medir el coste de ejecutar bucles de más en políticas de cómputo adaptativo.
- Reproducción de experimentos de cómputo latente: la interfaz permite guardar y cargar estados exactos y ramificar, lo que facilita réplicas controladas de experimentos de bucle y trasplante de estado.
- Docencia e ilustración de transformers con bucle: el repositorio incluye `example.py` con un problema en el formato entrenado y verificación contra `expected.json`, útil para demostrar el funcionamiento de un bucle recurrente sobre un modelo base pequeño.
- Pruebas de robustez del anclaje RMS: el autor documenta una ganancia de contracción de perturbaciones de ~0,33 por bucle bajo anclaje, lo que permite estudiar la estabilidad numérica de estados recurrentes sin garantía de cota en la peor dirección.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Precisión por bucle, profundidades 1-8 (entrenadas) | 1,00 |
| Ablación de reentrada, profundidades 3-8 | nivel de azar |
| Trasplante de estado (seguir cadena del donante) | 100 % de los casos |
| Seguimiento con anclaje, sin entrenamiento | exacto hasta el bucle 64 en problemas retenidos, incluidas cadenas de 16 ciclos |
| Seguimiento sin anclaje | falla en los bucles 10-11 |
| Piloto de parada (1.024 cadenas, coste 0,01/bucle): parar en la profundidad declarada | utilidad 0,915 (igual al óptimo con hindsight sin paradas tempranas afortunadas) |
| Piloto de parada: mejor regla interna (predictor de ganancia a un paso) | utilidad 0,48 |
| Transferencia cero: intercambios de cajas Track B (1.040 filas) | 0,18-0,23 en todas las profundidades 1-20 (azar 0,20) |
| Transferencia cero: balances Ledger (1.000 filas) | 0,18-0,23 en todas las profundidades 1-20 (azar 0,20) |
| LevBench (profundidad de reglas) y JevBench | nivel de azar en profundidades 1-16 |
| JevBench tras entrenamiento de cadena | ~0,37 con un bucle (frente a 0,65 del modelo base) |
| Eficiencia | no verificada; ~0,041 s por bucle con prompt de ~130 tokens, batch 1, una L40S |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; al derivar de un modelo de 2.000 millones de parámetros, la inferencia en fp16 requiere del orden de 4-5 GB solo para pesos, más el estado por token del bucle (n_tokens × 2048) y el estado de la LM head.
- GPU recomendadas: el autor cita una L40S para sus mediciones; por tamaño, cabría en A100, H100, L40S y en GPU de consumo con suficiente VRAM (RTX 4090, 3090).
- Cabe en GPU de consumo: previsiblemente sí, en modelos con 8 GB o más, aunque el autor no publica cifras de VRAM ni pruebas en consumer.
- Opciones de despliegue: el repositorio no usa vLLM, llama.cpp ni Ollama; se ejecuta mediante el paquete `shapiro_jev` incluido, que descarga Qwen/Qwen3.5-2B en la revisión fijada y verifica SHA256SUMS. Requiere la ruta del kernel Gated-DeltaNet registrada en cada archivo de estado.
- Latencia y throughput: ~0,041 s por bucle con batch 1 y prompt de ~130 tokens en una L40S; sin datos de throughput agregado ni comparación equiparada con razonamiento escrito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shapiro-Jev v0.1.0 | derivado de Qwen3.5-2B | no disponible | Bucle sobre capas 4-15, anclaje RMS, razonamiento latente | Apache 2.0 | Hugging Face (29 descargas) |
| Thinking-Jev-RMT v0.1.0 / v0.2.0 | derivado de Qwen3.5-2B | no disponible | Memoria latente de 16 vectores (~128 KB); la respuesta no lee el texto | no disponible en la información | Hugging Face (mismo autor) |
| Qwen/Qwen3.5-2B | ~2.000 millones | no disponible en la información | Transformer estándar | no disponible en la información | Hugging Face (modelo base) |

La comparación con modelos de propósito general de tamaño similar no está disponible en la información proporcionada; el propio autor advierte que este checkpoint no es un razonador de propósito general y que su rendimiento fuera del dominio entrenado está en nivel de azar.

## Limitaciones y advertencias

- Dominio entrenado único: cadenas de reglas P3a sobre 16 nombres de un solo token; en todo lo demás probado está en nivel de azar.
- La profundidad se declara en el prompt; leer el numeral es una línea base de parada muy fuerte, lo que limita el valor del benchmark de parada.
- La respuesta sigue avanzando tras la profundidad necesaria, por lo que el sobrepensamiento penaliza.
- La completitud no es decodificable linealmente más allá de los numerales de profundidad entrenados, y una cabeza de completitud congelada aprendió un contador de bucles.
- Las perturbaciones típicas se contraen bajo anclaje (ganancia ≈ 0,33 por bucle), pero no hay cota establecida en la peor dirección.
- Cómputo por pregunta y estado grande (n_tokens × 2048 más el RMS del bucle 1 por token).
- Una sola semilla de entrenamiento; probabilidades sin calibrar (temperatura 1).
- El entrenamiento de cadena eliminó la capacidad de respuesta directa del modelo base en JevBench (0,65 → ~0,37 con un bucle).
- Eficiencia no verificada: no hay comparación equiparada contra razonamiento escrito; menos tokens generados no implica por sí mismo menor coste de inferencia.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de calibración desaconsejan producción.
- Riesgo de alucinación no evaluado formalmente; el comportamiento fuera de dominio es de azar, no de error calibrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yixuanzheng/Thinking-Jev-Shapiro
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio relacionado del mismo autor (Thinking-Jev-RMT): no disponible en la información proporcionada
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada
