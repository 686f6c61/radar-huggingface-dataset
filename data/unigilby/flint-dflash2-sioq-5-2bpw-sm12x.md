# unigilby/Flint-DFlash2-SiOQ-5.2bpw-sm12x

## Resumen

Flint-DFlash2-SiOQ-5.2bpw-sm12x es un drafter especulativo cuantizado, publicado por el usuario unigilby, derivado del modelo `incoai/Flint-DFlash2`. No es un modelo generativo autonomo: es un componente que acelera la decodificacion de un modelo objetivo (`unigilby/Flint-1.1-SiOQ-L0-sm12x`, basado en `RecursiveSI/flint-v1.1`) mediante decodificacion especulativa verificada. El drafter propone tokens que el modelo objetivo valida, de modo que la salida final es bit a bit identica a la del objetivo sin drafter.

El modelo esta empaquetado en formato SiOQ (Silicon-Optimized Quantization) v0.8.0, un contenedor de pesos con mmap de copia cero disenado para maximizar el ancho de banda de memoria en hardware concreto. En este caso el objetivo es NVIDIA DGX Spark GB10 (`sm_121a`, 128 GiB) y GPUs Blackwell de estacion de trabajo (`sm_12x`). El artefacto ocupa 250,22 MiB en un unico fichero con 67 tensores y 402,56 millones de parametros, lo que equivale a 5,21 bits por peso (bpw) y es 3,07 veces mas pequeno que el BF16 original de 0,750 GiB.

La relevancia actual es doble: por un lado demuestra una receta de cuantizacion mixta (NVFP4 en lineales de GPU, codebooks INT8 simetricos y normas en BF16) con una relacion senal-ruido medida de 20,42 dB minima y 21,37 dB media frente al BF16 original; por otro, el drafter esta vinculado criptograficamente al modelo objetivo mediante `drafter_target_sha256`, lo que garantiza que solo se usa con el target previsto. Es una pieza de infraestructura para servir modelos en Blackwell, no un modelo para uso directo desde una API generica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo (DFlash2) empaquetado en contenedor SiOQ v0.8.0; arquitectura interna del transformer base no detallada en la model card |
| Parametros totales | 402,56 M |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible para el drafter; el target sirve con `--ctx 262144` |
| Tipos de cuantizacion | NVFP4 nativo en lineales de GPU + codebooks INT8 simetricos + normas BF16; 5,21 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `SIOQ0001` v0.8.0 (fichero unico `flint-dflash2.sioq`, 250,22 MiB, 67 tensores); 0 ficheros `.safetensors` |

## Arquitectura y entrenamiento

El modelo base es `incoai/Flint-DFlash2` (revision `39b0a7f7a12a14461b9eac8d90a9fcec24168889`), un drafter de decodificacion especulativa. La model card no detalla la arquitectura interna del transformer ni el proceso de entrenamiento del drafter original: no hay datos sobre numero de tokens, composicion del dataset, RLHF/DPO ni innovaciones de atencion. Lo que si se documenta es la receta de cuantizacion aplicada por unigilby.

La innovacion tecnica principal es el formato SiOQ: un contenedor de pesos con mmap de copia cero, alineado a paginas de 4 KiB, que empaqueta precision mixta (NVFP4, INT8, BF16) en un solo fichero y se apoya en kernels CUDA especificos para `sm_12x`. La cuantizacion alcanza 5,21 bpw con una SNR minima de 20,42 dB y media de 21,37 dB frente al BF16 de referencia. Ademas, el drafter se vincula criptograficamente al target mediante `drafter_target_sha256 = 0fb0b36d...e3a1718`, que coincide exactamente con el `weights_sha256` de `unigilby/Flint-1.1-SiOQ-L0-sm12x`. La verificacion de los tokens propuestos por el target garantiza que la distribucion final no se desplaza: la model card reporta `PP KL 0.004730` y `100,0%` de coincidencia Top-1, con paridad greedy de 0 bytes en 4 de 4 casos.

## Capacidades

