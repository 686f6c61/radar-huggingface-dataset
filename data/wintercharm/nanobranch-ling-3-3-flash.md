# WinterCharm/nanobranch-ling-3.3-flash

## Resumen

NanoBranch v0.1.0 para Ling 3.3 Flash es un paquete de decodificacion especulativa basada en prediccion de ramas que acelera la inferencia de `inclusionAI/Ling-3.3-flash` sin anadir memoria de GPU ni alterar la salida del modelo. El autor es WinterCharm y el repositorio se publica bajo la libreria `nanobranch`, con licencia Apache 2.0. No es un modelo de lenguaje generativo: es un artefacto auxiliar que predice tokens candidatos para que un modelo borrador verifique y acepte en bloque.

La propuesta tecnica es un Token-Primitive Branch Predictor (TPBP) en formato propio `NBD1` v2, acompanado de un DAWG BPE canonico minimizado. Ocupa 11,36 MiB en un `mmap` de CPU y promete una latencia de consulta de 2,38 µs en p50, lo que en la practica equivale a cero VRAM adicional. La decodificacion se declara matematicamente sin perdida: salida identica bit a bit en modo greedy y rechazo exacto punto-masa en modo muestreado.

Su relevancia actual reside en la adopcion de este tipo de aceleradores en ecosistemas locales (llama.cpp, mlx-vlm, Exo) y en el propio modelo objetivo, un MoE hibrido de 564B parametros totales, 24B activos y 1M de contexto. El paquete incluye autoverificacion de vocabulario con 16 centinelas FNV-1a, lo que evita emparejamientos erroneos de tokenizer antes de empezar a redactar borradores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de prediccion de ramas para decodificacion especulativa (TPBP `NBD1` v2 + DAWG BPE canonico); modelo objetivo: MoE hibrido 63 KDA + 9 CSA |
| Parametros totales | No disponible (artefacto de 11,36 MiB en `mmap` de CPU); modelo objetivo: 564B |
| Parametros activos | No disponible; modelo objetivo: 24B, 512 expertos top-8 |
| Longitud de contexto | No disponible en el paquete; modelo objetivo: 1M |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el corpus incluye ingles, frances, aleman, espanol, italiano, portugues y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | `nanobranch-ling-3.3-flash.nbdag` (plano 2, 11,36 MiB) y `nanobranch-ling-3.3-flash.dawg.npz` (plano 1, 2,62 MiB) |

## Arquitectura y entrenamiento

El paquete se estructura en dos planos. El plano 1 es un DAWG BPE minimizado que reduce 346.173 a 74.235 nodos (factor 4,66), ocupa 2,62 MiB y mantiene una biyeccion de 5061/5061 entradas. El plano 2 es un BP-DAG en `NBD1` v2 con 128.152 portales, 306.010 nodos, 30.317 nodos compartidos y 4.210 uniones canalizadas. El lookup se realiza en C, con latencias de 2,38 µs p50 y 4,12 µs p95 sobre un M5 Max. La integracion en `llama.cpp` se activa con `-DLLAMA_NANOBRANCH=ON` y `--spec-type nanobranch,ngram-mod`; en TensorFold, con `-Dnanobranch=true` y `propose()` o `proposeTree()`.

El corpus de entrenamiento se declara estrictamente publico y sin fuga: 30.411.262 tokens (25.799.547 de entrenamiento y 4.611.715 de validacion, con cero coincidencias de 12-grama). Procede de 34.945 documentos y 111.431.689 caracteres: CPython stdlib, 27 repositorios OSS permisivos (Flask, FastAPI, Pydantic, llama.cpp, MLX, TensorFold, libuv, ripgrep, tokio, Vite, Preact, Svelte, Hono, Zod, entre otros) y siete datasets de Hugging Face bajo Apache-2.0 o MIT (s1K-1.1, Bespoke-Stratos-17k, Hermes reasoning tool use, Hermes function calling v1, NuminaMath-CoT, synthetic text to SQL y Finance Alpaca), ademas de clasicos de dominio publico y extractos de Wikipedia. Los datos de validacion con 0% de solapamiento indican hit rate de 7,25%, precision step-1 de 71,7%, 1,10 tokens aceptados por acierto, 8,01 aceptados por cada 100 tokens y precision de activacion de 91,4%.

