# raess1/Slipstream-Qwen3.5-2B

## Resumen

Slipstream-Qwen3.5-2B es un paquete de pesos cuantizados del modelo Qwen/Qwen3.5-2B, publicado por el usuario raess1, destinado exclusivamente al motor de inferencia Slipstream, un runtime escrito directamente en CUDA sin framework intermedio. No es un modelo nuevo ni un fine-tune: es una recodificación de los pesos del modelo base de Qwen en un formato propietario optimizado para lectura secuencial en GPU durante la decodificación autorregresiva.

El formato emplea matrices con codificación trellis a 3,5 bits por peso, almacenadas en orden transpuesto y en la secuencia en que las lee un paso de decodificación, de modo que los hilos de un warp acceden a direcciones contiguas y el flujo completo se lee una sola vez por token. El paquete ocupa 2,1 GB en el repositorio e incluye además una cabeza de borrador (draft head) para decodificación especulativa de dos tokens por pasada y copias gruesas opcionales de la capa de salida a 2 y 1 bit por peso.

Su relevancia es acotada pero técnica: demuestra que una cuantización trellis de 3,5 bits puede superar en fidelidad a una cuantización MLX de 4 bits del mismo modelo original (KL de 0,0970 frente a 0,1783 sobre 5.120 posiciones held-out), reduciendo además el peso en disco. La contrapartida es que los pesos no son cargables por transformers, MLX, llama.cpp ni ningún otro runtime distinto de Slipstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B); no se detalla en la informacion disponible |
| Parametros totales | No disponible de forma explicita; el nombre del modelo indica 2B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.024 tokens por defecto en el motor; el contexto mayor incrementa el coste de la cache de atencion |
| Tipos de cuantizacion | Trellis a 3,5 bits por peso (matrices principales); copia 4-bit de matrices en `weights.bin`; cabeza de salida opcional a 2 bits y a 1 bit |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario Slipstream (`weights.bin`, `q-s3p5h.bin`, `tok.bin`, `chead-4.bin`, `chead-2.bin`, `mtp.bin`); no compatible con safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3.5-2B, un transformer de aproximadamente 2.000 millones de parametros publicado por Qwen con licencia Apache 2.0. La model card de este paquete no describe la arquitectura interna del modelo base (numero de capas, dimensiones, mecanismo de atencion ni datos de entrenamiento), por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion del paquete reside en el formato de pesos, no en el entrenamiento. Las matrices de `q-s3p5h.bin` (incluida la capa de salida) se codifican mediante una busqueda trellis a 3,5 bits por peso realizada directamente sobre el modelo original en coma flotante, sin datos de calibracion: las escalas se ajustan por grupo de columnas rotadas. La tabla de embeddings y las normas provienen del checkpoint MLX de 4 bits del mismo modelo (embeddings en 0,29 GB, normas en bf16), lo que permite una comparacion limpia entre formatos al compartir ambos la misma tabla de embeddings. El paquete incluye tambien `mtp.bin`, una cabeza de borrador para decodificacion especulativa de dos tokens por pasada, y copias gruesas opcionales de la capa de salida a 2 y 1 bit por peso.

## Capacidades

- Generacion de texto autorregresiva mediante el motor Slipstream, con decodificacion especulativa opcional de dos tokens por pasada gracias a la cabeza de borrador `mtp.bin`.
- Inferencia en GPU con kernels CUDA propios (`mma.m16n8k32` para matrices cuantizadas y `mma.m16n8k16.bf16` para atencion), un grafo CUDA por paso de decodificacion.
- Servidor HTTP incluido en el motor, con tablas de tokenizador en `tok.bin`.
- Multiples streams concurrentes de inferencia (el coste de memoria crece con el numero de streams y la longitud de contexto).
- Capacidades de razonamiento, codigo, matematicas o tool calling: no disponibles en la informacion proporcionada; dependen del modelo base Qwen3.5-2B, cuyas capacidades no se detallan en esta model card.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia de baja latencia en GPU de gama consumer: el paquete cabe en 1,89 GB de VRAM medidos con un stream y contexto de 1.024 tokens, lo que permite desplegar un modelo de 2B en tarjetas con 4 GB o mas, siempre que sean Ampere (sm_80) o posteriores.
- Servicio HTTP local de generacion de texto: el motor incluye un servidor HTTP y las tablas de tokenizador (`tok.bin`), por lo que puede exponerse como endpoint de completado en una maquina con GPU Ampere sin dependencias de Python ni de frameworks de inferencia.
- Evaluacion de tecnicas de cuantizacion: el paquete sirve como referencia reproducible para comparar cuantizacion trellis a 3,5 bits frente a cuantizacion MLX de 4 bits, con metricas de divergencia KL y acuerdo top-1 documentadas sobre un conjunto held-out de 5.120 posiciones.
- Decodificacion especulativa en produccion: la cabeza de borrador `mtp.bin` (34 MB) permite generar dos tokens por pasada, reduciendo el numero de lecturas completas del flujo de pesos por token generado.
- Verificacion de portabilidad entre GPUs: el repositorio incluye `bench/portable-check.txt`, una comprobacion bit-exacta (SHA-256 de 42 filas de 248.320 float32) que permite validar que una GPU distinta ejecuta los mismos kernels con resultados identicos.
- Investigacion sobre formatos de pesos orientados a hardware: el codigo del motor y el script `engine/pack.py` permiten estudiar el diseno de formatos transposed y trellis-coded para maximizar el ancho de banda efectivo en decodificacion.
- Despliegue en entornos con restricciones de memoria: las copias opcionales de la capa de salida a 2 bits (128 MB) y 1 bit (65 MB) permiten reducir aun mas la huella cuando la precision de la capa final no es critica.

