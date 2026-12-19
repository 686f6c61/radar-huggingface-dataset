# scratchery/Qwen3.8-27B-DFlash2-4bit

## Resumen

Qwen3.8-27B-DFlash2-4bit es una conversión a MLX en cuantización afín de 4 bits (group size 64) del borrador de bloques DFlash2 para el modelo Qwen3.8-27B, publicado por el usuario scratchery a partir del checkpoint original de incoai. No es un modelo de lenguaje autónomo: se trata de un drafter de decodificación especulativa que genera tokens candidatos para su modelo objetivo, del cual toma prestados el embedding y la lm_head.

El repositorio ocupa 2,5 GB y contiene 173 tensores en formato safetensors, con las normas, los kernels base de las convoluciones y los dos codebooks del selector de candidatos mantenidos en BF16, replicando el comportamiento del runtime Splash. Su relevancia radica en que permite acelerar la inferencia del modelo objetivo en Apple Silicon mediante MLX sin necesidad de reentrenar ni reconvertir el borrador.

La conversión está verificada: frente a seabit-ai/Qwen3.8-27B-DFlash2-4bit, los 173 tensores compartidos son idénticos, y el mismo script reproduce byte a byte mlx-community/Qwen3.6-35B-A3B-DFlash2-4bit (208 tensores). La licencia es Apache-2.0, heredada del trabajo original de incoai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de bloques DFlash2 para decodificacion especulativa (no es un modelo de lenguaje autonomo) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no debe inferirse el tamano de los pesos a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el config incluye ventana deslizante del drafter en dflash_config: use_swa, swa_window_size) |
| Tipos de cuantizacion | MLX afin 4-bit, group size 64; normas, kernels base de convoluciones y codebooks del selector en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un borrador de bloques (block drafter) DFlash2 diseñado para decodificación especulativa sobre Qwen3.8-27B. No se entrena ni se ejecuta de forma independiente: reutiliza el embedding y la lm_head del modelo objetivo, y propone secuencias de tokens candidatos que el modelo objetivo verifica. El checkpoint original es incoai/Qwen3.8-27B-DFlash2, en la revisión `015e795645c74b1a0eeef3b570031fb62e769bc5`.

La conversión a MLX se realizó con el script `convert_drafter.py` incluido en el repositorio, que cuantiza cada proyección del checkpoint BF16 siguiendo la misma regla que el loader de Splash (`quantizeGroup` en `runtime/model/GgufPreparation.cpp`, con el redondeo de `mlx.core.quantize`), y conserva en BF16 las normas, los kernels base de las convoluciones y los dos codebooks del selector de candidatos, tal como hace Splash en `runtime/model/DraftCheckpoint.cpp`. El `config.json` es el del modelo fuente más la entrada de cuantización y la ventana deslizante del drafter en `dflash_config` (`use_swa`, `swa_window_size`), derivada de `use_sliding_window` y `sliding_window` del original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es la propia decodificación especulativa por bloques con selector de candidatos, que acelera la generación del modelo objetivo verificando propuestas del drafter en paralelo.

## Capacidades

- Decodificación especulativa por bloques: propone tokens candidatos para Qwen3.8-27B, que los verifica; no genera texto de forma autónoma.
- Reutilización del embedding y la lm_head del modelo objetivo, lo que reduce el tamaño del borrador.
- Ventana deslizante configurable en el drafter (`use_swa`, `swa_window_size`) para limitar el coste de atención en secuencias largas.
- Selector de candidatos con dos codebooks mantenidos en BF16 para preservar la precisión de la selección.
- Ejecución nativa en Apple Silicon mediante la librería MLX.
- Integración como drafter por defecto en el runtime scratchy para Qwen3.8-27B (`mlx-community/Qwen3.8-27B-4bit`).
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento propios: esas capacidades dependen del modelo objetivo.

## Casos de uso

