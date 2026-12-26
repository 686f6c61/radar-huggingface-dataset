# tanman24/Qwen3.8-27B-W3P2-GGUF

## Resumen
Qwen3.8-27B-W3P2-GGUF es una cuantizacion personalizada en formato GGUF del modelo Qwen/Qwen3.8-27B, publicada por el usuario tanman24 (t24-lab). Emplea un esquema propietario denominado W3P2-g64, un formato no lineal de 3 bits con un presupuesto efectivo de 3,25 bits por peso (3,00 bits de pesos mas 0,25 bits de escalas) que almacena cada matriz cuantizada dentro de bloques estandar GGML_TYPE_IQ4_NL, usando un subconjunto optimizado de 8 niveles de la tabla IQ4_NL y escalas fp16 compartidas por cada 64 pesos.

La motivacion principal es doble: por un lado, obtener un archivo de 16,06 GB (14,95 GiB) que deja unos 15 GB de VRAM libre en una AMD Radeon Instinct MI50 de 32 GB para contextos largos; por otro, acelerar la inferencia en arquitectura gfx906 (Vega 20) gracias a un motor especifico (t24-llama) que repacka los tensores en bloques planares de 3 bits. Por ser compatible con llama.cpp estandar, el modelo puede ejecutarse out-of-the-box en CUDA, ROCm, Vulkan, Metal y CPU, con incrementos medidos de hasta +51,1% en generacion frente a Q4_0 en llama.cpp stock sobre una MI50.

La relevancia actual reside en la preservacion de la capa blk.64 de multi-token prediction (MTP) del modelo base, que habilita decodificacion especulativa draft-mtp con hasta 3 tokens de borrador, alcanzando 56,8 t/s en llama-server con contexto de 16.384 sobre una unica MI50.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.8-27B con capa multi-token prediction (MTP) en blk.64 (estructura interna exacta no disponible) |
| Parametros totales | 27B (segun el nombre del modelo base; distribucion por capas no disponible) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de uso de llama-server emplea -c 16384 y se mencionan escenarios de 32k-64k+ en MI50 |
| Tipos de cuantizacion | W3P2-g64 (3,25 bpw, subconjunto de 8 niveles de IQ4_NL con escalas fp16 por cada 64 pesos) para 344 tensores; Q5_K para ssm_out (48 tensores); Q4_1 para ffn_down temprano (8 tensores); Q6_K para output.weight; Q4_0 + Q8_0 eh_proj para blk.64 (MTP) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (un unico archivo de 16,06 GB / 14,95 GiB), compatible con llama.cpp estandar |

## Arquitectura y entrenamiento
El modelo es una cuantizacion del Qwen/Qwen3.8-27B original. La arquitectura heredada del base consta de 65 bloques numerados hasta blk.64, incluyendo una capa de multi-token prediction usada como draft para decodificacion especulativa. El proceso de cuantizacion se realizo con GPTQ capa por capa en FP32 con Cholesky, act-order, damping del 1% y busqueda de recorte de escalas por error cuadratico medio, calibrado con 128 ventanas mixtas de 2048 tokens de WikiText, C4 y codigo.

La innovacion tecnica principal es el formato W3P2-g64. Cada matriz se almacena dentro de bloques GGML_TYPE_IQ4_NL usando un subconjunto de 8 niveles de la tabla IQ4_NL (idx=[1,3,5,7,9,11,13,15], vals=[-104,-65,-35,-10,+13,+38,+69,+113]) con una relacion senal-ruido de cuantizacion de 14,58 dB y escalas fp16 compartidas por cada 64 pesos. Al no emplear enums GGUF propietarios, cualquier build de llama.cpp puede cargar el archivo. En cambio, el motor t24-llama, ajustado para gfx906, detecta el subconjunto de 8 niveles en tiempo de carga y repacka los tensores en bloques planares de 3 bits (48 B / 128w) decodificados con la instruccion v_perm_b32 de Vega 20, reduciendo el trafico de pesos desde HBM2 en un 28% frente a Q4_0 con salida greedy identica bit a bit. El formato concreto W3P2-g64 se documento por su autor en FORMAT.md del repositorio mi50-llm-recipes.

