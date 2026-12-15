# prithivMLmods/realtime1-mini-thinker-GGUF

## Resumen

realtime1-mini-thinker-GGUF es la distribucion en formato GGUF del modelo Fish Audio Realtime1-Mini-Thinker, un modelo de lenguaje y audio de tipo speech-in/text-out desarrollado por Fish Audio y publicado en diciembre de 2026. Se trata de un Mixture-of-Experts de 35.521.504.384 parametros totales (36B contando el codificador de audio) con 3B parametros activos por token, disenado como nucleo de razonamiento del agente de voz full-duplex Realtime1-Mini.

El modelo combina un backbone hibrido Qwen/Qwen3.5-35B-A3B (40 capas: 30 de atencion lineal Gated DeltaNet y 10 de atencion completa con compuerta, 256 expertos enrutados top-8 mas 1 experto compartido, ventana de contexto de 262.144 tokens y una cabeza de decodificacion especulativa Multi-Token Prediction de 1 capa y 3 tokens) con un codificador de audio causal en streaming de 32 capas derivado de Qwen/Qwen3-Omni-30B-A3B-Captioner. Procesa tramas log-mel de 16 kHz sobre una ventana pasada de unos 20 s a 13 tokens por segundo, sin transcripciones ASR intermedias.

La relevancia actual radica en que este repositorio ofrece cuantizaciones GGUF con soporte MTP de decodificacion especulativa integrada, lo que permite ejecutar localmente un modelo de razonamiento de audio/voz con llama.cpp. El modelo reporta un S2S Index de 84,9 en Artificial Analysis Speech-to-Speech v2.1, 99,7 en Big Bench Audio, 80,7 en tau-Voice 2.0 y 95,3 en telecom, liderando ademas MMSU (84,3) y MMAR (72,0) entre modelos abiertos comparables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal Gated DeltaNet y atencion completa con compuerta (backbone Qwen/Qwen3.5-35B-A3B) mas codificador de audio causal en streaming de 32 capas |
| Parametros totales | 35.521.504.384 (36B incluyendo el codificador de audio) |
| Parametros activos | 3B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, Q3_K_L, Q3_K_M, Q4_K_M, Q4_K_S, Q5_K_M, Q5_K_S, Q6_K, Q8_0; mmproj en bf16 y q8_0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Fish Audio Community License 1.1 |
| Formato de pesos | GGUF (con ficheros mmproj separados para la parte multimodal); el modelo base se distribuye en Safetensors BF16 |

## Arquitectura y entrenamiento

El backbone linguistico es un transformer hibrido de 40 capas que intercala 30 capas de atencion lineal Gated DeltaNet con 10 capas de atencion completa con compuerta. El bloque MoE contiene 256 expertos enrutados con seleccion top-8 mas un experto compartido, lo que reduce el coste de inferencia a 3B parametros activos por token. Se anade una cabeza Multi-Token Prediction de 1 capa y 3 tokens que actua como modelo borrador integrado para decodificacion especulativa sin necesidad de un draft model externo. El codificador de audio es causal, de 32 capas, convertido desde Qwen/Qwen3-Omni-30B-A3B-Captioner, y opera sobre tramas log-mel de 16 kHz con ventana solo pasada de aproximadamente 20 s, produciendo unos 13 tokens por segundo sin pasar por ASR.

El entrenamiento incluye alineamiento causal del codificador, mid-training audio-texto, SFT en dos etapas y GRPO sin KL en tres etapas sobre llamadas telefonicas simuladas con ruido a 8 kHz. El modelo razona dentro de etiquetas think antes de emitir respuestas hablables o llamadas a herramientas estructuradas, y descarta los bloques de razonamiento de turnos previos para mantener compactas las sesiones largas. En produccion se combina con fishaudio/realtime1-mini-atd para deteccion de turno a 320 ms y un motor TTS en streaming.

## Capacidades

- Razonamiento de audio y voz en tiempo real con modo de pensamiento previo a la respuesta (etiquetas think).
- Entrada de audio en streaming (speech-in) y salida de texto (text-out) con procesamiento full-duplex.
- Generacion de texto y razonamiento general sobre el backbone Qwen3.5.
- Soporte de tool calling y function calling estructurado.
- Capacidades de agente y razonamiento multi-paso.
- Multilingue limitado a ingles y chino.
- Decodificacion especulativa MTP integrada en los pesos GGUF.
- Compatible con llama.cpp (llama-cli) y con runtime SGLang-Omni / fish_omni para el modelo base.

