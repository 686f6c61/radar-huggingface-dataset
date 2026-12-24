# SempaiGG/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF es la version cuantizada en formato GGUF, para su uso con llama.cpp, del modelo Dory2.0-4B de NVIDIA, un modelo de lenguaje de 4.116.202.816 parametros (aproximadamente 4B) desarrollado por NVIDIA Labs dentro de la familia Nemotron. Su rasgo diferencial es que no es un transformer convencional: emplea una arquitectura hibrida de "looped hybrid gated delta product (GDP)" con recurrencia latente elastica, en la que un bloque compartido de capas se aplica repetidamente (de 1 a 4 veces, segun la peticion) para incrementar el computo por token sin anadir parametros.

El modelo esta orientado a razonamiento general con una huella pequena y una ventana de contexto de hasta 256K tokens, lo que lo hace relevante para despliegues en hardware modesto donde se quiere ajustar el presupuesto de computo por peticion sin cambiar de checkpoint. El repositorio analizado es un reempaquetado de terceros (autor SempaiGG) del checkpoint oficial de NVIDIA, con licencia OpenMDW 1.1 y soporte exclusivo de ingles.

La relevancia actual reside en dos innovaciones practicas: la decodificacion especulativa propia (el mismo checkpoint genera borradores con 1 loop y los verifica con mas loops) y el cacheo KV de solo ultimo loop, que mantiene el consumo de memoria de atencion constante independientemente del numero de loops. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su adopcion es practicamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + atencion; bloque de entrada de 14 capas, bloque compartido recurrente de 24 capas ejecutado k veces (k=1..4), bloque de salida de 14 capas y LM head |
| Parametros totales | 4.116.202.816 (~4B) |
| Parametros activos | no disponible (no es MoE; el computo varia por loops, no por parametros activos) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | GGUF (este repo); el modelo original esta disponible en BF16 y NVFP4; el repo ocupa 8,2 GB |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (etiquetada como "other" en el Hub, con license_name openmdw-1.1) |
| Formato de pesos | GGUF (para llama.cpp); originales en BF16 y NVFP4 |

## Arquitectura y entrenamiento

Dory2.0-4B se construye sobre una arquitectura hibrida que combina capas de atencion con capas de gated delta product (GDP), un mecanismo de estado recurrente lineal. La estructura se divide en tres tramos: un bloque de entrada de 14 capas, un bloque compartido de 24 capas que se ejecuta k veces (con k entre 1 y 4, elegido por peticion) y un bloque de salida de 14 capas antes de la cabeza de lenguaje. En cada loop se suma de nuevo la salida del bloque de entrada (h_in) y se inyecta una condicion de loop (c_i) que codifica la posicion del loop y el presupuesto total de loops. Esta recurrencia latente elastica permite escalar el computo de inferencia sin cambiar de modelo ni reentrenar.

Los datos de entrenamiento provienen de los conjuntos de NVIDIA referenciados en el Hub: `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`. No se proporciona en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se indica la fecha de corte de los datos (la model card contiene marcadores TODO en ese apartado). Como innovaciones tecnicas destacadas, la model card cita la decodificacion especulativa propia (borrador a 1 loop, verificacion a mas loops) y el cacheo KV de ultimo loop, que mantiene la memoria de atencion en el tamano de un solo loop sea cual sea el numero de loops configurado.

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento general y matematico con precision que mejora al aumentar el numero de loops (segun la model card, AIME25 pasa de 74,8 con 1 loop a 94,6 con 4 loops).
- Razonamiento de tipo agente y resolucion de tareas de codigo: SWE-bench Verified pasa de 47,1 a 65,5 entre 1 y 4 loops.
- Razonamiento token-eficiente: con looping, el modelo genera menos tokens para resolver una tarea, trasladando el computo extra a "pensamiento" en espacio latente.
- Presupuesto de computo ajustable por peticion (k=1..4) con un unico checkpoint.
- Decodificacion especulativa integrada (self-speculative decoding) sin modelo borrador externo.
- Cacheo KV de ultimo loop para limitar la memoria de atencion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo de texto.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Razonamiento matematico de coste controlado: en un servicio de resolucion de problemas, se puede fijar k=1 para consultas sencillas y k=4 para problemas complejos, usando el mismo checkpoint y sin cambiar de infraestructura, con una ventana de contexto de hasta 256K tokens para enunciados largos.
- Agentes de resolucion de incidencias de codigo: con SWE-bench Verified entre 47,1 y 65,5 segun loops, el modelo es adecuado para pipelines que reciben un issue y un repositorio y deben proponer un parche, ajustando el presupuesto de computo segun la criticidad de la tarea.
- Despliegue en hardware de consumo: al ser un GGUF de ~4B en llama.cpp, puede ejecutarse en GPU de gama media o incluso en CPU, lo que permite prototipar agentes de razonamiento en estaciones de trabajo sin GPU de datacenter.
- Analisis de documentos largos en ingles: la ventana de 256K tokens permite procesar informes, contratos o bases de codigo extensas en una sola pasada, aunque el modelo solo cubre ingles.
- Servicio de chat conversacional en ingles con coste por tarea optimizado: la model card indica que con 2 loops se reduce el coste por tarea resuelta en la mayoria de benchmarks frente a 1 loop, gracias a salidas mas cortas y mayor tasa de exito.
- Aceleracion de inferencia sin modelo borrador: en entornos con VRAM limitada, la decodificacion especulativa propia evita cargar un segundo modelo para acelerar la generacion.
- Evaluacion comparativa de arquitecturas recurrentes: investigadores que estudien modelos hibridos GDP/atencion pueden usar este GGUF para reproducir el efecto del numero de loops en calidad y latencia.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con Dory2.0-4B en K=1, 2, 3 y 4 loops frente a Qwen3.5 4B, Qwen3.5 9B, Gemma4 12B, Gemma4 26B-A4B y Qwen3.6 35B-A3B. En la informacion extraida solo estan disponibles los siguientes valores numericos:

