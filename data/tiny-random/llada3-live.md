# tiny-random/llada3-live

## Resumen

`tiny-random/llada3-live` es un checkpoint diminuto inicializado de forma aleatoria y derivado de `inclusionAI/LLaDA3.0-Live`, publicado por el usuario `tiny-random`. Su proposito no es la inferencia real, sino servir como banco de pruebas para depurar el codigo de carga, el protocolo duplex de audio y las rutas de ejecucion de la arquitectura LLaDA3.0-Live antes de escalar a los pesos completos.

El modelo conserva la topologia del original —un Thinker hibrido KDA/MLA con mezcla de expertos, un encoder de audio y un Talker con decodificador Code2Wav— pero reduce las dimensiones ocultas a 8 en el Thinker y a 32 en el Talker. El resultado son 10,14 M de elementos BF16 y 644,66 K F32 en 22,99 MB de safetensors, frente a los 10,80 B BF16 y 22,06 GB del modelo base.

Es relevante ahora porque permite validar en CPU o en una GPU consumer el flujo completo de audio-text-to-text (ventana duplex de 400 ms, generacion de audio a 24 kHz, token router) sin coste de memoria, lo que acelera el desarrollo de integraciones y evita consumir horas de GPU en comprobaciones estructurales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Thinker hibrido KDA + MLA con MoE, encoder de audio, Talker con MTP temporal y decodificador Code2Wav |
| Parametros totales | 10,14 M en BF16 y 644,66 K en F32 (checkpoint tensor elements) |
| Parametros activos | No disponible (top-k: 4 expertos enrutados + 1 compartido en el Thinker) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16 y F32; sin GGUF publicado) |
| Idiomas soportados | No disponible (el ejemplo de la model card usa chino para TTS) |
| Licencia | No disponible |
| Formato de pesos | safetensors (2 archivos: talker 17,3 MB y thinker 5,7 MB) |

## Arquitectura y entrenamiento

El Thinker mantiene la estructura del modelo base con 8 capas (6 KDA + 2 MLA, una MLA cada cuatro capas), transicion dense/MoE con 1 capa dense y 7 MoE, 16 expertos enrutados con top-k=4 y 1 experto compartido. Las anchuras quedan reducidas a 8 (hidden), 64 (dense) y 64 (expert). El MLA usa LoRA Q/KV de 16, dimensiones nope+RoPE de 32+32 y V de 32; la KDA emplea 2 cabezas de dimension 32. El encoder de audio tiene 4 capas, anchura 32 y 4 cabezas. El vocabulario del Thinker conserva las 157.248 filas sin tying, igual que en el original.

El Talker consta de 4 capas de anchura 32 con 2 cabezas Q y 1 KV, mas 19 capas MTP (4 compartidas + 15 residuales) de dimension 16, y un decodificador Code2Wav de 2 capas, anchura 32, latente 32 y 16 codebooks. Dos tablas de tokens no atadas dominan el reparto de parametros: las 157.248 filas BF16 del Thinker y las 151.936 filas de texto del Talker junto a dieciseis tablas de codebook de 2.048 filas. El decodificador de onda del Talker se inicializa en cero aguas arriba (`EuclideanCodebook.embedding_sum` a cero y atenuacion ~1e-10 de la pila convolucional), por lo que aqui se rellena con una normal de 0,1 con semilla fija para producir una senal finita y no constante. El protocolo duplex puntua las etiquetas think de respuesta y fin de turno desde pesos entrenados, de modo que las filas de embedding y head correspondientes al encabezado de rol, al token de cuerpo y al de cierre se inicializan tambien de forma sintetica para mantener chunks validos.

No hay entrenamiento real: la model card indica explicitamente que es un modelo aleatorio diminuto para testing y debugging. No se reportan volumenes de tokens, composicion de dataset ni etapas de RLHF/DPO. Como innovacion heredada del original destacan el protocolo duplex de audio (chunks de 400 ms a 16 kHz mono, con estados `silence`, `response`, `backchannel` y `listen`) y el decodificador Code2Wav de 16 codebooks que sintetiza audio a 24 kHz.

## Capacidades

- Generacion de texto autoregresiva en el Thinker (modo `ar` del protocolo duplex).
- Procesamiento de audio de entrada por chunks de 400 ms a 16 kHz mono.
- Sintesis de voz (TTS) a 24 kHz mediante el Talker y el decodificador Code2Wav.
- Protocolo conversational duplex con estados de escucha, respuesta, backchannel y silencio.
- Orquestacion por token router para alternar Thinker y Talker en una sesion en directo.
- Soporte de las rutas KDA/MLA/expert del original, util para comprobar que las implementaciones custom no rompen en ninguna rama.
- Multilingue: no disponible; el ejemplo de la model card sintetiza una frase en chino.
- Tool calling, agentes y razonamiento multi-paso: no disponibles como capacidades entrenadas (los pesos son aleatorios).

