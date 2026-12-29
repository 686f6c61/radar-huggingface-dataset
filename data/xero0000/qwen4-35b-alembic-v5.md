# xero0000/Qwen4-35B-Alembic-v5

## Resumen
Qwen4-35B-Alembic-v5 es un ajuste (fine-tune) mediante LoRA del modelo MoE Qwen/Qwen4-35B-A3B publicado por el usuario xero0000. Se presenta como la quinta generación de la línea Alembic y está orientado a tareas de generación de código de bajo nivel (kernels CUDA/Triton), verificación formal y razonamiento multi-agente con cómputo de inferencia extendido (test-time compute). El autor declara haberlo entrenado íntegramente en local sobre tres GPUs de consumo dispares (RTX 3060 Ti 8 GB, RTX 2080 SUPER 8 GB y RTX 3080 10 GB, 26 GB de VRAM totales) mediante su propio pipeline PivotRL (exploración guiada on-policy más RPO-DPO con verificador).

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B base (los tags del repositorio indican aproximadamente 35B parámetros totales y unos 3B activos, aunque el recuento de parámetros no está verificado) y añade un adaptador recurrente de "decision-fork" denominado mHC-LoopMoE de 3,2 MB sobre las capas 28 a 32, pensado para aplicar bucles selectivos en tiempo de inferencia. Se distribuye empaquetado en GGUF con cuantización de 4 bits (variante UD-IQ4_XS citada en la model card), lo que permite ejecutarlo en hardware de gama de consumo.

Su relevancia radica en que, según las mediciones publicadas por el autor, la versión local en 4 bits con tres streams concurrentes de 64K iguala o se acerca a modelos fronterizos alojados en BF16 en benchmarks de síntesis de kernels y verificación de pruebas formales (AnTT-32), todo con licencia Apache 2.0 y con los recibos de evaluación publicados de forma íntegra en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con adaptador LoRA y adaptador recurrente mHC-LoopMoE en capas 28-32 |
| Parámetros totales | 35B (según la denominación del modelo base; recuento no verificado) |
| Parámetros activos | 3B (según la denominación del modelo base; recuento no verificado) |
| Longitud de contexto | 64K por stream en modo multi-agente (192K agregados en 3 streams); 128K en el test de throughput con MTP4 |
| Tipos de cuantización | GGUF en 4 bits (variante UD-IQ4_XS citada en la model card) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamaño total del repositorio: 287,5 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos, y añade un adaptador LoRA entrenado con PivotRL (On-Policy Guided Exploration más Verifier-Gated RPO-DPO). El entrenamiento se realizó de forma local sobre 26 GB de VRAM repartidos entre tres GPUs de consumo heterogéneas, utilizando el entrenador propio ese-moe-trainer. Además del LoRA, se incorpora un adaptador Stage B mHC-LoopMoE de 3,2 MB en las capas 28 a 32 que introduce bifurcaciones de decisión recurrentes, permitiendo un bucle selectivo en tiempo de inferencia sobre una fracción pequeña de los tokens (en las ablaciones publicadas, entre un 0 % y un 3,6 % de tokens en bucle).

Según la model card, el entrenamiento se validó con ablaciones de tres brazos del mHC-LoopMoE, un control negativo de SFT off-policy sobre cadenas de pensamiento retrospectivas y experimentos de ablación sobre el top-k del MoE y el factor alfa de la ecuación 4 frente a la escala residual. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF convencional más allá del esquema de PivotRL descrito. La motorización de inferencia asociada es Expert Streaming Engine (ESE), que implementa soporte para decodificación especulativa MTP4, multi-slot QSA y cartuchos Dual PLE con auto-router O(1).

## Capacidades
- Generación de kernels CUDA y Triton de bajo nivel, incluida la fusión de operadores múltiples (multi-op fusion) y la gestión de formas dinámicas (dynamic shapes).
- Verificación formal y reparación de pruebas con el compilador antt, con diagnóstico iterativo en rondas.
- Razonamiento multi-paso y colaboración multi-agente mediante varios streams concurrentes (hasta 3×64K en el hardware del autor).
- Cómputo de inferencia extendido (test-time compute) con bucle selectivo y parada adaptativa parcial a través del adaptador mHC-LoopMoE.
- Decodificación especulativa MTP4 y auto-router de expertos sobre cartuchos Dual PLE.
- Soporte de generación de texto en inglés; no se documentan capacidades multilingües.
- Integración con tool calling y function calling: no disponible explícitamente en la información proporcionada; los tags mencionan multi-agent y auto-router, pero no se detalla el esquema de llamadas a herramientas.
- Capacidad de visión o audio: no disponible.

