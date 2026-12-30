# trshen925/machine-b-sft-compact192-step6298-arx-dojo-1epoch

## Resumen

Compact192 · RoboTwin ARX-X5 · RoboDojo es un modelo de vision-lenguaje-accion (VLA) para robotica, derivado mediante ajuste fino de `trshen925/machine-b-sft-compact192-step6298`. Lo desarrolla el usuario trshen925 y se publica en Hugging Face bajo licencia Apache 2.0. El modelo recibe tres vistas de camara (vista externa, muñeca izquierda y muñeca derecha) junto con el estado articular de ocho dimensiones por brazo y emite como salida un array JSON con una frase de progreso, una duracion y las acciones de ambos brazos.

Parte de una arquitectura etiquetada como `qwen3_5` y se expone mediante la clase `AutoModelForImageTextToText` de Transformers, con 9.409.813.744 parametros en pesos completos y un repositorio de 18,8 GB. La relevancia reside en que representa un ejemplo de ajuste fino completo (BF16) sobre un modelo VLA ya entrenado, empleando un conjunto especifico de 7.431 trayectorias demostrativas del entorno RoboTwin con un brazo robotico ARX-X5 y geometria de camara alineada con RoboDojo, lo que permite reproducir el pipeline de reentrenamiento en una arquitectura de protocolo documentada (Compact192).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (etiqueta `qwen3_5`), cargada con `AutoModelForImageTextToText` |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se documenta carga en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 18,8 GB, requiere ~19 GB en BF16) |

## Arquitectura y entrenamiento

El modelo se inicializa desde los pesos BF16 de Compact192 Step 6298 y se reentrena en modo de ajuste completo ("全参数续训") durante una epoca sobre nuevas vistas del entorno RoboTwin ARX-X5. La entrada es multimodal con tres flujos de imagen ordenados como `external_head`, `left_wrist` y `right_wrist`; las imagenes de formato panoramico se escalan proporcionalmente y se les aplica padding hasta 192×160. El estado de cada brazo es un vector continuo de ocho dimensiones, concatenado por brazo izquierdo y derecho. La salida es un array JSON con (frase de progreso, duracion, array aplanado de acciones de brazo izquierdo, array aplanado de acciones de brazo derecho).

El conjunto de entrenamiento de esta epoca (EXP-3267) consta de 2.369 trayectorias Clean y 5.062 trayectorias Rand, totalizando 7.431 trayectorias independientes; no se añadieron trayectorias de correccion ni datos de VQA en este paso (sí estan presentes en el historial de entrenamiento del modelo base). El procesamiento cubre 113.339 acciones, 7.843 ventanas y 22.822.710 tokens de supervision. Se instanció un optimizador AdamW nuevo con learning rate 1e-6 para el tronco y 2,5e-7 para el backbone visual. El entrenamiento se ejecutó en 117 pasos (115 lotes de 64 ejemplos, los dos ultimos de 35 y 36); la perdida de entrenamiento media ponderada por trayectoria fue 0,922063. No se realizó evaluacion en bucle cerrado ni validacion en robot fisico tras este ajuste.

## Capacidades

- Generacion de acciones de brazo robotico a partir de observaciones multimodales (tres vistas de camara mas estado articular).
- Razonamiento visual sobre imagenes de robot (vistas externas y de muñeca) para decidir la siguiente accion.
- Generacion de una frase de progreso y una duracion junto con las acciones, dentro del protocolo Compact192.
- Manipulacion bi-brazo sincronizada mediante arrays de acciones aplanados.
- Compatibilidad con el pipeline `image-text-to-text` de Transformers (clase `AutoModelForImageTextToText`, procesador `AutoProcessor`).
- Soporte de `attn_implementation="sdpa"` y carga en `torch.bfloat16`.
- Capacidades linguisticas o de codigo general no documentadas para esta variante especializada: **no disponible**.

## Casos de uso

