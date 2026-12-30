# yangyang686/Muse-Glimmer-1.5-30B-Splash-turbo

## Resumen

Muse-Glimmer-1.5-30B-Splash-turbo es un repositorio de *engine* modificado, no un modelo de pesos: contiene `start.sh` y el binario `engine/splash` que sustituyen al motor Splash 1.9.3 para acelerar el *prefill* (lectura del prompt) de Muse-Glimmer 1.5 30B en Apple Silicon, concretamente en un M4 Max con 40 núcleos de GPU y 128 GB de memoria. Lo publica el usuario `yangyang686` bajo licencia Apache 2.0 y está orientado a usuarios de macOS 26.4 o superior que trabajen con prompts largos.

El cambio técnico consiste en dar al Neural Engine programas propios para cada una de las primeras 51 capas, con los pesos de 8 bits ya residentes en el programa, de modo que no haya que copiarlos desde memoria compartida para cada *chunk*. Según el autor, esto eleva el *prefill* entre un 31% y un 58% en el hardware medido, sin acelerar la generación y a cambio de unos 20 GB adicionales de memoria.

Es relevante ahora porque demuestra cuánto rendimiento se deja sobre la mesa usando el Neural Engine de Apple de forma convencional en cargas de contexto largo (documentos, código, recuperación de información), un punto clave para inferencia local en Mac sin depender de CUDA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo: es un motor de inferencia personalizado (Splash modificado) para Muse-Glimmer 1.5 30B; arquitectura del modelo base no disponible |
| Parámetros totales | 30B (según el nombre del repositorio); parámetros del motor, no aplica |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (el autor mide prompts de hasta 15.612 tokens; ventana máxima no indicada) |
| Tipos de cuantización | Pesos de 8 bits en Neural Engine; el fichero de modelo de referencia está cuantizado a ~5,5 bits por peso (oQ4e, 20,6 GB) |
| Idiomas soportados | en (inglés), vi (vietnamita) |
| Licencia | apache-2.0 |
| Formato de pesos | No incluido en el repo (tamaño del repo: 0,0 GB); se usa un fichero externo del modelo base y un modelo *draft* de Meta (5,6 GB) |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye un modelo nuevo. En stock Splash cada capa *feed-forward* de un *chunk* de prompt se reparte entre GPU y Neural Engine, pero los pesos se copian a superficies compartidas para cada *chunk*, lo que deja al Neural Engine muy por debajo de su velocidad óptima. La versión *turbo* compila un programa de Neural Engine por capa (las 51 primeras) con los pesos incrustados, ejecuta de 256 tokens en 256 y trabaja por bloques de canales que recorren la capa completa. Cada programa guarda tres repartos (77%, 87% y 97% de los canales) sobre los mismos pesos, y el motor elige la combinación después de cada *chunk* porque GPU y Neural Engine comparten un mismo presupuesto de potencia y el reparto óptimo cambia según se calienta la máquina. Tras compilar, los pesos fuente en disco se vacían y macOS conserva su copia compilada.

No hay datos de entrenamiento ni de ajuste (RLHF/DPO) propios: el autor usa una variante *uncensored* del modelo base, `underlotus/Muse-Glimmer-1.5-30B-heretic-v2-oQ4e` (20,6 GB), más un modelo *draft* de Meta (5,6 GB).

## Capacidades

- Lectura (prefill) acelerada de prompts largos: mejora del 31% al 58% frente a stock Splash en el hardware medido.
- Generación tampoco empeora: 63,8 ms por ronda frente a 63,5 ms en stock, aproximadamente 65 tokens/s en media sobre código, razonamiento, prosa y una página web.
- Servidor HTTP local en `http://127.0.0.1:8000` con todas las opciones de `splash serve` (por ejemplo `--port 8001`).
- Ejecución en Apple Silicon con macOS 26.4 o superior (medido en M4 Max, 40 núcleos de GPU, 128 GB).
- Soporte de caché de prompt, reproducible por comparación con `TURBO=0`.
- Selección automática de motor: en chips distintos al M4 Max `start.sh` ejecuta stock Splash salvo `TURBO=force`.
- Desinstalación mediante `--uninstall`.
- No ofrececapacidades nuevas de tipo agente, tool calling o multimodalidad más allá de las que aporte el modelo base (no disponibles en la información).

## Casos de uso

- Análisis de documentos largos en local: con prompts de 4.113 a 15.612 tokens el prefill sube de 516 a 713 tokens/s y de 393 a 618 tokens/s, respectivamente, lo que hace viable procesar informes extensos en un portátil sin GPU discreta.
- Revisión de código de repositorios completos: el autor indica que el beneficio aparece al pegar código largo; tareas de lectura de varios miles de tokens completan en menos tiempo y con un 30% menos de energía en el equipo.
- Pipelines de recuperación aumentada (RAG) con contexto grande: al reenviar el prompt completo tras cada recuperación de fragmentos, reduce el coste de re-prefill en consultas con miles de tokens.
- Chat con historial extenso: útil solo si los turnos acumulan contextos largos; para preguntas cortas el ahorro es inferior a un segundo por petición, según el autor.
- Comparación de motores y pruebas de calidad de cuantización: `TURBO=0` permite alternar entre turbo y stock para medir impacto en latencia y salida.
- Servir el modelo a herramientas locales: el servidor escucha en `127.0.0.1:8000` con las mismas opciones que `splash serve`, reutilizable por clientes que hablen la API de Splash.
- Medición de rendimiento en Apple Silicon: el repositorio incluye una batería reproducible de experimentos (prefill, generación, energía) sobre el mismo fichero y ajustes.

## Benchmarks y rendimiento

