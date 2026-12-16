# unigilby/Qwen4-35B-A3B-SiOQ-9.1bpw-sm12x

## Resumen

`unigilby/Qwen4-35B-A3B-SiOQ-9.1bpw-sm12x` es un checkpoint derivado del modelo base `Qwen/Qwen4-35B-A3B`, publicado por el usuario `unigilby` en formato SiOQ con una cuantizacion nominal de 9,1 bits por peso (bpw) orientada a arquitecturas Blackwell sm_12x. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base es multimodal (entrada de imagen y texto, salida de texto), y el repositorio ocupa 41,2 GB.

El checkpoint se distribuye bajo licencia Apache 2.0 y se ha marcado con la etiqueta `moved`: la model card indica que todos los releases SiOQ se han consolidado en la organizacion `OpenSiOQ`, y que este pack concreto vive ahora en `OpenSiOQ/Qwen4-35B-A3B`, subcarpeta `9.1bpw-FP6/`. Se describe como un contenedor canonico SiOQ v0.9.3 con ejecucion zero-copy sobre Blackwell sm_12x y Volta sm_70, usando el runtime `gilby/TensorFold` (rama `sioq`).

Su relevancia es principalmente practica: ofrece una via de despliegue cuantizada de un modelo MoE de 35B parametros totales con solo unos 3B activos, pensada para reducir huella de memoria y mantener precision mediante un formato de pesos especifico (SiOQ) en lugar de GGUF o safetensors convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del sufijo A3B del modelo base; detalles no disponibles) |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SiOQ 9.1 bpw (FP6 en la subcarpeta consolidada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SiOQ (contenedor canonico SIOQ_ABI_CANONICAL = 16); libreria `tensorfold` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `Qwen/Qwen4-35B-A3B` mas alla de lo que sugiere su nombre: un transformer de mezcla de expertos (MoE) con 35B parametros totales y aproximadamente 3B activos por token. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras etapas de alineamiento.

La innovacion tecnica destacable de este checkpoint no esta en el entrenamiento sino en el formato de empaquetado: SiOQ v0.9.3, un contenedor canonico universal disenado para evitar duplicacion por ABI de hardware. Segun la model card, el pack 9.1bpw-FP6 puede ejecutarse zero-copy tanto en Blackwell sm_12x como en Volta sm_70, lo que sugiere un formato de pesos con layout alineado a memoria de GPU y sin necesidad de conversion en tiempo de carga. El runtime asociado es `TensorFold` (rama `sioq`), una libreria no estandar en el ecosistema habitual (no es transformers, vLLM ni llama.cpp).

## Capacidades

- Generacion de texto y procesamiento de imagenes (pipeline `image-text-to-text`), lo que implica capacidad multimodal de vision-lenguaje.
- Razonamiento y generacion de codigo: capacidades esperables de la familia Qwen4, aunque no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas aparece vacio).
- Capacidad especial: ejecucion zero-copy en Blackwell sm_12x y Volta sm_70 mediante el contenedor SiOQ.

## Casos de uso

- Despliegue multimodal en produccion con presupuesto de VRAM ajustado: el formato 9,1 bpw reduce el peso del modelo frente a FP16 (que rondaria 70 GB para 35B parametros) hasta aproximadamente 40 GB, permitiendo servir un modelo de vision-lenguaje en una unica GPU de 48 GB o en dos de 24 GB.
- Inferencia en hardware Blackwell sm_12x: el pack esta optimizado para sm_12x con ejecucion zero-copy, por lo que es adecuado para entornos con GPUs Blackwell donde se quiera evitar la conversion de pesos al arrancar.
- Evaluacion de precision de cuantizacion: al ser un checkpoint derivado de un modelo base conocido, sirve para comparar la degradacion de calidad de SiOQ 9,1 bpw frente al modelo original en tareas de vision-lenguaje.
- Prototipado de pipelines image-text-to-text: el pipeline declarado permite usarlo como base para tareas de descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de documentos con imagen.
- Investigacion sobre formatos de pesos alternativos: el contenedor canonico SIOQ_ABI_CANONICAL = 16 y la rama `sioq` de TensorFold son utiles para estudiar empaquetados sin duplicacion por ABI de hardware.
- Migracion a la version consolidada: cualquier uso en produccion deberia apuntar a `OpenSiOQ/Qwen4-35B-A3B` (subcarpeta `9.1bpw-FP6/`), por lo que este repo sirve como referencia historica del movimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 41,2 GB en disco, coherente con 35B parametros a 9,1 bpw (35 x 9,1 / 8 = 39,8 GB de pesos). A eso hay que sumar memoria para KV cache y activaciones, por lo que se necesita aproximadamente 44-48 GB de VRAM en una unica GPU o reparto entre varias.
- GPU recomendadas: el formato esta orientado a Blackwell sm_12x (serie B200/GB200) y declara compatibilidad con Volta sm_70 (V100). No se mencionan Ampere, Ada ni Hopper.
- Cabe en GPU consumer: no con los datos disponibles; 41,2 GB de pesos exceden la VRAM de cualquier GPU consumer actual (maximo 24 GB en RTX 4090), salvo reparto entre varias.
- Opciones de despliegue: runtime `gilby/TensorFold` (rama `sioq`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La ejecucion zero-copy en sm_12x sugiere menor overhead de carga, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| unigilby/Qwen4-35B-A3B-SiOQ-9.1bpw-sm12x | 35B totales / 3B activos | no disponible | Apache 2.0 | SiOQ, repo marcado como `moved` |
| OpenSiOQ/Qwen4-35B-A3B (9.1bpw-FP6) | 35B totales / 3B activos | no disponible | Apache 2.0 | SiOQ consolidado, ubicacion activa |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Pesos originales del modelo base |

La diferencia principal entre las tres variantes es el formato de pesos y la ubicacion: el modelo base ofrece el checkpoint original, `OpenSiOQ` el contenedor canonico consolidado y este repo una copia previa al movimiento. No hay datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- Repositorio marcado como `moved`: la model card indica que el desarrollo activo esta en `OpenSiOQ/Qwen4-35B-A3B`; usar este repo puede llevar a versiones desactualizadas.
- Formato no estandar: SiOQ requiere el runtime `TensorFold` (rama `sioq`), lo que limita la portabilidad frente a GGUF, safetensors o integraciones con vLLM/llama.cpp.
- Compatibilidad de hardware restringida: el pack esta orientado a Blackwell sm_12x y Volta sm_70; no se declara soporte para Ampere, Ada ni Hopper.
- Cuantizacion a 9,1 bpw: aunque es una precision relativamente alta, implica una perdida de calidad no cuantificada frente al modelo base, sin benchmarks publicados que la midan.
- Idiomas no declarados: el campo de idiomas esta vacio, por lo que no se puede asumir cobertura multilingue concreta.
- Riesgo de alucinacion y sesgos: no hay informacion sobre evaluaciones de seguridad, sesgos o tasas de alucinacion del modelo base ni de esta cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `Qwen/Qwen4-35B-A3B` y del runtime TensorFold antes de desplegar en produccion.
- Popularidad muy baja (19 descargas, 0 likes): no hay evidencia comunitaria de validacion del checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unigilby/Qwen4-35B-A3B-SiOQ-9.1bpw-sm12x
- Ubicacion consolidada: https://huggingface.co/OpenSiOQ/Qwen4-35B-A3B
- Organizacion OpenSiOQ: https://huggingface.co/OpenSiOQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
