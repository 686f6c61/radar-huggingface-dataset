# OpensourceWTF/Qwen4-35B-A3B-HINT8-E5-P4

## Resumen

Qwen4-35B-A3B-HINT8-E5-P4 es un empaquetado de pesos cuantizados del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario OpensourceWTF, orientado a la familia de motores Quicksilver sobre Apple Silicon con Metal 4 (NAX). Se trata de una cuantizacion HINT "table-free" mixta: el tronco (atencion, GDN, expertos compartidos y `lm_head`) en HINT8 de 8 bits, los expertos enrutados en HINT5 (5 bits) y una tabla de n-gramas PLE HINT4 externa, transmitida desde SSD.

El modelo base es un MoE de Qwen, segun la nomenclatura 35B totales y A3B activos, del que este paquete no publica ficha tecnica propia. El pack pesa 25,92 GiB (27,83 GB) repartidos en 23 ficheros `.safetensors` y requiere otros 11,33 GiB (12,16 GB) para la tabla PLE compartida `Qwen4-35B-A3B-NGRAM-HINT4`, totalizando 37,25 GiB en disco.

Su relevancia es limitada y muy experimental: a fecha de creacion del repositorio, ningun motor publicado ejecuta este pack, la model card marca los benchmarks end-to-end como pendientes y el repositorio tiene 0 descargas y 0 likes. Su interes es tecnico: documenta una estrategia de cuantizacion que usa int8 con rotacion Hadamard de 256 puntos como sustrato de computo, decodificando pesos sub-8-bit inline hacia int8 con niveles gaussianos sintetizados por aritmetica IEEE-754, sin LUT en memoria compartida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE del modelo base Qwen4-35B-A3B (transformer con atencion, GDN y expertos enrutados); arquitectura exacta no disponible |
| Parametros totales | 35B declarados por el nombre del modelo base (recuento no verificado; no inferir tamano de pesos a partir de el) |
| Parametros activos | 3B declarados por el nombre del modelo base ("A3B"); dato no verificado |
| Longitud de contexto | no disponible (las evaluaciones de calidad usan ventanas de 8.192 tokens, sin que eso confirme el contexto maximo del modelo) |
| Tipos de cuantizacion | HINT8 (I8-H256-B256F, 8,125 bpw) en tronco; HINT5 (L5G16M8-H256-B256F-V2, 5,625 bpw) en expertos enrutados; HINT4 (76 B/fila) en la tabla PLE de n-gramas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (23 ficheros), mas tabla PLE HINT4 en repositorio separado |

## Arquitectura y entrenamiento

El pack no entrena un modelo nuevo: cuantiza Qwen/Qwen4-35B-A3B. HINT aplica una rotacion Hadamard de 256 puntos sobre cada bloque de 256 pesos para distribuir pesos atipicos de forma casi gaussiana y compartir una unica escala `f32` por bloque con clipping minimo. En lugar de mantener tablas de busqueda por grupo en memoria compartida, sintetiza niveles int8 casi gaussianos mediante aritmetica de bits IEEE-754 sobre `half` (`fma` + `rint`). La decodificacion es determinista, con paridad FMA f64/f32 de 0 ULP, lo que permite auditar la calidad sobre los kernels de referencia HINT8.

Los expertos enrutados se cuantizan con GPTQ, LDLQ y CD, con formula de medios bits `G16 16s x 16d` y empaquetado `b256-plane` 4+1. El eje de expertos `E` se mantiene en la dimension 0 con cortes alineados a paginas (640/64/16 KiB en `down_proj`; 1.280/128/32 KiB en `gate_up_proj`) para permitir streaming directo desde SSD sin transposicion en carga. La tabla PLE de n-gramas en HINT4 se comparte y se transmite desde disco. No hay informacion sobre datos de entrenamiento, composicion del dataset, RLHF ni DPO; corresponderian al modelo base.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B; no hay detalle adicional en la informacion disponible.
- La model card no documenta capacidades de codigo, matematicas, vision, audio ni modo de razonamiento para este pack.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingue: no disponible.
- Capacidad especifica del pack: carga con streaming de expertos desde SSD y alineacion de paginas para ejecucion con memoria reducida en Apple Silicon.

