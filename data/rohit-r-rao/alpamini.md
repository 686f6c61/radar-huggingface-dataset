# Rohit-R-Rao/alpamini

## Resumen

alpamini es una version comprimida de Alpamayo 2 Edge, el modelo vision-language-action (VLA) de NVIDIA orientado a conduccion autonoma. Lo desarrolla Rohit-R-Rao y mantiene exactamente las mismas entradas que el modelo base (6 camaras, 22 fotogramas, historial del ego y una instruccion de navegacion) y las mismas salidas (una trayectoria de 6,4 s y un texto de razonamiento).

La propuesta central es reducir el coste computacional sin perder precision: pasa de 23,3 TFLOP a 6,6 TFLOP por decision (3,6 veces menos) y de 264-305 ms a 92-94 ms de latencia por decision en una RTX 5090 en bf16, lo que eleva la tasa de decision de 3,3-3,8 Hz a 10,6-10,9 Hz. Todo en PyTorch bf16, sin cuantizacion ni TensorRT.

Es relevante porque demuestra que un VLA de conduccion puede ejecutarse en tiempo real a 10 Hz en una GPU de consumo mediante poda de anchura en el vision tower, cacheo de fotogramas y una decodificacion de razonamiento en un solo paso (one-shot) con 40 slots aprendidos, en lugar de decodificacion autorregresiva token a token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA): vision tower + language model + action expert con flow matching; compresion de Alpamayo 2 Edge |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: 6 camaras, 22 fotogramas, historial del ego e instruccion de navegacion) |
| Tipos de cuantizacion | no disponible (el modelo se distribuye y evalua en bf16; no usa cuantizacion) |
| Idiomas soportados | ingles (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | PyTorch (bf16); el language model se descarga de nvidia/Alpamayo2-Edge, no se redistribuye |

## Arquitectura y entrenamiento

alpamini parte de Alpamayo 2 Edge y ataca las dos etapas que concentran el 97 % del computo nativo: el vision tower (27 bloques, reducido de 16 cabezas y MLP de 4.304 a 12 cabezas y MLP de 3.200, mas un adaptador de rango 64 por bloque, reentrenado) y el prefill del language model sobre los tokens de imagen. Ademas, reduce la resolucion por camara (tele frontal completa, wide frontal al 75 %, las otras cuatro al 50 %), conserva solo el 25 % de los tokens de imagen de fotogramas pasados (posiciones originales, manteniendo tele frontal y fotogramas mas recientes) y aplica cacheo de fotogramas: de los 22 fotogramas, 6 son nuevos en cada decision y las features de vision de los anteriores se reutilizan.

La innovacion principal es la decodificacion de razonamiento en un solo paso: en lugar de generar tokens autorregresivamente, usa 40 slots aprendidos en una pasada bidireccional con LoRA solo en los slots (rango 128), con un coste fijo de 5,5 ms sea cual sea la longitud. El language model no se modifica y el action expert se reentrena con 10 pasos de Euler, igual que el nativo. El entrenamiento destila del modelo nativo (tokens de razonamiento, estados KV y objetivos de flow matching) y anade flow matching con ground truth y perdidas explicitas de trayectoria lateral y longitudinal, sobre 8.000 muestras de PhysicalAI-AV.

## Capacidades

- Generacion de trayectorias de conduccion: salida de 64 puntos (6,4 s a 10 Hz) en el marco del ego en t0.
- Razonamiento textual sobre la decision de conduccion (campo `cot_text`), producido en una sola pasada bidireccional.
- Procesamiento multimodal de vision: 6 camaras con 22 fotogramas por decision.
- Integracion de instruccion de navegacion e historial del ego como entradas del modelo.
- Vision-language-action para conduccion autonoma en bucle cerrado (evaluado en AlpaSim).
- Inferencia a 10,6-10,9 decisiones por segundo en una RTX 5090 en bf16.
- Idiomas: solo ingles.

## Casos de uso

- Conduccion autonoma en tiempo real en vehiculo: el modelo genera una trayectoria de 6,4 s a 10 Hz con 92-94 ms de latencia, lo que permite cerrar el bucle de control dentro de los ciclos tipicos de planificacion.
- Simulacion en bucle cerrado con AlpaSim: permite ejecutar rollouts completos de escenas reconstruidas de conduccion real con un coste por decision 2,8-3,3 veces menor que Alpamayo 2 Edge.
- Prototipado en GPU de consumo: al requerir 5,6 GiB de pico de memoria en bf16 y ~93 ms por decision en una RTX 5090, permite desarrollar y evaluar politicas de conduccion sin infraestructura de datacenter.
- Investigacion en compresion de modelos VLA: sirve como referencia reproducible de poda de anchura, cacheo de fotogramas y decodificacion one-shot de razonamiento con codigo publico.
- Evaluacion offline sobre PhysicalAI-AV: el modelo consume clips del dataset de NVIDIA y produce trayectorias que pueden compararse contra el futuro grabado (FDE, error lateral).
- Despliegue en plataformas con presupuesto termico y de computo limitado: con 6,6 TFLOP por decision y sin necesidad de TensorRT ni cuantizacion, simplifica el stack de despliegue en PyTorch.

## Benchmarks y rendimiento

Latencia, computo y calidad por decision (RTX 5090, bf16, CUDA graphs en ambos):

| Metrica | Alpamayo 2 Edge | alpamini |
|---|---|---|
| Latencia extremo a extremo | 264-305 ms | 92-94 ms |
| Aceleracion | 1,0x | 2,8-3,3x |
| Frente a nativo con cache de fotogramas | 159-207 ms | 1,7-2,3x mas rapido |
| Tasa de decision | 3,3-3,8 Hz | 10,6-10,9 Hz |
| Computo por decision | 23,3 TFLOP | 6,6 TFLOP (3,6x menos) |
| GT FDE, 132 muestras reservadas | 4,60 m | 4,28 m |
| Error lateral medio | 0,241 m | 0,208 m |
| Bucle cerrado, 9 escenas (score medio) | 0,97 | 1,00 |
| Memoria GPU pico | 5,9 GiB | 5,6 GiB |

Desglose por etapa (ms, RTX 5090):

| Etapa | Alpamayo 2 Edge | alpamini |
|---|---|---|
| Preprocesamiento | 40-42 | 10-13 |
| Vision | 95 | 24-25 |
| Prefill del LM | 67 | 29-30 |
| Decodificacion de razonamiento | 25-76 (crece con la longitud) | 5,5 (cualquier longitud) |
| Action expert | 20-22 | 17 |

Evaluacion en bucle abierto (132 muestras reservadas de PhysicalAI-AV, 4 semillas de flow por muestra; errores en metros contra el futuro grabado):

| Metrica | Alpamayo 2 Edge | alpamini |
|---|---|---|
| GT FDE (6,4 s) | 4,60 | 4,28 |
| Lateral a 1 / 2 / 3 s | 0,019 / 0,073 / 0,150 | 0,019 / 0,069 / 0,142 |
| Lateral a 6,4 s | 0,764 | 0,643 |
| Lateral, media en el horizonte | 0,241 | 0,208 |

Bucle cerrado en AlpaSim (10 escenas, un rollout cada una; la media excluye f41175b5, donde la instruccion de navegacion indica seguir recto mientras el conductor grabado gira a la izquierda): score medio 0,97 para Alpamayo 2 Edge y 1,00 para alpamini; desviacion lateral maxima media respecto al ground truth de 1,72 m frente a 0,46 m.

## Requisitos de hardware

- Memoria GPU pico: 5,6 GiB en bf16 (frente a 5,9 GiB del nativo).
- GPU de referencia en las mediciones: RTX 5090, con 92-94 ms por decision y 10,6-10,9 Hz.
- Cabe en GPU de consumo: si, con al menos ~6 GiB de VRAM disponibles en bf16 (el modelo se evalua en una RTX 5090).
- GPU recomendadas: RTX 5090 para las cifras publicadas; no se publican mediciones en A100, H100 u otras GPU.
- Opciones de despliegue: PyTorch bf16 con flash-attn 2.8.3 y CUDA graphs; no se usa cuantizacion ni TensorRT. No hay informacion sobre vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 92-94 ms por decision (10,6-10,9 Hz) en RTX 5090; requiere llamar a `predict` en orden temporal a 10 Hz para aprovechar el cacheo de fotogramas.
- Distribucion de pesos: el repo ocupa 1,7 GB; el language model se descarga aparte desde nvidia/Alpamayo2-Edge.

## Comparativa con modelos similares

| Modelo | Relacion | Computo/decision | Latencia (RTX 5090) | Memoria pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Alpamayo 2 Edge (NVIDIA) | Modelo base destilado | 23,3 TFLOP | 264-305 ms | 5,9 GiB | no disponible en la informacion | Hugging Face: nvidia/Alpamayo2-Edge |
| alpamini | Version comprimida | 6,6 TFLOP | 92-94 ms | 5,6 GiB | openmdw-1.1 | Hugging Face: Rohit-R-Rao/alpamini |

No se dispone de informacion sobre otros VLA de conduccion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; el modelo produce texto de razonamiento y trayectorias, sin evaluacion publicada de fidelidad del texto.
- La decodificacion one-shot de razonamiento sustituye la generacion autorregresiva; el autor indica que las diferencias a 1-3 s estan dentro del ruido, pero no se detalla el comportamiento fuera de los horizontes evaluados.
- Depende de la descarga del language model de nvidia/Alpamayo2-Edge, que no se redistribuye con este repo; su licencia y acceso deben verificarse por separado.
- El dataset PhysicalAI-AV y las escenas de AlpaSim tienen restricciones de licencia que impiden redistribuir el footage; los videos publicados estan recortados.
- Evaluacion limitada: 132 muestras en bucle abierto y 9-10 escenas en bucle cerrado; la escena f41175b5 muestra que el modelo sigue la instruccion de navegacion aunque contradiga al conductor grabado.
- Solo soporta ingles.
- Uso comercial: la licencia openmdw-1.1 debe revisarse; no se detallan restricciones especificas en la informacion disponible.
- En produccion, el modelo debe invocarse en orden temporal a 10 Hz para que el cacheo de fotogramas sea valido; el uso fuera de ese patron no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rohit-R-Rao/alpamini
- Repositorio de codigo: https://github.com/Rohit-R-Rao/alpamini
- Articulo tecnico: https://www.rohitrrao.com/blog/alpamini
- Modelo base: https://huggingface.co/nvidia/Alpamayo2-Edge
- Simulador AlpaSim: https://github.com/NVlabs/alpasim
- Dataset: https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles
- Video de demostracion: https://huggingface.co/Rohit-R-Rao/alpamini/resolve/main/media/07981e6a.mp4
