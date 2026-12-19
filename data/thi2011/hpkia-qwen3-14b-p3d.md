# Thi2011/HPKIA-Qwen3-14B-p3d

## Resumen

HPKIA-Qwen3-14B-p3d es una version cuantizada y comprimida del modelo Qwen/Qwen3-14B, empaquetada en un cartucho binario propietario con extension `.hpkia v2.0` por el autor Thi2011. El modelo no introduce cambios en la arquitectura base (transformer Qwen3 con QK-Norm y sin sesgo de atencion), sino que aplica un pipeline de compresion especifico denominado HPKIA v2.0, basado en la transformada rapida de Walsh-Hadamard (FWHT128), cuantizacion vectorial residual asimetrica (RVQ) y un runtime Triton consciente del hardware.

El resultado es un unico fichero de 4.400,92 MB (aproximadamente 4,4 GB) que reduce el peso de los pesos originales de 14B parametros en BF16 (unos 28 GB) a un tamano apto para GPUs de consumo como la RTX 5060 de 8 GB. El autor reporta velocidades de decodificacion de 32,29 tok/s en BF16 KV con 2K de contexto y 44,1 tok/s con un runtime nativo Go/CUDA y decodificacion especulativa con un draft de 0,5B.

Su relevancia radica en que demuestra una via alternativa de cuantizacion agresiva (no basada en GPTQ/AWQ/GGUF estandar) que mantiene calidad razonable en tareas de codigo y contexto largo (HumanEval-20 85%, RULER 8K 100%) con un footprint de memoria muy reducido, aunque con caida notable en matematicas (GSM8K-15 53,33%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer con QK-Norm, sin sesgo de atencion) |
| Parametros totales | 14B (heredados de Qwen/Qwen3-14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K verificado en benchmarks (RULER 8K); contexto nativo de Qwen3-14B no confirmado en la ficha |
| Tipos de cuantizacion | HPKIA v2.0 (FWHT128 + RVQ asimetrica, perfil p3d V11 GPTQ Cholesky: G=8 L=3 en atencion/bloque 0/salida + G=8 L=2 en FFN) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos base sujetos a licencia upstream Apache-2.0) |
| Formato de pesos | `.hpkia` v2.0 (cartucho binario, mmap-ready, sin pickle) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer denso de 14.000 millones de parametros con QK-Norm y sin sesgos en los mecanismos de atencion. Sobre esa base, el autor aplica un esquema de compresion propio HPKIA v2.0 que combina tres componentes: una transformada rapida de Walsh-Hadamard de tamano 128 (FWHT128) para decorrelacionar los pesos antes de cuantizar, cuantizacion vectorial residual asimetrica (RVQ) con grupos de cuantizacion configurables, y un perfil especifico denominado p3d V11 GPTQ Cholesky que usa G=8 con L=3 para atencion, bloque 0 y capa de salida, y G=8 con L=2 para las capas FFN.

No se reporta reentrenamiento ni ajuste fino adicional sobre el modelo base: la ficha indica explicitamente "zero KD" (sin destilacion de conocimiento), lo que implica que la calidad depende unicamente de la fidelidad de la cuantizacion respecto a los pesos originales. El cartucho final ocupa 4.400,92 MB y se carga mediante mmap sin serializacion pickle, lo que reduce el tiempo de arranque y el consumo de memoria en el proceso de carga.

## Capacidades

- Generacion de texto autoregresiva en el mismo dominio que Qwen3-14B.
- Generacion de codigo: HumanEval-20 reportado en 85,00% (17/20).
- Razonamiento matematico basico: GSM8K-15 reportado en 53,33% (8/15), inferior al modelo base sin cuantizar.
- Manejo de contexto largo: RULER 8K reportado en 100,0% (12/12) con KV cache en BF16.
- Decodificacion especulativa mediante draft model de 0,5B en el runtime nativo Go/CUDA (v3.2.2).
- Inferencia con KV cache en BF16 o q8_0 segun configuracion del runtime.
- Capacidades de tool calling, agentes y multilingues: no disponibles en la informacion proporcionada (se heredarian del modelo base, pero no estan verificadas en esta ficha).

## Casos de uso