- Aceleracion de decodificacion especulativa: propone tokens que el modelo objetivo verifica, manteniendo paridad exacta con la salida sin drafter.
- Generacion de texto y razonamiento en el pipeline completo (drafter + target `Flint-1.1`), incluyendo modo de razonamiento por defecto con etiquetas think.
- Soporte de esquemas JSON en decodificacion (`json_schema` reportado con picos de 145,9 tok/s).
- Decodificacion concurrente con multiples asientos (`--seats 4`), con throughput agregado de 209,0 tok/s (distintos) y 306,0 tok/s (compartidos).
- Contexto largo en el target: 262.144 tokens configurados, con prueba de agujas en 250K superada (3 de 3).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No es un modelo para tool calling, vision ni audio por si mismo; esas capacidades dependerian del modelo objetivo.

## Casos de uso

- Servicio de inferencia de baja latencia en DGX Spark GB10: desplegar el par drafter + target con `flint_openai_server.py` y `--dflash` para obtener 140,86 tok/s en greedy frente a 103,8 tok/s sin drafter, una mejora de aproximadamente el 36% en el mismo hardware.
- Chat interactivo con `T=1.0`: usar la configuracion verificada (`top_p=0.95`, `top_k=20`) para servir conversaciones a 110,40-110,87 tok/s con paridad de salida respecto al target sin drafter.
- Generacion de codigo en produccion: el modo greedy con verificacion de gramatica (`FLINT_GRAMMAR_VERIFY=1`) y esquemas JSON permite integrar el par en pipelines que requieren salidas estructuradas y deterministas, con picos de 145,9 tok/s en `json_schema`.
- Analisis de documentos largos: con 262.144 tokens de contexto en el target y prefill medido de 3.847 tok/s a 2K, 3.493 tok/s a 8K y 2.557 tok/s a 32K, es adecuado para resumir o consultar documentacion extensa.
- Servicio multiusuario con concurrencia: los 4 asientos concurrentes con 209,0-306,0 tok/s agregados permiten atender varias sesiones simultaneas en un solo DGX Spark.
- Evaluacion de calidad reproducible: el `quality_suite.py` de 228 items (digest `cb6d38c977a7`) permite validar que la cuantizacion no degrada la salida frente al target sin drafter, con paridad de 0 bytes.
- Investigacion en cuantizacion: la receta SiOQ con NVFP4 + INT8 + BF16 y las metricas de SNR publicadas sirven como referencia para estudiar el impacto de la precision mixta en drafters especulativos.

## Benchmarks y rendimiento

Medidos en NVIDIA DGX Spark GB10 (`sm_121a`, 128 GiB) sirviendo el par target + drafter:

| Metrica | Resultado | Protocolo |
|---|---:|---|
| Decode `T=1.0`, `c=1` (codigo / chat) | 110,40 / 110,87 tok/s | 3 semillas (101, 202, 303), `top_p=0.95`, `top_k=20`; e2e 105,42 / 105,98 tok/s |
| Greedy `T=0`, `c=1` con drafter | 140,86 tok/s | Paridad exacta 0 bytes en 4/4 casos; picos de 145,9 (`json_schema`) y 171,0 tok/s (`VM=8`) |
| Greedy `T=0`, `c=1` sin drafter | 103,8 tok/s | Referencia plain |
| Greedy `T=0`, `c=4` concurrente (distintos / compartidos) | 209,0 / 306,0 tok/s | 4 asientos |
| Prefill en frio `pp2K` / `pp8K` / `pp32K` | 3.847 / 3.493 / 2.557 tok/s | Target `Flint-1.1-SiOQ-L0-sm12x` |
| `quality_suite.py` (228 items) | 147/228 (64,5%) | `gsm8k 73/100`, `mmlu 52/100`, `instructions 14/20`, `long_context 8/8`; 147/157 (93,6%) sobre items completados |
| SNR de cuantizacion del drafter | 21,37 dB media / 20,42 dB minima | Frente a BF16 de `incoai/Flint-DFlash2` |
| Desplazamiento de distribucion del target | KL 0,004730; Top-1 100,0% | Verificacion por el target |

