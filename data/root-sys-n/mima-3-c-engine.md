# root-sys-n/Mima-3-C-Engine

## Resumen

Mima 3 Pure-C Engine (`mima3.c`) es un motor de inferencia escrito desde cero en C11 con extensiones AVX2 y OpenMP, sin dependencias externas salvo `-lm`, desarrollado por root-sys-n. No es un modelo de lenguaje en si, sino el runtime de inferencia optimizado para dos modelos pequenos de la familia Mima 3: Mima 3 Gluon (50,02 M de parametros) y Mima 3 Photon (15,06 M de parametros), ambos especializados en turco.

El motor incrusta los pesos INT8 de los modelos y el tokenizer BPE byte-level de 16K vocabulario directamente en la seccion `.rodata` del binario ELF mediante `.incbin`, de modo que no requiere Python, PyTorch ni ficheros externos. El arranque completo se completa en 3,3 ms para el modelo de 50M y 3,9 ms para el de 15M.

Su relevancia actual reside en el rendimiento en CPU: alcanza 300,5 tok/s con Gluon 50M y 488,8 tok/s con Photon 15M en decodificacion greedy de 24 tokens, lo que supone entre 33x y 54x de aceleracion frente a PyTorch CPU en FP32 sobre el mismo portatil. Es un caso practico de despliegue de modelos pequenos en entornos sin GPU y con requisitos minimos de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Cross-Attention y Zero-Init FiLM; motor de inferencia en C11 + AVX2 + OpenMP |
| Parametros totales | 50,02 M (Gluon) / 15,06 M (Photon) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (tokenizer de 16K vocabulario turco) |
| Tipos de cuantizacion | INT8 (pesos embebidos en el binario) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario INT8 propietario embebido via `.incbin` en el ELF; modelos base en Hugging Face |
| Capas | 14 capas con Cross-Attention, 10 capas con Zero-Init FiLM |
| Tokenizer | Byte-Level BPE turco, 16K vocabulario, hash O(L) |
| Convolucion | CausalShortConv(k=4) con buffer circular O(1) |
| Dependencias | Ninguna salvo `-lm` |
| Plataforma | Linux x86_64 |

## Arquitectura y entrenamiento

El motor implementa la inferencia de dos arquitecturas transformer personalizadas de la familia Mima 3. La de 50M (Gluon) consta de 14 capas con Cross-Attention y 10 capas con modulacion Zero-Init FiLM (parametros gamma y beta inicializados a cero). Incluye una convolucion causal corta de 4 taps (`CausalShortConv(k=4)`) implementada con buffer circular de complejidad O(1), sin asignaciones dinamicas de memoria dentro del bucle de decodificacion.

Las optimizaciones clave del motor incluyen un kernel simetrico INT8xINT8 de cuatro lineas con `_mm256_maddubs_epi16`, que realiza 32 operaciones MAC por paso SIMD sin desbordamiento de INT16 (127x127x2 = 32.258 < 32.767). Ademas, las proyecciones K/V de Cross-Attention de las 14 capas y los coeficientes FiLM de las 10 capas se precalculan una sola vez por turno, manteniendo un KV-Cache completo. El tokenizer BPE turco de 16K se incrusta con tabla hash para fusiones O(L).

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion de datos ni uso de RLHF/DPO en la informacion proporcionada. Los modelos base (Gluon 50M y Photon 15M) son los artefactos entrenados; este repositorio contiene unicamente el motor de inferencia.

## Capacidades

- Generacion de texto autoregresiva en turco con decodificacion greedy.
- Razonamiento basico y respuesta a preguntas en turco (ejemplo de la model card: "Turkiye'nin baskenti neresidir?").
- Modo de chat interactivo por consola (sin argumentos, el binario entra en bucle de conversacion).
- Inferencia en CPU pura sin GPU, sin Python y sin PyTorch.
- Arranque en milisegundos (3,3-3,9 ms) gracias a pesos embebidos en el binario.
- Ejecucion standalone: un unico ELF autosuficiente en Linux x86_64.
- Soporte de UTF-8 nativo para turco mediante el tokenizer BPE incrustado.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Despliegue en dispositivos edge sin GPU: el binario ELF autosuficiente de 0,1 GB se ejecuta en cualquier Linux x86_64 sin instalar Python ni PyTorch, ideal para entornos embebidos o contenedores minimos.
- Chatbot turco de baja latencia: con 300-488 tok/s en CPU, permite respuestas interactivas en tiempo real en un portatil convencional, adecuado para asistentes de consola o prototipos.
- Procesamiento por lotes en servidores sin acelerador: el uso de OpenMP y AVX2 permite paralelizar la decodificacion en CPUs multinucleo para tareas de generacion masiva de texto turco.
- Educacion e investigacion en inferencia eficiente: el codigo C11 de un solo fichero sirve como referencia didactica para implementar kernels INT8 con AVX2, KV-Cache y tokenizers BPE desde cero.
- Integracion en pipelines CI/CD ligeros: al no tener dependencias, el binario puede incluirse en imagenes Docker minimas (por ejemplo, basadas en Alpine o scratch) para tests de generacion de texto.
- Prototipado de asistentes de voz o domotica en turco: la baja huella de memoria de los modelos de 15M y 50M permite ejecutarlos junto a otros procesos en hardware de bajos recursos.
- Benchmarking de motores de inferencia: sirve como baseline reproducible para comparar optimizaciones SIMD frente a frameworks como PyTorch CPU.