## Casos de uso
- Síntesis automatizada de kernels CUDA/Triton en pipelines de optimización: el modelo puede generar implementaciones de operadores (incluidas fusiones de varios operadores y formas dinámicas) evaluadas en KernelBench, donde el autor reporta un 87,5 % de compilación y un 96,2 % de aprobación en formas dinámicas en modo colaborativo de 3 streams.
- Revisión y reparación formal de pruebas: con los diagnósticos locales del compilador antt, el modelo puede proponer correcciones iterativas de pruebas; el autor mide un 68,8 % de resolución en AnTT-32 en modo colaborativo, cerca del 71,9 % de un modelo fronterizo alojado.
- Orquestación multi-agente en una sola máquina de consumo: la ejecución de tres streams concurrentes de 64K con roles especializados (precisión y formas dinámicas, velocidad y fusión, seguridad de Triton) permite síntesis colaborativa sin verificador en la nube.
- Asistencia a la ingeniería de bajo nivel en entornos con presupuesto limitado: al ejecutarse en GGUF IQ4_XS en 26 GB de VRAM, es apto para talleres o estaciones de trabajo sin GPU de datacenter para tareas de generación y depuración de código de bajo nivel.
- Evaluación de técnicas de cómputo de inferencia extendido: sus adaptadores de bucle selectivo y las ablaciones publicadas sirven para estudiar el equilibrio entre precisión y sobrepensamiento (overthinking) en modelos MoE.
- Investigación reproducible sobre RL con verificador: los recibos JSON públicos (evals/) permiten replicar experimentos de PivotRL, SFT off-policy y ablaciones de MoE sobre el mismo modelo base con licencia Apache 2.0.

## Benchmarks y rendimiento
Los resultados publicados por el autor en la model card se refieren a tareas de KernelBench (KB) y AnTT-32. Se muestran comparativas en las que el modelo local en 4 bits se enfrenta a Qwen4-35B-A3B alojado en BF16 y a Qwen4-max alojado en BF16.

| Sistema | Modo / Presupuesto | KB Comp | KB 1e-4 | All fast_1 | L1 / L2 fast_1 | Dyn Shapes | AnTT-32 |
|---|---|---:|---:|---:|---:|---:|---:|
| Hosted qwen4-35b-a3b (BF16) | 16K, 1× | no disponible | 47,5 % | 32,5 % | 15 % / 50 % | no disponible | 46,9 % |
| Local 4-bit Alembic-v4 | 4K, 1× | 77,5 % | 60,0 % | 40,0 % | 20 % / 60 % | 80,8 % | 46,9 % |
| Local 4-bit Alembic-v5 (standalone) | 4K, 1× | 75,0 % | 50,0 % | 27,5 % | 15 % / 40 % | 81,0 % | 59,4 % |
| Local 4-bit v5 + 3,2 MB Loop Auto | 4K, 3,6 % en bucle | 75,0 % | 55,0 % | 35,0 % | 10 % / 60 % | 82,6 % | 53,1 % |
| Local 4-bit v5 R1 Stream (mejor) | 3K, 1× | 75,0 % | 60,0 % | 40,0 % | 20 % / 60 % | 95,5 % | 50,0 % |
| Local 4-bit v5 3×64K COLLAB FINAL | 3×64K, 1 respuesta final | 87,5 % | 67,5 % | 50,0 % | 25 % / 75 % | 96,2 % (25/26) | 68,8 % (22/32) |
| Local 4-bit v5 R1 Oracle pass@3 | 3×64K, oráculo | 95,0 % | 77,5 % | 47,5 % | 20 % / 75 % | 96,5 % | 59,4 % (R1) |
| Hosted Frontier qwen4-max (BF16) | 16K, 1× | no disponible | 72,5 % | 55,0 % | 35 % / 75 % | no disponible | 71,9 % |

En la ablación de tres brazos del Stage B, sobre el mismo GGUF UD-IQ4_XS: el brazo v5 Guided LoRA (F16 sobre v4) logra 80,0 % KB Comp, 60,0 % KB 1e-4, 40,0 % All fast_1, 87,0 % en formas dinámicas y 53,1 % en AnTT-32 con 117 829 tokens totales y 1 522,1 s de reloj; el brazo standalone v5_loop0_base logra 75,0 % / 50,0 % / 27,5 % / 81,0 % / 59,4 % con 118 809 tokens y 1 226,8 s; el brazo v5_loop28_32_auto fue truncado en la información disponible. El autor reporta 174,3 tok/s en 1×128K con MTP4 y 150,6 tok/s en 3×64K concurrentes.

