# Rin1101/ReBF-CUDA

## Resumen

ReBF-CUDA es el backend experimental para GPUs NVIDIA de ReBF (Rethinking BF16), un formato de compresion sin perdida y motor de inferencia desarrollado por el usuario Rin1101. Su proposito es ejecutar modelos MoE en precision BF16 completa (sin cuantizacion, sin destilacion y sin descartar expertos) en GPUs con mucha menos memoria que el tamano original del modelo. El repositorio contiene unicamente codigo fuente y una pequena referencia grabada; no incluye pesos.

El caso demostrado es Qwen3-Next-80B-A3B-Instruct, un modelo MoE de 162,68 GB en BF16 que se ejecuta completo (48 capas) en una GPU de portatil con 12 GB de VRAM y en una RTX 5090 de 32 GB, manteniendo el 100 % de los pesos originales y la aritmetica de los expertos exacta bit a bit. La idea central es cambiar la pregunta de "cuantos bits se pueden tirar" a "cuanta memoria necesitan los bits originales": los pesos se almacenan comprimidos sin perdida y solo una fraccion de los expertos reside en GPU en cada momento, leyendo el resto de disco.

Es relevante ahora porque propone una via alternativa a la cuantizacion para modelos MoE de gran tamano, aunque el propio autor lo califica como experimental: "funciona, pero no esta listo". Requiere un runtime propio (no es compatible con Ollama, LM Studio ni llama.cpp) y un paquete de modelo de aproximadamente 115 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia y formato de compresion sin perdida para modelos MoE (modelo de referencia: Qwen3-Next-80B-A3B) |
| Parametros totales | No disponible en el repositorio (el modelo de referencia Qwen3-Next-80B-A3B tiene 80B) |
| Parametros activos | No disponible en el repositorio (el modelo de referencia activa 3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ninguna: BF16 sin perdida (compresion lossless, no cuantizacion) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete ReBF propietario (no contiene pesos este repo; el paquete de Qwen3-Next-80B-A3B-Instruct-ReBF ocupa unos 115 GB) |

## Arquitectura y entrenamiento

ReBF-CUDA no es un modelo entrenado, sino un backend de inferencia. Los expertos del modelo MoE se leen del paquete ReBF, se mantienen empaquetados en slots de memoria de GPU y se calculan alli mediante kernels CUDA propios. El resto del modelo (atencion, normalizaciones, enrutamiento y capa de salida) se ejecuta a traves de PyTorch y unos pocos kernels adicionales. El formato almacena los pesos en menos bits sin perdida y explota la dispersion de activacion de los MoE: un token solo toca una parte pequena de los expertos, y el resto puede permanecer en disco.

En el caso medido con Qwen3-Next-80B-A3B-Instruct (48 capas, 24.576 expertos en total), la aritmetica de los expertos es exacta bit a bit: 737.280 de 737.280 filas coinciden con la aritmetica declarada del formato en las capas 0, 12, 24 y 47. Sin embargo, el resto del modelo pasa por productos matriciales de PyTorch, que suman en un orden distinto al de MLX (motor de Apple Silicon), por lo que la salida no es identica bit a bit al motor de Apple: 949 de 960 y 950 de 960 tokens siguientes coinciden en las dos maquinas probadas. No existe modo exacto en este backend.

## Capacidades

- Inferencia de modelos MoE en BF16 completo sin cuantizacion ni perdida de pesos.
- Ejecucion de todas las capas de un modelo de 80B (162,68 GB en BF16) en GPUs de 12 GB o 32 GB de VRAM.
- Gestion de expertos por slots en memoria de GPU con lectura selectiva desde disco.
- Aritmetica de expertos exacta bit a bit mediante kernels CUDA.
- Compatibilidad con los mismos ficheros de paquete que el motor de Apple Silicon.
- Soporte de conversaciones multi-turno (medido con seis conversaciones y 966 tokens).
- Ajuste del presupuesto de memoria de GPU para expertos mediante el parametro `--slots`.
- No dispone de tool calling, vision, audio ni modo de razonamiento documentados; no es un modelo de proposito general sino un runtime.

## Casos de uso

- Evaluacion de modelos MoE de gran tamano en hardware limitado: permite probar un modelo de 80B en BF16 completo en una GPU de portatil de 12 GB, algo inviable con los runtimes convencionales sin cuantizar.
- Investigacion sobre formatos de compresion sin perdida: sirve como banco de pruebas para medir el impacto de la compresion lossless y del intercambio de expertos con disco en la calidad de la salida.
- Reproduccion de resultados del motor de Apple Silicon en GPUs NVIDIA: el backend permite comparar tokens generados frente a la ejecucion en Mac (949-950 de 960 tokens iguales en las pruebas).
- Validacion de kernels CUDA para aritmetica BF16 exacta: los tests de 737.280 filas frente a la aritmetica declarada del formato son utiles para verificar implementaciones de bajo nivel.
- Desarrollo de motores de inferencia alternativos: el codigo y el protocolo de slots sirven de base para integrar ReBF en otros backends o para construir el conversor de checkpoints (aun no disponible).
- Experimentacion con presupuestos de VRAM: el parametro `--slots` permite trazar curvas de velocidad frente a memoria (de 10,4 tok/s con 4 GB a 15,6 tok/s con 26,9 GB en RTX 5090), util para planificar despliegues.
- Analisis de cuellos de botella de E/S: las metricas de lecturas de disco por token (42 lecturas y 31 ms de 64 ms en RTX 5090; 66 lecturas y 128 ms de 216 ms en RTX 5070 Ti Laptop) permiten estudiar el equilibrio entre VRAM y almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica mediciones de rendimiento del motor de inferencia:

| Metrica | RTX 5090 (32 GB, Linux) | RTX 5070 Ti Laptop (12 GB, Windows) |
|---|---|---|
| Velocidad (6 conversaciones, 966 tokens) | 15,6 tokens/s (64 ms/token) | 4,6 tokens/s (216 ms/token) |
| Expertos en GPU | 5.811 de 24.576 (24 %), en 26,9 GB | 1.104 (4 %), en 5,4 GB |
| Lectura de expertos de disco | 31 ms de 64, 42 lecturas/token | 128 ms de 216, 66 lecturas/token |
| Aritmetica de expertos (capas 0, 12, 24, 47) | 737.280 de 737.280 filas exactas | 737.280 de 737.280 |
| Siguiente token igual al motor de Apple | 949 de 960 | 950 de 960 |
| Texto identico palabra por palabra (6 conversaciones) | 2 | 1 |
| Software | Ubuntu 24.04, PyTorch 2.15.0 + CUDA 13.2, CuPy 14.2.0 | Windows, PyTorch 2.14.1 + CUDA 13, CuPy 14.2 |

Escalado con memoria de GPU para expertos en RTX 5090 (`--slots`):

| GB para expertos | 4 | 8 | 16 | 26,9 |
|---|---|---|---|---|
| Tokens/s | 10,4 | 12,3 | 13,2 | 15,6 |
| Expertos movidos a GPU por token | 224 | 167 | 109 | 67 |
| Siguiente token igual al motor de Apple (de 960) | 949 | 949 | 949 | 949 |

## Requisitos de hardware

- VRAM: el backend funciona con 12 GB (RTX 5070 Ti Laptop, 4 % de expertos en GPU) y con 32 GB (RTX 5090, 24 % de expertos). Se ha demostrado una relacion de mas de 12 veces el tamano del modelo respecto a la memoria de GPU.
- Memoria de host: aproximadamente 41 GB con la configuracion por defecto (`--ram 32`); el autor indica que no se probo con menos.
- Almacenamiento: el paquete del modelo ocupa unos 115 GB y se lee desde disco durante la inferencia.
- GPU recomendadas: RTX 5090 (32 GB) y RTX 5070 Ti Laptop (12 GB) son las unicas medidas. No hay datos para A100, H100 ni otras.
- Cabe en GPU de consumo: si, en las dos GPUs de consumo citadas.
- Opciones de despliegue: runtime propio con CUDA y PyTorch; no es compatible con vLLM, llama.cpp, Ollama, LM Studio ni TGI.
- Latencia y throughput: 64 ms/token (15,6 tok/s) en RTX 5090 y 216 ms/token (4,6 tok/s) en RTX 5070 Ti Laptop, con seis conversaciones de 966 tokens.
- Otros requisitos: el autor recomienda usar un asistente de codigo con el fichero `AGENTS.md` para la puesta en marcha.

## Comparativa con modelos similares

No disponible. El repositorio no incluye comparativas con otros motores de inferencia ni con modelos de la misma categoria; la unica referencia es el motor de Apple Silicon del mismo formato, sin comparacion en igualdad de condiciones (maquinas y discos distintos).

## Limitaciones y advertencias

- Estado experimental: el propio autor indica que "funciona, pero no esta listo" y que debe tomarse como algo para probar, no para usar.
- La salida no es identica bit a bit al motor de Apple Silicon, porque el resto del modelo (fuera de los expertos) pasa por PyTorch; no existe modo exacto.
- No hay comparacion en igualdad de condiciones con el motor de Apple (maquinas y discos distintos).
- Requiere mucha memoria de host (unos 41 GB con la configuracion por defecto); no se ha probado con menos.
- El conversor de checkpoints originales, el motor de Apple Silicon y la especificacion escrita del formato no estan disponibles todavia.
- El repositorio no contiene pesos; el paquete del modelo (unos 115 GB) debe descargarse aparte.
- Solo soporta un modelo: Qwen3-Next-80B-A3B.
- Solo funciona en GPUs NVIDIA (CUDA); no hay soporte para otros aceleradores.
- No es compatible con los runtimes habituales (Ollama, LM Studio, llama.cpp, vLLM, TGI).
- Licencia Apache-2.0: permite uso comercial, pero el estado experimental y la ausencia de tests de calidad del modelo desaconsejan su uso en produccion.
- No hay datos sobre sesgos, alucinacion, idiomas ni longitud de contexto del modelo de referencia en la informacion disponible.
- De las 10 predicciones registradas antes de la ejecucion en RTX 5090, se cumplieron 6 y una en parte; entre los fallos, los ficheros del paquete no eran todos identicos byte a byte a los generados en Mac (los tensores si).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rin1101/ReBF-CUDA
- Paquete del modelo de referencia: https://huggingface.co/Rin1101/Qwen3-Next-80B-A3B-Instruct-ReBF
