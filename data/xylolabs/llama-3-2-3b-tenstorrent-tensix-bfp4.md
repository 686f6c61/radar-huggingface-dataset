# Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4 es una version cuantizada en formato block floating point (BFP) del modelo Llama-3.2-3B de Meta, empaquetada en tiles nativos de Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El autor, Xylolabs, distribuye los pesos en dos carpetas con precisiones distintas: `bfp4-packed/` (bfloat4_b en atencion y MLP, bf16 en el resto) y `bfp8-packed/` (bfloat8_b en atencion y MLP, bf16 en el resto), pensadas para ejecutarse con su runner `tensix-runner` sobre TT-Metal/TT-NN.

La relevancia practica del modelo reside en que permite ejecutar un LLM de 3B de parametros sobre hardware Tenstorrent con un consumo medido de entre 74,7 W y 223,5 W segun el numero de chips y la precision, y con un rendimiento de decodificacion de hasta 220,50 tokens/s en configuracion de 2 chips BFP4. El modelo base Llama-3.2-3B es un transformer decoder-only autoregresivo con ventana de contexto de 128K tokens, y esta version mantiene los idiomas declarados por Meta (ingles y coreano).

Se trata de un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc., distribuido bajo Llama 3.2 Community License. La fecha de publicacion en Hugging Face es noviembre de 2026 y la ultima actualizacion es diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Llama-3.2-3B), con pesos empaquetados como Tensix tiles |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros de Hugging Face figura como no verificado; no se infiere a partir del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada para esta version cuantizada (el modelo base Llama-3.2-3B de Meta soporta 128K tokens) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (carpeta `bfp4-packed/`, 2,383 GB) y `bfloat8_b` (carpeta `bfp8-packed/`, 3,792 GB); atencion y MLP en BFP, resto en BF16 |
| Idiomas soportados | Ingles (en) y coreano (ko), segun los metadatos de la model card |
| Licencia | Llama 3.2 Community License, con Acceptable Use Policy |
| Formato de pesos | safetensors empaquetados en Tensix tiles (un directorio por precision); no se indica conversión a GGUF |

## Arquitectura y entrenamiento

El modelo base es Llama-3.2-3B de Meta, un transformer decoder-only autoregresivo. Esta version no reentrena ni altera la arquitectura: aplica cuantizacion post-entrenamiento (PTQ) de tipo block floating point sobre los tensores de atencion y MLP, manteniendo el resto de capas en BF16. El proceso de calibracion y empaquetado se realiza con la herramienta `tensix-bfp-gptq` de Xylolabs, que convierte los pesos a formatos `bfloat4_b` y `bfloat8_b` y los dispone en tiles compatibles con TT-Metal/TT-NN.