## Casos de uso

- Inferencia local en Apple Silicon con memoria unificada limitada: el pack descarga solo los expertos necesarios mediante slices alineados a pagina en SSD, de modo que el espacio residente puede ser mucho menor que los 25,92 GiB del paquete. Es adecuado porque los expertos estan dispuestos con el eje `E` en dimension 0 y sin transposicion al cargar.
- Investigacion sobre cuantizacion sub-8-bit sobre sustrato int8: los benchmarks KLD por corpus permiten comparar HINT5 frente a HINT6, HINT4 y `oQ4e` con ventanas de 8.192 tokens. Es util para equipos que estudian rotacion Hadamard y niveles sintetizados sin LUT.
- Evaluacion de kernels Metal 4 (NAX): el pack esta disenado para MMA int8 nativo, por lo que sirve para validar rutas de multiplicacion int8 x int8 y el ahorro de staging frente a fp16/bf16.
- Prototipado de decodificacion especulativa: la model card contempla una armadura con `DFlash2` como drafter y mide la tasa de aciertos de spec-decode como metrica pendiente; el pack es el sujeto de ese experimento.
- Auditoria bit-exacta de pesos: la decodificacion determinista con paridad de 0 ULP permite verificar tensores int8 resultantes frente a la referencia HINT8, util en pipelines de control de calidad de cuantizaciones.
- -despliegue de demostracion con Quicksilver (`qpk`/`qsrv`): solo cuando exista una version del motor `quicksilver-ai/qwen4` con soporte de kernels HINT5; a dia de hoy no es un caso de produccion viable.

## Benchmarks y rendimiento

Calidad, medida como KLD top-1 sobre 36 ventanas x 8.192 tokens (294.876 posiciones evaluadas), con la tabla PLE HINT4 activa. `sel-rp` y `sel-code` se evaluan contra logits `f32` de referencia con oMLX 0.8.5; `wikitext-2` contra logits `bf16`:

| Pack | Tronco / expertos (bpw) | `sel-rp` KLD (top-1) | `sel-code` KLD (top-1) | `wikitext-2` KLD (top-1) |
|---|---:|---:|---:|---:|
| `HINT8-E6-P4` | 8,125 / 6,625 | 0,019731 (94,21 %) | 0,026003 (96,54 %) | 0,025637 (93,57 %) |
| `HINT8-E5-P4` (este pack) | 8,125 / 5,625 | 0,021908 (94,00 %) | 0,029013 (96,35 %) | 0,027432 (93,41 %) |
| `HINT8-E4-P4` | 8,125 / 4,625 | 0,029105 (93,09 %) | 0,040650 (95,73 %) | 0,035070 (92,60 %) |
| `HINT6-E4-P4` | 6,625 / 4,625 | 0,029752 (93,01 %) | 0,041537 (95,67 %) | 0,035867 (92,53 %) |
| `HINT5-E3-P4` | 5,625 / 3,625 | 0,059360 (90,38 %) | 0,087456 (93,78 %) | 0,068421 (89,72 %) |
| `HINT4-E2-P4` | 4,625 / 2,750 | 0,140332 (85,28 %) | 0,188073 (90,76 %) | 0,161626 (84,21 %) |
| `HINT4L` (SMEM LUT) | 8,125 / 4,375 | 0,033528 (92,70 %) | 0,047800 (95,37 %) | 0,040220 (92,15 %) |
| `oQ4e` (referencia) | ~4,5 | 0,045916 (91,31 %) | 0,063035 (94,66 %) | 0,052450 (90,82 %) |

Segun el autor, este pack reduce el KLD un 52,3 % en `sel-rp`, un 54,0 % en `sel-code` y un 47,7 % en `wikitext-2` frente a `oQ4e`, y un 22-29 % frente a `HINT8-E4-P4`.

