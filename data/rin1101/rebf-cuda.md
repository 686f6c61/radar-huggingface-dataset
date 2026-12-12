# Rin1101/ReBF-CUDA

## Resumen

ReBF-CUDA es el backend experimental para GPUs NVIDIA del formato y motor de inferencia ReBF, desarrollado por Rin1101. No es un modelo de lenguaje en si, sino un repositorio de codigo que implementa la ejecucion de modelos MoE en precision BF16 completa sobre CUDA, sin cuantizacion, sin destilacion y sin eliminar expertos. El modelo de referencia que demuestra es Qwen3-Next-80B-A3B-Instruct, con 80.000 millones de parametros totales y 3.000 millones activos por token.

La propuesta tecnica central es reinterpretar el almacenamiento de los pesos BF16: en lugar de asumir 16 bits por peso, el formato aprovecha que los valores reales de estos checkpoints ocupan aproximadamente 10,48 bits de entropia, empaquetandolos en un layout de 11,2 a 11,4 bits sin perdida. Combinado con una gestion de memoria que mantiene solo una fraccion de los expertos en VRAM y lee el resto desde disco, permite ejecutar un modelo de 162,68 GB en una GPU de portatil con 12 GB.

El repositorio es explicitamente una vista previa: el autor indica que "funciona, pero no esta listo". Incluye codigo fuente y una referencia medida, pero no contiene pesos. La licencia es Apache-2.0 y la fecha de publicacion es diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (modelo de referencia: Qwen3-Next-80B-A3B) |
| Parametros totales | 80.000 millones (modelo de referencia) |
| Parametros activos | 3.000 millones por token (modelo de referencia) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Sin cuantizacion; empaquetado lossless BF16 a 11,2-11,4 bits por peso (layout directo en GPU) y codigo de 10,515 bits (decodificacion valor a valor) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquetes ReBF propietarios (no safetensors ni GGUF); el repositorio no contiene pesos |

## Arquitectura y entrenamiento

ReBF-CUDA no entrena ningun modelo: es un motor de inferencia. La arquitectura subyacente del modelo de referencia es un transformer MoE con 48 capas y 24.576 expertos en total. El motor lee los expertos desde el paquete ReBF, los mantiene empaquetados en slots de memoria de GPU y los computa alli mediante kernels CUDA propios; el resto del modelo (atencion, normalizaciones, routing y capa de salida) pasa por PyTorch y unos pocos kernels auxiliares.

La innovacion tecnica es doble. Por un lado, el empaquetado lossless: los pesos BF16 se comprimen a 11,2-11,4 bits sin perdida y se decodifican bit a bit, con un codigo alternativo de 10,515 bits que queda un 0,3% por encima de la entropia medida. Por otro, la gestion de memoria por demanda: un token solo activa una fraccion pequena de los expertos, de modo que el resto puede permanecer en disco. No hay datos de entrenamiento, RLHF ni DPO porque no se entrena ningun modelo.

## Capacidades

- Ejecucion de inferencia de modelos MoE BF16 completos sin cuantizacion, sin destilacion y sin modificar el router.
- Preservacion del 100% de los pesos BF16 originales: los mismos ficheros de paquete que en Apple Silicon.
- Aritmetica de expertos exacta al bit: 737.280 de 737.280 filas coinciden con la aritmetica declarada del formato (capas 0, 12, 24 y 47).
- Ejecucion de modelos que superan en mas de 12 veces la memoria de GPU disponible.
- Generacion de texto autoregresiva a traves del modelo de referencia Qwen3-Next-80B-A3B-Instruct.
- Soporte de conversaciones multi-turno (las mediciones usan seis conversaciones, 966 tokens).
- No incluye tool calling, vision, audio ni modo thinking propios: esas capacidades dependerian del modelo de referencia, no del motor.
- No es bit-identico al motor de Apple: el resto del modelo usa productos matriciales de PyTorch con otro orden de suma, por lo que las salidas divergen cuando dos tokens estan casi empatados.

## Casos de uso

- Investigacion en compresion lossless de pesos: el repositorio sirve para reproducir y auditar el empaquetado de 11,2-11,4 bits y verificar la igualdad bit a bit de la aritmetica de expertos en GPU.
- Evaluacion de motores de inferencia out-of-core: util para medir el compromiso entre VRAM asignada a expertos y velocidad (de 10,4 a 15,6 tokens por segundo en una RTX 5090 segun los slots configurados).
- Prototipado en hardware de consumo: permite probar un modelo de 80B en una GPU de portatil de 12 GB, adecuado para experimentacion, no para produccion.
- Validacion cruzada de backends: comparar las salidas del motor CUDA con las del motor Apple Silicon alimentando los mismos tokens para detectar divergencias numericas.
- Docencia y demostracion de arquitecturas MoE: ilustra como un token activa solo una fraccion de los expertos y como el resto puede residir en disco.
- Desarrollo de kernels CUDA para decodificacion de pesos empaquetados: el codigo sirve como base para optimizar la lectura de expertos desde disco (42 a 66 lecturas por token en las pruebas).