La fidelidad frente al modelo en BF16 se reporta mediante la divergencia KL media: 0,0440 para la cuantizacion BFP4 y 0,0009 para BFP8. Ademas, con decodificacion greedy sobre 32 tokens, la coincidencia con `transformers` es de 32/32 en todos los casos salvo BFP8 con 4 chips (31+1/32), con un PCC minimo por capa de 0,999961. Para ejecucion en Blackhole se utiliza decodificacion traced simple (MTP desactivado) con `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0.

## Capacidades

- Generacion de texto autoregresiva.
- Razonamiento general, matematicas y generacion de codigo, heredados del modelo base Llama-3.2-3B.
- Soporte multilingue limitado a ingles y coreano segun los metadatos del modelo.
- Compatibilidad con el runner de Xylolabs (`tensix-runner`) y con kernels propietarios de Tenstorrent (`tensix-kernels`).
- Capacidad de desempaquetado a BF16 mediante `tensix-bfp-gptq` para ejecucion en otros entornos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (el pipeline es text-generation).

## Casos de uso

- Inferencia de LLM en NPU de Tenstorrent en produccion: el modelo permite desplegar un LLM de 3B en acceleradores Wormhole o Blackhole usando el runner de Xylolabs, con consumo medido de 81 W (1 chip) a 223,5 W (4 chips BFP8) y throughput de hasta 220,5 tokens/s en decodificacion steady.
- Prototipado y desarrollo sobre hardware Tenstorrent: al estar empaquetado en tiles nativos de Tensix, sirve para validar pipelines de TT-NN y TT-Metal en una configuracion accesible de 2,383 GB (BFP4).
- Despliegue de asistentes conversacionales en ingles y coreano: el modelo base soporta conversaciones multi-turno y esta version mantiene las capacidades del original con una fidelidad medida min layer PCC mayor o igual a 0,999961.
- Generacion de codigo asistida en entornos con hardware dedicado: Llama 3.2 3B es adecuado para autocompletado y generacion de fragmentos cortos, y la cuantizacion BFP4 reduce la huella de memoria a 2,383 GB empaquetados.
- Investigacion sobre block floating point en aceleradores: los dos niveles de cuantizacion BFP4 y BFP8 permiten estudiar el compromiso entre divergencia KL (0,0440 frente a 0,0009) y consumo energetico (0,503 frente a 0,667 J/tok).
- Evaluacion de decodificacion especulativa y optimizacion de kernels: las metricas publicadas (pp512, tg128, d4096) sirven como referencia para comparar configuraciones de chips y precisions en pipelines de optimizacion.
- Educacion e investigacion con hardware alternativo a GPU: al ejecutarse en TT-QuietBox 2 y productos Blackhole, facilita experimentos en entornos que no dependen de CUDA.

## Benchmarks y rendimiento

El autor reporta el siguiente rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c de 180 W TDP, batch 1, traced decode simple con MTP desactivado):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.354,96 | 136,73 | 113,53 | 161,29 | 81,0 | 0,503 |
| `bfp4-packed/` | 2 | 10.316,53 | 197,30 | 163,06 | 220,50 | 129,1 | 0,585 |
| `bfp4-packed/` | 4 | 10.880,26 | 181,65 | 155,59 | 201,38 | 200,3 | 0,994 |
| `bfp8-packed/` | 1 | 3.437,27 | 90,25 | 81,56 | 112,12 | 74,7 | 0,667 |
| `bfp8-packed/` | 2 | 8.596,69 | 164,77 | 139,00 | 176,90 | 139,0 | 0,786 |
| `bfp8-packed/` | 4 | 11.718,49 | 165,49 | 143,26 | 179,63 | 223,5 | 1,244 |

| Metrica de fidelidad | BFP4 (`bfp4-packed/`) | BFP8 (`bfp8-packed/`) |
|---|---:|---:|
| Tamano empaquetado (GB) | 2,383 | 3,792 |
| Divergencia KL media frente a BF16 | 0,0440 | 0,0009 |
| Coincidencia greedy-32 con `transformers` | 32/32 | 31+1/32 con 4 chips |

No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica, ya que el modelo esta empaquetado para NPU de Tenstorrent. En disco, el directorio `bfp4-packed/` ocupa 2,383 GB y `bfp8-packed/` ocupa 3,792 GB. El repositorio completo ocupa 5,4 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo esta disenado para acceleradores Tenstorrent Tensix (Wormhole y Blackhole).
- Cabe en hardware Tenstorrent: si, en configuraciones de 1, 2 y 4 chips Blackhole en TT-QuietBox 2.
- Opciones de despliegue: `tensix-runner` (runners de Xylolabs) con `tensix-kernels` sobre TT-Metal/TT-NN 0.83.0; desempaquetado a BF16 mediante `tensix-bfp-gptq`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla anterior. El mejor valor de decodificacion sostenida es 220,50 tokens/s con BFP4 y 2 chips (129,1 W); el mayor throughput absoluto es 197,30 tokens/s en tg128 con las mismas condiciones.
- Consumo: 81,0 W (BFP4, 1 chip) a 223,5 W (BFP8, 4 chips), con 0,503 J/tok como mejor eficiencia energetica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4 | No disponible (base 3B) | No disponible (base 128K) | BFP4 / BFP8 + BF16 | Llama 3.2 Community | Tenstorrent Wormhole/Blackhole |
| Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix (referencia de la model card) | No disponible (base 3B) | No disponible | BFP4 / BFP8 + BF16 | Llama 3.2 Community | Tenstorrent Wormhole/Blackhole |
| meta-llama/Llama-3.2-3B | 3B | 128K | BF16 | Llama 3.2 Community | GPU / NPU genericos |
| Alternativa GGUF de Llama 3.2 3B | 3B | 128K | Q4/Q8 | Llama 3.2 Community | CPU / GPU消费 |

No se dispone de datos de benchmarks de calidad comparativos entre esta version cuantizada y alternativas GGUF o versiones BF16, por lo que la comparativa en rendimiento no esta disponible mas alla de las metricas de KL y coincidencia greedy reportadas.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,0440 frente a BF16, lo que supone una degradacion notable respecto a BFP8 (0,0009); para tareas sensibles a la precision conviene usar `bfp8-packed/`.
- El modelo esta empaquetado especificamente para Tensix y requiere `tensix-runner` y kernels propios; no es directamente utilizable con `transformers` sin desempaquetar a BF16.
- Idiomas limitados a ingles y coreano; no se documenta soporte para castellano.
- Licencia Llama 3.2 Community con Acceptable Use Policy; el uso comercial esta sujeto a las condiciones establecidas por Meta, incluida la obligacion de atribucion ("Built with Llama").
- Proyecto comunitario independiente de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc. y no implican respaldo.
- Los datos de rendimiento corresponden a una configuracion concreta de batch 1, traced decode con MTP desactivado y versiones especificas de TT-NN (0.83.0) y kernels; otros entornos pueden ofrecer resultados distintos.
- El recuento de parametros de Hugging Face figura como no verificado; no se debe asumir el tamano del modelo a partir del tamano del repositorio.
- Riesgo de alucinacion y sesgos propios del modelo base Llama-3.2-3B, no caracterizados en esta model card.
- Numero de descargas y likes muy bajo en la fecha de la ficha (20 descargas, 0 likes), por lo que el ecosistema y las pruebas de terceros son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md dentro del repositorio de Hugging Face