Nota: 71 de los 228 items alcanzaron el limite fijo de 512 tokens de completado dentro de un bloque think sin cerrar; sobre los items completados la puntuacion es 147/157 (93,6%), con 73/73 en GSM8K, 52/62 en MMLU, 14/14 en instrucciones y 8/8 en contexto largo.

## Requisitos de hardware

- Hardware objetivo: NVIDIA DGX Spark GB10 (`sm_121a`, 128 GiB) y GPUs Blackwell de estacion de trabajo (`sm_12x`). No hay soporte documentado para arquitecturas anteriores.
- VRAM del drafter: el contenedor ocupa 250,22 MiB, por lo que el peso en memoria es minimo; el grueso de la VRAM lo consume el modelo objetivo.
- Cabe en GPU de consumo: no hay datos para RTX 4090 u otras GPU consumer; los kernels estan compilados para `compute_121a`/`sm_121a`, lo que excluye generaciones anteriores.
- Despliegue: servidor propio `flint_openai_server.py` del repositorio `gilby/TensorFold` (rama `sioq`), compilando `libflint_sioq.so` con `nvcc -gencode arch=compute_121a,code=sm_121a`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Variables de entorno relevantes: `FLINT_KV_MODE=1`, `FLINT_DFLASH_TRIM_VOCAB=65536`, `FLINT_SAM_MIN_MATCH=6`, `FLINT_GRAMMAR_VERIFY=1`, `FLINT_PREFILL_MODE=0`, `FLINT_KV_CACHE_MAX_GB=8`.
- Latencia y throughput: ver tabla de benchmarks; la mejora del drafter sobre el target sin drafter es de 103,8 a 140,86 tok/s en greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Flint-DFlash2-SiOQ-5.2bpw-sm12x | 402,56 M (drafter) | no disponible (target a 262.144) | SIOQ v0.8.0 | Apache 2.0 | Blackwell `sm_12x` |
| incoai/Flint-DFlash2 (BF16 original) | no disponible (0,750 GiB) | no disponible | safetensors BF16 | no disponible | generico |
| unigilby/Flint-1.1-SiOQ-L0-sm12x (target) | no disponible | 262.144 | SIOQ | Apache 2.0 | Blackwell `sm_12x` |

No se dispone de datos de benchmarks de drafters especulativos alternativos en la informacion proporcionada, por lo que la comparacion de rendimiento con otras familias (EAGLE, Medusa, etc.) queda como no disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el target `unigilby/Flint-1.1-SiOQ-L0-sm12x` y el binario `libflint_sioq.so` compilado para `sm_121a`; no funciona con APIs genericas ni con runtimes estandar.
- Dependencia de hardware muy especifica: solo NVIDIA DGX Spark GB10 y Blackwell `sm_12x`. No hay soporte para Ampere, Hopper ni consumer.
- Vinculacion criptografica estricta: el `drafter_target_sha256` debe coincidir con el target; usar otro target rompe la garantia de paridad.
- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: heredado del target; el drafter no lo incrementa porque todos los tokens se verifican, pero no lo elimina.
- Limitaciones de contexto e idioma: no hay datos sobre idiomas soportados ni sobre el contexto maximo del drafter.
- Restriccion practica: la compilacion debe omitir `--use_fast_math` para garantizar paridad bit a bit en prefill BF16.
- En la suite de calidad, 71 de 228 items no completaron por el limite de 512 tokens dentro de bloques think sin cerrar; conviene ajustar ese limite en produccion.
- Uso comercial: la licencia Apache 2.0 del artefacto lo permite, pero el modelo base `incoai/Flint-DFlash2` no declara licencia en la informacion disponible; verificar antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unigilby/Flint-DFlash2-SiOQ-5.2bpw-sm12x
- Modelo base: https://huggingface.co/incoai/Flint-DFlash2
- Modelo objetivo: https://huggingface.co/unigilby/Flint-1.1-SiOQ-L0-sm12x
- Modelo target original: https://huggingface.co/RecursiveSI/flint-v1.1
- Repositorio TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
- Repositorio SiOQ: https://github.com/gilby/sioq
