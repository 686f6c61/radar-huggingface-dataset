# SentientNapkin/gslv-stage3

## Resumen

GSLV stage-3 es un artefacto de inferencia publicado en Hugging Face por el usuario SentientNapkin bajo el identificador `SentientNapkin/gslv-stage3`. No se trata de un modelo de lenguaje: el repositorio contiene ficheros WebAssembly (`.wasm`) y código C (`gslv_s3ft2.c`) que implementan una red neuronal de pequeñas dimensiones para estimar velocidad en un contexto de navegación aérea (vuelos GSLV, con referencias a IMU, ESKF y "velocity net"). El tamaño total del repositorio es de 0.2 GB y no se declaran pipeline, licencia ni idiomas.

La model card describe tres builds experimentales: `gslv_s3_F_sp10.wasm` (recomendado), `gslv_s3_auto727_sp10.wasm` (reentrenado sobre 727 vuelos nuevos) y `ins_C_lo32_kd1_P5.wasm` (variante basada en IMU + ESKF sin visión). Se reportan métricas de error en metros sobre conjuntos de validación internos (`v3val`, `v1val`) y consumo de combustible, lo que sugiere un dominio de simulación o control de vuelo más que de procesamiento de lenguaje natural.

Por su naturaleza (WASM embebible, red pequeña, sin tokenizador ni vocabulario), esta ficha no puede rellenar la mayoría de apartados estándar de un modelo de lenguaje con datos verificables. Se indica "no disponible" en todo aquello que la información proporcionada no cubre, y se advierte que el contenido de la model card es material de referencia del autor, no instrucciones a seguir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para estimación de velocidad ("velocity net") compilada a WebAssembly; variante alternativa con IMU + ESKF de 21 estados |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | WebAssembly (`.wasm`) y código fuente C (`.c`) |
| Tamano del repositorio | 0.2 GB |
| Pipeline declarado | no disponible |
| Fecha de creacion | 2026-11-26 |
| Ultima actualizacion | 2026-12-05 |

## Arquitectura y entrenamiento

La información disponible describe una red de estimación de velocidad ("velocity net") reentrenada en una segunda fase (`ft2`) e integrada en builds compilados a WASM. Los builds `gslv_s3_F_sp10.wasm` y `gslv_s3_auto727_sp10.wasm` comparten flags de compilación (`-DPRIOR_MODE=1 -DSTART_STD=2.0 -DSPEED_STD=1.0`), que según la model card corresponden a una prior de arranque de media cero y una prior de velocidad más laxa. El segundo build se afina sobre 727 vuelos nuevos de entrenamiento v3.

La variante `ins_C_lo32_kd1_P5` combina una red de velocidad `C_lo32_kd1` evaluada cada 5 fotogramas con un filtro de Kalman extendido (ESKF) de 21 estados y datos de IMU, sin visión. No se especifican el número de parámetros, la composición del dataset de entrenamiento, el número de tokens (no aplica) ni si hubo RLHF/DPO, por lo que estos datos deben considerarse no disponibles.

## Capacidades

- Estimación de velocidad a partir de observaciones de vuelo (red "velocity net").
- Integración con IMU y filtro de Kalman extendido de 21 estados en la variante `ins_C_lo32_kd1_P5`.
- Ejecución embebible vía WebAssembly, con código C fuente disponible para los builds que lo incluyen.
- Modo de arranque con prior de media cero y prior de velocidad configurable mediante flags de compilación.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Simulación de dinámica de vuelo: la red de velocidad puede integrarse en un simulador para estimar el estado de la aeronave a partir de observaciones, usando los builds WASM como componente ligero.
- Navegación inercial sin visión: la variante `ins_C_lo32_kd1_P5` (IMU + ESKF de 21 estados) es adecuada para entornos donde no hay cámara disponible y se requiere una estimación de velocidad cada 5 fotogramas.
- Prototipado en navegador o edge: al compilarse a WASM, el modelo puede ejecutarse en un runtime JavaScript/WASM sin GPU dedicada, útil para demos o validación rápida.
- Investigación en fusión sensorial: sirve como referencia para comparar esquemas de prior de arranque y velocidad (`PRIOR_MODE`, `START_STD`, `SPEED_STD`) en pipelines de estimación de estado.
- Evaluación de consumo de combustible: las métricas de "peak fuel" reportadas (4.6-5.1 M para los builds F_sp10 y 150,661 para la variante inercial) permiten usar el modelo en estudios de eficiencia de trayectoria.
- Reproducibilidad de experimentos: el código C fuente (`gslv_s3ft2.c`) y los flags documentados permiten recompilar y verificar los resultados reportados en `v3val` y `v1val`.

