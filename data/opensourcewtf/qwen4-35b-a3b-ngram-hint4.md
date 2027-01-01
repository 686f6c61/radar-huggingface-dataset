# OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4

## Resumen

Qwen4-35B-A3B-NGRAM-HINT4 es una tabla de embeddings n-gram por capa (PLE, Per-Layer Embedding) cuantizada, publicada por el usuario OpensourceWTF como componente auxiliar de su familia de paquetes de pesos comprimidos `HINT*-P4` derivados de Qwen/Qwen4-35B-A3B. No es un modelo de lenguaje completo: es un artefacto de 12,16 GB en disco que contiene 160.003.584 filas de 128 valores, cada una empaquetada en 76 bytes mediante el formato HINT4 (`L4G16M8-B128F-V2`), con una tasa efectiva de 4,750 bits por valor.

El objetivo del artefacto es servir de tabla compartida para todos los paquetes `HINT*-P4` del modelo base (HINT8-E6-P4, HINT8-E5-P4, HINT8-E4-P4, HINT6-E4-P4, HINT5-E3-P4 y HINT4-E2-P4). En lugar de duplicar la tabla en cada paquete, se descarga una vez y el motor Quicksilver `qwen4` la lee bajo demanda desde SSD mediante mmap/pread, con una pequeña caché de filas calientes en memoria.

La relevancia técnica está en el formato HINT: en vez de descomprimir a fp16 o bf16, decodifica códigos de 4 bits por grupo directamente a int8 usando aritmética IEEE-754 sobre half-bits, sin tablas de búsqueda en memoria compartida (0 bytes de SMEM LUT). Esto encaja con los tensor cores int8 nativos de Metal 4 en Apple Silicon (NAX) y reduce la presión de registros y staging. El proyecto está orientado al ecosistema Apple Silicon/Metal y, según la model card, ningún motor publicado soporta aún estos paquetes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tabla de embeddings n-gram por capa (PLE); no es un modelo de lenguaje completo |
| Parámetros totales | 12.160.272.384 (metadatos del Hub); 160.003.584 filas × 128 valores |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base y del paquete de pesos) |
| Tipos de cuantización | HINT4, formato `L4G16M8-B128F-V2`; 4,750 bits/valor; 76 bytes/fila |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (8 archivos, 128 shards); 12,16 GB en disco (11,33 GiB) |

## Arquitectura y entrenamiento

El artefacto no es una red neuronal entrenada de nuevo, sino una tabla de embeddings cuantizada. Cada fila contiene 128 valores empaquetados en 76 bytes: 64 bytes de códigos de 4 bits (dos por byte, nibble bajo par y nibble alto impar), 8 bytes de selectores u8 (uno por grupo de 16 valores) y 4 bytes de escala f32 por fila. El formato se denomina `L4G16M8-B128F-V2`, sin tabla de búsqueda y sin rotación.

La decodificación a int8 se realiza sin LUT: a partir del código de 4 bits `c` se construye un half IEEE-754 con `bits16 = ((c & 7) * 384 + 192) | ((c & 8) << 12)`, y con el selector `sel = byte[64 + g]` (`m = sel & 15`, `k = sel >> 4`) se calculan `s = (m + 13) * 0x1.0f06b0p+14` y `d = fma(k, 2 * 0x1.4a1c1ep+0, -15 * 0x1.4a1c1ep+0)`, obteniendo `q = int8(rint(fma(h, s, d)))` y finalmente `bf16_rne(row_scale * q)`. La tabla de fórmulas es `halfbits-s384-o192-ns16-nd16-b13-d18-abs` (16s × 16d half-bits IEEE).

La cuantización se realizó con GPTQ sobre la gramática de la proyección PLE `[Wk; Wv]` balanceada, según el comando `tools/quantize/quantize_ple_ngram.py --format hint4v2 --gram balanced`. No se dispone de información sobre datos de entrenamiento, tokens procesados, composición del dataset ni fases de RLHF/DPO, porque el modelo base Qwen/Qwen4-35B-A3B no se describe en la información proporcionada.

## Capacidades

- Almacenamiento y streaming de embeddings n-gram por capa para el modelo base Qwen4-35B-A3B.
- Decodificación determinista con 0 ULP a int8 sin tabla de búsqueda en memoria compartida.
- Lectura bajo demanda desde SSD con mmap/pread y caché de filas calientes.
- Compartición de una única tabla entre seis paquetes de pesos `HINT*-P4` distintos.
- Orientación a Apple Silicon con Metal 4 y tensor cores int8 nativos (NAX).
- Generación de texto, razonamiento, código, matemáticas, visión, tool calling o agentes: no disponible (el artefacto es una tabla de embeddings, no un modelo que invoque directamente estas capacidades; dependen del modelo base y de los paquetes asociados).

## Casos de uso

