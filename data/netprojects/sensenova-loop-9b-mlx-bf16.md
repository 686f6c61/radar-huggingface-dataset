# netprojects/SenseNova-Loop-9B-MLX-bf16

## Resumen

SenseNova-Loop-9B-MLX-bf16 es la conversion a formato MLX en bfloat16 (sin cuantizar) del modelo SenseNova-Loop-9B, desarrollado por SenseTime/SenseNova y portado a Apple Silicon por NetProjects (Internet Projects Ltd). El modelo original es un transformer basado en Qwen3.5 con una innovacion arquitectonica central: ejecucion en bucle (looped execution) de un subconjunto de capas con pesos compartidos, de modo que las capas 4 a 27 se ejecutan dos veces por token, sumando 56 pasadas de capa por token. Incorpora ademas un mecanismo de dos flujos residuales (mHC) con enrutadores en float32 y una cabeza MTP (multi-token prediction) que acelera la decodificacion aproximadamente 1,7 veces.

Con 8.956.947.840 parametros (unos 9B) y un contexto configurado mediante YaRN de 512K tokens, el modelo esta orientado a tareas agenticas, generacion de codigo y analisis de datos, e incluye entrada de texto e imagen. Esta version concreta pesa 17,9 GB y esta pensada como referencia fiel para Apple Silicon y como base para generar cuantizaciones propias (4, 6 y 8 bits).

Es relevante ahora porque demuestra que la arquitectura de bucle con pesos compartidos puede competir con modelos mucho mayores en tareas agenticas (AutomationBench 36,67, GAIA 69,90), manteniendo un tamano manejable y una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con ejecucion en bucle (looped), dos flujos residuales mHC y atencion hibrida (full attention + Gated DeltaNet) |
| Parametros totales | 8.956.947.840 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512K tokens (escalado YaRN, factor 2 sobre 262.144 posiciones) |
| Tipos de cuantizacion | bf16 (esta version); variantes del port: 4-bit, 6-bit y 8-bit MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `model.fp32norms.safetensors` con las 81 normas RMSNorm en float32 |
| Tamano del repo | 19,3 GB (17,9 GB de pesos) |
| Pasadas de capa por token | 56 (capas 0-3 una vez, 4-27 dos veces, 28-31 una vez) |
| Libreria | mlx-lm >= 0.32, Python >= 3.11 |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen3.5 y anade dos modificaciones principales. La primera es la ejecucion en bucle: las capas 0 a 3 se ejecutan una vez, las capas 4 a 27 se ejecutan dos veces compartiendo pesos, y las capas 28 a 31 se ejecutan una vez, totalizando 56 pasadas de capa por token. Cada pasada dispone de su propia ranura de cache: KV cache para la atencion completa y estado convolucional y recurrente para Gated DeltaNet. La segunda es el mecanismo mHC (multi-stream residual) de dos flujos en las capas 4 a 27: el estado oculto se divide en dos flujos residuales enrutados por pequenos routers en float32 (puertas pre y post, y una matriz de mezcla 2x2 de Sinkhorn con 20 iteraciones). Los 96 tensores de los routers permanecen siempre en float32 y nunca se cuantizan.

El contexto largo se consigue con escalado YaRN de rope (factor 2 sobre 262.144 posiciones), replicando la configuracion de SenseNova. El modelo incluye una cabeza MTP (multi-token prediction) que permite una decodificacion aproximadamente 1,7 veces mas rapida. El codigo del modelo (`sensenova_loop.py`) se incluye en el repo y se carga mediante `trust_remote_code=True`. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional con modo thinking activable (`enable_thinking=True`) y desactivable.
- Razonamiento multi-paso y tareas agenticas (uso de herramientas, ejecucion de terminal, automatizacion).
- Generacion y comprension de codigo, incluyendo tareas de tipo NL2Repo (traduccion de lenguaje natural a repositorio).
- Analisis de datos y consultas SQL (evaluado en BIRD y AIDABench).
- Entrada de imagen: el modelo acepta texto e imagen, con soporte de multiples imagenes por prompt en el runtime de referencia.
- Decodificacion especulativa mediante cabeza MTP para acelerar la generacion.
- Contexto largo efectivo: se ha verificado la recuperacion de un codigo oculto en un prompt de 64K tokens con la variante de 6 bits.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: inferido de las evaluaciones agenticas (AutomationBench, Terminal-Bench, GAIA), aunque no se detalla el esquema exacto en la informacion disponible.

## Casos de uso