## Capacidades
- Generacion de texto autoregresiva con el modelo base Qwen3.8-27B (no se detallan capacidades adicionales como razonamiento, codigo o matematicas en la informacion proporcionada).
- Decodificacion especulativa mediante la capa MTP preservada (blk.64), configurable con --spec-type draft-mtp --draft-max 3 en llama-server.
- Inferencia en llama.cpp estandar en multiples backends: CUDA, ROCm, Vulkan, Metal y CPU.
- Aceleracion opcional en GPUs gfx906 (MI50/MI60) con el motor t24-llama, que aplica repack planar y decodificacion por instruccion unica.
- Soporte de contexto largo en MI50 32 GB aprovechando los ~15 GB de VRAM libre tras cargar los 16,06 GB de pesos (se documentan pruebas hasta d32768).
- Capacidades multilingues: no disponible.
- Tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Vision, audio o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia local en AMD Radeon Instinct MI50 MI60 de servidores ya desplegados: el archivo de 16,06 GB cabe holgadamente en 32 GB de HBM2 y permite servir Qwen3.8-27B en GPUs gfx906 sin modificar el stack, con llama-server y aceleracion opcional mediante t24-llama (+51,1% en tg128 frente a llama.cpp estandar con Q4_0).- Atencion a usuarios con contexto largo en MI50: los ~15 GB de VRAM libre posibilitan ventanas de 32k a 64k+, utiles para resumen o Q&A sobre documentos extensos sin recurrir a servidores externos.
- Servidores de codigo o chat interactivo con decodificacion especulativa: activar --spec-type draft-mtp --draft-max 3 en llama-server eleva la generacion a 56,8 t/s con -c 16384, viable para asistentes de codigo en tiempo real con un solo acelerador.
- Despliegue en infraestructura heterogenea: al ser GGUF compatible con llama.cpp estandar, el mismo archivo sirve en CPUs, GPUs NVIDIA con CUDA, Apple Silicon con Metal o GPUs AMD modernas, simplificando la distribucion en entornos mixtos.
- Experimentacion en investigacion sobre cuantizacion de 3 bits: la ficha publica PPL y KLD frente a la referencia FP16 (WikiText-2 y Non-Wiki), lo que facilita reproducir la evaluacion y comparar esquemas de compresion en un modelo de 27B.
- Entornos con restricciones de memoria: con 3,25 bpw y 16,06 GB, el modelo se ajusta en nodos de 24 GB o 32 GB que no podrian cargar el 27B en BF16, manteniendo una degradacion acotada (PPL WikiText-2 de 7,056 frente a 6,551 de referencia y 88,78% de Same Top-1).
- Evaluacion de rendimiento de motores alternativos de llama.cpp (por ejemplo furnace frente a t24-llama y llama.cpp stock): la ficha aporta medidas comparativas de tg128 y pp512 que sirven como referencia para seleccionar motor en gfx906.

## Benchmarks y rendimiento
Calidad frente a la referencia FP16 (llama-perplexity --kl-divergence):

| Dataset | PPL referencia base | PPL W3P2-g64 (3,25 bpw) | KLD media | Same Top-1 |
|---|---:|---:|---:|---:|
| WikiText-2 | 6,551 | 7,056 | 0,0749 | 88,78% |
| Non-Wiki | 3,398 | 3,639 | 0,1655 | 86,02% |

Velocidad en una unica AMD MI50 32 GB (gfx906, 200 W / -50 mV, TheRock ROCm 10.3, -fa on -ctk q4_0 -ctv q4_0):

| Benchmark | llama.cpp stock (Q4_0) | sixvolts/furnace (Q4_0) | t24-llama (Q4_0) | t24-llama (W3P2-g64) | Ganancia vs stock | Ganancia vs furnace |
|---|---:|---:|---:|---:|---:|---:|
| tg128 @ d0 | 27,3 t/s | 35,1 t/s | 37,6 t/s | 41,24 ± 0,10 t/s | +51,1% | +17,5% |
| tg128 @ d8192 | — | — | 37,0 t/s | 40,15 t/s | — | — |
| tg128 @ d32768 | — | — | 35,4 t/s | 38,22 t/s | — | — |
| pp512 @ d0 | — | — | 330 t/s | 260 t/s | — | — |
| llama-server -c 16384 codigo (MTP d3) | — | — | — | 56,8 t/s | — | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM de carga: 16,06 GB (14,95 GiB) de pesos en el archivo GGUF; en una MI50 de 32 GB quedan ~15 GB libres para cache KV y buffers de contexto.
- GPUs recomendadas: AMD Radeon Instinct MI50/MI60 (gfx906) como objetivo original del autor, con ganancias de velocidad especificas en t24-llama; compatible ademas con cualquier GPU soportada por llama.cpp (CUDA, ROCm, Vulkan, Metal) y CPU.
- GPU de consumo: no se documentan pruebas en GPUs consumer en la informacion proporcionada; cabe teoricamente en tarjetas con mas de 16 GB de VRAM tras KV cache, pero no se aportan medidas.
- Opciones de despliegue: llama-server o llama-cli de llama.cpp estandar; t24-llama (motor ajustado a gfx906) para aprovechar el repack planar; se citan tambien binaries/forks de sixvolts/furnace como termino de comparacion.
- Latencia y throughput: 41,24 t/s en tg128 @ d0 con t24-llama frente a 27,3 t/s de llama.cpp stock con Q4_0 (+51,1%); pp512 a 260 t/s frente a 330 t/s con Q4_0 en t24-llama; 56,8 t/s con MTP d3 en llama-server con contexto de 16.384.
- Recomendaciones de ejecucion: banderas -fa on -ctk q4_0 -ctv q4_0 para cache KV cuantizada y --spec-type draft-mtp --draft-max 3 para activar decodificacion especulativa.