## Benchmarks y rendimiento

Los únicos datos disponibles son métricas internas del autor sobre conjuntos de validación propios, no benchmarks estándar de modelos de lenguaje.

| Build | Conjunto | Error (m) | Error ponderado servidor (m) | Combustible pico |
|---|---|---|---|---|
| `gslv_s3_F_sp10.wasm` | v3val (430 vuelos, 3 réplicas) | 0.828 | 0.803 | 4.6-5.1 M |
| `gslv_s3_F_sp10.wasm` | v1val | 0.665 | no disponible | no disponible |
| `gslv_s3_auto727_sp10.wasm` | v3val (749 vuelos) | diferencia vs F_sp10: d = -0.012 m [-0.058, +0.031] (no significativa) | no disponible | no disponible |
| `ins_C_lo32_kd1_P5.wasm` | v3val | 4.70 | no disponible | 150,661 |
| `ins_C_lo32_kd1_P5.wasm` | v1val | 4.08 | no disponible | no disponible |
| Baseline GSLV-linejac | v3val | 1.524 | 1.390 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Al ser artefactos WebAssembly, la inferencia puede ejecutarse en CPU sin GPU dedicada; no se especifican requisitos de VRAM.
- No se documentan GPU recomendadas (A100, H100, RTX 4090) ni si el modelo cabe en GPU de consumo, porque el formato de despliegue es WASM.
- Opciones de despliegue: runtime WASM (navegador, Node.js, Wasmtime, Wasmer) o recompilación del código C con los flags indicados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `SentientNapkin/gslv-stage3` (F_sp10) | Red de velocidad en WASM | no disponible | no aplica | 0.828 m en v3val | no disponible | Hugging Face |
| `SentientNapkin/gslv-stage3` (auto727) | Red de velocidad en WASM | no disponible | no aplica | d = -0.012 m vs F_sp10 (no significativa) | no disponible | Hugging Face |
| `SentientNapkin/gslv-stage3` (ins_C_lo32_kd1_P5) | IMU + ESKF 21 estados | no disponible | no aplica | 4.70 m en v3val | no disponible | Hugging Face |
| Baseline GSLV-linejac | Referencia del autor | no disponible | no aplica | 1.524 m en v3val | no disponible | no disponible |

No se dispone de información sobre modelos externos comparables en la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- La licencia no está declarada, por lo que el uso comercial es incierto y requiere contactar con el autor.
- Los benchmarks son internos (`v3val`, `v1val`) y no comparables con estándares públicos; las cifras de error y combustible no son verificables de forma independiente.
- La variante inercial `ins_C_lo32_kd1_P5` no es competitiva frente a los builds con visión (4.70 m frente a 0.828 m en v3val según el propio autor).
- El build `auto727` no muestra mejora significativa frente a `F_sp10` (intervalo de confianza cruza cero), por lo que su adopción no está justificada por los datos reportados.
- El repositorio se describe como "private" en la model card, lo que puede implicar disponibilidad limitada o retirada futura.
- Riesgo de sobreajuste a los conjuntos de validación del autor; no hay evaluación en dominios externos.
- Alucinación y sesgos: no aplica en el sentido habitual, pero sí existe riesgo de estimaciones erróneas de velocidad fuera de la distribución de vuelos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/SentientNapkin/gslv-stage3
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
