# oneiron-dev/Muse-Glimmer-30B-DFlash2-GGUF

## Resumen

Muse-Glimmer-30B-DFlash2-GGUF es un modelo borrador (drafter) en formato GGUF para decodificacion especulativa, publicado por oneiron-dev y disenado especificamente para acelerar la inferencia del modelo denso meta-models/Muse-Glimmer-30B. No es un modelo generativo autonomo: se carga junto al modelo objetivo y propone tokens candidatos que el verificador del objetivo acepta o rechaza, reduciendo el numero de pasos de decodificacion necesarios.

El repositorio incluye una variante cuantizada Q4_K_M del drafter DFlash-2 (originalmente publicado por incoai) y un driver en C++17 (`driver/ze_bench.cpp`) que implementa un verificador de arbol de 16 nodos sobre llama.cpp b13171. Segun el autor, este verificador eleva la tasa de decodificacion de 185,76 a 205,70 tok/s en una RTX 4090 sobre un panel de 120 prompts, lo que supone una mejora de 1,11x frente a la cadena DFlash-2 publica mas rapida.

La relevancia del proyecto radica en que demuestra que la verificacion en arbol (frente a la verificacion en cadena lineal que usa llama-server de serie) puede aportar ganancias medibles de throughput en GPUs de consumo, aunque con caveats numericos importantes: la verificacion multi-fila puede alterar decisiones argmax en casos de empate cercano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (drafter DFlash-2 para decodificacion especulativa; el modelo objetivo es un transformer denso de 30B) |
| Parametros totales | 3.208.432.896 (pesos del drafter segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens en las pruebas publicadas; el autor no declara contexto maximo del drafter |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El artefacto es un drafter DFlash-2, un modelo auxiliar de menor tamano que se ejecuta en paralelo al modelo objetivo (Muse-Glimmer-30B, denso de 30B) para proponer secuencias de tokens candidatos que el objetivo verifica en una sola pasada. El drafter Q4_K_M es el archivo original de incoai/Muse-Glimmer-30B-DFlash2-GGUF, sin modificaciones; el valor anadido de este repositorio es el driver de verificacion en arbol de 16 nodos (`verify16_tree_t0` para decodificacion greedy y `ze_tree_t10` para muestreo con temperatura 1.0), compilado contra llama.cpp b13171.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento del drafter, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El autor indica que el drafter solo funciona con Muse-Glimmer-30B y no con otros modelos. La innovacion tecnica destacable es la verificacion en arbol de 16 nodos frente a la verificacion en cadena lineal de llama-server estandar, que permite aceptar multiples ramas candidatas por paso del objetivo.

## Capacidades

- Generacion de texto asistida por decodificacion especulativa: el drafter acelera la generacion del modelo objetivo Muse-Glimmer-30B, no genera texto de forma autonoma.
- Verificacion greedy en arbol (`verify16_tree_t0`): modo determinista con verificacion de 16 nodos por paso.
- Verificacion probabilistica en arbol (`ze_tree_t10`): modo de muestreo con temperatura 1.0 que alcanza 192,25 tok/s en RTX 4090.
- Compatibilidad con llama.cpp: se integra mediante `llama-server` con `--spec-type draft-dflash2` o mediante el driver `ze_bench`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo objetivo, no del drafter).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun los metadatos del modelo.
- Capacidades especiales: el modo de muestreo T=1.0 (`ze_tree_t10`) ofrece 3,77x de aceleracion frente al objetivo sin drafter.

## Casos de uso

- Aceleracion de servidores de inferencia en produccion: integrar el drafter con llama-server (`--spec-type draft-dflash2 --no-mmproj`) para reducir la latencia de decodificacion de Muse-Glimmer-30B en despliegues de un solo usuario, aprovechando la mejora de cadena lineal sin necesidad de compilar C++.
- Despliegue en GPU de consumo (RTX 4090): el par objetivo + drafter Q4_K_M cabe en 24 GiB de VRAM a contexto 2048 sin proyector de vision, lo que permite servir Muse-Glimmer-30B en hardware de gama alta de consumo con ~205 tok/s en modo greedy.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el driver `ze_bench` y el panel de 120 prompts (80 IFEval, 20 HumanEval, 20 GSM8K) sirven como banco de pruebas reproducible para medir el impacto de la verificacion en arbol frente a la verificacion en cadena.
- Generacion de codigo de baja latencia: los benchmarks incluyen 20 prompts de HumanEval, y el modo greedy en arbol puede aplicarse a tareas de autocompletado o generacion de codigo donde la determinismo bit a bit no sea un requisito estricto.
- Investigacion sobre verificacion especulativa en arbol: el codigo del driver y los resultados de replay W16 (30.720 tokens, 0 diferencias de margen amplio, 159 empates cercanos) son material util para estudiar el impacto numerico de la verificacion multi-fila.
- Prototipado de asistentes conversacionales en ingles: el modelo objetivo es conversacional y el drafter acelera la generacion de respuestas en escenarios de un solo turno o baja concurrencia, siempre que no se requiera vision ni contextos largos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por terceros):

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de decodificacion greedy en arbol (tok/s, 120 prompts) | 205,70 | RTX 4090, panel de 120 prompts (80 IFEval, 20 HumanEval, 20 GSM8K) |
| Speedup greedy en arbol vs cadena DFlash-2 publica mas rapida | 1,1074x | Mismo panel de 120 prompts |
| Speedup en panel confirmatorio IFEval-80 | 1,1219x | 80 prompts IFEval |
| Tasa de decodificacion Zero Entropy T=1.0 en arbol (tok/s) | 192,25 | Mismo panel de 120 prompts |
| Speedup Zero Entropy T=1.0 en arbol vs objetivo sin drafter | 3,7709x | Objetivo sin drafter: 50,98 tok/s |
| Speedup Zero Entropy T=1.0 en arbol vs cadena DFlash-2 probabilistica | 1,09x | Cadena probabilistica: 177,14 tok/s |
| Cadena DFlash-2 publica mas rapida (referencia) | 185,76 tok/s | RTX 4090, mismo panel |