Velocidad de lectura de prompt (M4 Max, 40 núcleos de GPU, 128 GB, macOS 27.3.1, caché de prompt vacía):

| Tamaño de prompt | Stock Splash 1.9.3 | Turbo | Mejora |
|---|---|---|---|
| 533 tokens | 344 tokens/s | 542 tokens/s | +58% |
| 1.283 tokens | 509 tokens/s | 667 tokens/s | +31% |
| 4.113 tokens | 516 tokens/s | 713 tokens/s | +38% |
| 8.013 tokens | 461 tokens/s | 633 tokens/s | +37% |
| 15.612 tokens | 393 tokens/s | 618 tokens/s | +57% |

Calidad (6.156 predicciones, últimos 513 tokens de 12 textos de código, documentación en inglés y vietnamita):

| Configuración | Siguiente token correcto | Misma primera opción que BF16 de Meta | KL frente a BF16 de Meta |
|---|---|---|---|
| Original de Meta, BF16 | 66,10% | 100% | 0 |
| Este fichero, solo GPU | 64,86% | 89,25% | 0,0706 |
| Este fichero, stock Splash | 64,77% | 89,41% | 0,0705 |
| Este fichero, turbo | 64,83% | 89,46% | 0,0707 |

Frente al mismo fichero ejecutado solo en GPU, turbo acertó el mismo primer token el 98,7% de las veces. Para referencia, el BF16 original de Meta (59,6 GB) con stock Splash leyó un prompt de 4.113 tokens a 495 tokens/s y generó unos 37 tokens/s; turbo generó a unos 65 tokens/s con este fichero cuantizado.

## Requisitos de hardware

- Hardware medido: un M4 Max con 40 núcleos de GPU y 128 GB de RAM. Otros chips M4 arrancan pero no fueron medidos; fuera de Apple Silicon `start.sh` cae a stock Splash salvo `TURBO=force`.
- Sistema operativo: macOS 26.4 o posterior.
- Memoria: tras un prompt de 8.000 tokens turbo ocupó 46 GB frente a 26 GB de stock, más unos pocos GB por conversación larga. Con menos de 96 GB `start.sh` ejecuta stock Splash; el uso forzado con `TURBO=force zsh start.sh --max-memory 30G` está indicado para máquinas de 64 GB pero no probado por el autor.
- Disco: 45 GB libres en el primer arranque además del modelo; quedan en uso unos 20 GB. La primera puesta en marcha añade unos 4 minutos por compilación de programas de Neural Engine y se repite tras actualizaciones de macOS; los arranques siguientes tardan menos de 10 segundos.
- Opciones de despliegue: Splash (motor propio, versión 1.9.3 stable sustituida), servidor local `splash serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~65 tokens/s de generación en media y 63,8 ms por ronda de decodificación; prefill según tabla. No hay estimaciones para GPU CUDA ni cifras de VRAM.
- GPU: no aplica; el motor depende del Neural Engine y de la GPU integrada de Apple Silicon, no se ofrecen requisitos para A100, H100 ni RTX 4090.

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer-1.5-30B-Splash-turbo | Stock Splash 1.9.3 | M5 Mac (GPU nativa) |
|---|---|---|---|
| Función | Motor con prefill acelerado | Motor de referencia | No necesita turbo según el autor |
| Prefill (mismo prompt largo) | 618-713 tokens/s en rangos medidos | 393-516 tokens/s | No disponible |
| Generación | 63,8 ms/ronda, ~65 tokens/s | 63,5 ms/ronda, ~65 tokens/s | No disponible |
| Memoria adicional | +20 GB | Base (26 GB con 8k tokens) | No disponible |
| Licencia | Apache 2.0 | Splash, licencia no indicada en la información | No aplica |

## Limitaciones y advertencias

- No contiene pesos del modelo: solo el motor; el usuario debe descargar un fichero Muse-Glimmer 1.5 30B compatible y un modelo *draft*.
- Solo acelera el prefill; la generación no mejora y el sobrecoste en memoria de ~20 GB puede ser prohibitivo en máquinas de 64-96 GB.
- El ahorro real es inferior a un segundo por petición en conversaciones con prompts cortos, donde stock Splash es la opción recomendada.
- Depende de una interfaz de Apple no pública, igual que stock Splash: una actualización de macOS puede romperla; ante fallos de carga o de verificación, el motor vuelve al uso estándar del Neural Engine y, si un *chunk* falla, la GPU lo relee.
- `--max-memory` no contabiliza los 20 GB extra.
- Con la GPU ocupada en otras tareas (videollamadas, por ejemplo) el rendimiento esperado es menor.
- Solo se ha probado un fichero de modelo; otros de la misma familia deberían funcionar pero no se han verificado.
- El fichero de referencia es una variante *uncensored* cuantizada a ~5,5 bits por peso: el autor documenta una caída de 66,10% a 64,83% en el siguiente token correcto respecto al BF16 original, y una divergencia de primera opción del ~10,5%.
- La cuantización introducida por el propio motor es de 8 bits, por lo que los resultados difieren ligeramente de los de la GPU.
- Riesgo de alucinación, sesgos y limitaciones idiomáticas del modelo base: no disponibles en la información proporcionada.
- Licencia Apache 2.0 para el repositorio del motor; las condiciones del modelo y del fichero *uncensored* de terceros deben comprobarse por separado.
- El idioma de la documentación y del soporte de la herramienta es inglés y vietnamita; no hay instrucciones en español.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yangyang686/Muse-Glimmer-1.5-30B-Splash-turbo
- Motor Splash: https://github.com/incoai/splash
- Fichero de modelo recomendado (variante *uncensored*): https://huggingface.co/underlotus/Muse-Glimmer-1.5-30B-heretic-v2-oQ4e
