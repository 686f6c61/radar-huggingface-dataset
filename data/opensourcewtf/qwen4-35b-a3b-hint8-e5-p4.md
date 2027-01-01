# OpensourceWTF/Qwen4-35B-A3B-HINT8-E5-P4

## Resumen

`Qwen4-35B-A3B-HINT8-E5-P4` es una cuantificación de precisión mixta del modelo MoE `Qwen/Qwen4-35B-A3B`, publicada por el usuario OpensourceWTF. El paquete combina tres niveles de cuantización HINT: tronco en 8 bits (`HINT8`, 8,125 bits por peso), expertos enrutados en 5 bits (`HINT5`, 5,625 bits por peso) y una tabla de n-gramas PLE en 4 bits (`HINT4`) que se carga desde disco de forma compartida. El resultado es un pack de 27,83 GB (23 ficheros `.safetensors`) que, junto a la tabla PLE de 12,16 GB, suma 39,99 GB en disco.

La propuesta técnica de HINT es usar `int8` con rotación Hadamard de 256 puntos (esquema `I8-H256-B256F`) como sustrato de cómputo universal, decodificando pesos sub-8-bit en línea hacia `int8` en lugar de hacia `fp16`/`bf16`. Esto permite aprovechar las tensor cores `int8` de Metal 4 (NAX) en Apple Silicon y reducir a la mitad los bytes de staging en el bucle K. El pack está orientado a Metal y al runtime Quicksilver (`qpk` / `qsrv` / `qwen4`).

