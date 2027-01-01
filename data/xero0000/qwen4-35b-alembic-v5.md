# xero0000/Qwen4-35B-Alembic-v5

## Resumen

Qwen4-35B-Alembic-v5 es un ajuste fino derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario xero0000 y distribuido en formato GGUF con cuantización local. Se trata de un modelo de generación de texto con arquitectura Mixture of Experts (MoE) orientado a tareas de programación de kernels en CUDA y Triton, verificación formal y razonamiento multi-agente, según las etiquetas y la model card del autor.

El modelo se entrenó localmente sobre tres GPU de consumo heterogéneas (RTX 3060 Ti de 8 GB, RTX 2080 SUPER de 8 GB y RTX 3080 de 10 GB, 26 GB de VRAM en total) mediante una combinación de exploración guiada on-policy y RPO-DPO con compuerta de verificador (denominado PivotRL por el autor). Incluye además un adaptador recurrente de test-time compute denominado mHC-LoopMoE de 3,2 MB que actúa sobre las capas 28 a 32.

Su relevancia radica en que propone un flujo de entrenamiento e inferencia completamente local con cuantización de 4 bits, compitiendo en la model card con modelos alojados en BF16 de mayor precisión. El modelo base declarado es Qwen4-35B-A3B, un MoE de 35B parámetros totales con 3B parámetros activos, aunque el autor no detalla la longitud de contexto oficial ni la composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen4-35B-A3B, con adaptador recurrente mHC-LoopMoE en las capas 28-32 |
| Parametros totales | 35B (según nombre del modelo y modelo base Qwen/Qwen4-35B-A3B) |
| Parametros activos | 3B (según nombre del modelo y modelo base Qwen/Qwen4-35B-A3B) |
| Longitud de contexto | no disponible oficialmente (la model card menciona experimentos con ventanas de 4K, 16K y 64K) |
| Tipos de cuantizacion | GGUF en 4 bits (se menciona explícitamente la variante UD-IQ4_XS); no se detallan otras cuantizaciones |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también se mencionan LoRA y adaptadores F16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos por token. Sobre esa base, el autor aplica un ajuste fino en dos etapas documentadas en la model card: una etapa de exploración guiada on-policy junto con RPO-DPO con compuerta de verificador (PivotRL), y la incorporación de un adaptador recurrente de test-time compute denominado mHC-LoopMoE de 3,2 MB que actúa sobre las capas 28 a 32 y decide bifurcaciones de cómputo adicional.

El entrenamiento se realizó íntegramente en local sobre 26 GB de VRAM repartidos en tres GPU de consumo. La model card menciona ablaciones con tres brazos de mHC-LoopMoE, un control negativo de SFT off-policy con cadenas de pensamiento retrospectivas y experimentos de selección top-k del MoE, aunque no se especifica el número de tokens de entrenamiento ni la composición exacta del dataset. El autor publica los recibos JSON de las evaluaciones en el directorio `evals/` del repositorio.

## Capacidades

- Generación de texto y razonamiento en inglés.
- Generación de código de kernels CUDA y Triton, con pruebas documentadas en KernelBench.
- Verificación formal y reparación iterativa de pruebas mediante el compilador `antt` (AnTT-32).
- Soporte de razonamiento multi-agente con múltiples flujos simultáneos (la model card documenta 3 flujos de 64K concurrentes).
- Test-time compute mediante el adaptador mHC-LoopMoE, que activa bucles selectivos de cómputo en las capas 28-32.
- Decodificación especulativa MTP4 y multi-slot QSA en el motor de inferencia ESE.
- Ajuste mediante LoRA.
- No se documentan capacidades de visión, audio ni tool calling explícito.

## Casos de uso

- Generación de kernels CUDA y Triton en local: el modelo está ajustado específicamente para KernelBench y puede producir implementaciones de kernels con bucles de reparación guiados por compilador, lo que permite iterar sobre código de bajo nivel sin depender de servicios en la nube.
- Verificación formal asistida: con el compilador `antt` y el conjunto AnTT-32, el modelo puede proponer y reparar pruebas formales en rondas sucesivas, usando los diagnósticos del compilador como señal de retroalimentación.
- Síntesis multi-agente en estación de trabajo: la model card documenta la ejecución de tres flujos de 64K con roles especializados (precisión y formas dinámicas, velocidad y fusión, seguridad estricta de Triton) que convergen en un sintetizador final, útil para problemas de optimización con múltiples objetivos en conflicto.
- Investigación sobre overthinking y test-time compute: el adaptador mHC-LoopMoE y las ablaciones publicadas permiten estudiar cuándo el cómputo adicional mejora la precisión y cuándo introduce bucles de repetición, con métricas de tokens totales y truncamientos.
- Entrenamiento local con presupuesto reducido: el autor documenta un flujo completo de ajuste fino sobre 26 GB de VRAM con `ese-moe-trainer`, replicable en entornos académicos o de laboratorio sin clúster.
- Evaluación comparativa de cuantización: al distribuirse en GGUF 4 bits y compararse en la model card con modelos BF16 alojados, sirve como caso de estudio sobre la pérdida de precisión por cuantización en tareas de código.

