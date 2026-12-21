# Renesas/Alpamayo2-Edge

## Resumen

Alpamayo2-Edge es un modelo de vision-lenguaje-accion (VLA) para conduccion autonoma desarrollado por Renesas a partir del modelo base nvidia/Alpamayo2-Edge. Recibe seis vistas de camara, el historial del vehiculo (ego history) y una orden de ruta, y produce una trayectoria planificada de 64 waypoints que cubren un horizonte de 6,4 segundos. Esta empaquetado especificamente para ejecutarse en la NPU NPX6-48K del SoC Renesas R-Car X5H, usando los dos clusters de NPU disponibles.

El modelo combina un codificador visual SigLIP2, un LLM de prefill de 28 capas y un "action expert" de 28 capas que genera la trayectoria mediante flow matching en 5 pasos de Euler. El total es de 2.651 B parametros, con cuantizacion post-entrenamiento W8 general y W4 para el MLP del LLM. En placa, con la NPU a 850 MHz y ambos clusters activos, la latencia extremo a extremo es de 498,8 ms por consulta, lo que equivale a una tasa de trayectoria de 2,0 Hz.

Su relevancia radica en que demuestra un despliegue de un VLA de conduccion autonoma completamente cuantizado y ejecutado en hardware automotriz de Renesas, con reproducibilidad bit a bit frente a la referencia del paquete. Es un paquete de evaluacion orientado a integradores y desarrolladores que trabajan sobre la plataforma R-Car X5H.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA hibrido: SigLIP2 (vision) + LLM transformer con GQA y mRoPE (prefill) + action expert con flow matching |
| Parametros totales | 2,651 B |
| Parametros activos | no disponible (no es MoE; el LLM prefill tiene 1,97 B, el action expert 0,20 B y el vision encoder + projector 0,49 B) |
| Longitud de contexto | 3.256 tokens de prompt (2.892 de imagen de 22 fotogramas + 57 de ego-history + 307 de texto); bucket estatico de prefill de 3.264 |
| Tipos de cuantizacion | W8 (int8) en todos los pesos; W4 (int4) en el MLP del LLM; activaciones int8, int16 donde el rango lo requiere; PTQ |
| Idiomas soportados | no disponible |
| Licencia | other (see-licenses-in-package) |
| Formato de pesos | no disponible en la informacion proporcionada (paquete de despliegue con binarios para R-Car X5H; repo de 5,9 GB) |

## Arquitectura y entrenamiento

La arquitectura se divide en tres bloques. El codificador visual es un SigLIP2 de 27 capas con dimension 1152, fusion de parches 2x2 y un proyector, que suma 0,41 B + 0,08 B de parametros. El LLM de prefill tiene 28 capas, dimension 2048, atencion GQA con 16 cabezas de consulta y 8 de clave/valor, MLP ReLU² de 9216 y mRoPE, con 1,97 B de parametros. El action expert tiene 28 capas, dimension 512, genera la trayectoria mediante flow matching con 5 pasos de Euler sobre 64 tokens de waypoint y atiende a la cache KV del LLM, con 0,20 B de parametros.

En ejecucion, la NPU NPX6-48K (dos clusters a 850 MHz) se encarga del codificador visual y el proyector (las camaras se reparten entre los dos clusters), del prefill del LLM (wavefront de dos clusters) y del action expert (los 5 pasos de flow). La CPU Arm Cortex-A720 gestiona el control de consultas, la escritura de entradas en memoria de la NPU y la lectura del resultado 64 x 2. No hay generacion de texto autoregresiva: se usa modo solo trayectoria y se omite la decodificacion del texto de razonamiento.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. El modelo es un finetune de nvidia/Alpamayo2-Edge.

## Capacidades

- Generacion de trayectorias de conduccion: 64 waypoints x 2 coordenadas, horizonte de 6,4 s.
- Entrada multimodal: 6 vistas de camara (22 fotogramas en el prompt: 12 nuevos por consulta, 4 frontales y 8 laterales, 1.448 tokens de imagen; 10 fotogramas anteriores reutilizados) mas historial del vehiculo y orden de ruta.
- Planificacion de ruta condicionada por comando de ruta y estado ego.
- Modo solo trayectoria: sin decodificacion de texto autoregresiva.
- No soporta tool calling, function calling ni agentes multi-paso segun la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidad especial: ejecucion en NPU automotriz con cuantizacion W8/W4 y reproducibilidad bit a bit.

## Casos de uso