- Despliegue de Qwen4-35B-A3B en Apple Silicon: la tabla se sitúa junto a un paquete `HINT*-P4` (por ejemplo `HINT4-E2-P4`, 14,2 GiB) y el motor Quicksilver `qwen4` lee las filas PLE desde SSD, permitiendo ejecutar el modelo en máquinas de 24-32 GB de memoria unificada con contexto de 16K-32K.
- Servidores con memoria unificada limitada: al mantener la tabla de 11,33 GiB en disco y solo una caché de filas calientes en RAM, se liberan varios GB de memoria unificada para pesos enrutados, estado KV/GDN y drafter DFlash2.
- Ahorro de espacio en disco: descargar la tabla una sola vez y compartirla entre seis variantes de pesos evita duplicar 11,33 GiB por paquete, lo que supone decenas de GB ahorrados en una biblioteca local de modelos.
- Evaluación comparativa de niveles de cuantización: al usar la misma tabla, las diferencias entre `HINT8-E6-P4` y `HINT4-E2-P4` en tareas de generación de texto, código o razonamiento son atribuibles solo a los pesos del tronco/expertos y no a la tabla PLE.
- Integración en pipelines de investigación sobre cuantización int8: el formato `L4G16M8-B128F-V2` con decodificación IEEE-754 half-bits permite reproducir exactamente la reconstrucción (0 ULP) y comparar contra alternativas como fp16 o bf16 en consumo de ancho de banda de SSD.
- Prototipado de motores de inferencia: documenta un caso de referencia de streaming de embeddings de 160 M filas con 4,75 bits/valor y 12,16 GB en disco, útil para validar implementaciones de mmap/pread, caché de filas y kernels Metal int8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: 11,33 GiB (12,16 GB) en disco para la tabla, más el tamaño del paquete de pesos asociado (entre 14,2 GiB y 29,7 GiB según el paquete).
- La tabla puede residir en SSD con lectura bajo demanda (mmap/pread) o cargarse completa en memoria si hay margen.
- Estimaciones de memoria unificada en Apple Silicon (M5 / Metal 4, una solicitud concurrente, incluido KV/GDN, estado de reutilización de prompt y drafter DFlash2), calculadas a partir de los tamaños de checkpoint y no medidas en todos los tamaños de máquina:
  - `HINT4-E2-P4` (14,2 GiB): no cabe en 16 GB; 24 GB con 32K de contexto y tabla en SSD; 32 GB con 32K y tabla en memoria (chunk de prefill reducido); 36 GB o más con 32K y tabla en memoria.
  - `HINT5-E3-P4` (17,8 GiB): no cabe en 16 GB; 24 GB con 16K y tabla en SSD; 32 GB con 32K y tabla en SSD; 36 GB con 32K y tabla en memoria (chunk de prefill reducido); 48 GB o más con 32K y tabla en memoria.
  - `HINT6-E4-P4` (21,8 GiB) y `HINT8-E4-P4` (22,2 GiB): no caben en 16 ni 24 GB; 32 GB con 32K y tabla en SSD; 36 GB con 32K y tabla en SSD; 48 GB o más con 32K y tabla en memoria.
  - `HINT8-E5-P4` (25,9 GiB): no cabe en 16 ni 24 GB; 32 GB con 16K y tabla en SSD; 36 GB con 32K y tabla en SSD; 48 GB con 32K y tabla en memoria (chunk de prefill reducido); 64 GB o más con 32K y tabla en memoria.
  - `HINT8-E6-P4` (29,7 GiB): no cabe en 16, 24 ni 32 GB; 36 GB con 16K y tabla en SSD; 48 GB con 32K y tabla en SSD; 64 GB o más con 32K y tabla en memoria.
- En los casos de 16K en 32 GB, los tres paquetes indicados superan el límite de GPU en menos de 0,5 GiB a 32K de contexto.
- Opciones de despliegue: motor Quicksilver `qwen4` (no publicado todavía); no hay soporte conocido en vLLM, llama.cpp, Ollama ni TGI.
- GPU recomendadas: Apple Silicon de serie M5 con Metal 4 para el camino int8 nativo; GPUs NVIDIA (A100, H100, RTX 4090) no están documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado alternativas directamente comparables en la información proporcionada: se trata de una tabla de embeddings PLE cuantizada específica de Qwen4-35B-A3B, no de un modelo de lenguaje.

| Modelo | Tipo | Parámetros | Contexto | Licencia |
|---|---|---|---|---|
| OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4 | Tabla PLE cuantizada HINT4 | 12.160.272.384 (160 M filas × 128) | No aplica | Apache-2.0 |
| OpensourceWTF/Qwen4-35B-A3B-HINT*-P4 (6 paquetes) | Paquetes de pesos del modelo base | No disponible | No disponible | Apache-2.0 |
| Qwen/Qwen4-35B-A3B | Modelo base | 35B totales, 3B activos (según el nombre) | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo utilizable por sí solo: requiere un paquete `HINT*-P4` compatible y el motor Quicksilver `qwen4`.
- Según la model card, ningún motor publicado ejecuta aún estos paquetes; el soporte está en preparación para una futura versión de `qwen4`.
- Las cifras de memoria en Apple Silicon son estimaciones calculadas a partir de los tamaños de checkpoint y del plan de memoria del motor, no mediciones reales en todas las máquinas.
- En configuraciones de 16 GB la tabla no cabe en ninguno de los seis paquetes; en 32 GB con contexto de 32K algunos paquetes superan el límite en menos de 0,5 GiB y requieren `--context 16384`.
- El almacenamiento debe tener ancho de banda suficiente para el streaming de filas PLE desde SSD; un SSD lento puede degradar la latencia de prefill.
- El repositorio no tiene modelo base declarado en la ficha más allá de Qwen/Qwen4-35B-A3B; no se dispone de información sobre idiomas soportados, sesgos, alucinación ni restricciones de uso comercial adicionales a Apache-2.0.
- La decodificación HINT4 a int8 introduce cuantización agresiva (4,75 bits/valor), por lo que la fidelidad de los embeddings PLE frente a la versión bf16 no está cuantificada en la información disponible.
- Las etiquetas think de la model card no se mencionan; si el modelo base las usa internamente, esta tabla no las procesa.

## Enlaces

- Repositorio de la tabla: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4
- Paquete HINT8-E6-P4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E6-P4
- Paquete HINT8-E5-P4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E5-P4
- Paquete HINT8-E4-P4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E4-P4
- Paquete HINT6-E4-P4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT6-E4-P4
- Paquete HINT5-E3-P4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT5-E3-P4
- Paquete HINT4-E2-P4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4-E2-P4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Papers, blogs, repositorios y demos adicionales: no disponibles