## Comparativa con modelos similares
No se dispone en la informacion proporcionada de otras cuantizaciones de Qwen3.8-27B ni de modelos de 27B de referencia con los que comparar parametros y contexto. La unica comparacion disponible es frente a variantes Q4_0 del mismo modelo en distintos motores, resumida a continuacion:

| Variante/motor | Peso efectivo | Velocidad tg128 @ d0 (MI50) | Calidad frente a FP16 | Fuente |
|---|---:|---:|---|---|
| llama.cpp stock + Q4_0 | ~4 bpw | 27,3 t/s | linea base Q4_0 (no reportada) | ficha del modelo |
| sixvolts/furnace + Q4_0 | ~4 bpw | 35,1 t/s | no reportada | ficha del modelo |
| t24-llama + Q4_0 | ~4 bpw | 37,6 t/s | no reportada | ficha del modelo |
| t24-llama + W3P2-g64 | 3,25 bpw | 41,24 t/s | KLD 0,0749 WikiText-2 | ficha del modelo |

Comparativa frente a otras familias: no disponible.

## Limitaciones y advertencias
- La cuantizacion a 3,25 bpw implica perdida de calidad medible: PPL en WikiText-2 sube de 6,551 a 7,056 y en Non-Wiki de 3,398 a 3,639, con un 11,22% y un 13,98% de elecciones Top-1 distintas respectivamente en los conjuntos evaluados; no es adecuado para tareas sensibles a precision numerica si existe acceso a la referencia FP16.
- La aceleracion en gfx906 depende de t24-llama; en llama.cpp estandar la cuantizacion funciona sin ganancias especificas y con pp512 inferior (260 t/s frente a 330 t/s en Q4_0 sobre t24-llama).
- La decodificacion especulativa MTP con draft-mtp d3 requiere llama-server reciente que soporte la opcion; en otros clientes o librerias puede no estar disponible.
- No se proporcionan datos de idiomas, sesgos, alucinacion ni benchmarks generales (MMLU, HumanEval, GSM8K) para este artefacto; las evaluaciones de la ficha se limitan a calidad de cuantizacion y velocidad en MI50.
- La ficha corresponde a una cuantizacion de terceros (tanman24) y no al modelo oficial de Qwen; las actualizaciones, soporte y validaciones dependen del autor y del repositorio mi50-llm-recipes.
- La licencia declarada es Apache 2.0, heredada del modelo base; conviene verificar las condiciones de la licencia de Qwen/Qwen3.8-27B antes de uso comercial en produccion.
- El registro de la cuantizacion indica 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria amplia de resultados.
- El calibrado GPTQ empleo solo 128 ventanas de 2048 tokens; dominios muy alejados de WikiText/C4/codigo pueden degradarse por encima de las cifras publicadas.

## Enlaces
- Hugging Face: https://huggingface.co/tanman24/Qwen3.8-27B-W3P2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de recetas MI50 del autor: https://github.com/tannerbruhn/mi50-llm-recipes
- Especificacion del formato W3P2-g64: https://github.com/tannerbruhn/mi50-llm-recipes/blob/main/docs/FORMAT.md
- Motor de inferencia t24-llama (gfx906): https://github.com/tannerbruhn/t24-llama
- Actualizaciones del autor en X: https://x.com/t24_lab