- Evaluacion de plataforma R-Car X5H: el paquete permite medir latencia, tasa de trayectoria y precision frente a FP32 sobre 56 pasos de test, validando el rendimiento del SoC antes de integrar un stack de conduccion.
- Prototipado de planificacion de trayectoria en vehiculo: con 498,8 ms por consulta y 2,0 Hz de salida, encaja en bucles de planificacion de baja frecuencia donde la trayectoria de 6,4 s se recalcula varias veces por segundo.
- Integracion en pipelines de conduccion asistida: el modelo consume vistas de camara, ego-history y comando de ruta, y entrega waypoints que pueden alimentar control longitudinal y lateral.
- Validacion de cuantizacion: comparar la salida cuantizada W8/W4 con la referencia FP32 (ADE medio de 0,280 m en drive 1 y 0,485 m en drive 2) para decidir tolerancias de precision en produccion.
- Investigacion en VLA para robotica y automocion: el pipeline de vision-lenguaje-accion con action expert de flow matching sirve como referencia para estudiar arquitecturas de planificacion por difusion/flow en hardware embebido.
- Reproducibilidad y certificacion: los 56 pasos de test son bit-identicos a la referencia del paquete, lo que facilita pruebas de regresion y auditoria en entornos con requisitos de determinismo.
- Demostracion en feria o banco de pruebas: el script run_demo.sh --all ejecuta los 56 pasos con tiempos y PASS/FAIL por paso, util para validar la placa en laboratorio.

## Benchmarks y rendimiento

Resultados en placa R-Car X5H, NPU a 850 MHz, ambos clusters, R-Car xOS v4.42, sin trazas, mediana de 56 pasos de test de dos drives:

| Metrica | Valor |
|---|---|
| Latencia por consulta (extremo a extremo) | 498,8 ms |
| Tasa de trayectoria | 2,0 Hz |
| Codificador visual | 190 ms, 7,6 k tok/s (1.448 tokens; 30,5 k parches/s) |
| Prefill | 210 ms, 15,5 k tok/s (3.256 tokens) |
| Generacion de tokens | no aplica (sin decodificacion autoregresiva) |
| Action expert | 91 ms (5 pasos de flow, unos 18 ms cada uno) |
| Precision frente al modelo FP32 | ADE medio 0,280 m (drive 1), 0,485 m (drive 2) |
| Reproducibilidad | 56 / 56 pasos bit-identicos a la referencia del paquete |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: paquete de 5,4 GiB con el modelo cuantizado completo residente en ambos clusters mas los datos de test; se requieren unos 7 GB de disco libre.
- Hardware objetivo: Renesas R-Car X5H con NPU NPX6-48K, dos clusters a 850 MHz, y R-Car xOS v4.40 o v4.42.
- CPU: Arm Cortex-A720 para control de consultas y transferencia de memoria.
- No cabe en GPU consumer: el paquete esta compilado para la NPU del R-Car X5H; no se mencionan opciones para RTX, A100 o H100.
- Opciones de despliegue: runner propio alpamayo2-edge-runner-0.1.0-Linux.sh; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 498,8 ms por consulta y 2,0 Hz de trayectoria en la configuracion medida.
- Requisitos de ejecucion: python3 con numpy, permisos de root, ningun otro usuario de la NPU y NPU a 850 MHz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/Alpamayo2-Edge | 2,651 B | 3.256 tokens de prompt | 498,8 ms/consulta, 2,0 Hz en R-Car X5H | other (see-licenses-in-package) | Paquete para R-Car X5H en Hugging Face |
| nvidia/Alpamayo2-Edge | no disponible | no disponible | no disponible | no disponible | Modelo base en Hugging Face |
| Otras alternativas VLA de conduccion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Conjunto fijo de 56 pasos de test; las entradas de camara son codigos de patch-embedding precalculados, no imagenes en bruto. La decodificacion y el redimensionado de imagen no forman parte del tiempo medido.
- Solo funciona a 850 MHz y usa la placa completa (ambos clusters de NPU).
- Modo solo trayectoria: no genera texto de razonamiento, lo que limita su uso en tareas que requieran explicabilidad textual.
- Precision frente a FP32 con ADE medio de hasta 0,485 m en el drive 2, relevante para aplicaciones con tolerancias estrictas.
- Licencia "other" con condiciones en el paquete (see-licenses-in-package); es necesario revisar las restricciones de uso comercial antes de produccion.
- Idiomas soportados no disponibles; el prompt de texto es de 307 tokens y no se documenta cobertura multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Requiere permisos de root y acceso exclusivo a la NPU, lo que complica el despliegue concurrente con otros procesos.

## Enlaces

- Hugging Face: https://huggingface.co/Renesas/Alpamayo2-Edge
- Modelo base: https://huggingface.co/nvidia/Alpamayo2-Edge
- Paquete de despliegue: w4w8/binaries/rcar-x5hv1/xOS-v4.42/alpamayo2-edge-runner-0.1.0-Linux.sh (5,4 GiB)