## Casos de uso

- Pruebas de integracion del protocolo duplex: el modelo permite ejecutar `new_duplex_session` en modo autorregresivo con chunks de silencio y verificar que `protocol_errors` queda vacio y que el estado transita entre `silence`, `response`, `backchannel` y `listen` sin tocar GPU.
- Validacion de pipelines Code2Wav: el Talker genera audio de 24 kHz cuyos frames coinciden con `frames * samples_per_frame`, util para comprobar formas tensoriales y tasas de muestreo antes de cargar los 22 GB del modelo base.
- Depuracion de kernels KDA y MLA: las 8 capas del Thinker (6 KDA + 2 MLA) permiten validar implementaciones Triton o CUDA de atencion lineal y MLA con tensores de 8 dimensiones ocultas en cuestiones de segundos.
- Tests de CI/CD de transformers: al ocupar 23 MB y cargar con `trust_remote_code=True`, encaja en runners sin GPU y sirve como smoke test de versiones de transformers, AutoProcessor y AutoModel para audio-text-to-text.
- Verificacion de enrutamiento MoE: las 7 capas MoE con 16 expertos y top-k=4 permiten comprobar que el router y la politica de expert-sharing funcionan sin depender de pesos reales.
- Desarrollo de la capa de duplexidad conversacional: equipos que construyan un cliente de llamadas en tiempo real pueden probar la maquina de estados, el encabezado de rol y el cierre de turno antes de integrar el checkpoint completo.
- Evaluacion de cuantizacion del Talker: con solo 17,3 MB, es posible convertir las tablas de codebook y el decodificador a otras precisiones y comparar el error numerico de la reconstruccion de onda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~23 MB en BF16/F32 (los propios safetensors), menos de 100 MB contando activaciones para chunks de 400 ms.
- GPU recomendadas: innecesarias; cualquier GPU consumer con soporte BF16 (RTX 3050 en adelante) basta, y la ejecucion en CPU es viable.
- Cabe en consumer GPU: si, en cualquier tarjeta moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unico flujo verificado en la model card); vLLM, llama.cpp, Ollama y TGI no tienen soporte publicado para este checkpoint.
- Latencia y throughput: no disponibles; con 10,14 M de parametros, la latencia vendria dominada por el muestreo de audio y no por el calculo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-random/llada3-live | 10,14 M BF16 + 644,66 K F32 | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| inclusionAI/LLaDA3.0-Live | 10,80 B BF16 + 114,70 M F32 | No disponible | No disponible | No disponible | Hugging Face |
| Tiny-random de transformers (p. ej. TinyLlama random) | ~1-20 M | No disponible | No disponible | Segun repo | Hugging Face |

La unica comparativa con sentido es con su propio modelo base: el tiny conserva exactamente la topologia de capas (proporcion KDA/MLA, transicion dense/MoE, numero de expertos relativos, 19 capas MTP, 16 codebooks) pero reduce las anchuras en uno o dos ordenes de magnitud, de modo que sirve para validar codigo, no rendimiento.

## Limitaciones y advertencias

- Los pesos son aleatorios: cualquier salida de texto o audio carece de coherencia semantica y no debe evaluarse por calidad.
- El decodificador de onda del Talker se reinicializo con una normal de 0,1 porque el original arranca en cero y atenuaba la senal a ~1e-10; las ondas generadas son finitas pero no son voz inteligible.
- Las filas de embedding y head del encabezado de rol, token de cuerpo y cierre de turno estan bootstrapeadas, por lo que el protocolo es valido estructuralmente pero no conversacional.
- La licencia no esta publicada en la ficha, por lo que no se garantiza uso comercial; conviene consultar la del modelo base antes de reutilizar artefactos derivados.
- No se declaran idiomas soportados ni longitud de contexto.
- El codigo se carga con `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio: revisar `.meta/create_model.py` u otras fuentes antes de desplegar.
- Requiere `AutoProcessor` y una sesion duplex en modo `ar`; no existe una via estandar de `generate()` para el Thinker.
- El tamano de repo (0.0 GB redondeado) y la ausencia de descargas indican que es un artefacto de desarrollo, no una version destinada a produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tiny-random/llada3-live
- Modelo base: https://huggingface.co/inclusionAI/LLaDA3.0-Live
- Codigo de creacion: .meta/create_model.py (dentro del repo)
- Estructura del modelo: .meta/model.log (dentro del repo)
- Entorno de generacion: .meta/env.json (dentro del repo)
