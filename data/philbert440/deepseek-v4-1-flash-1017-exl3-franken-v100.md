# philbert440/DeepSeek-V4.1-Flash-1017-EXL3-franken-v100

## Resumen

DeepSeek-V4.1-Flash-1017-EXL3-franken-v100 es un empaquetado cuantizado en formato EXL3 del modelo DeepSeek-V4.1-Flash-1017, publicado por el usuario philbert440. Su proposito es hacer viable la inferencia de un modelo MoE de gran tamano con vision y contexto de 1.048.576 tokens sobre 8 GPU Tesla V100-SXM2-32GB (256 GB de HBM2 Volta con NVLink), un hardware que no dispone de soporte nativo para los kernels modernos que exige el modelo original.

El pack no re-cuantiza los pesos: selecciona por experto entre dos packs EXL3 publicos, con unos 2,8 bits por peso (bpw) en los expertos enrutados, mientras que las capas densas, de atencion, Engram y MTP conservan los pesos oficiales FP8/BF16/MXFP4. Se sirve con un port SM70 de 1Cat-vLLM y decodificacion especulativa DSpark, alcanzando velocidades de decodificacion de 35-66 tok/s en un solo flujo y prefill de ~3.000 tok/s.

El autor indica que este build esta superado por la version 1214 (`DeepSeek-V4.1-Flash-1214-EXL3-franken-v100`), que usa 40/40 capas calibradas a 3,125 bpw sin capas de 2 bits. La relevancia actual del pack reside en que demuestra que es posible ejecutar modelos de frontera con contexto de un millon de tokens en infraestructura Volta, ampliando la vida util de clusters V100 en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con torre de vision y modulo Engram; cuantizacion EXL3 por experto |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (pool KV de 1.055.580 tokens) |
| Tipos de cuantizacion | EXL3 (~2,8 bpw en expertos enrutados); capas densas, atencion, Engram y MTP en FP8/BF16/MXFP4 oficiales |
| Idiomas soportados | no disponible (la model card menciona prompts multilingues en benchmarks) |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), libreria vllm; tamano del repo 218,6 GB |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017 (revision `1bae0e10`), un transformer de mezcla de expertos (MoE) con torre de vision y un componente denominado Engram. El pack EXL3 conserva los tensores densos, de atencion, Engram y MTP en sus precisiones oficiales (FP8, BF16 y MXFP4) y solo aplica cuantizacion EXL3 a los expertos enrutados, con una seleccion por experto entre dos packs publicos para que el modelo completo, el drafter DSpark y una cache KV de 1M de tokens quepan en 8 tarjetas de 32 GB.