Rendimiento end-to-end (`qsrv` + `qwen4`, Apple M5 Ultra, con y sin drafter `DFlash2`): prefill tok/s, decode tok/s, TTFT, tiempo de pared, tasa de aciertos de decodificacion especulativa y memoria pico aparecen como "Pending" en la model card. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria en disco: 25,92 GiB (27,83 GB) para el pack en 23 safetensors; 11,33 GiB adicionales para la tabla PLE `Qwen4-35B-A3B-NGRAM-HINT4`. Total 37,25 GiB.
- Memoria residente no disponible: la model card no publica cifra de VRAM ni de memoria unificada pico; el diseno de streaming de expertos sugiere un residente inferior al tamano en disco, pero no se indica cuanto.
- GPU recomendadas: Apple Silicon con Metal 4 (NAX), con Apple M5 Ultra como armadura de referencia en la model card. No se documentan GPUs NVIDIA, AMD ni consumer de otra familia.
- Compatibilidad con consumer GPU: no disponible; el pack esta segmentado para Metal sobre Apple Silicon.
- Despliegue: motor Quicksilver (`qpk install github:quicksilver-ai/qwen4`, binarios `qpk`, `qsrv`, `qwen4`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: pendientes de medicion segun el autor.
- Advertencia: no hay ninguna version publicada del motor que ejecute este pack.

## Comparativa con modelos similares

No hay informacion suficiente para comparar contra modelos externos; la unica comparacion disponible es interna, dentro de la familia HINT del propio autor sobre Qwen4-35B-A3B:

| Variante | Tronco / expertos (bpw) | `sel-rp` KLD | `wikitext-2` KLD | Estado |
|---|---:|---:|---:|---|
| `HINT8-E6-P4` | 8,125 / 6,625 | 0,019731 | 0,025637 | Pack de la misma familia |
| `HINT8-E5-P4` (este pack) | 8,125 / 5,625 | 0,021908 | 0,027432 | Objeto de la ficha |
| `HINT8-E4-P4` | 8,125 / 4,625 | 0,029105 | 0,035070 | Enlazado en la model card |
| `oQ4e` | ~4,5 | 0,045916 | 0,052450 | Referencia de cuantizacion |

Comparativa con modelos de la misma categoria (MoE de ~35B con ~3B activos, licencia Apache 2.0, disponibilidad publica): no disponible.

## Limitaciones y advertencias

- No existe ningun motor publicado que ejecute este pack; la instalacion solo funcionara cuando salga una version de `quicksilver-ai/qwen4` con kernels HINT5.
- La model card califica explicitamente los benchmarks end-to-end como pendientes: no hay datos de latencia, throughput ni memoria pico.
- La tabla PLE HINT4 es obligatoria y vive en otro repositorio; sin los 11,33 GiB adicionales el pack no se puede ejecutar en su configuracion prevista.
- Recuento de parametros no verificado: no se debe inferir tamano de pesos ni VRAM a partir de "35B" o "A3B".
- Idiomas soportados, contexto maximo y capacidades funcionales (tool calling, vision, agentes) no estan documentados para este pack.
- Riesgo de alucinacion y sesgos: no hay evaluacion especifica para esta cuantizacion; la degradacion medida via KLD (0,021-0,029 frente a la referencia) implica una perdida de fidelidad de distribucion respecto al modelo en `f32`/`bf16`, con mayor riesgo en tareas sensibles.
- Riesgo de reproducibilidad: repositorio con 0 descargas y 0 likes, creado el 2026-12-29; el autor no publica identificacion ni procesos de revision.
- Licencia Apache 2.0, sin restricciones de uso comercial declaradas en la informacion disponible; deben respetarse igualmente las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Soporte de plataforma restringido a Apple Silicon con Metal 4; no apto para despliegue en GPU de centro de datos de otras marcas ni en CUDA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E5-P4
- Tabla PLE compartida: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4
- Pack hermano HINT8-E4-P4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E4-P4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Quicksilver (qwen4): https://github.com/quicksilver-ai/qwen4 (referenciado en la model card)
- Grafico de KLD por corpus: `./charts/hint_kld_bars_x16x9.png` (ruta relativa al repositorio)
- Grafico de precision frente a bitwidth efectivo: `./charts/hint_kld_pareto_x16x9.png` (ruta relativa al repositorio)