- Agentes de automatizacion de flujos de trabajo: el modelo obtiene 36,67 en AutomationBench, por lo que es adecuado para orquestar acciones multi-paso con tool calling en entornos como navegacion o gestion de sistemas.
- Asistente de terminal y operaciones: con 59,55 en Terminal-Bench 2.1, puede emplearse para interpretar comandos, diagnosticar errores y ejecutar tareas de administracion en un entorno controlado.
- Generacion de repositorios completos a partir de especificaciones: la puntuacion de 41,36 en NL2Repo lo hace util para prototipado rapido de proyectos de codigo a partir de descripciones en lenguaje natural.
- Analisis de datos conversacional: con 65,31 en AIDABench y 72,34 en BIRD, puede traducir preguntas de negocio a consultas SQL y explicar resultados sobre bases de datos relacionales.
- Procesamiento de documentos largos en local: gracias al contexto de 512K tokens y al soporte de 64K verificado, sirve para resumir o extraer informacion de expedientes, contratos o bases de codigo extensas en un Mac.
- Asistente multimodal en Apple Silicon: la entrada de imagen permite describir fotografias, extraer texto de capturas o responder preguntas sobre diagramas en un flujo completamente local con MLX.
- Evaluacion e investigacion de arquitecturas en bucle: al ser una conversion fiel en bf16 con routers y normas en float32, es la referencia adecuada para estudiar el efecto del bucle y generar cuantizaciones propias.

## Benchmarks y rendimiento

Resultados reportados por SenseNova para el modelo original en BF16 (no para esta conversion MLX):

| Benchmark | SenseNova-Loop-9B | SenseNova-Loop-9B-Preview | Qwen3.8-27B |
|---|---|---|---|
| AutomationBench | 36,67 | 14,33 | 36,67 |
| Terminal-Bench 2.1 | 59,55 | 40,45 | no disponible |
| GAIA | 69,90 | 37,86 | no disponible |
| AIDABench | 65,31 | no disponible | 65,01 |
| NL2Repo | 41,36 | no disponible | 44,60 |
| BIRD | 72,34 | 71,38 | no disponible |

Fidelidad de esta conversion MLX bf16 respecto al codigo PyTorch de SenseNova (16 prompts, todas las posiciones, MacBook Pro M5 Max de 128 GB):

| Metrica | bf16 (este repo) |
|---|---|
| Mismo token top que el codigo de SenseNova | 99,1% |
| KL en el ultimo token | 0,0005 |
| Texto greedy identico (16 prompts) | 12 / 16 |
| Prompts de imagen: mismo token top que bf16 | referencia |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17,9 GB de pesos en bf16; el repo ocupa 19,3 GB. En Apple Silicon se recomienda un Mac con 48 GB o mas para esta version, segun la tabla del autor.
- GPU recomendadas: en el ecosistema Apple, MacBook Pro M5 Max de 128 GB (hardware usado en las pruebas). Para el modelo original en PyTorch, no se especifican GPU en la informacion disponible.
- Cabe en GPU de consumo: las variantes cuantizadas si (6-bit de 7,3 GB para 16 GB de memoria; 4-bit de 5,1 GB; 8-bit de 9,5 GB para 24 GB). La version bf16 requiere 48 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm` (>= 0.32) con `trust_remote_code=True`; servidor mediante `mlx_lm.server`; entrada de imagen y decodificacion MTP mediante el runtime `sensenova-loop-mlx v0.3.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversion.
- Latencia y throughput: la cabeza MTP proporciona una decodificacion aproximadamente 1,7 veces mas rapida; no se publican cifras absolutas de tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AutomationBench | GAIA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SenseNova-Loop-9B (este) | ~9B | 512K (YaRN) | 36,67 | 69,90 | Apache 2.0 | HF (original y ports MLX) |
| SenseNova-Loop-9B-Preview | ~9B | no disponible | 14,33 | 37,86 | no disponible | HF |
| Qwen3.8-27B | 27B | no disponible | 36,67 | no disponible | no disponible | HF |

El modelo iguala a Qwen3.8-27B en AutomationBench y AIDABench con un tercio de los parametros, aunque queda por detras en NL2Repo (41,36 frente a 44,60). Frente a su propia version Preview, la mejora es sustancial en todas las metricas comparadas.

## Limitaciones y advertencias

- Esta es una conversion no oficial de NetProjects, no afiliada a SenseTime/SenseNova; los resultados de benchmarks corresponden al modelo original, no a esta conversion.
- La fidelidad no es total: el 0,9% de las posiciones difieren del token top del codigo de referencia y solo 12 de 16 prompts generan texto greedy identico.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene revisar `sensenova_loop.py` antes de usarlo en produccion.
- La version bf16 necesita 48 GB o mas de memoria unificada; en equipos menores hay que recurrir a las variantes de 4, 6 u 8 bits, con perdida de fidelidad (la de 4 bits baja al 84,4% de coincidencia en el token top).
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan tasas especificas en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo de carga remota deben cumplir sus propias condiciones.
- El soporte de imagen y la decodificacion MTP no funcionan con `mlx_lm.load` estandar; requieren el runtime externo `sensenova-loop-mlx v0.3.0`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-bf16
- Modelo base original: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Variante 6-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-6bit
- Variante 8-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-8bit
- Variante 4-bit (LayerFit): https://huggingface.co/netprojects/SenseNova-Loop-9B-LayerFit-MLX-4bit
- Runtime MLX para vision y MTP: https://github.com/internet-projects/sensenova-loop-mlx/releases/tag/v0.3.0
- NetProjects: https://netprojects.com
