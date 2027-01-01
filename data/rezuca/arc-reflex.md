# rezuca/arc-reflex

## Resumen

Arc Reflex v2 es una política extremadamente pequeña de sensor a motor para robótica embebida, desarrollada por Rezuca y publicada bajo licencia Apache-2.0. Implementa una red neuronal recurrente de 487 parámetros (sin contar estados auxiliares) que mapea 8 lecturas de sensores (distancias, IMU, batería y comandos de velocidad y giro) a 7 salidas (motores izquierdo y derecho, probabilidad de parada de emergencia y un estado de memoria de 4 elementos). Su propósito es sustituir reglas estáticas frágiles por una política entrenada extremo a extremo en un simulador físico 2D de tracción diferencial, manteniendo un coste computacional ínfimo: 0,263 µs por tick a `-O2`.

El modelo está diseñado específicamente para entornos con restricciones duras: cero asignaciones dinámicas de memoria (`zero malloc`), cero dependencia de `libm` (la activación `tanh` se resuelve mediantе una tabla de búsqueda de 257 entradas y una sigmoide racional) y un único header C11 de 9,2 KB. Los pesos se almacenan en cuantización simétrica por tensor `int8_t` con sesgos en `float32`, lo que reduce el payload de tensores a 580 bytes (0,57 KB), frente a 19,3 KB en FP32 de la versión anterior.

Su relevancia actual radica en el nicho TinyML y edge AI con garantías de determinismo: incluye un firewall de seguridad determinista que devuelve una máscara de bits de fallo (`fault_flags`) y aplica limitación de slew-rate en los motores, envolviendo cada paso de la política neuronal. Esto lo hace adecuado para microcontroladores y plataformas robóticas donde no se puede asumir un sistema operativo, un intérprete de Python ni un asignador de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente (RNN) de capas densas con estado oculto recurrente de 4 elementos; activación `tanh` por LUT de 257 entradas y sigmoide racional |
| Parámetros totales | 487 |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (memoria recurrente de 4 elementos por tick, sin ventana de contexto definida) |
| Tipos de cuantización | Pesos `int8_t` simétricos por tensor (`AR2_W1_Q`, `AR2_W2_Q`) con sesgos en `float32` |
| Idiomas soportados | Inglés (documentación y etiquetas de la model card); el modelo no procesa lenguaje natural |
| Licencia | Apache-2.0 |
| Formato de pesos | Header C11 (`arc_reflex_v2.h`) con arrays `int8_t` y `float` embebidos; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

Arc Reflex v2 es una red recurrente de 8 entradas, 24 unidades ocultas con activación `tanh` por tabla de búsqueda, 7 salidas y un estado de memoria recurrente de 4 componentes que se arrastra entre ticks para recuperación de callejones sin salida y esquinas. Las salidas son `[left_motor, right_motor, e_stop_prob, next_mem_0..3]`. La cuantización es simétrica por tensor en `int8_t` para las dos matrices de pesos (`AR2_W1_Q` y `AR2_W2_Q`), con sesgos en coma flotante de 32 bits, sumando 580 bytes de payload total de tensores. El header C11 resultante ocupa 9,2 KB y no requiere enlazar `-lm` ni reservar memoria en el heap.

El entrenamiento se realizó con estrategias de evolución (Evolution Strategies) dentro de un simulador físico 2D de tracción diferencial escrito en NumPy puro (`train_arc_reflex_v2.py`), con inicialización warm-start. No se emplearon RLHF, DPO ni supervisión con etiquetas humanas. La optimización se centró en la navegación en arena; los fallos de inclinación y batería no se inyectaron durante el entrenamiento, por lo que la garantía de corte de emergencia en esos estados recae en el firewall de seguridad determinista escrito en C11, no en la política aprendida.

## Capacidades

- Política reactiva de sensor a motor para robots de tracción diferencial: convierte distancias frontales, izquierda y derecha, `imu_pitch`, `imu_roll`, batería, velocidad comandada y giro comandado en señales de motor.
- Memoria temporal recurrente de 4 elementos para recuperación de callejones sin salida y maniobras de esquina.
- Cálculo de probabilidad de parada de emergencia (`e_stop_prob`) como salida adicional de la red.
- Firewall de seguridad determinista con máscara de bits `fault_flags`: watchdog de telemetría obsoleta (`0x01`, más de 3 ticks sin datos frescos), colisión frontal inminente (`0x02`, `dist_front < 0.12`), inclinación excesiva de pitch (`0x04`, `|imu_pitch| > 0.55`), inclinación excesiva de roll (`0x08`, `|imu_roll| > 0.55`) y batería crítica (`0x10`, `battery < 0.12`).
- Limitación de slew-rate (`max_slew`) sobre el delta de motor por tick para evitar inversiones bruscas de `+1.0` a `-1.0`.
- Ejecución sin asignación dinámica de memoria y sin dependencias externas más allá de la biblioteca estándar de C11.
- Inferencia determinista con latencia de 0,263 µs por tick a `-O2` (equivalente a unos 3,8 MHz de tasa de ejecución).
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni procesamiento de lenguaje natural.

## Casos de uso