- Aceleración de la inferencia de Qwen3.8-27B en Apple Silicon: el drafter se carga junto al modelo objetivo en MLX y propone bloques de tokens que el modelo verifica, reduciendo la latencia por token en generación autoregresiva.
- Servicio local de chat o asistencia en Mac con chip de la serie M: al ser un borrador de 2,5 GB en 4 bits, cabe en memoria unificada junto al modelo objetivo cuantizado y mejora el throughput sin GPU dedicada.
- Integración en el runtime scratchy: se usa como drafter por defecto de Qwen3.8-27B (`mlx-community/Qwen3.8-27B-4bit`), de modo que cualquier aplicación construida sobre scratchy obtiene la aceleración sin cambios de código.
- Evaluación de decodificación especulativa en investigación: el repositorio permite reproducir byte a byte conversiones conocidas (mlx-community/Qwen3.6-35B-A3B-DFlash2-4bit) y comparar tensores frente a otras conversiones (seabit-ai/Qwen3.8-27B-DFlash2-4bit), lo que sirve para validar pipelines de cuantización.
- Despliegue en entornos con memoria limitada: al mantener en BF16 solo normas, kernels base y codebooks, el grueso de las proyecciones queda en 4 bits, lo que reduce la huella del borrador frente a una conversión completa en BF16.
- Generación de código o texto largo en local: al acelerar la decodificación del modelo objetivo, escenarios de autocompletado o redacción extensa en Mac se benefician de menor tiempo de respuesta por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada para el drafter: el repositorio ocupa 2,5 GB en disco en cuantización 4-bit; la memoria en ejecución será del mismo orden, aunque no se ha publicado una cifra exacta.
- Requisito adicional: el modelo objetivo Qwen3.8-27B cuantizado (por ejemplo, `mlx-community/Qwen3.8-27B-4bit`) debe cargarse también, con su propio consumo de memoria; el drafter no funciona solo.
- GPU recomendadas: Apple Silicon con MLX (chips de la serie M). No se indica compatibilidad con GPU NVIDIA ni con CUDA.
- Cabe en equipos consumer Apple Silicon si la memoria unificada permite alojar simultáneamente el modelo objetivo y el drafter; no se dispone de cifras oficiales de memoria mínima.
- Opciones de despliegue: librería MLX y runtime scratchy (https://github.com/AI-native-Systems-Research/scratchy). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el propósito del drafter es reducir la latencia de decodificación del modelo objetivo, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Tamano del repo | Licencia | Notas |
|---|---|---|---|---|---|
| scratchery/Qwen3.8-27B-DFlash2-4bit | Drafter DFlash2 para Qwen3.8-27B | MLX afin 4-bit, group size 64; codebooks en BF16 | 2,5 GB | Apache-2.0 | Conversion verificada frente a seabit-ai; 173 tensores |
| seabit-ai/Qwen3.8-27B-DFlash2-4bit | Drafter DFlash2 para Qwen3.8-27B | MLX 4-bit (via `mlx_vlm.convert`) | No disponible | No disponible | Cuantiza tambien los dos codebooks del selector; 173 tensores compartidos identicos |
| incoai/Qwen3.8-27B-DFlash2 | Drafter DFlash2 original (BF16) | BF16 | No disponible | Apache-2.0 | Modelo fuente de ambas conversiones |
| mlx-community/Qwen3.6-35B-A3B-DFlash2-4bit | Drafter DFlash2 para Qwen3.6-35B-A3B | MLX 4-bit | No disponible | No disponible | Reproducido byte a byte por el mismo script (208 tensores) |

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: no puede generar texto por sí solo y depende del embedding y la lm_head de Qwen3.8-27B.
- Requiere cargar el modelo objetivo en memoria; el consumo total es la suma de ambos.
- Solo es ejecutable con MLX en Apple Silicon y con el runtime scratchy; no hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- No se han publicado benchmarks, métricas de latencia ni tasas de aceptación del drafter.
- Los idiomas soportados no están documentados en esta ficha; dependen del modelo objetivo.
- La licencia Apache-2.0 permite uso comercial, pero el trabajo original es de incoai y este repositorio solo realiza la conversión; conviene conservar la atribución.
- Al ser una conversión de cuantización, cualquier divergencia numérica frente al checkpoint BF16 original puede afectar a la tasa de aceptación de la decodificación especulativa, aunque el autor verifica la identidad de tensores frente a otras conversiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scratchery/Qwen3.8-27B-DFlash2-4bit
- Modelo base: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2 (revisión `015e795645c74b1a0eeef3b570031fb62e769bc5`)
- Conversión alternativa: https://huggingface.co/seabit-ai/Qwen3.8-27B-DFlash2-4bit
- Conversión de referencia reproducida: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-DFlash2-4bit
- Runtime scratchy: https://github.com/AI-native-Systems-Research/scratchy
- Modelo objetivo recomendado: `mlx-community/Qwen3.8-27B-4bit` (referenciado en la model card; sin URL directa en la información disponible)
