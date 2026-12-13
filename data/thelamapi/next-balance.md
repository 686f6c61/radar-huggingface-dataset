# thelamapi/Next-Balance

## Resumen

Next Balance es un controlador adaptativo para una plataforma de elevación simulada, no un modelo de lenguaje. Lo publica el usuario thelamapi en Hugging Face bajo licencia Apache 2.0 y su propósito es mantener una plataforma en 0,5 m de altura cuando cambian la carga (t≈4 s) y la fricción (t≈7 s). El repositorio compara un PID fijo con un controlador adaptativo que estima en línea la masa, la fricción viscosa y la fricción de Coulomb mediante mínimos cuadrados recursivos (RLS) sobre señales filtradas, y reescala su ley de control con esas estimaciones.

El interés técnico está en la metodología de evaluación: 200 semillas por partición, las mismas perturbaciones para ambos controladores, búsquedas de rejilla de igual tamaño y coste para sintonizar las ganancias, y un port a JavaScript que se ejecuta en el navegador con paridad verificada frente a Node (diferencia absoluta máxima de 8,46e-14 en 6 ejecuciones fijas). Todo el trabajo es simulación; no se ha probado en una plataforma física.

Para desarrolladores e investigadores, el valor no está en un modelo preentrenado sino en una referencia reproducible de control adaptativo con planta 1-D rígida, retardo puro del actuador y ruido de sensor configurable. Conviene tratarlo como un artefacto de simulación y benchmarking de controladores, no como un componente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Controlador adaptativo con estimación RLS sobre una planta 1-D rígida simulada; se compara con un PID fijo |
| Parámetros totales | no disponible (no es un modelo neuronal; las ganancias y parámetros de la planta se listan en la sección de método) |
| Parámetros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantización | no aplica |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio contiene scripts de Python y un port a JavaScript; tamaño del repo 0,0 GB) |

## Arquitectura y entrenamiento

La planta simulada es un cuerpo rígido de 1-D: m(z̈+g) = u(t−delay) − c·ż − F·tanh(ż/0,01), con paso de integración de 10 ms, fuerza limitada a [0, 400] N y plataforma de 2,0 kg. Ambos controladores comparten un estimador α-β (α=0,3, β=0,05) y solo conocen la carga nominal. El PID fijo usa Kp=300, Ki=400, Kd=80 más una alimentación directa de la gravedad nominal. El controlador adaptativo aplica RLS (λ=0,99) sobre [m, c, F] con filtros de variable de estado (ω=10,0 rad/s) y la ley u = m̂(ωn²e − 2ζωn v + ki∫e + g) + ĉv, con ωn=6, ζ=0,7 y ki=30; F̂ se estima pero no se realimenta porque produce chattering con velocidad ruidosa. El retardo del actuador se proporciona al controlador para alinear su regresión. La consigna de 0,5 m se alcanza con una rampa de 1 s que empieza en t=0,5 s.

No hay entrenamiento en el sentido de aprendizaje profundo: las ganancias de ambos controladores provienen de búsquedas de rejilla del mismo tamaño y coste (IAE + 0,5·energía) sobre 40 semillas de sintonización, con semillas de test disjuntas. La innovación destacable es la doble implementación (Python y JavaScript) con verificación de paridad numérica, que permite reproducir los experimentos en el navegador.

## Capacidades

- Control de regulación de altura de una plataforma simulada con consigna de 0,5 m.
- Estimación en línea de masa, fricción viscosa y fricción de Coulomb mediante RLS con filtros de variable de estado.
- Adaptación a cambios de carga (incluida retirada de carga) y a incrementos de fricción durante la simulación.
- Robustez configurable frente a retardo del actuador y ruido de sensor.
- Comparación pareada con un PID fijo bajo las mismas perturbaciones.
- Ejecución en navegador mediante un port a JavaScript con paridad verificada frente a Node.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Docencia de control adaptativo: el espacio de Hugging Face permite al alumno modificar carga, retardo, ruido y fricción y ver ambos controladores re-ejecutarse en el navegador, lo que ilustra en vivo la diferencia entre realimentación fija y estimación en línea.
- Validación de metodología de benchmarking: las 200 semillas por partición con perturbaciones idénticas para ambos controladores y búsquedas de rejilla de igual coste sirven como plantilla para comparaciones justas en otros lazos de control.
- Prototipado de leyes de control antes de pasar a hardware: el script `inference.py` permite barrer condiciones (`--dm`, `--delay`, `--noise`) y descartar configuraciones antes de invertir en una plataforma física.
- Estudio de estimación de fricción: el modelo separa fricción viscosa y de Coulomb, lo que permite analizar qué componente explica el fallo de un PID fijo en escenarios de carga pesada o retirada de carga.
- Análisis de compromiso entre tiempo de establecimiento y energía de control: los resultados muestran que el adaptativo tarda más en establecerse (5,03 s frente a 1,97 s en nominal) pero gasta menos energía (0,052 frente a 0,061 kN²·s), un caso útil para discutir criterios de diseño.
- Pruebas de robustez frente a retardo: la partición de estrés con retardo ≥40 ms (88 escenarios) permite estudiar la degradación del PID (51% establecido) frente al adaptativo (82%).
- Referencia para portar controladores a JavaScript: la verificación de paridad (diferencia máxima 8,46e-14) es un ejemplo de cómo validar una implementación web frente a la de referencia.