## Requisitos de hardware

- VRAM estimada: el par objetivo Q4_K_M + drafter Q4_K_M cabe en una RTX 4090 de 24 GiB a contexto 2048 sin el proyector de vision. El autor no registro el delta incremental aislado de VRAM del drafter.
- GPU recomendadas: NVIDIA RTX 4090 (unica GPU probada en los benchmarks publicados). No se han publicado resultados en A100, H100 ni otras GPUs.
- GPU de consumo: si, cabe en RTX 4090 (24 GiB). No se ha verificado en GPUs con menos VRAM.
- Opciones de despliegue: llama.cpp b13171 (llama-server con `--spec-type draft-dflash2` para cadena lineal; driver `ze_bench` compilado en C++17 para verificacion en arbol). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 205,70 tok/s en modo greedy con arbol, 192,25 tok/s en modo T=1.0 con arbol, 185,76 tok/s con cadena DFlash-2 publica, 50,98 tok/s sin drafter (objetivo solo), todos en RTX 4090, batch 1, contexto 2048, hasta 256 tokens, sin proyector de vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oneiron-dev/Muse-Glimmer-30B-DFlash2-GGUF (este) | 3.208.432.896 (drafter) | 2048 en pruebas | 205,70 tok/s greedy en arbol; 192,25 tok/s T=1.0 en arbol | Apache-2.0 | Hugging Face, GGUF |
| incoai/Muse-Glimmer-30B-DFlash2-GGUF | No disponible | No disponible | 185,76 tok/s en cadena lineal | Apache-2.0 | Hugging Face, GGUF |
| Muse-Glimmer-30B sin drafter (objetivo solo) | 30B (denso) | No disponible | 50,98 tok/s (T=1.0) | No disponible | Hugging Face, GGUF |

No se dispone de informacion sobre otros drafters comparables para Muse-Glimmer-30B en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con meta-models/Muse-Glimmer-30B; no es compatible con otros modelos objetivo.
- La mejora de 1,11x solo se obtiene compilando `driver/ze_bench.cpp` contra llama.cpp b13171; llama-server estandar usa verificacion en cadena lineal y no aplica el speedup en arbol.
- La verificacion en arbol de 16 nodos puede alterar decisiones argmax en empates cercanos: se registraron 159 empates cercanos en 30.720 tokens (separacion maxima de 0,3194 nats), con 82 de 120 prompts difiriendo de la cadena nativa. No usar si se requiere identidad bit a bit con decodificacion de un solo token.
- Solo se probo batch 1, contexto 2048 y un unico usuario en una RTX 4090; no hay datos de batching multi-usuario, contextos largos, entradas de vision ni otras GPUs.
- El panel de 120 prompts se reutilizo de una auditoria anterior con analisis confirmatorio predeclarado, no es una muestra nueva de prompts no vistos.
- Idioma: solo ingles.
- El modo T=1.0 y el modo greedy en arbol no han sido verificados por terceros (metrica `verified: false` en el model-index).
- Riesgo de alucinacion: no evaluado en la informacion disponible; depende del modelo objetivo Muse-Glimmer-30B.
- Licencia Apache-2.0 en el drafter; las restricciones de uso comercial del modelo objetivo no se detallan en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Muse-Glimmer-30B-DFlash2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Repositorio del drafter original: https://huggingface.co/incoai/Muse-Glimmer-30B-DFlash2-GGUF
- Metadatos de release: https://huggingface.co/oneiron-dev/Muse-Glimmer-30B-DFlash2-GGUF/resolve/main/oneiron-release.json
- llama.cpp: https://github.com/ggml-org/llama.cpp (version b13171 citada)
- Paper referenciado en tags: arxiv:2612.25280 (no verificado en la informacion proporcionada)
