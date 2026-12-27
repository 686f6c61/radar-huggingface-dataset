# Val198765/qwen4-35b-a3b-inf2-engram-q4

## Resumen

`Val198765/qwen4-35b-a3b-inf2-engram-q4` es un artefacto experimental publicado por el usuario Val198765 que contiene una tabla de embeddings de n-gramas (denominada "engram") empaquetada en cuantizacion Q4, derivada del modelo Qwen4-35B-A3B de Qwen/Alibaba Cloud. Se corresponde con la Per-Layer Embedding (PLE) del decodificador en la capa 2 (capa 1 en indexacion 0-based).

No es un modelo autonomo: funciona como pieza complementaria del modelo de texto empaquetado `Val198765/qwen4-35b-a3b-inf2-w4` y de la cabeza MTP `Val198765/qwen4-35b-a3b-inf2-mtp`, junto con un runtime propio (Qwen4 Inf2) alojado en un repositorio de GitHub. El objetivo es hacer viable en memoria una tabla n-grama de gran tamano (40,96 GB en BF16 original) dentro de los 16 GiB de RAM de una instancia `inf2.xlarge`, comprimiendola a 10,88 GB.

Su relevancia es acotada pero tecnica: documenta un formato de empaquetado Q4 por fila con escalas FP16 y codigos de 4 bits con offset, util para investigadores que experimenten con embeddings n-grama en host y despliegue de modelos grandes en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de embeddings n-grama host (PLE, capa 2) complementaria a un transformer Qwen4 MoE; bigram + trigram, 16 cabezas x 128 dimensiones |
| Parametros totales | 160.003.584 filas x 128 dimensiones (vocabulario n-grama con padding); 10,88 GB empaquetados |
| Parametros activos | No aplica (artefacto de tabla, no de modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4 por fila: escala FP16 simetrica (`amax(row)/7`), 128 nibbles por fila, codigos de 4 bits con offset-8 (`q` en `[-7, 7]`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | 128 shards binarios `engram_q4_000.bin` … `engram_q4_127.bin`, 68 bytes por fila, con `manifest.json`; formato custom (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La tabla representa la Per-Layer Embedding (PLE) del decodificador de Qwen4-35B-A3B en la capa 2. Cada fila almacena 128 valores cuantizados a 4 bits con escala simetrica FP16 por fila (`amax(row)/7`), codificados como nibbles con offset-8 en rango `[-7, 7]` y dos bytes de padding de alineacion, totalizando 68 bytes por fila. Los datos provienen de la tabla n-grama BF16 original de 40,96 GB, que no se redistribuye. El hash de n-gramas (bigram y trigram) se implementa en `build_ngram_layout()` y `NGramState` con 16 cabezas de 128 dimensiones.

No se ha realizado entrenamiento: es una conversion/empaquetado de pesos de Qwen4-35B-A3B. El autor indica que el Q4 se eligio como formato de viabilidad de memoria para el host de 16 GiB de una instancia `inf2.xlarge`, y que el empaquetado se verifico mediante desduantizacion por muestreo, con un error relativo L2 por fila de aproximadamente 0,09–0,13 en las filas muestreadas. La carga end-to-end con el modelo real sigue en desarrollo en el repositorio del proyecto.

## Capacidades

- No genera texto ni razona por si mismo: es una tabla de embeddings n-grama (bigram + trigram) para el host.
- Soporte multilingue: no disponible (depende del modelo base Qwen4-35B-A3B).
- No incluye tool calling, function calling ni modo de razonamiento.
- No soporta agentes ni razonamiento multi-paso por si sola.
- Capacidad tecnica especifica: lectura por mmap de 128 shards (`ShardedMmapTable`), con 160 millo de filas y 128 dimensiones, codificacion Q4 por fila.
- Solo valida como pieza de un sistema Qwen4 Inf2 custom; no es utilizable fuera de ese ecosistema.

## Casos de uso

- Despliegue de la PLE en un host de 16 GiB: la tabla Q4 cabe en memoria (10,88 GB) en una instancia `inf2.xlarge`, donde la tabla BF16 original (40,96 GB) no entra. Se carga una vez y se mantiene en page cache.
- Investigacion sobre cuantizacion de embeddings: permite analizar el impacto del Q4 por fila (relL2 ≈ 0,09–0,13) frente a BF16/Q8 en la calidad de salida de un modelo Qwen4.
- Empaquetado de grandes tablas n-grama: el formato de 68 bytes por fila y el layout de 128 shards sirven de referencia para empacar tablas de embeddings masivas con escalas por fila y codigos de 4 bits con offset.
- Pruebas de runtime host/device: se usa con `Scripts/experiments/engram_host.py` y `ShardedMmapTable` para validar lectura por mmap, orden de shards y desduantizacion.
- Validacion de arquitectura PLE: el documento `docs/QWEN4_TEXT_ARCHITECTURE.md` describe gate, norm y conv de la PLE, y esta tabla permite probar esa matematica en un entorno real.
- Benchmark de viabilidad de memoria: al ser un artefacto de investigación, sirve para comparar consumo de RAM y tiempo de carga entre Q4, Q8 y BF16 en el host antes de adoptar un formato definitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico es la verificacion por muestreo del empaquetado: error relativo L2 por fila del Q4 de aproximadamente 0,09–0,13 en las filas muestreadas, sin evaluacion de calidad de modelo frente a BF16/Q8.

## Requisitos de hardware

- VRAM: no aplica en inferencia clasica; es un artefacto de host. Requiere 10,88 GB de disco y page cache; el formato Q4 se diseno para entrar en los 16 GiB de RAM de una instancia `inf2.xlarge`.
- GPU recomendadas: no disponibles en la informacion; el modelo base Qwen4-35B-A3B requeriria hardware de gama alta (no detallado aqui).
- Cabe en GPU consumer: no disponible (depende del modelo base y del runtime; el repo indica que la carga end-to-end sigue en progreso).
- Opciones de despliegue: solo el runtime custom Qwen4 Inf2 del repositorio `github.com/Val198765/qwen4-inf2-bench` (lectura mmap con `ShardedMmapTable`); no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | qwen4-35b-a3b-inf2-engram-q4 | qwen4-35b-a3b-inf2-w4 | qwen4-35b-a3b-inf2-mtp |
|---|---|---|---|
| Tipo | Tabla n-grama (PLE) Q4 | Modelo de texto empaquetado | Cabeza MTP draft |
| Parametros | 160.003.584 filas x 128 dim | No disponible | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | Apache-2.0 | No disponible | No disponible |
| Disponibilidad | Hugging Face, repo custom | Hugging Face | Hugging Face |

No hay otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona junto con `qwen4-35b-a3b-inf2-w4`, `qwen4-35b-a3b-inf2-mtp` y el runtime custom; no puede usarse como modelo independiente.
- No se ha evaluado la calidad del modelo con la tabla Q4 frente a BF16 o Q8; las salidas no deben tratarse como de calidad de referencia.
- La carga end-to-end con el modelo real sigue en progreso en el repositorio; puede no funcionar todavia en produccion.
- La tabla BF16 original (40,96 GB) no se redistribuye; la reproduccion depende de los shards Q4 empaquetados.
- Sesgos conocidos: no disponibles (dependen del modelo base Qwen4-35B-A3B).
- Riesgo de alucinacion: no aplica a la tabla, pero si al modelo base con el que se use.
- Idioma: no disponibles los idiomas soportados.
- Licencia: Apache-2.0, derivada de Qwen4-35B-A3B (Alibaba Cloud); hay que conservar `LICENSE` y `NOTICE` al redistribuir.
- Formato custom sin soporte en herramientas estandar (no safetensors, no GGUF), lo que limita su integracion con pipelines habituales.

## Enlaces

- Hugging Face: https://huggingface.co/Val198765/qwen4-35b-a3b-inf2-engram-q4
- Modelo principal empaquetado: https://huggingface.co/Val198765/qwen4-35b-a3b-inf2-w4
- Cabeza MTP draft: https://huggingface.co/Val198765/qwen4-35b-a3b-inf2-mtp
- Repositorio de codigo y runtime: https://github.com/Val198765/qwen4-inf2-bench
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