## Capacidades

- Prediccion de tokens candidatos para decodificacion especulativa sin perdida sobre Ling 3.3 Flash.
- Modo greedy bit-identico al decodificador base; rechazo exacto punto-masa para decodificacion muestreada.
- Verificacion de seguridad de vocabulario: 16 sentinelas FNV-1a validan el tokenizer antes de emitir borradores.
- Integracion en `llama.cpp` (compilacion con flag `LLAMA_NANOBRANCH`), TensorFold (propuesta lineal y arbol de dos ramas), `mlx-vlm`, `mlx-lm` y Exo.
- Uso en CPU mediante `mmap`, con huella en L2/SLC y sin consumo de VRAM ni de ancho de banda de GPU.
- Soporte de etiquetas think (IDs 156903 y 156904) en el tokenizer validado.
- No incorpora MTP nativo: el modelo borrador companion (dspark) es un modelo independiente.

## Casos de uso

- Servido local de Ling 3.3 Flash en `llama.cpp`: activar `--spec-type nanobranch,ngram-mod` acelera la generacion greedy sin reasignar memoria de GPU, lo que permite mantener el modelo de 564B/24B activos en el mismo hardware.
- Despliegue en portatiles Apple Silicon con MLX: el pack cabe en 11,36 MiB de `mmap` y se consulta en microsegundos, adecuado para servidores o clientes con GPU unificada limitada.
- Clusters distribuidos con Exo: cada nodo necesita un unico fichero `.nbdag` y no consume VRAM, por lo que se puede replicar el mismo pack en todos los nodos sin recalibrar presupuestos de memoria.
- Entornos de produccion en TensorFold con `proposeTree()`: el arbol de dos ramas mejora la aceptacion en tareas de codigo y SQL donde la continuacion es muy predecible.
- Procesamiento de razonamiento de cadena larga: los 30M tokens de corpus incluyen s1K y NuminaMath-CoT, que alinean los portales con cadenas de pensamiento y matematicas, reduciendo borradores erroneos.
- Generacion de SQL y llamadas a herramientas: el corpus incorpora text-to-SQL, JSON y Hermes function calling, por lo que los portales `P_LEX3` y `P_LEX2` (precisions step-1 del 73,4% y 74,1%) son especialmente utiles en agentes con tool calling.
- Verificacion de integridad en pipelines de CI: `SHA256SUMS.txt` y la comprobacion de sentinelas permiten rechazar un tokenizer incompatible antes de levantar el servidor.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Hit rate (held-out, 0% solapamiento) | 7,25% |
| Precision step-1 | 71,7% |
| Tokens aceptados por acierto | 1,10 |
| Tokens aceptados por cada 100 generados | 8,01 |
| Precision de activacion (`wake_prec`) | 91,4% |
| Latencia de lookup C (M5 Max) | 2,38 µs p50 · 4,12 µs p95 |
| Aciertos y precision `P_LEX3` | 8.042 hits · 73,4% · 1,19 tokens por acierto |
| Aciertos y precision `P_HYB_MID` | 1.122 hits · 68,8% · 0,99 tokens por acierto |
| Aciertos y precision `P_HYB_LEFT` | 2.984 hits · 66,0% · 0,92 tokens por acierto |
| Aciertos y precision `P_LEX2` | 2.640 hits · 74,1% · 1,08 tokens por acierto |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores miden el predictor, no el modelo objetivo.

## Requisitos de hardware

- VRAM: cero VRAM adicional en GPU; el pack ocupa 11,36 MiB en memoria de CPU (`mmap`) y el DAWG 2,62 MiB.
- GPU recomendadas: no hay GPU especifica para el predictor; el modelo objetivo Ling 3.3 Flash (564B/24B activos) necesita hardware de gama alta, no disponible en la informacion proporcionada.
- Consumer GPU: el predictor cabe en cualquier equipo; el modelo objetivo no cabe en consumer GPU de un solo dispositivo segun sus datos de tamano.
- Despliegue: `llama.cpp` con `-DLLAMA_NANOBRANCH=ON`, TensorFold con `-Dnanobranch=true`, `mlx-vlm`, `mlx-lm` y Exo.
- Latencia: lookup de 2,38 µs p50 y 4,12 µs p95 en Apple M5 Max; throughput de extremo a extremo no disponible.

