# StuartRiffle/Qwen4-35B-A3B-Flashbang

## Resumen

Qwen4-35B-A3B-Flashbang es un paquete de pesos redistribuidos por StuartRiffle para el motor de inferencia Flashbang, un servidor local compatible con la API de OpenAI disenado para GPUs NVIDIA y orientado a alto rendimiento con muchos agentes concurrentes. No es un modelo nuevo: contiene los tensores del modelo base Qwen/Qwen4-35B-A3B en cuantizaciones GGUF de Unsloth (Q2, Q3, Q4 y Q6), empaquetados en ficheros ZIP sin compresion junto con la capa MTP, el codificador de vision, el tokenizer y la plantilla de chat.

El paquete anade dos componentes que no estan en el modelo original: el drafter DFlash2 de RadixArk/Qwen4-35B-A3B-Dflash2 (matrices convertidas a Q8_0) para decodificacion especulativa, y una abliteracion comunitaria de SC117 que se aplica en tiempo de ejecucion mediante ediciones de pocos MB sobre las matrices del modelo base. El modelo base es un Mixture-of-Experts de 35B parametros totales y 3B activos, con licencia Apache 2.0.

Su relevancia es practica: permite desplegar un MoE de 35B con vision, MTP y decodificacion especulativa en un servidor local compatible con OpenAI, pensado para cargas de trabajo con multiples agentes. La contrapartida es que solo funciona con Flashbang: no es un GGUF estandar y llama.cpp u otros motores no pueden cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capa MTP y codificador de vision; inferida del nombre y del contenido del paquete |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2 (UD-IQ2_S), Q3 (UD-Q3_K_XL), Q4 (UD-Q4_K_XL), Q6 (UD-Q6_K_XL); drafter DFlash2 en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos del modelo base); el drafter DFlash2 no declara licencia |
| Formato de pesos | ZIP sin compresion con tensores GGUF + MTP + vision encoder + tokenizer + chat template (solo Flashbang) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts con 35B parametros totales y 3B activos por token. El paquete incluye la capa MTP (multi-token prediction), que Flashbang usa por defecto para decodificacion especulativa, y el codificador de vision del modelo base. Ademas incorpora el drafter DFlash2 de RadixArk, con matrices convertidas a Q8_0, que Flashbang activa cuando la opcion `dflash` esta habilitada.

La abliteracion de SC117 proyecta fuera dos direcciones de rechazo (una para modo thinking y otra para modo sin thinking) en 78 matrices que escriben al residual stream en las capas 8 a 33: salidas de atencion o GDN, experto compartido y proyecciones down de los expertos enrutados. No se modifican los pesos: son ediciones de pocos MB que Flashbang (versiones posteriores a 0.11.0) aplica en tiempo de ejecucion cuando el ajuste `abliterated` esta activo, desactivado por defecto. No hay datos disponibles sobre tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Capacidades de vision gracias al codificador de vision incluido en el paquete.
- Decodificacion especulativa mediante la capa MTP (por defecto) o el drafter DFlash2 (opcional).
- Servidor local compatible con la API de OpenAI, orientado a muchos agentes concurrentes.
- Modo abliterado opcional que elimina las direcciones de rechazo del modelo base.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Servidor local multiagente: Flashbang esta disenado para throughput con muchos agentes concurrentes, por lo que el paquete encaja en entornos donde varios agentes comparten una GPU NVIDIA y necesitan una API compatible con OpenAI.
- Inferencia con vision en local: el codificador de vision incluido permite procesar imagenes sin depender de servicios en la nube.
- Decodificacion especulativa de bajo coste: activar `dflash` con el drafter Q8_0 incluido puede reducir la latencia de generacion respecto a la decodificacion autoregresiva estandar.
- Despliegue en GPUs con poca VRAM: las cuantizaciones Q2 y Q3 reducen el espacio de memoria a costa de calidad, utiles para pruebas o entornos con recursos limitados.
- Evaluacion de seguridad y red-teaming: el modo abliterado, que reduce los rechazos de 96 a 2 sobre 100 peticiones daninas en Q4, sirve para estudiar comportamiento de modelos sin guardrails en entornos controlados.
- Integracion con pipelines existentes de API OpenAI: al ser compatible con esa API, se puede sustituir un endpoint remoto por uno local sin cambiar el codigo cliente.
- Prototipado de agentes con contexto largo: no hay datos de longitud de contexto, por lo que conviene verificar el limite antes de usarlo en tareas que dependan de ventanas extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 547.7 GB e incluye las cuatro cuantizaciones, el drafter y el codificador de vision. Cada paquete individual corresponde a una cuantizacion de un MoE de 35B.
- GPU recomendadas: NVIDIA, requisito del motor Flashbang; no se especifican modelos concretos.
- GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente Flashbang (instalador en Windows disponible en su pagina de releases); llama.cpp y otros motores no pueden cargar estos paquetes.
- Latencia y throughput: no disponibles; el proyecto se presenta como orientado a throughput con muchos agentes concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Flashbang | 35B totales / 3B activos | no disponible | Apache 2.0 | ZIP Flashbang | Solo Flashbang; incluye MTP, vision, DFlash2 y abliteracion opcional |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | no disponible | Modelo base original |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Cargable en llama.cpp y motores GGUF; origen de los tensores del paquete |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no declarada | no disponible | Drafter de decodificacion especulativa incluido en el paquete |

## Limitaciones y advertencias

- Solo funciona con Flashbang: no es un GGUF estandar y llama.cpp u otros motores no pueden cargarlo.
- El modo abliterado elimina los guardrails integrados: con el activado, el Q4 rechaza 2 de 100 peticiones daninas frente a 96 con el desactivado. Requiere moderacion propia y solo debe usarse en entornos controlados.
- El drafter DFlash2 no declara licencia, lo que puede ser un riesgo legal en uso comercial.
- No hay datos de longitud de contexto, idiomas soportados, benchmarks ni requisitos de VRAM en la informacion disponible.
- El modelo base es un MoE de 35B: las cuantizaciones Q2 y Q3 pueden degradar la calidad de forma notable.
- El repositorio tiene 0 descargas y 2 likes, por lo que no hay evidencia de uso en produccion.
- Las ediciones de abliteracion se aplican en tiempo de ejecucion solo en versiones de Flashbang posteriores a 0.11.0.

## Enlaces

- https://huggingface.co/StuartRiffle/Qwen4-35B-A3B-Flashbang
- https://github.com/StuartRiffle/Flashbang
- https://github.com/StuartRiffle/Flashbang/releases
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- https://huggingface.co/datasets/mlabonne/harmful_behaviors