No se han publicado en la información disponible resultados de benchmarks clásicos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada: no especificada con cifras exactas; el autor ejecuta el GGUF en 4 bits UD-IQ4_XS en un total de 26 GB repartidos entre tres GPUs. El repositorio ocupa 287,5 GB, pero el autor no reporta el tamaño de la cuantización específica.
- GPUs utilizadas en las mediciones: RTX 3060 Ti 8 GB, RTX 2080 SUPER 8 GB y RTX 3080 10 GB (26 GB agregados). No se reportan pruebas en A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: sí, en configuración multi-GPU de 26 GB totales según el autor; no se detalla si es viable en una única GPU de consumo de 24 GB como la RTX 4090.
- Opciones de despliegue: el motor recomendado por el autor es Expert Streaming Engine (ESE), con soporte de bucle selectivo (--loop-adapter), Dual PLE Cartridges, auto-router O(1), MTP4 y multi-slot QSA. Al ser pesos GGUF, podría ser compatible con llama.cpp u otros entornos GGUF, aunque no se documenta en la información disponible. vLLM, TGI u Ollama: no disponible.
- Latencia y throughput: 174,3 tok/s en 1×128K con MTP4; 150,6 tok/s agregados en 3×64K concurrentes, medidos en el hardware de tres GPUs descrito.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-Alembic-v5 | 35B totales / 3B activos (no verificado) | 64K por stream, 192K en 3 streams | KB Comp 87,5 %, KB 1e-4 67,5 %, AnTT-32 68,8 % (4-bit, colaborativo) | Apache 2.0 | Hugging Face (GGUF) |
| Qwen4-35B-A3B (base, hosted BF16) | 35B totales / 3B activos (según nombre) | 16K en el test mostrado | KB 1e-4 47,5 %, fast_1 32,5 %, AnTT-32 46,9 % | no disponible en la información | alojado, BF16 |
| Qwen4-max (frontier hosted) | no disponible | 16K en el test mostrado | KB 1e-4 72,5 %, fast_1 55,0 %, AnTT-32 71,9 % | no disponible en la información | alojado, BF16 |
| Qwen4-35B-Alembic-v4 | 35B totales / 3B activos (no verificado) | 4K en el test mostrado | KB Comp 77,5 %, KB 1e-4 60,0 %, AnTT-32 46,9 % | no disponible en la información | Hugging Face |

La comparativa se limita a los modelos citados por el autor; no se dispone de datos de otros modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias
- Recuento de parámetros sin verificar: el autor advierte explícitamente que no se infiera tamaño de pesos ni VRAM a partir de él.
- Sesgos conocidos: no documentados en la información disponible; al estar entrenado exclusivamente en inglés, no hay garantías de rendimiento en otros idiomas.
- Riesgo de alucinación: no evaluado explícitamente; los benchmarks se centran en compilación, corrección numérica y pruebas formales, no en fidelidad factual general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y de las dependencias del adaptador antes de producción.
- Caveats de producción: las métricas proceden de un conjunto reducido de pruebas (72 tareas en KernelBench y 32 en AnTT), con presupuestos y configuraciones concretos (modo colaborativo de 3 streams, sin verificador en la nube); el rendimiento fuera de esos escenarios puede diferir.
- Dependencia de motor de inferencia propietario: las capacidades de bucle selectivo y auto-router dependen de Expert Streaming Engine; no se documenta equivalencia en motores estándar.
- Repositorio de gran tamaño (287,5 GB): requiere espacio en disco y medios de descarga robustos.
- El rendimiento en modelos comparables hosted (BF16) se mide con presupuestos distintos (16K frente a 3×64K en el caso local), por lo que la comparación no es homogénea.

## Enlaces
- Hugging Face: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Lanzamiento anterior: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v4
- Repositorio del motor de inferencia ESE: https://github.com/xero00000/expert-streaming-engine
- Repositorio del entrenador local: https://github.com/xero00000/ese-moe-trainer
- Web del proyecto: https://xero00000.github.io/expert-streaming-engine/
- Comunidad Discord: https://discord.gg/A7cHGupjKx
