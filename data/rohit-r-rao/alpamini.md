# Rohit-R-Rao/alpamini

## Resumen

alpamini es una versión comprimida de Alpamayo 2 Edge, el modelo de visión-lenguaje-acción (VLA) de NVIDIA orientado a conducción autónoma. Lo desarrolla Rohit-R-Rao como derivado del modelo base de NVIDIA, y su objetivo es reducir el coste computacional de la inferencia sin sacrificar precisión en la tarea de conducción. El modelo mantiene las mismas entradas que el original (6 cámaras, 22 fotogramas, historial del ego y una instrucción de navegación) y produce las mismas salidas (una trayectoria de 6,4 s y un texto de razonamiento), pero ejecutándose entre 2,8 y 3,3 veces más rápido.

La relevancia de alpamini es práctica: demuestra que es posible comprimir un VLA de conducción autónoma hasta 6,6 TFLOP por decisión (frente a 23,3 TFLOP del nativo) manteniendo o mejorando métricas de error de trayectoria y puntuaciones en simulación de bucle cerrado. Todo ello en PyTorch bf16 puro, sin cuantización ni TensorRT, lo que facilita su integración y depuración en pipelines de investigación.

El modelo se distribuye bajo licencia OpenMDW 1.1, con pesos en formato PyTorch (no safetensors ni GGUF), y está pensado exclusivamente para inglés. Su pipeline declarado es robotics y su caso de uso central es la investigación en planificación de trayectorias y razonamiento para vehículos autónomos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA basada en transformer: torre de visión (27 bloques) + modelo de lenguaje + action expert con flow matching |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (entrada fija de 6 cámaras × 22 fotogramas + instrucción de navegación) |
| Tipos de cuantización | no disponible (el modelo se publica y evalúa en bf16; no se documentan cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | PyTorch (repositorio de 1,7 GB; pesos del modelo base descargados desde nvidia/Alpamayo2-Edge) |

## Arquitectura y entrenamiento

alpamini parte de la arquitectura de Alpamayo 2 Edge: un sistema VLA compuesto por una torre de visión que procesa 6 cámaras durante 22 fotogramas, un modelo de lenguaje que consume los tokens de imagen y genera razonamiento, y un action expert que produce la trayectoria mediante flow matching con 10 pasos de Euler. La compresión actúa en tres frentes: poda de anchura en la torre de visión (de 16 a 12 cabezas y MLP de 4.304 a 3.200, con un adaptador de rango 64 por bloque y reentrenamiento), reducción de resolución por cámara (frontal tele completa, frontal wide al 75%, las otras cuatro al 50%) y retención del 25% de los tokens de imagen de fotogramas pasados, conservando íntegros los de la cámara frontal tele y los fotogramas más recientes.

La innovación principal es la sustitución de la decodificación autorregresiva del razonamiento por una pasada única: 40 slots aprendidos en un pase bidireccional con un LoRA de rango 128 restringido a los slots. Además, se reutilizan las características visuales de fotogramas anteriores mediante caché, de modo que solo 6 de los 22 fotogramas son nuevos en cada decisión. El entrenamiento destila el modelo nativo (tokens de razonamiento, estados KV y objetivos de flow matching) y añade flow matching con verdad de referencia y pérdidas explícitas de trayectoria lateral y longitudinal, sobre 8.000 muestras de PhysicalAI-AV. El modelo de lenguaje no se modifica ni se redistribuye: se descarga desde el repositorio de NVIDIA.

## Capacidades

- Generación de trayectorias de conducción: produce una trayectoria de 64 puntos a 10 Hz que cubre 6,4 s en el marco del ego en t0.
- Razonamiento textual: genera un texto de razonamiento (`cot_text`) en una sola pasada, sin decodificación token a token.
- Percepción multivista: procesa 6 cámaras con 22 fotogramas de historial, con resolución diferenciada por cámara.
- Integración de instrucciones de navegación: condiciona la trayectoria a una instrucción en lenguaje natural (por ejemplo, continuar recto o girar).
- Historial del ego: incorpora el estado pasado del vehículo como entrada.
- Inferencia en tiempo real: 10,6–10,9 decisiones por segundo en una RTX 5090, compatible con control a 10 Hz.
- Caché de fotogramas: reutiliza características visuales de decisiones previas, reduciendo el coste por paso.
- No soporta tool calling, function calling, agentes multi-paso, visión general, audio ni otras modalidades fuera del pipeline de conducción.

## Casos de uso

- Investigación en planificación de trayectorias: el modelo permite ejecutar experimentos de bucle cerrado en AlpaSim a 10 Hz en una sola GPU consumer, lo que abarata la iteración sobre políticas de conducción.
- Evaluación comparativa de compresión: sirve como referencia para estudiar el impacto de la poda de visión y la decodificación one-shot en métricas de error lateral y longitudinal.
- Desarrollo de sistemas ADAS en laboratorio: su latencia de 92–94 ms por decisión y 5,6 GiB de memoria pico permiten prototipar bucles de percepción-planificación en una RTX 5090 sin infraestructura de centro de datos.
- Destilación y investigación sobre flow matching: el código y los pesos permiten analizar cómo se comportan las pérdidas de trayectoria explícitas frente a la destilación pura del profesor.
- Validación de instrucciones de navegación: útil para estudiar discrepancias entre la instrucción y la conducción humana registrada, como el caso f41175b5 documentado por el autor.
- Docencia y reproducción de resultados: el repositorio incluye un ejemplo (`python -m alpamini.example`) que conduce un clip de PhysicalAI-AV a 10 Hz e imprime la latencia por decisión, lo que facilita la reproducción en cursos y talleres.
- Benchmarking de hardware para robótica: permite medir latencia y throughput de un VLA real en GPUs consumer frente a alternativas nativas más pesadas.

## Benchmarks y rendimiento

Datos publicados por el autor, por decisión en RTX 5090 con bf16 y CUDA graphs:

| Métrica | Alpamayo 2 Edge | alpamini |
|---|---|---|
| Latencia extremo a extremo | 264–305 ms | 92–94 ms |
| Aceleración | 1,0× | 2,8–3,3× |
| Tasa de decisión | 3,3–3,8 Hz | 10,6–10,9 Hz |
| Cómputo | 23,3 TFLOP | 6,6 TFLOP (3,6× menos) |
| GT FDE (132 muestras) | 4,60 m | 4,28 m |
| Error lateral medio | 0,241 m | 0,208 m |
| Bucle cerrado, 9 escenas (media) | 0,97 | 1,00 |
| Memoria GPU pico | 5,9 GiB | 5,6 GiB |

Desglose por etapa (ms, RTX 5090):

| Etapa | Alpamayo 2 Edge | alpamini |
|---|---|---|
| Preprocesamiento | 40–42 | 10–13 |
| Visión | 95 | 24–25 |
| Prefill del LM | 67 | 29–30 |
| Decodificación del razonamiento | 25–76 (crece con la longitud) | 5,5 (cualquier longitud) |
| Action expert | 20–22 | 17 |

Error lateral en bucle abierto (metros): a 1 s, 0,019 en ambos; a 2 s, 0,073 frente a 0,069; a 3 s, 0,150 frente a 0,142; a 6,4 s, 0,764 frente a 0,643. En bucle cerrado sobre 10 escenas de AlpaSim, la media de puntuación es 0,97 frente a 1,00 y la desviación lateral máxima respecto a la verdad de referencia es 1,72 m frente a 0,46 m. El autor excluye de la media la escena f41175b5 por una discrepancia entre la instrucción de navegación y la conducción registrada.

## Requisitos de hardware

- VRAM estimada: 5,6 GiB de memoria GPU pico en bf16, según la medición del autor.
- GPU recomendada: RTX 5090 para las cifras publicadas (10,6–10,9 Hz). No se documentan mediciones en A100, H100 ni otras GPU.
- Cabe en GPU consumer: sí, al menos en RTX 5090; no se confirman otros modelos consumer.
- Despliegue: PyTorch bf16 con flash-attn 2.8.3 y CUDA graphs; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no es GGUF.
- Latencia y throughput: 92–94 ms por decisión y 10,6–10,9 decisiones por segundo en RTX 5090 con CUDA graphs; sin caché de fotogramas, el nativo tarda 159–207 ms frente a la alternativa comprimida, que es 1,7–2,3 veces más rápida.
- Requisitos de software: clonar el repositorio, instalar el paquete con extras de dataset y flash-attn 2.8.3 sin aislamiento de build; se necesita acceso a Hugging Face para descargar el modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Latencia por decisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alpamini | no disponible | no disponible | 92–94 ms (RTX 5090) | openmdw-1.1 | Hugging Face y GitHub |
| Alpamayo 2 Edge (nvidia) | no disponible | no disponible | 264–305 ms (RTX 5090) | no disponible en la información | Hugging Face (nvidia/Alpamayo2-Edge) |
| Otros VLA de conducción | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo base del que deriva. No se han proporcionado datos de otros VLA de conducción comparables (por ejemplo, de la familia OpenDriveVLA u otros), por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- El modelo solo admite inglés y está especializado en conducción autónoma; no es un modelo de propósito general.
- Riesgo de alucinación en el texto de razonamiento: el autor no documenta una evaluación sistemática de la fidelidad del `cot_text`, solo de la trayectoria.
- Dependencia del modelo base: los pesos del lenguaje no se redistribuyen y deben descargarse de nvidia/Alpamayo2-Edge, lo que añade una dependencia externa y posibles condiciones adicionales de la licencia del modelo base.
- Licencia OpenMDW 1.1: es necesario revisar sus términos para uso comercial; la información disponible no detalla restricciones específicas más allá del identificador.
- El dataset PhysicalAI-AV y las escenas de AlpaSim son reconstrucciones de conducciones reales y su licencia no permite redistribuir el metraje, lo que limita la reproducibilidad visual de los resultados.
- La evaluación en bucle cerrado se limita a 10 escenas y una sola rollout por escena, por lo que la significación estadística es limitada.
- El caso f41175b5 muestra que el modelo prioriza la instrucción de navegación sobre la trayectoria humana registrada, lo que puede penalizar en evaluaciones que usen la conducción humana como referencia.
- No se documentan sesgos demográficos, geográficos ni de condiciones meteorológicas; la evaluación se circunscribe a las muestras de PhysicalAI-AV.
- El rendimiento solo está medido en RTX 5090; no hay datos de latencia en otras GPU ni en CPU.
- No se ofrecen cuantizaciones ni formatos alternativos de pesos, lo que limita el despliegue en entornos con menos VRAM o sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rohit-R-Rao/alpamini
- Repositorio de código y setup: https://github.com/Rohit-R-Rao/alpamini
- Modelo base: https://huggingface.co/nvidia/Alpamayo2-Edge
- Simulador AlpaSim: https://github.com/NVlabs/alpasim
- Dataset PhysicalAI-Autonomous-Vehicles: https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles
- Vídeo de demostración en bucle cerrado: https://huggingface.co/Rohit-R-Rao/alpamini/resolve/main/media/07981e6a.mp4