## Comparativa con modelos similares

| Paquete | Modelo objetivo | Tamano del pack | Licencia | Disponibilidad |
|---|---|---|---|---|
| `WinterCharm/nanobranch-ling-3.3-flash` | inclusionAI/Ling-3.3-flash | 11,36 MiB (`nbdag`) + 2,62 MiB (`npz`) | Apache 2.0 | Hugging Face |
| `WinterCharm/nanobranch-qwen38-qwen4` | Qwen3.8-Flash-Next / Qwen4 | No disponible | No disponible | Hugging Face |
| `WinterCharm/nanobranch-glm53-flash` | GLM-5.3-Flash | No disponible | No disponible | Hugging Face |
| `WinterCharm/nanobranch-deepseek-v4.1-flash-1214` | DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | Hugging Face |
| `WinterCharm/nanobranch-mistral5` | Mistral 5 Nano / Mistral 5 Flash | No disponible | No disponible | Hugging Face |
| `WinterCharm/nanobranch-kimi-k3.1` | Kimi K3.1 Pro / Kimi K3 | No disponible | No disponible | Hugging Face |

Los paquetes hermanos son solo compatibles con modelos basados en tokenizers equivalentes; sin las sentinelas verificadas no deben intercambiarse.

## Limitaciones y advertencias

- El paquete solo cubre `inclusionAI/Ling-3.3-flash` con el tokenizer cuyo hash SHA-1 es `22f1a611e80b48a604e489775be6dbedd7cfde60`; cualquier otra variante invalida los 16 centinelas.
- La tasa de acierto held-out es del 7,25%, es decir, la garantia de neutralidad matematica no implica aceleracion alta; solo 1,10 tokens aceptados por acierto.
- No tiene MTP nativo: requiere un modelo borrador companion (dspark) si se quiere un esquema especulativo completo.
- La licencia Apache 2.0 con seccion 3 de patentes debe revisarse si se redistribuye o se integra en producto comercial; la responsabilidad de la sublicencia del modelo base Ling 3.3 Flash recae en quien lo despliegue.
- No se documentan sesgos, alucinaciones ni limitaciones linguisticas del predictor porque este no genera texto propio; los riskas quedan en el modelo objetivo.
- El repositorio declara 0 descargas y 0 likes y la libreria `nanobranch` es un ecosistema propio, con riesgo de falta de soporte comunitario y cambios incompatibles entre versiones.
- Se recomienda verificar `SHA256SUMS.txt` tras la descarga, ya que el pack se distribuye como blobs binarios y un fichero corrupto degrada la verificacion al inicio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WinterCharm/nanobranch-ling-3.3-flash
- Modelo objetivo: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Codigo e integraciones: https://github.com/wintercharm/nanobranch
- Directorio de integracion para llama.cpp: https://github.com/wintercharm/nanobranch/tree/main/integrations/llama.cpp
- Directorio de integracion para TensorFold: https://github.com/wintercharm/nanobranch/tree/main/integrations/tensorfold
- Paquete hermano Qwen3.8/Qwen4: https://huggingface.co/WinterCharm/nanobranch-qwen38-qwen4
- Paquete hermano GLM-5.3-Flash: https://huggingface.co/WinterCharm/nanobranch-glm53-flash
- Paquete hermano DeepSeek-V4.1-Flash-1214: https://huggingface.co/WinterCharm/nanobranch-deepseek-v4.1-flash-1214
- Paquete hermano Mistral 5: https://huggingface.co/WinterCharm/nanobranch-mistral5
- Paquete hermano Kimi K3.1: https://huggingface.co/WinterCharm/nanobranch-kimi-k3.1