- Control de robot rover de bajo coste en microcontrolador: el header C11 se integra en el firmware del vehículo y se invoca en cada tick del bucle de control; los 580 bytes de tensores y la ausencia de `malloc` permiten encajar en MCU con decenas de KB de flash y RAM.
- Navegación reactiva en laberintos y pasillos estrechos: la memoria recurrente de 4 elementos maneja la recuperación tras entrar en un callejón sin salida, escenario en el que la versión v1 basada en reglas estáticas alcanzaba 0/4 objetivos.
- Robots de competición con presupuesto computacional mínimo: la latencia de 0,263 µs por tick deja prácticamente todo el ciclo de control disponible para el lazo de odometría y los drivers de motor.
- Sistemas de seguridad embebidos con requisitos de determinismo: el firewall devuelve `fault_flags` en cada llamada, de modo que el firmware puede activar un corte duro ante telemetría obsoleta, colisión inminente, inclinación excesiva o batería crítica sin depender de la salida de la red.
- Prototipado rápido en navegador: el archivo `arc_reflex_demo.html` ejecuta los pesos INT8 exactos en un playground de rover, útil para validar el comportamiento antes de portar el header a hardware.
- Sustitución de máquinas de estados en robótica educativa: la política reduce el número de reglas manuales a mantener y se reentrena con el simulador NumPy incluido cuando cambian las condiciones de la arena.
- Validación de pipelines de simulación a realidad con jitter de sensores: el entrenamiento y la evaluación se hicieron con jitter `σ=0.015`, lo que da una referencia de robustez frente al ruido de los sensores reales.

## Benchmarks y rendimiento

Evaluación en arena física 2D frente a las reglas estáticas de v1, sobre 4 arenas deterministas (slalom, pasillo estrecho, trampa en U sin salida y campo con obstáculos) con jitter de sensores `σ=0.015`:

| Métrica | v1 reglas estáticas | Arc Reflex v2 |
|---|---|---|
| Objetivos alcanzados | 0/4 | 4/4 |
| Colisiones | 400 | 65 |
| Ticks atascado | 162 | 22 |
| Recompensa de arena | -17,99 | +35,86 |
| Payload de tensores | 19,3 KB (FP32) | 0,57 KB (INT8 + bias) |
| Latencia de CPU (`-O2`) | No disponible | 0,263 µs/tick (~3,8 MHz) |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo no está pensado para GPU. El payload de tensores es de 580 bytes y el header C11 completo ocupa 9,2 KB, por lo que el modelo reside íntegramente en flash y RAM de microcontrolador.
- GPU recomendadas: no aplica. El autor reporta latencia de 0,263 µs por tick en CPU con `-O2`, ejecutando en un único hilo.
- Cabe en GPU de consumo: no aplica; tampoco requiere GPU. Está diseñado para CPU embebida y, por tamaño, para cualquier MCU con soporte de C11.
- Opciones de despliegue: inclusión directa del header `arc_reflex_v2.h` en el proyecto C11 (`gcc -O2 -Wall -Wextra -std=c11 main.c -o rover`), sin `-lm` ni bibliotecas externas. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: 0,263 µs por tick a `-O2` (aproximadamente 3,8 millones de ticks por segundo en el hardware de referencia del autor). El hardware exacto de la medición no se detalla en la información disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados en la información proporcionada. La única referencia cuantitativa disponible es la comparación interna con la versión v1 basada en reglas estáticas:

| Aspecto | Arc Reflex v1 (reglas estáticas) | Arc Reflex v2 |
|---|---|---|
| Enfoque | Reglas manuales | Política neuronal recurrente entrenada con Evolution Strategies |
| Parámetros | No disponible | 487 |
| Payload | 19,3 KB (FP32) | 0,57 KB (INT8 + bias) |
| Objetivos alcanzados | 0/4 | 4/4 |
| Colisiones | 400 | 65 |
| Ticks atascado | 162 | 22 |
| Recompensa de arena | -17,99 | +35,86 |
| Licencia | No disponible | Apache-2.0 |

## Limitaciones y advertencias

- Entrenado exclusivamente en un simulador físico 2D de tracción diferencial; no hay evidencia publicada de transferencia a un robot físico real ni a configuraciones cinemáticas distintas.
- La política no fue entrenada con fallos de inclinación ni de batería inyectados; el corte ante esos estados depende enteramente del firewall determinista en C11, no del comportamiento aprendido.
- La memoria recurrente es de solo 4 elementos, lo que limita la recuperación a horizontes cortos; no hay ventana de contexto larga ni planificación multi-paso.
- No procesa lenguaje natural ni admite tool calling, function calling ni razonamiento multi-paso. Solo admite inglés como idioma de documentación.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de comportamiento fuera de distribución cuando los rangos de entrada (`dist_*`, `imu_*`, `battery`, comandos) se salen de los observados en entrenamiento.
- El firewall aplica umbrales fijos y documentados (`dist_front < 0.12`, `|imu_pitch| > 0.55`, `|imu_roll| > 0.55`, `battery < 0.12`, más de 3 ticks sin telemetría fresca); requieren revisión y ajuste para cada plataforma antes de producción.
- Los resultados de evaluación proceden de 4 arenas deterministas con jitter `σ=0.015`; no se han publicado evaluaciones en entornos más amplios ni con perturbaciones severas.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con las obligaciones habituales de atribución y aviso de cambios.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rezuca/arc-reflex
- Perfil del autor: https://huggingface.co/rezuca
- Contacto declarado por el autor: team.rezuca@gmail.com