El motor de inferencia es un port SM70 de 1Cat-vLLM (PR #1243) con mejoras posteriores: replay del decodificador en prefill (las capas 21-39 solo procesan las ultimas 3.072 filas de cada peticion), atencion dispersa WMMA fusionada para prefill, kernel MoE EXL3 por bloques, tablas Engram residentes en RAM con hugepages, prefill por capas intercalado entre pasos de decodificacion, kernels de indexador fusionados y capturables en grafo, y decodificacion especulativa DSpark con k=5. Todas las optimizaciones estan controladas por variables de entorno `VLLM_DS41_*` y validadas contra un oraculo fp32. La model card no detalla el dataset de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento, codigo, matematicas y generacion de JSON estructurado (con velocidades medidas superiores en codigo y JSON).
- Entrada de imagenes: partes `image_url` estilo OpenAI, hasta 64 imagenes por prompt, incluidas dentro de resultados de herramientas; cada imagen ocupa hasta 1.024 tokens de prompt.
- Soporte de tool calling y function calling con resultados que pueden contener imagenes.
- Sesiones agenticas de codigo de varios pasos (el autor reporta ~80 tok/s de decodificacion en sesiones reales con aceptacion de borradores de 4,3).
- Decodificacion especulativa DSpark integrada (k=5), con correccion del bug de taps fp16 que afectaba a los primeros ~100 pasos de cada chat.
- Capacidades multilingues: la model card incluye benchmarks de prompts multilingues, aunque no se enumeran los idiomas soportados.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de 1M de tokens, lo que permite mantener historiales completos y documentacion de producto sin truncar, sobre hardware V100 ya amortizado.
- Generacion de codigo en produccion: el soporte de tool calling y las sesiones agenticas de varios pasos permiten integrarlo en pipelines de CI/CD o asistentes de IDE; el autor mide 64,9 tok/s en codigo con un solo flujo.
- Analisis de documentos extensos: con 1M de tokens de contexto y pruebas de aguja superadas a 64K, 256K y 512K, es adecuado para resumir o consultar repositorios, expedientes o libros completos.
- Procesamiento de capturas y documentos escaneados: la entrada de imagenes (hasta 64 por prompt, 1.024 tokens cada una) permite extraer texto de capturas de pantalla o formularios dentro de flujos con herramientas.
- Agentes de automatizacion con herramientas: el modelo puede encadenar llamadas a funciones cuyos resultados incluyan imagenes, con latencia de prefill de ~3.000 tok/s en un flujo y 1.460 tok/s cuando otro flujo decodifica en paralelo.
- Despliegue en clusters V100 existentes: organizaciones con nodos de 8x V100-SXM2-32GB pueden servir un modelo de frontera con vision y contexto de un millon de tokens sin migrar a GPU Ampere o Hopper.
- Generacion de JSON estructurado para integracion de sistemas: 65,9 tok/s en un flujo y 103,3 tok/s con dos flujos, con la fidelidad medida frente al oraculo fp32 (KL 0,0358, 95,79 % top-1).

## Benchmarks y rendimiento

Datos publicados en la model card para el build del 2026-10-21 sobre 8x V100, PP2xTP4, 1Cat-vLLM SM70 (PR #1243). Decodificacion con DSpark k=5, temperatura 0, contexto 1M; AL es el numero de tokens por paso de verificacion, incluido el token bonus.

| Contenido | 1 flujo | AL | 2 flujos | Build anterior, 1 flujo |
|---|---|---|---|---|
| Codigo | 64,9 tok/s | 4,38 | 95,5 tok/s | 43,8 tok/s |
| JSON estructurado | 65,9 tok/s | 4,35 | 103,3 tok/s | 44,4 tok/s |
| Chat | 35,0 tok/s | 2,27 | 57,3 tok/s | 29,1 tok/s |
| Prosa | 34,5 tok/s | 2,25 | 52,3 tok/s | 26,3 tok/s |

| Metrica del build actual | Valor |
|---|---|
| KL frente al oraculo fp32 | 0,0358; 95,79 % top-1 (3.134 posiciones); autoconsistencia PASS, peor media 0,0237 |
| Prefill, 1 flujo | 2.985 / 3.231 / 3.194 tok/s a 8K / 32K / 128K |
| Decodificacion en contexto largo | 51,0 tok/s a 8K; 52,6 tok/s a 128K (TTFT 3,2 s / 40,9 s) |
| Prefill de 32K mientras otro flujo decodifica | prefill 1.460 tok/s; el flujo en decodificacion mantiene 56,0 tok/s |
| Contexto | 1.048.576 tokens; pool KV 1.055.580; agujas a 64K / 256K / 512K superadas |
| Prompt de completado sin BOS (`replay_bench`) | 69,5 tok/s en regimen estable |

Tras la correccion del bug de taps fp16 de DSpark, en 12 prompts de aceptacion a un flujo: codigo 43,5 -> 62,7 tok/s, matematicas 42,8 -> 63,7, JSON 45,7 -> 67,5, multilingue 31,9 -> 45,9, chat 29,4 -> 35,3, prosa 26,3 -> 31,7. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack esta dimensionado para 8x Tesla V100-SXM2-32GB (256 GB de HBM2 con NVLink). El repo ocupa 218,6 GB; la torre de vision y el aligner (926 MiB en FP16) se mantienen en memoria de host fijada y se transmiten por imagen.
- GPU recomendadas: 8x V100-SXM2-32GB con NVLink es el objetivo de diseno. No hay datos de despliegue en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPU de consumo; el propio pack esta construido para el port SM70 de 1Cat-vLLM sobre Volta.
- Opciones de despliegue: 1Cat-vLLM con el port SM70 (PR #1243) y el motor publicado en `philbert440/deepseek-v4.1-v100`, con wheel SM70 precompilado en el release `ds41-vision-20261025b` y lanzador `v100/serve_ds41.sh`. El lanzador `recipe/serve_gpubox_exl3.sh` corresponde al build del 2026-10-21 y es solo texto. No se mencionan vLLM estandar, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 2.985 / 3.231 / 3.194 tok/s a 8K / 32K / 128K; decodificacion de 34,5-69,5 tok/s segun contenido y flujos; TTFT de 3,2 s a 8K y 40,9 s a 128K; ~80 tok/s en sesiones agenticas reales. Procesamiento de imagenes: 0,8 s para una imagen de texto, 5,3 s para una de 2400x1600 y 1,2 s para una captura dentro de un resultado de herramienta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-EXL3-franken-v100 (este) | no disponible (MoE, ~2,8 bpw en expertos) | 1.048.576 | 34,5-69,5 tok/s decodificacion en 8x V100; prefill ~3.000 tok/s | MIT | Hugging Face, 197 descargas |
| DeepSeek-V4.1-Flash-1214-EXL3-franken-v100 | no disponible (40/40 capas a 3,125 bpw) | no disponible | no disponible | no disponible | Hugging Face (sucesor recomendado por el autor) |
| DeepSeek-V4.1-Flash-1017-EXL3-2.7bpw (0xSero) | no disponible (EXL3 2,7 bpw) | no disponible | base de referencia del pack; el build actual lo supera (p. ej. codigo 43,8 -> 64,9 tok/s) | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1017 (oficial) | no disponible (FP8/BF16/MXFP4) | 1.048.576 | no disponible | no disponible | Hugging Face (deepseek-ai) |

## Limitaciones y advertencias

- El autor marca este build como superado por la version 1214; para despliegues nuevos recomienda el pack 1214 con shards Engram de `deepseek-ai/DeepSeek-V4.1-Flash-1214`.
- Requiere hardware muy especifico (8x V100-SXM2-32GB con NVLink) y un port no oficial de vLLM (SM70); no es un despliegue estandar y las optimizaciones dependen de variables `VLLM_DS41_*`.
- La cuantizacion EXL3 a ~2,8 bpw en expertos introduce una divergencia medible frente al oraculo fp32 (KL 0,0358, 95,79 % top-1); el autor menciona capas de 2 bits en este pack, ausentes en el 1214.
- La model card documenta un bug corregido de taps fp16 en DSpark que dejaba borradores a cero en los primeros ~100 pasos de cada chat; builds anteriores al parche se ven afectados.
- El lanzador `recipe/serve_gpubox_exl3.sh` del 2026-10-21 es solo texto; la entrada de imagenes requiere el build `ds41-vision-20261025b` o posterior.
- La torre de vision se transmite desde memoria de host por imagen, con latencias de hasta 5,3 s en imagenes grandes; cada imagen consume hasta 1.024 tokens de prompt.
- Riesgo de alucinacion y sesgos: no hay informacion disponible en la model card.
- Idiomas soportados: no disponibles; solo se mencionan benchmarks multilingues sin listado.
- Licencia MIT segun la model card y los tags, pero la licencia del modelo base no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- No hay benchmarks academicos publicados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/philbert440/DeepSeek-V4.1-Flash-1017-EXL3-franken-v100
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Sucesor recomendado: https://huggingface.co/philbert440/DeepSeek-V4.1-Flash-1214-EXL3-franken-v100
- Pack de referencia de 0xSero: https://huggingface.co/0xSero/DeepSeek-V4.1-Flash-1017-EXL3-2.7bpw
- Perfil de 0xSero: https://huggingface.co/0xSero
- Motor 1Cat-vLLM: https://github.com/1CatAI/1Cat-vLLM
- Motor SM70 publicado por el autor: https://github.com/philbert440/deepseek-v4.1-v100
- Release con wheel SM70: https://github.com/philbert440/deepseek-v4.1-v100/releases/tag/ds41-vision-20261025b