## Benchmarks y rendimiento

Resultados en escenarios retenidos (200 semillas por partición, mismas perturbaciones para ambos controladores):

| Partición | Controlador | Desviación máxima tras cambio de carga, media / p90 (m) | Tiempo de establecimiento, mediana (s) | Establecido | Energía de control (kN²·s) |
|---|---|---:|---:|---:|---:|
| nominal | PID fijo | 0,144 / 0,283 | 1,97 | 81% | 0,061 |
| nominal | Adaptativo (Next Balance) | 0,140 / 0,263 | 5,03 | 96% | 0,052 |
| estrés | PID fijo | 0,286 / 0,540 | 2,19 | 68% | 0,098 |
| estrés | Adaptativo (Next Balance) | 0,292 / 0,504 | 5,10 | 90% | 0,094 |

Partición de estrés por condición (desviación máxima media en m, tasa de establecimiento):

| Condición | n | PID | Adaptativo | PID establecido | Adaptativo establecido |
|---|---:|---:|---:|---:|---:|
| heavy_load_change (dm>4 kg) | 121 | 0,322 | 0,406 | 73% | 88% |
| load_removed (dm<0) | 10 | 0,234 | 0,035 | 20% | 100% |
| long_delay (≥40 ms) | 88 | 0,447 | 0,359 | 51% | 82% |
| high_noise (>2 mm) | 143 | 0,294 | 0,310 | 65% | 90% |

Victorias pareadas (adaptativo mejor en el mismo escenario): desviación máxima nominal 86/200, desviación máxima en estrés 69/200, energía en estrés 148/200. El tiempo de establecimiento se mide desde el cambio de carga hasta la última salida de la banda de ±1 cm (el cambio de fricción posterior cuenta); las ejecuciones que salen de la banda en los últimos 0,5 s cuentan como no establecidas.

## Requisitos de hardware

- El modelo no requiere GPU para inferencia: la simulación se ejecuta en CPU y el port a JavaScript corre en el navegador.
- Los resultados publicados se generaron en una NVIDIA L4, según la model card.
- Cabe en cualquier GPU de consumo y en equipos sin GPU dedicada; no hay requisitos de VRAM relevantes.
- Despliegue: script `inference.py` en local (`python inference.py --dm 8 --delay 4 --noise 0.003` para imprimir métricas de ambos controladores; `--selftest` para la autocomprobación) y el Space de Hugging Face para ejecución interactiva en el navegador.
- Latencia y throughput: no disponibles; al ser una simulación de 10 ms de paso, el coste por ejecución es bajo, pero no se publican cifras.

## Comparativa con modelos similares

| Aspecto | Next Balance (adaptativo) | PID fijo (línea base del repo) | Controladores adaptativos clásicos (MRAC, STR) |
|---|---|---|---|
| Tipo | Controlador con RLS en línea sobre planta 1-D | Controlador proporcional-integral-derivativo | Familia de control adaptativo por modelo de referencia o autoajuste |
| Parámetros | Ganancias fijas ωn=6, ζ=0,7, ki=30; RLS λ=0,99 | Kp=300, Ki=400, Kd=80 | Depende de la implementación |
| Contexto / alcance | Plataforma 1-D, retardo puro, fuerza limitada | Misma planta | Varía |
| Rendimiento | 96% establecido en nominal, 90% en estrés | 81% nominal, 68% estrés | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 (mismo repo) | Varía |
| Disponibilidad | Repo y Space públicos | Incluido en el repo | No disponible |

No se han identificado en la información proporcionada otros modelos o controladores publicados directamente comparables; la comparación con MRAC y STR es genérica y no se apoya en datos del repositorio.

## Limitaciones y advertencias

- Modelo de cuerpo rígido 1-D: no incluye flexibilidad estructural, dinámica del actuador más allá del retardo puro ni sesgo del sensor.
- El controlador adaptativo recibe el retardo del actuador como dato; un retardo desconocido requeriría estimación adicional.
- Todos los resultados son de simulación en una NVIDIA L4; no se ha probado en una plataforma física.
- En carga pesada (dm>4 kg) el PID obtiene menor desviación máxima media que el adaptativo (0,322 frente a 0,406 m), aunque el adaptativo se establece con más frecuencia (88% frente a 73%).
- El adaptativo tarda más en establecerse que el PID (5,03 s frente a 1,97 s en nominal), lo que puede ser inaceptable en lazos con requisitos de respuesta rápida.
- La estimación de fricción de Coulomb no se realimenta por chattering con velocidad ruidosa; en sistemas con velocidad muy ruidosa esta componente queda sin aprovechar.
- No es un modelo de lenguaje: no admite prompts, generación de texto ni tool calling; cualquier expectativa en ese sentido es un error de categoría.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar los avisos de licencia y no atribuir al autor resultados no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelamapi/Next-Balance
- Space interactivo: https://huggingface.co/spaces/thelamapi/Next-Balance
- Vídeo de repetición: replay.mp4 (referenciado en la model card del repositorio)
- Imagen de previsualización: preview.png (referenciada en la model card del repositorio)
