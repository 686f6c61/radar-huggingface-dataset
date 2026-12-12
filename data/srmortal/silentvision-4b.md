# srmortal/SilentVision-4B

## Resumen

SilentVision-4B es un sistema de inferencia para modelos de lenguaje en dispositivos de borde extremo, publicado por el autor srmortal (Youssef Mohamed Aly). El objetivo declarado es ejecutar un modelo de 4.000 millones de parametros derivado de Qwen3-4B en una Raspberry Pi Zero 2 W con 512 MiB de RAM fisica. Para ello, el autor segmenta los pesos por capas (36 ficheros de aproximadamente 64 MB cada uno) y los transmite desde disco, manteniendo en memoria una sola capa a la vez.

La innovacion principal no esta en los pesos del modelo, sino en el motor de inferencia: un hibrido entre GGML para la decodificacion token a token y NumPy BLAS para el procesamiento por lotes del prompt. El repositorio incluye tambien un motor simbolico AST para aritmetica, una base SQLite en disco para recuperacion factual y adaptadores LoRA opcionales de dominio (matematicas, fisica, historia).

Es relevante como demostracion de ingenieria de sistemas en entornos con restricciones severas de memoria, aunque el coste es un rendimiento de aproximadamente 0,008 tokens por segundo. El repositorio contiene ademas pesos en safetensors de un modelo mucho menor (52.078.080 parametros), que corresponde al modelo base Qwen2.5-0.5B y que el autor usa como referencia comparativa de velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con GQA, segmentado por capas para streaming desde disco |
| Parametros totales | 4.000 millones (modelo segmentado); 52.078.080 (pesos safetensors del repo, basados en Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_seq_len=512` en el ejemplo de uso) |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles y arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF segmentado (`.seg` por capa), safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo segmentado se deriva de Qwen3-4B: 36 capas, dimension oculta de 2560, dimension FFN de 9728, 32 cabezas de atencion, 8 cabezas KV (GQA), dimension de cabeza 128 y vocabulario de 151.936 tokens. La cuantizacion es Q4_K_M en formato GGUF. La segmentacion divide los pesos en 36 ficheros de capa (aproximadamente 64 MB cada uno) mas un fichero compartido de 319 MB con embeddings y proyeccion de salida. En tiempo de inferencia, solo una capa se mapea en memoria (mmap) y el vocabulario/proyeccion de salida se transmite en bloques de 64 filas.

El motor de inferencia combina NumPy BLAS para el procesamiento por lotes del prompt y GGML cuantizado para la decodificacion token a token, lo que elimina la sobrecarga de desquantizacion. Segun el autor, con 4 hilos GGML se alcanzan 1.717 MB/s frente a 503 MB/s en un solo hilo. El sistema incorpora ademas un motor simbolico AST determinista para expresiones aritmeticas (menos de 0,7 ms de latencia y 100% de acierto exacto), recuperacion factual desde SQLite en disco con cero uso de RAM y adaptadores LoRA de rango 32 opcionales para matematicas, fisica e historia. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; los pesos provienen de Qwen3-4B.

## Capacidades

- Generacion de texto conversacional bilingue (ingles y arabe).
- Razonamiento aritmetico exacto mediante el motor simbolico AST, con enrutamiento automatico de herramientas.
- Recuperacion factual de entidades del mundo, monedas y geografia desde una base SQLite en disco.
- Especializacion opcional por dominio mediante adaptadores LoRA (matematicas, fisica, historia).
- Inferencia en streaming con uso de memoria constante (una capa residente a la vez).
- Ejecucion en dispositivos ARM de 512 MiB de RAM sin paginacion ni OOM.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio ni tool calling generico mas alla del enrutador AST.

## Casos de uso

- Demostracion de inferencia de LLM en hardware de 512 MiB: util para investigacion sobre limites de memoria y para validar tecnicas de segmentacion y streaming de pesos en dispositivos ARM de bajas prestaciones.
- Procesamiento por lotes en nodos de borde con memoria limitada: el motor NumPy BLAS permite procesar prompts largos de forma eficiente antes de la decodificacion lenta, adecuado para tareas de clasificacion o extraccion de informacion donde la latencia no es critica.
- Asistente conversacional bilingue en ingles y arabe para entornos con conectividad intermitente, donde el modelo y la base SQLite residen en disco local.
- Calculo aritmetico determinista integrado: el motor AST ofrece resultados exactos en menos de 0,7 ms, apropiado para aplicaciones financieras o educativas que requieran precision absoluta en operaciones.
- Recuperacion factual sin consumo de RAM: la base SQLite en disco permite responder consultas sobre entidades, monedas y geografia en dispositivos con memoria muy restringida.
- Especializacion por dominio bajo demanda: los adaptadores LoRA de rango 32 permiten alternar entre matematicas, fisica e historia sin recargar el modelo base completo.
- Prototipado y educacion: el repositorio incluye scripts de instalacion y ejemplos en Python que facilitan reproducir el sistema en una Raspberry Pi Zero 2 W.

## Benchmarks y rendimiento

| Configuracion | RAM activa | RAM libre | Velocidad de generacion | Paginacion |
|---|---|---|---|---|
| SilentVision-4B streaming (Q4_K_M, 4 hilos GGML) | ~184 MB | ~230 MB | ~0,008 tok/s (limitado por I/O de SD) | Cero |
| SilentVision-4B streaming (Q4_K_M, 1 hilo) | ~184 MB | ~230 MB | ~0,005 tok/s | Cero |
| Baseline llama.cpp Q4_K_M | ~95 MB | ~320 MB | 14,28 tok/s | Cero |
| Modelo previo de 52M | ~94,7 MB | ~250 MB | 14,28 tok/s | Cero |

Mediciones realizadas en una Raspberry Pi Zero 2 W fisica con Debian 13 (Trixie) de 64 bits y 415 MiB de RAM fisica util. El cuello de botella es la lectura secuencial de la tarjeta SD (21,7 MB/s), con aproximadamente 2,15 GB transmitidos por token. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM: aproximadamente 184 MB de huella activa en la configuracion de streaming con Q4_K_M; cabe en dispositivos de 512 MiB.
- Almacenamiento: el repositorio ocupa 4,2 GB; se requiere una tarjeta SD con lectura secuencial sostenida, que es el factor limitante de velocidad.
- GPU recomendadas: no aplica para el modo streaming; el sistema esta disenado para CPU ARM. Para el modelo completo sin segmentar, se requeriria una GPU con suficiente VRAM para 4B en Q4_K_M (no especificado en la informacion disponible).
- Cabe en GPU de consumo: no se documenta; el enfoque esta orientado a CPU ARM de borde.
- Opciones de despliegue: motor propio de streaming (`sv chat`), backend llama.cpp (`sv chat --backend llama_cpp`), Python con `numpy`, `gguf` y `transformers`.
- Latencia y throughput: ~0,008 tok/s en Raspberry Pi Zero 2 W con 4 hilos; 1.717 MB/s de ancho de banda efectivo con 4 hilos GGML frente a 503 MB/s con un hilo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad en Pi Zero 2 W | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SilentVision-4B (streaming) | 4.000 M | 512 | ~0,008 tok/s | Apache 2.0 | Hugging Face |
| Baseline llama.cpp Q4_K_M (repo) | 52 M | No disponible | 14,28 tok/s | Apache 2.0 | Hugging Face |
| Qwen3-4B (original) | 4.000 M | No disponible en la informacion | No ejecutable en 512 MiB | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos aportados por el autor; no se dispone de resultados de calidad que permitan comparar el rendimiento cognitivo frente a Qwen3-4B u otros modelos de 4B.

## Limitaciones y advertencias

- Rendimiento extremadamente bajo: aproximadamente 0,008 tok/s en Raspberry Pi Zero 2 W, lo que hace inviable el uso interactivo en ese hardware.
- El cuello de botella es la E/S de la tarjeta SD; el rendimiento depende criticamente del almacenamiento.
- Contexto limitado a 512 tokens en la configuracion documentada.
- Solo soporta ingles y arabe; no se documentan otros idiomas.
- No se han publicado benchmarks de calidad (razonamiento, codigo, matematicas) que permitan evaluar la fidelidad respecto al modelo base.
- Riesgo de alucinacion inherente a los LLM; la recuperacion factual se limita a la base SQLite incluida.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta garantias ni soporte.
- Existe una discrepancia entre el nombre "4B" del modelo segmentado y los pesos safetensors del repositorio (52 millones de parametros, derivados de Qwen2.5-0.5B); conviene verificar que artefacto se descarga antes de desplegar.
- El sistema depende de un motor de inferencia propio y de scripts de instalacion remotos (`install.sh`), lo que introduce riesgos de seguridad y mantenimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/srmortal/SilentVision-4B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Script de instalacion: https://huggingface.co/srmortal/SilentVision-4B/resolve/main/install.sh