## Casos de uso

- Atencion al cliente telefonica automatizada: el modelo procesa audio de llamadas a 8 kHz con ruido y emite respuestas hablables, adecuado porque fue entrenado con GRPO sobre llamadas telefonicas simuladas y reporta 95,3 en la metrica de telecom.
- Agentes de voz full-duplex: junto con un detector de turno y un TTS en streaming, gestiona conversaciones multi-turno con baja latencia (77-85 ms TTFT en B200), eliminando transcripciones ASR intermedias.
- Razonamiento sobre audio con tool calling: puede analizar una llamada y emitir llamadas a funciones estructuradas, util en flujos de soporte que requieren consultar sistemas externos.
- Sesiones conversacionales largas: la ventana de 262.144 tokens y el descarte de bloques think de turnos previos permiten mantener contexto extenso sin degradar la latencia.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (21,7 GB) y Q5_K_M (25,4 GB) permiten ejecutar el modelo con llama.cpp en GPU de consumo de gama alta.
- Investigacion en modelos de audio-lenguaje: base abierta para estudiar atencion lineal Gated DeltaNet, MoE y MTP en tareas de audio-texto.
- Evaluacion de agentes de voz en entornos controlados: los ficheros mmproj permiten probar la parte audio-texto con distintas precisiones (bf16, q8_0).

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Artificial Analysis Speech-to-Speech v2.1 (S2S Index) | 84,9 |
| Big Bench Audio | 99,7 |
| tau-Voice 2.0 | 80,7 |
| Telecom | 95,3 |
| MMSU | 84,3 |
| MMAR | 72,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q3_K_M 17,2 GB; Q3_K_L 18,6 GB; Q4_K_S 20,4 GB; Q4_K_M 21,7 GB; Q5_K_S 24,6 GB; Q5_K_M 25,4 GB; Q6_K 29,2 GB; Q8_0 37,8 GB; BF16 71,1 GB. Anadir 703 MB (mmproj q8_0) o 1,3 GB (mmproj bf16) para la parte de audio.
- GPU recomendadas: NVIDIA B200 para el modelo base con MTP (77-85 ms TTFT y 367 tokens/s reportados); para GGUF, GPU con 24 GB o mas (RTX 4090, RTX 5090, A6000) para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M o Q4_K_S; Q5_K_M queda muy justo en 24 GB y puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, soporte mainline confirmado), runtime fish_omni (FishOmniModel) o SGLang-Omni para el modelo base; no es compatible con transformers.AutoModel estandar.
- Latencia y throughput: 77-85 ms TTFT y 367 tokens/s con MTP en NVIDIA B200 (modelo base). No se han publicado cifras para las cuantizaciones GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| realtime1-mini-thinker-GGUF | 35,5B totales / 3B activos | 262.144 | Fish Audio Community License 1.1 | GGUF en Hugging Face |
| fishaudio/realtime1-mini-thinker (base) | 35,5B totales / 3B activos | 262.144 | Fish Audio Community License 1.1 | Safetensors BF16 |
| Qwen/Qwen3.5-35B-A3B | no disponible | no disponible | no disponible | no disponible |
| Qwen/Qwen3-Omni-30B-A3B-Captioner | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; el modelo razona con etiquetas think y puede emitir respuestas plausibles pero incorrectas en audio ruidoso.
- Limitaciones de idioma: solo ingles y chino; no hay soporte declarado para castellano.
- Restricciones de licencia: Fish Audio Community License 1.1 permite uso gratuito para investigacion, uso no comercial y entidades comerciales con ingresos anuales inferiores a 500.000 USD, excluyendo servicios alojados de terceros. Verificar antes de uso comercial.
- Requiere runtime especifico (fish_omni o SGLang-Omni) para el modelo base; no funciona con transformers.AutoModel estandar.
- El repositorio GGUF ocupa 267,9 GB y las cuantizaciones de menor bits (Q3) degradan la calidad de forma apreciable segun la propia model card.
- La parte de audio necesita los ficheros mmproj adicionales; sin ellos no hay capacidad audio-texto.
- El modelo esta disenado para full-duplex con un detector de turno externo (realtime1-mini-atd) y un TTS en streaming; usarlo aislado no reproduce el comportamiento de produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/realtime1-mini-thinker-GGUF
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Licencia: https://huggingface.co/fishaudio/realtime1-mini-thinker/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
