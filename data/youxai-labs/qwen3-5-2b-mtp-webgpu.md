# YouxAI-Labs/Qwen3.5-2B-MTP-WebGPU

## Resumen

Qwen3.5-2B-MTP-WebGPU es un paquete de pesos cuantizados en 4 bits, empaquetados especificamente para su ejecucion en WebGPU dentro de un navegador, junto con la cabeza nativa de prediccion multi-token (MTP) del modelo base Qwen3.5-2B. Lo publica YouxAI-Labs, el laboratorio asociado al runtime `youxai-webgpu`, un motor de inferencia en TypeScript y WGSL sin dependencias (0 B de WASM, 249 KB minificados) que ejecuta el modelo localmente en una pestana del navegador sin llamadas al servidor una vez cacheado.

El modelo base es Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con atencion Gated DeltaNet segun las etiquetas del autor, del que aqui se incluye una version GPTQ 4-bit calibrada sobre texto publico (`v140k-broad`, sin LoRA fusionado) y un vocabulario recortado de 248.320 a 140.189 tokens (ingles, codigo y escritura latina). El repositorio anade una cabeza MTP de una capa exportada en `mtp-q4-hot16k.safetensors` (34,52 MB) que actua como drafter para decodificacion especulativa residente en GPU, con un vocabulario caliente de 16.384 filas.

Su relevancia actual es practica: demuestra inferencia de un LLM de ~2B en el navegador con aceleracion especulativa verificada bit a bit frente a decodificacion greedy, con tasas de 520,92 tok/s en una RTX 5070 12 GB y 86,35 tok/s en un Apple M1 bajo Chrome 158. El repo ocupa 1,1 GB y los pesos suman 297.644.928 parametros segun safetensors (cifra que refleja el vocabulario recortado y la cuantizacion empaquetada, no el conteo nominal del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con Gated DeltaNet (segun etiquetas del autor); backbone GPTQ 4-bit + cabeza MTP nativa de 1 capa |
| Parametros totales | 297.644.928 (safetensors del repo, vocabulario recortado a 140.189 tokens) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16K nativo (cabeza MTP hot-vocab de 16.384 filas); el ejemplo del runtime usa `maxContext: 4096` |
| Tipos de cuantizacion | GPTQ 4-bit en grupos de 32 con escalas f16; `down_proj` de FFN en int8; embedding y LM head atados en una matriz 4-bit g32 (`embed.qweight` U32 [140189, 256]); cabeza MTP en q4 |
| Idiomas soportados | no disponible oficialmente; el vocabulario recortado cubre ingles, codigo y escritura latina |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `mtp-q4-hot16k.safetensors`) |

## Arquitectura y entrenamiento

El backbone sigue la arquitectura Qwen3.5 con atencion Gated DeltaNet, segun las etiquetas declaradas por el autor. Sobre el modelo base se aplica cuantizacion GPTQ 4-bit con grupos de 32 y escalas f16, calibrada sobre texto publico en la variante `v140k-broad`, sin LoRA fusionado. El vocabulario se recorta de 248.320 a 140.189 tokens, lo que reduce `model.safetensors` de 1.211.436.224 a 1.086.869.400 bytes. La cabeza MTP empaqueta los 15 tensores `mtp.*` originales de Qwen3.5-2B en 18 entradas safetensors (con `qkv` y `gate_up` fusionados y `hot_rows`), y su cabeza de vocabulario caliente de 16.384 filas recoge filas directamente de la tabla de embedding atada del backbone en la GPU. No se ha realizado entrenamiento adicional en la cabeza MTP exportada.

La innovacion principal es la decodificacion especulativa nativa en el navegador: el drafter MTP propone 2 tokens (`draft: 2`, `K = 2`) y el verificador los valida en GPU, con salida identica bit a bit a la decodificacion greedy simple (12/12 comprobaciones SHA-256 en cada configuracion). El motor `youxai-webgpu` no usa WASM y expone una API de tres lineas (`loadDecoder`, `attachMtp`, `generate`). El autor documenta ademas un simulador PyTorch 4-bit (`research/quant-drift/`) para medir la deriva de cuantizacion frente a fp32.

## Capacidades

- Generacion de texto conversacional y continuacion de prosa en ingles y escritura latina.
- Razonamiento matematico basico: en el simulador 4-bit del autor obtiene 134/200 flex (126/200 estricto) en GSM8K frente a 136/200 flex (128/200 estricto) en fp32.
- Generacion de codigo: 87/164 en HumanEval en 4-bit frente a 88/164 en fp32.
- Salida JSON estructurada, con rendimiento medido en el benchmark interno del autor (537,98 tok/s en RTX 5070 con MTP).
- Decodificacion especulativa con drafter MTP residente en GPU y verificacion exacta frente a greedy.
- Ejecucion local en el navegador via WebGPU, sin llamadas al servidor tras el cacheo.
- API de streaming de tokens (`engine.generate` como iterador asincrono).
- Soporte de plantilla de chat con roles (`role: 'user'`, `content`).
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible.