## Benchmarks y rendimiento

Los unicos datos de calidad publicados comparan el paquete `s3p5h` frente a la cuantizacion MLX de 4 bits del mismo modelo original, medidos sobre 5.120 posiciones de texto no vistas por ninguno de los dos paquetes (160 documentos):

| Metrica | Slipstream s3p5h (3,5 bits) | MLX 4-bit | Diferencia |
|---|---|---|---|
| Divergencia KL frente al original float | 0,0970 | 0,1783 | 0,0813 +- 0,0073 (11 errores estandar) |
| Acuerdo top-1 con el siguiente token del float | 86,0 % | 81,3 % | 4,7 puntos |

Una version anterior de la model card citaba 0,0485 frente a 0,0769 y 91,3 % frente a 89,6 %, pero esas cifras provenian de 288 posiciones de continuaciones greedy del propio modelo, el conjunto sobre el que se seleccionaron las variantes del formato, y el autor las sustituye por la medicion held-out anterior.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,89 GB medidos con un stream y contexto de 1.024 tokens (commit `2f47215` en adelante). Compilaciones anteriores requieren 0,72 GB adicionales (copia 4-bit de las matrices reemplazadas) o 56 MB adicionales (buffers por capa no liberados).
- Arquitectura de GPU: Ampere (sm_80) o posterior obligatoriamente; Turing (sm_75) no puede compilar el motor porque usa instrucciones `mma.m16n8k32` y solicita 96 KB de memoria compartida por bloque.
- GPU recomendadas: no se especifica un modelo concreto en la informacion disponible; el repositorio incluye `RUNNING-ON-ANOTHER-CARD.md` con instrucciones para tarjetas distintas de la usada para las mediciones.
- Cabe en GPU consumer: si, en cualquier tarjeta Ampere o posterior con al menos 2 GB de VRAM libre para un stream a 1.024 tokens; el consumo crece con el numero de streams y la longitud de contexto por el crecimiento de la cache de atencion.
- Opciones de despliegue: exclusivamente el motor Slipstream (repositorio `github.com/robinandreeklund-collab/Slipstreams`), compilado con `nvcc -O3 -std=c++17 -arch=sm_86`. No es compatible con vLLM, llama.cpp, Ollama, TGI, transformers ni MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Slipstream-Qwen3.5-2B (s3p5h) | ~2B | 1.024 tokens (por defecto) | Slipstream propietario, 3,5 bits trellis | Apache 2.0 | Solo motor Slipstream, sm_80+ |
| Qwen/Qwen3.5-2B (original float) | ~2B | No disponible | Safetensors (float) | Apache 2.0 | transformers, vLLM, etc. |
| Qwen3.5-2B MLX 4-bit | ~2B | No disponible | MLX 4-bit | Apache 2.0 | MLX (Apple Silicon) |

La ventaja medida del paquete Slipstream frente a la cuantizacion MLX 4-bit es de 0,0813 puntos menos de divergencia KL y 4,7 puntos mas de acuerdo top-1, con menor tamano en disco (828 MB de matrices trellis frente a los pesos 4-bit equivalentes). La desventaja es la ausencia total de portabilidad: solo funciona con el motor Slipstream y solo en GPU Ampere o posterior.

## Limitaciones y advertencias

- Los pesos no son cargables por transformers, MLX, llama.cpp ni ningun otro runtime distinto de Slipstream; cualquier intento de uso con herramientas estandar fallara.
- Requiere GPU Ampere (sm_80) o posterior; Turing (sm_75) y arquitecturas anteriores no pueden compilar el motor.
- El contexto por defecto es de 1.024 tokens; contextos mayores y multiples streams incrementan el consumo de VRAM por el crecimiento de la cache de atencion.
- La tabla de embeddings y las normas provienen del checkpoint MLX de 4 bits, no del modelo float original, por lo que la fidelidad del paquete respecto al original esta limitada por esa parte del modelo.
- La cuantizacion a 3,5 bits introduce una divergencia KL de 0,0970 frente al original y un acuerdo top-1 del 86,0 %; no es equivalente al modelo en coma flotante.
- No se dispone de informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni capacidades especificas (tool calling, agentes) en la documentacion proporcionada; deben evaluarse con el modelo base Qwen3.5-2B.
- La licencia Apache 2.0 del modelo base se hereda, pero el formato de pesos y el motor Slipstream son proyectos independientes cuya licencia de uso no se detalla en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (14 de diciembre de 2026); no hay evidencia de uso en produccion ni de validacion por terceros.
- Las cifras de calidad publicadas provienen del autor del paquete y no han sido replicadas de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raess1/Slipstream-Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Motor Slipstream: https://github.com/robinandreeklund-collab/Slipstreams