- Manipulacion bi-brazo en simulacion RoboTwin: el modelo puede generar trayectorias de accion a partir de las tres vistas de camara para tareas de mesa con el brazo ARX-X5, aprovechando que el entrenamiento cubre 7.431 trayectorias Clean/Rand y una geometria de camara alineada con RoboDojo.
- Evaluacion de politicas VLA en entornos benchmark: puede integrarse como policy en evaluadores de robo-benchmark para medir tasas de exito en tareas de manipulacion en simulacion, aunque en la documentacion disponible aun no se han publicado resultados.
- Investigacion sobre ajuste fino completo (full-parameter SFT): sirve como caso de estudio reproducible de un experimento de una epoca con AdamW de learning rate 1e-6 en tronco y 2,5e-7 en backbone visual.
- Transferencia de dominio en vistas de camara: el modelo puede usarse como referencia para evaluar como cambia el rendimiento al sustituir vistas originales por nuevas vistas de camara con reescalado a 192×160 y padding.
- Prototipado de aprendizaje por imitacion en brazo ARX-X5: para pipelines que aprenden de 2.369 trayectorias limpias y 5.062 aleatorias, el modelo puede servir de base antes de aplicar técnicas de DAgger o trayectorias de correccion.
- Generacion estructurada de acciones via JSON: util para sistemas que necesitan parsear salida accion por accion (frase de progreso + duracion + acciones concatenadas) en un entorno controlado, siempre tras calibracion de coordenadas y comprobacion de colisiones.
- Investigacion en protocolos de interfaz VLA (Compact192): sirve para comparar distintas politicas sobre un mismo esquema de entrada (tres vistas y estado 8D por brazo) y salida (array JSON).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha realizado evaluacion en bucle cerrado ni validacion en robot fisico para este checkpoint. El unico dato de rendimiento reportado es la perdida de entrenamiento media ponderada por trayectoria de 0,922063 con 22.822.710 tokens de supervision.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16 (2 bytes por parametro): ~18,8 GB para pesos, mas activaciones y buffers de atencion; con 9.409.813.744 parametros es de esperar un consumo total por encima de 20 GB en configuracion de inferencia normal.
- En FP16 el consumo de pesos es identico al ser 2 bytes por parametro (~18,8 GB); en cuantizacion de 8 bits seria ~9,4 GB y en 4 bits ~4,7 GB, aunque no se documentan checkpoints cuantizados ni se verifica que el pipeline `image-text-to-text` los soporte con este modelo.
- GPU recomendadas: no disponibles explicitamente en la informacion; por tamaño, GPUs con 24 GB o mas (RTX 4090, A6000, L40S, A100 40GB/80GB, H100) son las que pueden alojar los pesos en BF16.
- Cabe en GPU de consumo: solo en modelos con al menos ~24 GB (RTX 4090, RTX 5090, etc.), y aun asi conviene reservar margen para activaciones; en GPUs de menos de 24 GB no cabe en BF16 sin cuantizacion.
- Opciones de despliegue: Transformers 5.3.0 verificada con `AutoProcessor` y `AutoModelForImageTextToText`; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Notas |
|---|---|---|---|---|---|
| Compact192 · RoboTwin ARX-X5 · RoboDojo (este modelo) | 9.409.813.744 | no disponible | Robotica (VLA, tres vistas, brazo ARX-X5) | Apache 2.0 | Una epoca de ajuste completo sobre base Step 6298 |
| trshen925/machine-b-sft-compact192-step6298 | no disponible | no disponible | Robotica (mismo protocolo Compact192) | Apache 2.0 (inferida del modelo derivado; no disponible en el contexto directo) | Modelo base del ajuste fino |
| Otros VLA (OpenVLA, Pi0, RT-2, etc.) | no disponible | no disponible | Robotica | no disponible | No se dispone de datos comparativos en la informacion suministrada |

No se dispone de datos suficientes de modelos comparables para hacer una comparacion numerica rigurosa; se recomienda contrastar con OpenVLA-7B, Pi0 y modelos de la propia familia Qwen3.5-VL solo si se accede a sus fichas.

## Limitaciones y advertencias

- El modelo solo ha sido entrenado una epoca tras el checkpoint Step 6298 y no se ha evaluado en bucle cerrado ni en robot fisico; su rendimiento en tareas reales no esta verificado.
- La model card advierte de que antes de enviar acciones a un robot real es obligatorio realizar calibracion de coordenadas, comprobaciones de alcanzabilidad y verificacion de colisiones.
- La salida es un array JSON con una frase de progreso, una duracion y arrays de acciones; cualquier consumidor debe validar el formato y manejar errores de parseo.
- El entrenamiento de esta epoca no incluyo trayectorias de correccion ni datos VQA; el historial del modelo base si incluia demostraciones de correccion, pero este checkpoint no se ha reentrenado con nuevas correcciones.
- El checkpoint solo se ha verificado con Transformers 5.3.0; con otras versiones pueden aparecer incompatibilidades.
- No se documentan sesgos, idiomas, contexto maximo ni restricciones adicionales del modelo base Qwen3.5; estos datos quedan como no disponibles.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales (incluir licencia, aviso de cambios). No obstante, el modelo no debe usarse en robotica fisica sin validacion previa por el riesgo de daño material o personal.
- Sesgos conocidos y riesgo de alucinacion especificos de esta variante: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/trshen925/machine-b-sft-compact192-step6298-arx-dojo-1epoch
- Modelo base: https://huggingface.co/trshen925/machine-b-sft-compact192-step6298/tree/c90782cd2e103308b3f853db9a4b18de0d45ff79
- Configuracion del protocolo Compact192: archivo `compact192.json` en el repositorio (enlace directo no disponible; referenciado en la model card)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion suministrada.