## Casos de uso

- Asistentes privados en el navegador: el modelo se ejecuta integramente en la pestana del usuario tras el cacheo, sin llamadas al servidor, lo que permite asistentes de texto donde la privacidad del prompt es requisito y no hay backend que mantener.
- Demos y prototipos sin infraestructura: con `npm install github:Ar5en1c/youxai-webgpu` y tres lineas de TypeScript se levanta un decoder funcional; util para validar ideas de producto antes de aprovisionar GPUs.
- Generacion de codigo en herramientas web: el modelo produce codigo aceptable para autocompletado y snippets (87/164 en HumanEval en 4-bit) y el motor permite streaming token a token en un editor web.
- Formateo y extraccion de JSON: el benchmark interno mide 537,98 tok/s en tareas JSON en RTX 5070, adecuado para convertir texto libre en estructuras en aplicaciones cliente.
- Razonamiento matematico ligero en educacion: con 134/200 en GSM8K en 4-bit, sirve para tutoria de problemas aritmeticos de primaria y secundaria dentro de una pagina web.
- Procesamiento por lotes de prompts cortos en hardware consumer: con contexto de 4K en el ejemplo del runtime y 366,71 tok/s en modo greedy en una RTX 5070, es viable para clasificacion y resumen de textos breves en local.
- Investigacion sobre decodificacion especulativa: el repo incluye recibos de rendimiento y un simulador de deriva de cuantizacion, lo que lo convierte en banco de pruebas reproducible para comparar drafters MTP frente a EAGL1 y frente a decodificacion simple.

## Benchmarks y rendimiento

Rendimiento de inferencia medido por el autor en Chrome 158, misma sesion, 4 prompts x 3 rondas, greedy, `K = 2`, pesos servidos en local:

| Modo | JSON (tok/s) | Math (tok/s) | Code (tok/s) | Prose (tok/s) | Media (tok/s) | Tokens/ronda | TTFT | SHA-256 = plain |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| RTX 5070 12 GB, greedy simple | 365,76 | 368,61 | 366,87 | 365,61 | 366,71 | 1,00 | 36 ms | baseline |
| RTX 5070 12 GB, EAGL1 | 484,89 | 554,56 | 464,23 | 333,00 | 459,17 | 2,03 | 35 ms | 12/12 |
| RTX 5070 12 GB, MTP nativo 16K | 537,98 | 604,50 | 535,47 | 405,72 | 520,92 | 2,42 | 54 ms | 12/12 |
| Apple M1, greedy simple | 43,13 | 45,16 | 45,33 | 45,20 | 44,71 | 1,00 | 226 ms | baseline |
| Apple M1, EAGL1 | 77,92 | 91,76 | 79,00 | 54,55 | 75,81 | 2,03 | 227 ms | 12/12 |
| Apple M1, MTP nativo 16K | 88,88 | 98,54 | 91,97 | 66,02 | 86,35 | 2,42 | 239 ms | 12/12 |

Comparativa de motores en Apple M1, misma sesion, Chrome 158:

| Motor | Media (tok/s) | vs Transformers.js | vs WebLLM | RAM pico de Chrome | Runtime JS + WASM |
|---|---:|---:|---:|---:|---|
| YouxAI WebGPU plain (`v140k-broad`) | 47,58 | 2,01x | 3,23x | 2,54 GB | 249 KB, 0 B WASM |
| YouxAI WebGPU Turbo (EAGL1, `K = 2`) | 80,73 | 3,40x | 5,47x | 2,54 GB | 249 KB, 0 B WASM |
| Transformers.js 4.3.2 (`q4f16`) | 23,72 | 1,00x | 1,61x | 5,59 GB | 27,6 MB |
| WebLLM 0.2.89 (`q4f16_1`) | 14,75 | 0,62x | 1,00x | 3,60 GB | 13,5 MB |