- Despliegue en GPUs de consumo de 8 GB: el cartucho de 4,4 GB cabe en una RTX 5060 de 8 GB con KV cache BF16 hasta 8K de contexto segun las mediciones del autor, permitiendo servir Qwen3-14B en hardware de gama media donde el modelo original en BF16 no cabria.
- Generacion de codigo asistida en local: con HumanEval-20 al 85%, es adecuado para autocompletado y generacion de funciones en entornos de desarrollo sin conexion a la nube, usando el runtime Go/CUDA para baja latencia.
- Procesamiento de documentos largos: RULER 8K al 100% sugiere que el modelo mantiene coherencia en ventanas de 8.000 tokens, util para resumen y extraccion sobre contratos, informes o articulos extensos.
- Prototipado de agentes con decodificacion especulativa: los 44,1 tok/s con draft de 0,5B permiten iterar rapidamente en pipelines de agentes de multiples pasos en una sola GPU de consumo.
- Evaluacion comparativa de tecnicas de cuantizacion: el proyecto HPKIA esta pensado como referencia abierta, por lo que sirve para reproducir y comparar esquemas FWHT+RVQ frente a GPTQ, AWQ o GGUF en el mismo modelo base.
- Investigacion academica sobre compresion extrema: el cartucho mmap-ready sin pickle y el codigo abierto del motor permiten analizar el impacto de cada componente (FWHT, RVQ, Cholesky) en la calidad final.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval-20 | 85,00% (17/20) | Zero KD, sin destilacion |
| GSM8K-15 | 53,33% (8/15) | Zero KD |
| RULER 8K | 100,0% (12/12) | Contexto largo |
| Prefill (512 tokens, Full, RTX 5060 8 GB WDDM) | 0,5456 s / 938,47 tok/s | Chunk512 CosSim = 0,999943 |
| Decode 2K KV BF16 | 32,29 tok/s | 1.405 MB CUDA libres |
| Decode 8K KV BF16 | 32,21 tok/s | RTX 5060 8 GB |
| Decode con runtime Go/CUDA v3.2.2 + draft 0,5B | 44,1 tok/s | 8K KV q8_0, RTX 5060 8 GB |

No se han publicado resultados de benchmarks adicionales (MMLU, MMLU-Pro, BBH, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,4 GB para el cartucho de pesos, mas KV cache. Con KV BF16 a 2K el autor reporta 1.405 MB de CUDA libres en una GPU de 8 GB, lo que implica uso total en torno a 6,6 GB; a 8K de contexto el modelo sigue funcionando en la misma GPU segun las mediciones.
- GPU recomendadas: RTX 5060 de 8 GB es la plataforma de referencia medida por el autor. Cualquier GPU con 8 GB o mas de VRAM (RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100) deberia poder ejecutarlo, aunque no hay mediciones publicadas en esas tarjetas.
- Cabe en GPU de consumo: si, verificado en RTX 5060 de 8 GB con Windows WDDM.
- Opciones de despliegue: runtime nativo Go/CUDA `hpkia.exe` + `hpkia-worker-v3.exe` (v3.x, sin Python ni Triton) o toolchain Python/Triton `engine.v2_triton` (comandos `chat` y `bench`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill 0,5456 s para 512 tokens (938,47 tok/s); decode 32,29 tok/s a 2K y 32,21 tok/s a 8K en BF16 KV; 44,1 tok/s con decodificacion especulativa y KV q8_0 en el runtime nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Formato |
|---|---|---|---|---|---|
| HPKIA-Qwen3-14B-p3d | 14B | 8K verificado | HumanEval-20 85%, GSM8K-15 53,33%, RULER 8K 100% | Apache-2.0 | `.hpkia` v2.0 |
| Qwen/Qwen3-14B (base) | 14B | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 | safetensors |
| GPTQ/AWQ de Qwen3-14B en 4 bits | 14B | no disponible | no disponible | Apache-2.0 | safetensors / GPTQ / AWQ |
| GGUF Q4_K_M de Qwen3-14B via llama.cpp | 14B | no disponible | no disponible | Apache-2.0 | GGUF |

No se dispone de datos publicados de los modelos comparables en la informacion proporcionada; la comparativa se limita a formato, licencia y tamano de pesos. El cartucho HPKIA de 4,4 GB es comparable en tamano a un GGUF Q4 de 14B, pero usa un formato y runtime propietarios en lugar del ecosistema llama.cpp.

## Limitaciones y advertencias

- Caida notable en matematicas: GSM8K-15 al 53,33% frente a los valores tipicos del Qwen3-14B sin cuantizar, lo que sugiere perdida de precision en razonamiento numerico por la cuantizacion agresiva.
- Evaluacion limitada: los benchmarks publicados son de muestras pequenas (20 y 15 problemas), por lo que la varianza estadistica es alta y no permiten extrapolar a uso en produccion sin evaluacion adicional.
- Formato y runtime propietarios: `.hpkia` no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers estandar; requiere el runtime HPKIA (Go/CUDA o Python/Triton) del mismo autor.
- Dependencia de un proyecto joven: el repositorio HPKIA y el runtime v3.2.2 tienen traccion limitada (0 descargas y 0 likes en el momento de la ficha), lo que implica riesgo de mantenimiento y soporte.
- Idiomas no documentados: la ficha no declara cobertura multilingue, aunque el modelo base Qwen3-14B si la soporta; no hay verificacion en este cartucho.
- Sin datos de sesgos ni alucinacion especificos: no se han publicado evaluaciones de seguridad, sesgo o tasa de alucinacion para esta version cuantizada.
- Licencia Apache-2.0 permite uso comercial, pero el runtime y el cartucho dependen del proyecto HPKIA; conviene revisar la licencia del codigo del motor antes de integrarlo en productos.
- Mediciones en Windows WDDM: los numeros de rendimiento se obtuvieron en RTX 5060 con Windows WDDM, lo que puede no reflejar el rendimiento en Linux con CUDA nativo.

## Enlaces

- Hugging Face: https://huggingface.co/Thi2011/HPKIA-Qwen3-14B-p3d
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio del motor HPKIA: https://github.com/thiag02011/HPKIA
- Releases del runtime nativo Go/CUDA: https://github.com/thiag02011/HPKIA/releases