Es relevante porque muestra una vía de despliegue de un MoE de 35B parámetros totales con 3B activos en hardware consumer de Apple, con streaming de expertos desde SSD sin transposición en tiempo de carga y con métricas de calidad auditadas bit a bit contra kernels de referencia. La licencia Apache 2.0 y el base model Qwen4-35B-A3B lo hacen utilizable comercialmente, aunque el soporte depende del ecosistema Quicksilver/Metal 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según modelo base Qwen4-35B-A3B; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | 3B (según nomenclatura del modelo base; recuento sin verificar) |
| Longitud de contexto | 8.192 tokens (contexto usado en la evaluación de WikiText-2; no se declara el máximo oficial) |
| Tipos de cuantizacion | HINT8 en tronco (8,125 bpw), HINT5 en expertos enrutados (5,625 bpw), HINT4 en tabla PLE (4 bpw), decodificación a `int8` con rotación Hadamard H256 y bloques de 256 pesos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (23 ficheros, 27,83 GB / 25,92 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen4-35B-A3B`, un MoE del que esta ficha no dispone de detalles de entrenamiento (tokens vistos, composición del dataset y si hubo RLHF/DPO: no disponible). Lo que documenta esta publicación es la cuantización posterior: el tronco (atención, GDN, expertos compartidos y `lm_head`) se cuantiza con `HINT8` (`I8-H256-B256F`), los expertos enrutados con `HINT5` (`L5G16M8-H256-B256F-V2`, con packing 4+1 en plano de 256 bytes, calibración GPTQ + LDLQ + CD y una fórmula de medios bits Gaussiana sin LUT) y la tabla PLE de n-gramas se mantiene como tabla compartida `HINT4` de 76 bytes por fila (11,33 GiB en disco) que se sirve por streaming desde SSD.

Las innovaciones técnicas declaradas son: rotación Hadamard de 256 puntos por bloque para convertir valores atípicos en bloques casi gaussianos compartiendo una única escala `f32` por bloque; síntesis de niveles cuantizados a partir de aritmética de bits IEEE-754 `half` (`fma` + `rint`) sin tablas en memoria compartida; y verificación bit-exacta (paridad FMA `f64` frente a `f32` con 0 ULP) que permite auditar la calidad sobre los kernels de referencia `HINT8`. El eje de expertos `E` queda en la dimensión 0 con cortes alineados a página (640/64/16 KiB para `down_proj`, 1.280/128/32 KiB para `gate_up_proj`), lo que evita transposiciones en tiempo de carga.

## Capacidades

- Generación de texto autoregresiva, razonamiento, código y matemáticas (capacidades heredadas del modelo base; evaluación específica en esta ficha solo disponible para GPQA Diamond y perplejidad).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Razonamiento de opción múltiple en ciencia evaluado en GPQA Diamond (170/198, 85,86 %).
- Decodificación determinista bit-exacta a `int8` sobre kernels HINT de referencia.
- Streaming de expertos y tabla PLE desde SSD sin transposición previa.

## Casos de uso

- **Inferencia local en Apple Silicon:** desplegar un MoE de 35B (3B activos) en un Mac con NPU/GPU Metal 4 mediante Quicksilver, cargando los expertos desde SSD con cortes alineados a página y sin transposición en tiempo de carga. Es adecuado porque el pack reduce el tronco a 8 bits y los expertos a 5 bits, y el streaming evita mantener todo residente en memoria unificada.
- **Evaluación de calidad de cuantizaciones en investigación:** comparar `HINT8-E5-P4` frente a `HINT8-E6-P4` o `HINT8-E4-P4` midiendo KLD y top-1 en WikiText-2 con ventanas de 8.191 tokens, aprovechando la paridad bit-exacta frente a los kernels `HINT8` para reproducir logits.
- **Generación de código asistida en escritorio:** usar el modelo como backend local de un editor o CLI, con contexto de 8.192 tokens; adecuado por su tamaño activo de 3B, que reduce el coste de听说 por token frente a un dense equivalente, siempre que el runtime Quicksilver esté disponible.
- **Prototipado de atención en ciencia (GPQA):** aprovechar su 85,86 % en GPQA Diamond (170/198, IC 95 % 80,99 %–90,72 %) en pipelines de evaluación académica offline sin depender de APIs de terceros.
- **Servicios de inferencia con memoria unificada limitada:** escenarios donde un dense de 35B en 8 bits no cabe; el MoE con expertos en 5 bits y streaming de tabla PLE permite operar con 27,83 GB de pesos y 12,16 GB de tabla compartida repartibles entre modelo tamaño memoria y tamaño SSD.
- **Reproducción de resultados de benchmarks:** el pack documenta configuración de muestreo (temperatura 1,0, top_p 0,95, top_k 20, límite de 65.536 tokens de salida) y ventanas de evaluación, lo que facilita replicar resultados con un mismo prompt y semilla en entornos controlados.

## Benchmarks y rendimiento

Los resultados disponibles proceden de la model card del autor, medidos en Apple M5 Ultra con la base BF16 `Qwen4-35B-A3B` servida en `oMLX 0.8.5` (perplejidad base 6,7305), 36 ventanas × 8.191 tokens = 294.876 posiciones evaluadas en WikiText-2 y 198 preguntas de GPQA Diamond.

| Pack | Tamaño total (GB) | KLD media (± SE) | Same Top-1 (± SE) | Ratio PPL (± SE) | GPQA Diamond (k/198, %) |
|---|---|---|---|---|---|
| HINT8-E6-P4 | 44,02 (31,86 + 12,16 PLE) | 0,025637 (± 0,000618) | 93,571 % (± 0,109 %) | 0,999207 (± 0,000562) | 173 / 198 (87,37 %) |
| **HINT8-E5-P4 (este pack)** | **39,99 (27,83 + 12,16 PLE)** | **0,027432 (± 0,000648)** | **93,407 % (± 0,115 %)** | **0,999860 (± 0,000547)** | **170 / 198 (85,86 %)** |
| HINT8-E4-P4 | 35,97 (23,81 + 12,16 PLE) | 0,035070 (± 0,000776) | 92,597 % (± 0,123 %) | 1,000089 (± 0,000609) | 166 / 198 (83,84 %) |

El autor reporta, además, una reducción de KLD del 48–54 % frente a `oQ4e` (`-52,3 %` en `sel-rp`, `-54,0 %` en `sel-code` y `-47,7 %` en `wikitext-2`) y del 22–29 % frente a `HINT8-E4-P4`. La información disponible se corta antes de detallar los resultados del resto de packs (`HINT6-E4-P4` en adelante) y no incluye MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 27,83 GB de pesos más 12,16 GB de tabla PLE si se carga completa; la tabla PLE puede servir por streaming desde SSD, por lo que el requisito residente aproximado es el de los 27,83 GB de pesos más buffers de activación y de contexto (no cuantificados en la información disponible).
- El tamaño del repo es de 27,8 GB (27,83 GB decimales, 25,92 GiB en disco según el autor), y el conjunto completo con la tabla PLE ocupa 39,99 GB.
- GPU recomendadas: Apple Silicon con Metal 4 (NAX) —el autor menciona Apple M5 Ultra como plataforma de referencia—. No se documentan GPU NVIDIA (A100, H100, RTX 4090) como objetivo de este pack.
- Cabe en consumer GPU de sobremesa: no disponible; la inferencia documentada es con Metal 4 en Apple Silicon.
- Opciones de despliegue: runtime Quicksilver (`qpk` / `qsrv` / `qwen4`) sobre Metal 4 (NAX); los kernels de referencia son los `HINT8`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond | Licencia | Tamaño en disco |
|---|---|---|---|---|---|
| HINT8-E5-P4 (este pack) | 35B totales / 3B activos (sin verificar) | 8.192 (en evaluación; máximo no disponible) | 170/198 (85,86 %) | Apache 2.0 | 27,83 GB (+ 12,16 GB PLE) |
| HINT8-E6-P4 | 35B totales / 3B activos (sin verificar) | 8.192 (en evaluación) | 173/198 (87,37 %) | Apache 2.0 | 31,86 GB (+ 12,16 GB PLE) |
| HINT8-E4-P4 | 35B totales / 3B activos (sin verificar) | 8.192 (en evaluación) | 166/198 (83,84 %) | Apache 2.0 | 23,81 GB (+ 12,16 GB PLE) |
| oQ4e `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | 35B totales / 3B activos (sin verificar) | No disponible | No disponible | No disponible | 35,22 GB (incluye su propia tabla n-grama) |

No se dispone de comparativas oficiales frente a modelos densos de tamaño similar ni a otros MoE cuantizados aparte de los packs de la misma familia HINT.

## Limitaciones y advertencias

- **Dependencia de hardware:** los kernels HINT8 y el runtime Quicksilver están orientados a Metal 4 (NAX) en Apple Silicon; fuera de esa plataforma no se documenta funcionamiento.
- **Calidad ligeramente inferior a HINT8-E6-P4:** el pack sacrifica 3 preguntas de GPQA (170 frente a 173) y aumenta la KLD (0,027432 frente a 0,025637) a cambio de 4,03 GB menos de pesos; para tareas sensibles puede ser preferible el pack E6.
- **Alucinaciones:** no se reportan análisis específicos de alucinación; como todo modelo de lenguaje de 35B, existe riesgo en dominios fuera de entrenamiento.
- **Idiomas:** la información proporcionada no declara cobertura idiomática, por lo que no se puede asegurar rendimiento en castellano ni en otros idiomas distintos de inglés.
- **Cuantización agresiva en expertos:** 5 bits (HINT5) introduce error frente a 8 bits; la evaluación de calidad disponible se limita a WikiText-2, GPQA Diamond y KLD, no a HumanEval ni MMLU.
- **Tabla PLE externa:** requiere descargar por separado `OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4` (12,16 GB) y gestionar streaming desde SSD; sin ella el modelo no opera en condiciones nominales.
- **Licencia Apache 2.0:** permite uso comercial, pero conviene revisar las condiciones del modelo base `Qwen/Qwen4-35B-A3B` (no disponibles en esta información) por si imponen restricciones adicionales.
- **Recuento de parámetros sin verificar:** las cifras de 35B y 3B proceden de la nomenclatura y no de un recuento verificado de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E5-P4
- Tabla PLE compartida: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4
- Pack HINT8-E6-P4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E6-P4
- Pack HINT8-E4-P4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E4-P4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Comparativa oQ4e: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