Calidad en el simulador PyTorch 4-bit del autor (no en navegador): GSM8K 134/200 flex (126/200 estricto) frente a 136/200 flex (128/200 estricto) en fp32; HumanEval 87/164 frente a 88/164 en fp32. No se han publicado resultados de benchmarks estandar (MMLU, MMLU-Pro) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 1,1 GB y el backbone `model.safetensors` 1.086.869.400 bytes en 4-bit; la cabeza MTP anade 34,5 MB. El pico de RAM del navegador medido en Apple M1 es de 2,54 GB, por lo que 4 GB de memoria grafica compartida o dedicada es un suelo razonable.
- GPU verificadas por el autor: NVIDIA RTX 5070 12 GB (520,92 tok/s de media con MTP) y Apple M1 integrado (86,35 tok/s con MTP, 44,71 tok/s en greedy simple).
- Cabe en GPU consumer: si, con el respaldo WebGPU de Chrome 158; el autor no documenta otras GPU probadas.
- Opciones de despliegue: exclusivamente el runtime `youxai-webgpu` (TypeScript + WGSL, 0 B WASM) sobre WebGPU en Chrome. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: TTFT de 36 ms en RTX 5070 (greedy) y 54 ms con MTP; 226 ms en Apple M1 (greedy) y 239 ms con MTP. El coste del drafter es de 18 ms de TTFT en RTX 5070 a cambio de un 42 % mas de throughput (366,71 a 520,92 tok/s).
- Nota del autor: la sesion en M1 se ejecuto con carga de fondo (load average 17,8 a 19,8), por lo que las cifras deben compararse dentro de la misma tabla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput navegador (M1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-MTP-WebGPU (este) | 297.644.928 en safetensors 4-bit | 16K nativo (4K en el ejemplo) | 47,58 tok/s plain; 86,35 tok/s con MTP | Apache-2.0 | Hugging Face, GitHub, demo en HF Space y GitHub Pages |
| Qwen3.5-2B con Transformers.js 4.3.2 (`q4f16`) | mismo modelo base | no disponible | 23,72 tok/s | Apache-2.0 (modelo base) | npm, CDN |
| Qwen3.5-2B con WebLLM 0.2.89 (`q4f16_1`) | mismo modelo base | no disponible | 14,75 tok/s | Apache-2.0 (modelo base) | npm, CDN |
| YouxAI-Qwen3.5-2B-Drafter-EAGL1 (drafter pareado) | no disponible | no disponible | 75,81 tok/s en M1 | no disponible | Hugging Face (repo `Ar5en1c/...`) |

La comparativa se limita al mismo modelo base servido por distintos motores de navegador, porque el autor no ofrece comparaciones con otros modelos de ~2B. No hay datos publicados de MMLU ni de otros benchmarks estandar que permitan contrastar calidad frente a alternativas como Gemma o Llama de tamano similar.

## Limitaciones y advertencias

- El vocabulario esta recortado a 140.189 tokens (ingles, codigo y escritura latina); el rendimiento en otros idiomas, incluido el castellano, no esta documentado y previsiblemente degrada.
- La cuantizacion 4-bit introduce deriva medible: 134/200 frente a 136/200 en GSM8K y 87/164 frente a 88/164 en HumanEval respecto a fp32 en el simulador del autor.
- La cabeza MTP no tiene entrenamiento adicional; su calidad como drafter depende de la verificacion exacta, pero el autor advierte que el recorte de vocabulario y la cuantizacion afectan al modelo en su conjunto.
- Dependencia estricta de WebGPU y de Chrome 158; no se documenta compatibilidad con Firefox, Safari ni con backends de servidor (vLLM, llama.cpp, TGI).
- El contexto practico del ejemplo es de 4K (`maxContext: 4096`), aunque la cabeza MTP soporte 16K; no se documenta el comportamiento mas alla de esa ventana.
- Riesgo de alucinacion inherente a un modelo de ~2B: no se han publicado evaluaciones de factualidad ni de sesgos.
- El autor no documenta sesgos conocidos ni evaluaciones de seguridad; la licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el integrador.
- Las cifras de rendimiento provienen de recibos del propio autor en hardware concreto; la sesion en M1 se ejecuto bajo carga de fondo, lo que limita la extrapolacion.
- El repo no incluye el checkpoint EAGL1 pareado, que vive en otro repositorio y es necesario para reproducir las filas EAGL1 de las tablas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YouxAI-Labs/Qwen3.5-2B-MTP-WebGPU
- Manifiesto de integridad SHA-256: https://huggingface.co/YouxAI-Labs/Qwen3.5-2B-MTP-WebGPU/resolve/main/sha256-manifest.json
- Demo en HF Space: https://huggingface.co/spaces/Ar5en1c/YouxAI-WebGPU
- Demo en GitHub Pages: https://ar5en1c.github.io/youxai-webgpu/demo/
- Codigo del motor (Apache-2.0): https://github.com/Ar5en1c/youxai-webgpu
- Repo del drafter EAGL1 pareado: https://huggingface.co/Ar5en1c/YouxAI-Qwen3.5-2B-Drafter-EAGL1
- Producto principal: https://youxai.app
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
