# tomas123123/nuofang-9b-ninfer-v3-q6head

## Resumen

nuofang-9b-ninfer-v3-q6head es un artefacto de conversión de formato, no un modelo entrenado desde cero. Lo publica el usuario tomas123123 a partir de los pesos de `nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored`, un modelo de 9B orientado a escritura creativa en chino (novela web, roleplay y contenido para adultos) obtenido por fusión SLERP de dos linajes derivados de Qwen3.5-9B. El repositorio contiene únicamente el contenedor empaquetado para el motor NInfer v3, sin pesos nuevos, sin ajuste fino adicional y sin alineamiento de instrucciones.

El interés técnico del artefacto está en su perfil de despliegue: empaqueta un modelo híbrido de 32 capas (24 de atención lineal GDN y 8 de atención completa) con 9.197 millones de parámetros y una ventana nativa de 262.144 tokens en un único fichero de 5,93 GB, con cuantización mixta por tensor y cabecera de vocabulario en Q6. Según las mediciones del autor en una RTX 3090 de 24 GB, alcanza 132,4 tok/s de decodificación con contexto corto y 79,3 tok/s con la ventana completa, ocupando 10,1 GB de VRAM con KV en int8.

Su relevancia es acotada: es un caso práctico de cómo exprimir un modelo de 9B con contexto de 256K en hardware de consumo, no una alternativa generalista. La licencia declarada es Apache 2.0, pero la naturaleza NSFW del contenido y la dependencia de un fork de motor no oficial condicionan seriamente su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5-9B hybrid: transformer de 32 capas, 24 de atención lineal (GDN) y 8 de atención completa (`full_attention_interval=4`), con cabeza MTP de una capa |
| Parámetros totales | 9.197.093.888 (9,19 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos (`max_position_embeddings`); verificado 253.783 tokens sin truncamiento |
| Tipos de cuantización | Mixta por tensor: `q4_g64_fp16`, `q5_g64_fp16`, `q6_g64_fp16`, `q8_g32_fp16`, más bf16/fp32 en normas, RoPE y parámetros GDN (`A_log`, `dt_bias`) |
| Idiomas soportados | Chino (principal) e inglés (capacidad heredada de la base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.ninfer` (5,93 GB, 403 objetos); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

La base arquitectónica es Qwen3.5-9B: 32 capas con dimensión oculta 4096, vocabulario de 248.320 tokens y un patrón híbrido en el que tres de cada cuatro capas usan atención lineal GDN (gated delta net) y la cuarta usa atención completa, lo que reduce el coste de memoria del KV cache en contextos largos. El modelo incorpora además una cabeza MTP (multi-token prediction) de una sola capa, pensada para decodificación especulativa, y no incluye torre de visión.

El linaje de entrenamiento es indirecto y conviene leerlo con cuidado. El padre directo es una fusión SLERP de dos modelos: por un lado, `petruhonk/Qwen3.8-9B-Distill-uncensored-heretic`, que destila Qwen3.8 completo sobre la arquitectura de Qwen3.5-9B y aplica una eliminación de rechazos estilo heretic; por otro, `DavidAU/Qwen3.5-9B-The-Bradbury-F451-Pro-Writer-Uncensored-Heretic`, especializado en prosa vívida. La destilación original procede de `empero-ai/Qwen3.8-9B-Distill`. Sobre esta fusión, el artefacto publicado no aplica ningún entrenamiento: la conversión con la herramienta oficial (`tools/convert`, receta `qwen3_6_27b`, componentes `text,mtp`, unos 130 s en CPU) solo recodifica cada tensor según su precisión de grupo ggml.

La decisión de diseño más llamativa es la cabecera de vocabulario en Q6 en lugar de Q8: el fork del motor para la forma de 9B no tiene entrada `n248320_k4096` en su tabla de formas q8, y un vocabulario en Q8 provoca un error `q8 linear: unsupported shape` en el arranque. Bajar a Q6 cuesta aproximadamente 0,5 GB y resuelve el problema.

## Capacidades

- Generación de texto en chino e inglés, con especial énfasis en prosa literaria y narrativa larga.
- Escritura creativa sin censura: el linaje heretic elimina los rechazos típicos de los modelos alineados, orientado explícitamente a contenido NSFW para adultos.
- Roleplay multi-turno y mantenimiento de personajes y estilo a lo largo de conversaciones extensas.
- Continuación de novelas y seriales con coherencia sobre ventanas de hasta 256K tokens.
- Modo thinking desactivable: el motor admite `--no-thinking`, y las mediciones publicadas se hicieron con ese ajuste.
- Decodificación especulativa mediante la cabeza MTP, aunque con aceptación baja (28,7 % con 3 tokens de borrador).
- No dispone de visión, audio, tool calling ni capacidades de agente; no hay evidencia de soporte de function calling en la información disponible.
- Multilingüismo limitado a chino e inglés; el resto de idiomas no está evaluado.

## Casos de uso

- Continuación de novela web en chino: con 256K tokens de contexto, el modelo puede mantener arcos argumentales, fichas de personaje y estilo a lo largo de capítulos extensos sin reinyectar resúmenes, lo que encaja con el flujo de trabajo de plataformas de serialización.
- Roleplay de larga duración: la ventana completa permite conservar el historial íntegro de una sesión de rol sin truncar, y el ajuste de muestreo recomendado (temperatura 1,0, top_p 0,95, top_k 20, min_p 0,02, presencia 0,5, frecuencia 0,3) reduce la deriva hacia plantillas repetidas.
- Escritura asistida con control de estilo: el linaje Bradbury F451 está orientado a prosa vívida y anti-slop, útil para generar borradores con registro literario que luego se editan manualmente.
- Prototipado de motores de inferencia: el artefacto sirve como banco de pruebas de NInfer v3 en GPUs sm_86, comparando prefill, decode y VRAM frente a llama.cpp con el mismo peso en GGUF.
- Investigación sobre cuantización mixta: la asignación Q4/Q5/Q6/Q8 por tipo de tensor y el efecto de la cabecera de vocabulario en Q6 son un caso documentado de compromiso entre compatibilidad de kernel y tamaño.
- Despliegue local con privacidad: al ejecutarse en una sola RTX 3090 con 10,1 GB de VRAM en ventana completa, permite generar contenido sensible sin enviar prompts a servicios externos.
- Generación de datos sintéticos narrativos: útil para crear corpus de ficción en chino con diversidad controlada mediante semilla aleatoria por petición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo reporta métricas de inferencia en una RTX 3090 de 24 GB con KV en int8, `--no-thinking` y MTP desactivado:

| Contexto (tokens) | Prefill | Decode | VRAM |
|---|---:|---:|---:|
| 903 | 1,75k tok/s | 132,4 tok/s | no disponible |
| 29.033 | 3,39k tok/s | 122,4 tok/s | no disponible |
| 253.783 (ventana completa) | 2,23k tok/s (TTFT 1m 54s) | 79,3 tok/s | 10,1 GB |

Comparativa en la misma tarjeta y con los mismos pesos: llama.cpp b12470 con GGUF Q8_0 rinde 76,8 / 64,9 / 25,2 tok/s en los tres escenarios. La decodificación especulativa con `--spec mtp --draft-tokens 3` da una aceptación del 28,7 % y 120,4 tok/s, es decir, resulta más lenta que sin MTP y el autor desaconseja activarla.

## Requisitos de hardware

- VRAM estimada: 10,1 GB con contexto completo de 253.783 tokens y KV en int8; el KV consume aproximadamente 16 KiB por token sobre las 8 capas de atención completa, por lo que contextos menores reducen bastante la huella.
- GPU verificada: RTX 3090 (sm_86) de 24 GB. Arquitecturas Ada y Blackwell no están validadas según el autor.
- Cabe en GPU de consumo: sí, en una RTX 3090; no hay datos para tarjetas de 16 GB o menos, aunque con contextos reducidos y `--kv-capacity` ajustado podría ser viable.
- Despliegue: exclusivamente mediante el motor NInfer v3 en su fork para sm_86 (`ninfer-serve-sm86-win-x64.zip` desde las releases del proyecto), con CUDA 13.3 (`cublasLt64_13.dll`, `cublas64_13.dll`, `cudart64_13.dll`) y bibliotecas FFmpeg (`avcodec-63`, `avformat-63`, `avutil-61`, `swscale-10`, `swresample-7`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este contenedor.
- Latencia y throughput: TTFT de 1m 54s en ventana completa; 132,4 tok/s de decode en contexto corto y 79,3 tok/s en el peor caso.
- Límites del motor: `top_k` restringido a 0–20, sin soporte de `n>1` ni `logprobs`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nuofang-9b-ninfer-v3-q6head | 9,19 B | 262.144 | 132,4 / 122,4 / 79,3 tok/s (3090) | Apache 2.0 | Solo contenedor `.ninfer`, motor en fork no oficial |
| nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored | 9 B (aprox.) | no disponible | no disponible | no disponible | Pesos originales en Hugging Face |
| dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-Novel | 27 B (aprox.) | no disponible | no disponible | no disponible | Pesos en Hugging Face; requiere más VRAM |
| llama.cpp + GGUF Q8_0 del mismo peso | 9,19 B | según configuración | 76,8 / 64,9 / 25,2 tok/s (3090) | Apache 2.0 | Amplia, herramientas estándar |

La comparación con el 27B es la que el propio autor señala: en calidad de novela web en chino el 9B queda por debajo, y su ventaja es la combinación de 256K de contexto y 132 tok/s en una sola tarjeta de consumo.

## Limitaciones y advertencias

- Contenido NSFW: el modelo está diseñado para material para adultos y no ha pasado ninguna evaluación de rechazo ni de alineamiento de seguridad; el autor lo declara explícitamente.
- Riesgo de alucinación: sin benchmarks ni evaluación de fidelidad, y con temperatura recomendada de 1,0 o superior, la propensión a inventar detalles es alta.
- Sesgos: no hay documentación sobre sesgos de género, culturales o políticos; el corpus de entrenamiento no se detalla.
- Idiomas: solo chino e inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Licencia: Apache 2.0 declarada, pero la cadena de modelos base incluye fusiones de terceros cuyos términos conviene verificar antes de un uso comercial; el contenido generado puede infringer normativas locales sobre material adulto.
- Dependencia de un motor no oficial: el fork de NInfer procede de un repositorio comunitario sin estrellas ni soporte del proyecto upstream, validado solo en sm_86; cambiar de nivel de cuantización puede provocar errores `unsupported shape`.
- Restricciones del motor: `top_k` máximo 20, sin `n>1` ni `logprobs`, lo que limita técnicas de muestreo y evaluación.
- Calidad: el propio autor reconoce que la calidad en novela china del tramo 9B es inferior a la del tramo 27B.
- Reproducibilidad: la semilla es aleatoria por petición por defecto; fijarla reduce la diversidad y no hay garantía de resultados idénticos entre versiones del motor.

## Enlaces

- Repositorio del modelo: https://huggingface.co/tomas123123/nuofang-9b-ninfer-v3-q6head
- Proyecto del motor y documentación de reproducción: https://github.com/qianchong666/nuofang-9b-ninfer-v3
- Modelo base directo: https://huggingface.co/nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored
- Padre de fusión A: https://huggingface.co/petruhonk/Qwen3.8-9B-Distill-uncensored-heretic
- Padre de fusión B: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Bradbury-F451-Pro-Writer-Uncensored-Heretic
- Origen de la destilación: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Arquitectura base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo 27B citado como referencia de calidad: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-Novel