## Benchmarks y rendimiento

Datos de la model card (mismo portatil, CPU, 24 tokens turcos, decodificacion greedy):

| Motor | Arranque | Encode | Decode (24 tok) | Tok/s | Aceleracion |
|---|---|---|---|---|---|
| PyTorch CPU (FP32, 50M) | ~2.500 ms | 26,4 ms | 2.675,4 ms | 9,0 | 1,0x |
| `mima3.c` C puro (50M, Q8, 1 hilo) | 3,3 ms | 12,8 ms | 153,6 ms | 156,2 | 17,4x |
| `mima3_gluon_standalone` (50M, 4 hilos) | 3,3 ms | 12,4 ms | 79,9 ms | 300,5 | 33,4x |
| `mima3_photon_standalone` (15M, 4 hilos) | 3,9 ms | 6,4 ms | 49,1 ms | 488,8 | 54,3x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU.
- RAM: el repositorio ocupa 0,1 GB; los pesos INT8 de 50M y 15M caben holgadamente en cualquier sistema con unos pocos cientos de MB libres.
- CPU: requiere x86_64 con AVX2. Se recomienda compilar con `-march=native` para explotar las extensiones disponibles.
- GPU: no se utiliza GPU en ningun caso.
- Cabe en cualquier portatil consumer moderno (Intel/AMD con AVX2); no requiere tarjeta grafica dedicada.
- Despliegue: binario ELF standalone o compilacion desde fuente con `gcc -O3 -march=native -ffast-math -fopenmp -std=c11`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque 3,3-3,9 ms; encode 6,4-12,8 ms; decode 49,1-153,6 ms para 24 tokens; 156-488 tok/s segun modelo e hilos (1T vs 4T).
- Paralelismo: OpenMP, escalado de 1 a 4 hilos documentado (156,2 a 300,5 tok/s en Gluon 50M).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar con modelos de la misma categoria. A continuacion se comparan caracteristicas estructurales con alternativas de tamano similar orientadas a inferencia en CPU:

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Mima 3 Gluon 50M (motor C) | 50,02 M | no disponible | Apache 2.0 | ELF C standalone, CPU AVX2 | 300,5 tok/s en CPU, solo turco |
| Mima 3 Photon 15M (motor C) | 15,06 M | no disponible | Apache 2.0 | ELF C standalone, CPU AVX2 | 488,8 tok/s en CPU, solo turco |
| Modelos tipo SmolLM-135M | ~135 M | 2K-8K | Apache 2.0 | llama.cpp, transformers | Mayor tamano, multilingue |
| Modelos tipo Qwen2.5-0.5B | ~500 M | 32K | Apache 2.0 | llama.cpp, vLLM | Multilingue, mayor calidad |

Las cifras de modelos alternativos son orientativas y no provienen de la informacion proporcionada; no se han verificado en este contexto.

## Limitaciones y advertencias

- Solo soporta turco; no hay capacidades multilingues documentadas.
- Modelos muy pequenos (15M y 50M): alta probabilidad de alucinacion y baja calidad en razonamiento complejo, matematicas o codigo.
- No se documentan datos de entrenamiento, por lo que no es posible evaluar sesgos ni composicion del dataset.
- No hay benchmarks de calidad publicados; el rendimiento solo esta medido en velocidad.
- Requiere CPU x86_64 con AVX2; no funciona en ARM, Apple Silicon ni CPUs sin AVX2.
- Solo Linux x86_64; no hay binarios para Windows ni macOS.
- El formato de pesos es propietario (INT8 embebido); no es compatible con llama.cpp, GGUF ni transformers de forma directa.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion de calidad desaconseja su uso en produccion critica sin validacion previa.
- El repositorio tiene 0 descargas y 0 likes; es un proyecto reciente (diciembre de 2026) sin validacion comunitaria.
- El contexto maximo no esta documentado, lo que impide planificar conversaciones largas con garantias.

## Enlaces

- Hugging Face (motor): https://huggingface.co/root-sys-n/Mima-3-C-Engine
- Modelo base Mima 3 Gluon 50M: https://huggingface.co/root-sys-n/Mima-3-Gluon-50m
- Modelo base Mima 3 Photon 15M: https://huggingface.co/root-sys-n/Mima-3-Photon-15m
- Demo en vivo (Space): https://huggingface.co/spaces/root-sys-n/Mima-3-Chat