## Benchmarks y rendimiento

| Metrica | RTX 5090 (32 GB, Linux) | RTX 5070 Ti Laptop (12 GB, Windows) |
|---|---|---|
| Velocidad (6 conversaciones, 966 tokens) | 15,6 tokens/s (64 ms/token) | 4,6 tokens/s (216 ms/token) |
| Expertos en VRAM | 5.811 de 24.576 (24%), en 26,9 GB | 1.104 (4%), en 5,4 GB |
| Lectura de expertos desde disco | 31 ms de 64, 42 lecturas/token | 128 ms de 216, 66 lecturas/token |
| Filas de expertos exactas al bit | 737.280 de 737.280 | 737.280 de 737.280 |
| Siguiente token igual al run de Apple | 949 de 960 | 950 de 960 |
| Texto identico palabra por palabra (6 conversaciones) | 2 | 1 |

Escalado de VRAM para expertos en la RTX 5090:

| GB para expertos | 4 | 8 | 16 | 26,9 |
|---|---|---|---|---|
| Tokens por segundo | 10,4 | 12,3 | 13,2 | 15,6 |
| Expertos movidos a VRAM por token | 224 | 167 | 109 | 67 |
| Siguiente token igual al de Apple (de 960) | 949 | 949 | 949 | 949 |

## Requisitos de hardware

- VRAM: desde 12 GB en una RTX 5070 Ti Laptop (4% de expertos en GPU) hasta 32 GB en una RTX 5090 (24% de expertos). El consumo de memoria de host es elevado: unos 41 GB con la configuracion empleada.
- GPU recomendadas: RTX 5090 (32 GB) y RTX 5070 Ti Laptop (12 GB) son las unicas medidas; no hay datos para A100, H100 ni otras RTX.
- Cabe en GPU de consumo: si, con 12 GB se ejecuta el modelo completo a 4,6 tokens/s.
- Software probado: Ubuntu 24.04 con PyTorch 2.15.0 + CUDA 13.2 y CuPy 14.2.0; Windows con PyTorch 2.14.1 + CUDA 13 y CuPy 14.2.
- Opciones de despliegue: solo el motor ReBF-CUDA propietario; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 64 ms por token en RTX 5090 y 216 ms por token en RTX 5070 Ti Laptop, con 42 y 66 lecturas de disco por token respectivamente.

## Comparativa con modelos similares

| Motor / formato | Precision | Requisito de VRAM | Velocidad medida | Licencia |
|---|---|---|---|---|
| ReBF-CUDA (este repo) | BF16 lossless (11,2-11,4 bits/peso) | 12 GB (parcial) a 32 GB | 4,6-15,6 tokens/s | Apache-2.0 |
| ReBF (Apple Silicon) | BF16 lossless, mismos paquetes | no disponible | no disponible | Apache-2.0 |
| Cuantizacion convencional (GGUF/AWQ) | Reducida con perdida | Menor | no disponible | Segun implementacion |

No se dispone de datos de rendimiento de motores alternativos sobre el mismo modelo y hardware en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental: el propio autor lo describe como algo para probar, no para usar; la API y el comportamiento cambiaran.
- No es bit-identico al motor de Apple: solo la aritmetica de expertos es exacta; el resto depende de PyTorch y diverge cuando dos tokens estan casi empatados. No existe modo exacto.
- Consumo elevado de memoria de host: aproximadamente 41 GB con la configuracion de referencia, lo que limita el hardware anfitrion.
- Sin comparacion en igualdad de condiciones con el motor de Apple: se usaron maquinas y discos distintos.
- Dependencia de lectura desde disco: entre 42 y 66 lecturas de expertos por token, con la latencia de almacenamiento como cuello de botella principal.
- Un solo modelo soportado: Qwen3-Next-80B-A3B; no hay evidencia de generalizacion a otros checkpoints.
- Sin datos de sesgos, alucinacion ni cobertura idiomatica del modelo de referencia en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial del codigo, pero el estado experimental y la ausencia de garantias lo desaconsejan en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rin1101/ReBF-CUDA
- Repositorio principal (Apple Silicon): https://huggingface.co/Rin1101/ReBF
- Convertidor de paquetes: https://huggingface.co/Rin1101/ReBF-Converter
- Paquete listo para ejecutar: https://huggingface.co/Rin1101/Qwen3-Next-80B-A3B-Instruct-ReBF
