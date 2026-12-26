# ziemkowski/Hy4.1-flash-oQ3e-mtp

## Resumen

Hy4.1-flash-oQ3e-mtp es una cuantización mixta del modelo Hy4.1-flash (familia hy_v4_flash), publicada por el usuario ziemkowski en el ecosistema oMLX. La conversión se ha realizado con la herramienta oQ de oMLX v0.8.9, que aplica cuantización de precisión mixta sobre el checkpoint original para reducir su huella en disco y memoria manteniendo una media efectiva de 4,140 bits por peso.

El repositorio incluye el modelo de lenguaje (218,939B de pesos lógicos), un módulo de visión (0,467B) y una cabeza MTP (0,852B), lo que suma 220,258B de pesos lógicos almacenados en 106,157 GiB. La variante incorpora un "drafter" DFly2.1 para decodificación especulativa mediante MTP, que requiere la ejecución del PR#7000 de oMLX para funcionar.

Su relevancia radica en que permite ejecutar un modelo de más de 220.000 millones de parámetros lógicos en hardware Apple con un formato de cuantización optimizado para MLX, a costa de depender de una versión concreta del runtime y de un despliegue mayormente experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabeza MTP (no se especifica el tipo interno de atención) |
| Parametros totales | 220,258B de pesos lógicos (218,939B LM + 0,467B visión + 0,852B MTP) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta oQ: affine 3-bit grupo 64, affine 4-bit grupo 32, affine 8-bit grupo 64, BF16, FP32 e I32; media efectiva 4,140 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors para MLX (librería mlx) |

Desglose de almacenamiento por componente:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 218,939B | 112,129 GB / 104,428 GiB |
| Visión | 0,467B | 0,933 GB / 0,869 GiB |
| Cabeza MTP | 0,852B | 0,923 GB / 0,860 GiB |
| Total | 220,258B | 113,985 GB / 106,157 GiB |

Distribución de precisión:

| Formato de almacenamiento | Pesos logicos | Porcentaje | Almacenamiento | Bits/peso efectivos |
|---|---|---|---|---|
| Affine 3-bit, grupo 64 | 148,579B | 67,457% | 60,539 GiB | 3,50 |
| Affine 4-bit, grupo 32 | 63,361B | 28,767% | 36,881 GiB | 5,00 |
| Affine 8-bit, grupo 64 | 7,758B | 3,522% | 7,677 GiB | 8,50 |
| BF16 | 0,551B | 0,250% | 1,026 GiB | 16,00 |
| FP32 | 0,009B | 0,004% | 0,033 GiB | 32,00 |
| I32 | 0,000B | 0,000% | 0,002 GiB | 32,00 |
| Total | 220,258B | 100% | 106,157 GiB | 4,140 |

## Arquitectura y entrenamiento

El checkpoint corresponde a un modelo de lenguaje multimodal de la familia hy_v4_flash, con un módulo de visión y una cabeza de predicción multi-token (MTP), asociada a un drafter DFly2.1 para decodificación especulativa. La model card no documenta el tipo exacto de atención ni la configuración de capas, por lo que no se puede confirmar si la arquitectura base es transformer denso, MoE o híbrida.

La cuantización se ha realizado con oQ (oMLX v0.8.9) sobre el checkpoint original. El 67,457% de los pesos lógicos se almacena en affine 3-bit con grupo 64, el 28,767% en affine 4-bit con grupo 32 y el 3,522% en affine 8-bit con grupo 64, dejando en BF16 el 0,250%. Este esquema de precisión mixta preserva capas sensibles en mayor precisión y comprime el grueso de los pesos a 3 bits.

La model card no aporta detalles sobre el proceso de entrenamiento original: no indica número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras técnicas de ajuste.

## Capacidades

- Generación de texto en el modelo de lenguaje.
- Procesamiento visual, dado que el checkpoint incluye un módulo de visión (0,467B).
- Decodificación especulativa mediante la cabeza MTP y el drafter DFly2.1, pensada para acelerar la inferencia en runtime oMLX.
- Razonamiento y código: no disponible; la model card no detalla capacidades específicas.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización mixta permiten ejecutar un modelo de 220,258B de pesos lógicos en equipos macOS con memoria unificada, algo inviable en BF16 (que superaría los 440 GB solo en pesos).
- Evaluación de decodificación especulativa: la cabeza MTP y el drafter DFly2.1 permiten medir el beneficio de throughput en oMLX respecto a decodificación autorregresiva clásica, útil para investigación sobre aceleración de inferencia.
- Investigación sobre cuantización de precisión mixta: el desglose detallado por bits y grupos permite estudiar el impacto de asignar 3, 4 y 8 bits a distintos módulos sobre la calidad de salida.
- Prototipado multimodal en local: el módulo de visión incluido permite probar tareas de descripción de imágenes o preguntas visuales sin depender de servicios en la nube.
- Benchmarking de pipelines MLX: el repo sirve como caso de prueba para comparar rendimiento de oMLX v0.8.9 o superiores frente a otras herramientas de cuantización en macOS.
- Pruebas de despliegue experimental: para equipos que necesitan validar el PR#7000 de oMLX y la integración del drafter antes de adoptar versiones estables del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 113,985 GB (106,157 GiB) de pesos en el repositorio; el repo ocupa 114,0 GB.
- Memoria para inferencia: no se ha publicado una estimación oficial; a partir de los 106,157 GiB de pesos sería necesario hardware Apple con memoria unificada superior a esa cifra, además del overhead del KV cache y del runtime.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (las cifras de pesos apuntan a configuraciones de gama alta, sin especificar modelo concreto en la model card).
- Cabeza MTP y drafter DFly2.1: requieren oMLX con el PR#7000 para ejecutarse.
- Opciones de despliegue: librería mlx y runtime oMLX (v0.8.9 para la cuantización). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-oQ3e-mtp | 220,258B lógicos (4,140 bits/peso) | no disponible | no disponible | no disponible | Hugging Face (ziemkowski) |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si se permite uso comercial o si existen restricciones.
- La cuantización a 3 bits del 67,457% de los pesos puede degradar la calidad frente al checkpoint original, aunque el autor no publica evaluaciones comparativas.
- Requiere oMLX con el PR#7000 para ejecutar el drafter DFly2.1; sin esa versión la decodificación especulativa no funciona correctamente.
- Dependencia del ecosistema MLX: no es directamente ejecutable en GPUs NVIDIA ni en stacks como vLLM o llama.cpp sin conversión adicional.
- Los 106,157 GiB de pesos exigen hardware Apple con memoria unificada muy grande; no cabe en equipos con memoria estándar.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide validar su comportamiento en tareas concretas.
- Al tratarse de una publicación de usuario con 0 descargas y 0 likes, carece de validación comunitaria.
- El alcance del recuento de parámetros no está verificado por Hugging Face.
- Riesgo de alucinación: no disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ziemkowski/Hy4.1-flash-oQ3e-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- PR#7000 de oMLX (drafter DFly2.1): https://github.com/jundot/omlx/pull/7000