## Benchmarks y rendimiento

La model card incluye resultados del autor en KernelBench y AnTT-32. Se reproducen a continuación los datos publicados, sin verificación independiente.

| Sistema | Presupuesto / modo | KB Comp | KB `1e-4` | All `fast_1` | L1 / L2 `fast_1` | Dyn Shapes | AnTT-32 |
|---|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B alojado (BF16) | 16K, 1x | no disponible | 47,5% | 32,5% | 15% / 50% | no disponible | 46,9% |
| Alembic-v4 local 4 bits | 4K, 1x | 77,5% | 60,0% | 40,0% | 20% / 60% | 80,8% | 46,9% |
| Alembic-v5 local 4 bits (individual) | 4K, 1x | 75,0% | 50,0% | 27,5% | 15% / 40% | 81,0% | 59,4% |
| Alembic-v5 + Loop Auto (3,6% en bucle) | 4K | 75,0% | 55,0% | 35,0% | 10% / 60% | 82,6% | 53,1% |
| Alembic-v5, flujo R1 mejor (0/1/2) | 3K, 1x | 75,0% | 60,0% | 40,0% | 20% / 60% | 95,5% | 50,0% |
| Alembic-v5, colaborativo 3x64K (1 respuesta final) | 3x64K | 87,5% | 67,5% | 50,0% | 25% / 75% | 96,2% (25/26) | 68,8% (22/32) |
| Alembic-v5, oráculo R1 pass@3 (techo) | 3x64K | 95,0% | 77,5% | 47,5% | 20% / 75% | 96,5% | 59,4% |
| Qwen4-Max frontera alojado (BF16) | 16K, 1x | no disponible | 72,5% | 55,0% | 35% / 75% | no disponible | 71,9% |

La model card también reporta las siguientes métricas de rendimiento del motor ESE: 174,3 tok/s con un flujo de 128K y MTP4, y 150,6 tok/s agregados con tres flujos concurrentes de 64K.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra oficial; la model card documenta ejecución en 4 bits sobre 26 GB de VRAM totales (tres GPU de 8, 8 y 10 GB).
- GPU recomendadas según la documentación del autor: RTX 3060 Ti 8 GB, RTX 2080 SUPER 8 GB y RTX 3080 10 GB, combinadas. No se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, según el autor, con el motor Expert Streaming Engine y cuantización 4 bits; el tamaño del repositorio es de 287,5 GB, por lo que el almacenamiento necesario para los pesos sin cuantizar o el conjunto completo es elevado.
- Opciones de despliegue: Expert Streaming Engine (ESE) con `--loop-adapter`, MTP4 y multi-slot QSA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 174,3 tok/s en un flujo de 128K con MTP4 y 150,6 tok/s agregados en tres flujos de 64K concurrentes, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento KB `1e-4` (según model card) |
|---|---|---|---|---|---|
| Qwen4-35B-Alembic-v5 | 35B totales / 3B activos | no disponible (experimentos hasta 64K) | Apache 2.0 | GGUF, local | 50,0% individual; 67,5% colaborativo 3x64K |
| Qwen4-35B-A3B (alojado, BF16) | 35B totales / 3B activos | no disponible (experimentos a 16K) | no disponible en la información proporcionada | alojado | 47,5% |
| Qwen4-35B-Alembic-v4 | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF, local | 60,0% |
| Qwen4-Max (frontera, BF16) | no disponible | no disponible (experimentos a 16K) | no disponible en la información proporcionada | alojado | 72,5% |

## Limitaciones y advertencias

- Los benchmarks proceden exclusivamente del autor y no se han verificado de forma independiente.
- El modelo solo declara soporte de inglés; no hay evidencia de rendimiento multilingüe.
- La model card no detalla la composición del dataset de entrenamiento ni el número de tokens, lo que dificulta evaluar sesgos y cobertura.
- El riesgo de alucinación en tareas de código y verificación formal es relevante; la model card reporta truncamientos y bucles de repetición en versiones previas, mitigados parcialmente en v6.
- La inferencia depende de un motor propio (Expert Streaming Engine) con adaptadores y configuraciones específicas; la portabilidad a otros motores no está documentada.
- El tamaño del repositorio (287,5 GB) es muy superior al de un GGUF 4 bits típico de 35B, por lo que conviene verificar qué artefactos se descargan.
- Aunque la licencia declarada es Apache 2.0, conviene revisar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.
- El nombre del modelo incluye "35B" y el autor indica que el recuento de parámetros está sin verificar; no deben inferirse tamaños de pesos ni VRAM a partir del nombre.

## Enlaces

- Hugging Face: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión anterior: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v4
- Versión posterior: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v6
- Motor de inferencia ESE: https://github.com/xero00000/expert-streaming-engine
- Entrenador local: https://github.com/xero00000/ese-moe-trainer
- Web del proyecto: https://xero00000.github.io/expert-streaming-engine/
- Discord de la comunidad: https://discord.gg/A7cHGupjKx