| Benchmark | Dory2.0-4B K=1 | Dory2.0-4B K=4 |
|---|---|---|
| AIME25 | 74,8 | 94,6 |
| SWE-bench Verified | 47,1 | 65,5 |

La model card afirma que, con cuatro loops, Dory2.0-4B obtiene la puntuacion mas alta entre los modelos comparados en τ³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, incluyendo modelos con muchos mas parametros. El resto de cifras de la tabla no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 8,2 GB, por lo que la inferencia completa cabe en torno a 9-10 GB de VRAM en el formato mas pesado; con cuantizaciones menores (no detalladas en la informacion disponible) el requisito baja proporcionalmente. La memoria de atencion se mantiene constante gracias al cacheo KV de ultimo loop.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, encaja en RTX 4090, RTX 3090, L40S, A100 y H100 sin problemas; en GPU de consumo de 8-12 GB dependeria de la cuantizacion concreta del fichero GGUF.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 12 GB o mas con cuantizaciones de 4-8 bits, aunque no se detallan los tipos de cuantizacion incluidos en el repo.
- Opciones de despliegue: llama.cpp (libreria declarada del repo), Ollama y cualquier runtime compatible con GGUF; vLLM y TGI no se mencionan y no esta confirmado su soporte para la arquitectura GDP.
- Latencia y throughput: no disponibles. El coste por token crece con el numero de loops, pero la model card indica que las salidas son mas cortas y el coste por tarea resuelta baja en la mayoria de benchmarks con 2 loops frente a 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Loops / computo ajustable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B | ~4B | 256K | Si (k=1..4) | OpenMDW 1.1 | BF16, NVFP4, GGUF |
| Qwen3.5 4B | 4B | no disponible | No | no disponible | no disponible |
| Qwen3.5 9B | 9B | no disponible | No | no disponible | no disponible |
| Gemma4 12B | 12B | no disponible | No | no disponible | no disponible |
| Gemma4 26B-A4B | 26B (MoE, 4B activos) | no disponible | No | no disponible | no disponible |
| Qwen3.6 35B-A3B | 35B (MoE, 3B activos) | no disponible | No | no disponible | no disponible |

Los modelos de la comparativa son los que emplea la propia model card en su tabla de benchmarks; los datos de contexto, licencia y disponibilidad de esos modelos no estan en la informacion proporcionada. Segun la model card, Dory2.0-4B con 4 loops supera a todos ellos en τ³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El repositorio es un reempaquetado de terceros (SempaiGG) con 0 descargas y 0 likes; no es el repositorio oficial de NVIDIA y no hay garantia de mantenimiento ni de que las cuantizaciones hayan sido validadas por el fabricante.
- La licencia OpenMDW 1.1 aparece etiquetada como "other" en el Hub; aunque la model card indica que el modelo esta listo para uso comercial y no comercial, conviene revisar los terminos completos de OpenMDW 1.1 antes de produccion.
- La model card oficial contiene marcadores TODO en las fechas de corte de los datos de preentrenamiento y postentrenamiento, por lo que se desconoce el conocimiento temporal del modelo.
- Riesgo de aluhinacion: no se documenta en la informacion disponible; como modelo de razonamiento de 4B, debe asumirse el riesgo habitual y validar salidas en tareas criticas.
- El rendimiento depende del numero de loops: con k=1 los resultados en AIME25 (74,8) y SWE-bench Verified (47,1) son notablemente inferiores a k=4 (94,6 y 65,5), por lo que el presupuesto de computo debe elegirse con criterio.
- La arquitectura GDP es poco comun; el soporte en runtimes distintos de llama.cpp (vLLM, TGI) no esta confirmado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El tipo exacto de cuantizacion de los ficheros GGUF incluidos en el repo no se detalla.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SempaiGG/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo original BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Blog: https://research.nvidia.com/labs/nemotron/dory2.0/
- Paper (arXiv:2610.12582): https://arxiv.org/abs/2610.12582
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
