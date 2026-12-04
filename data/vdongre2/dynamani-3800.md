# vdongre2/dynamani-3800

## Resumen

DynaMani-3800 es un checkpoint intermedio de un modelo de politica robotica (world-action model) desarrollado por el usuario vdongre2 sobre la base de Cosmos Policy 2B de NVIDIA. Se trata de un fine-tuning de `nvidia/Cosmos-Predict2-2B-Video2World` sobre el conjunto de demostraciones DynaMani Base-Object, en el que un brazo robotico PiperX recoge productos de una cinta transportadora en movimiento (a 0,1, 0,3 y 0,5 m/s) y los deposita en un contenedor, usando camaras RGB externa y de muneca.

El modelo convierte observaciones visuales (224x224) y un estado medido de 17 dimensiones en secuencias de acciones de control de 32 pasos a 60 Hz, expresadas como endpoints TCP absolutos de 10 dimensiones. Sigue la arquitectura y el formato de latentes de Cosmos Policy, con un layout de 9 slots estilo LIBERO y embeddings de instrucciones T5-11B para seis tareas concretas.

Es relevante unicamente como material de evaluacion temprana: se publica en el paso 3.800 de un entrenamiento planificado de 7.600 pasos, no se ha medido ninguna tasa de exito en bucle cerrado y la unica senal de calidad disponible es la perdida de entrenamiento. No es un modelo listo para produccion ni para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos Policy (world-action model derivado de Cosmos-Predict2-2B-Video2World, transformer de difusion video-a-mundo) |
| Parametros totales | 1,96B (bf16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (usa solo el frame actual, sin historial de camara) |
| Tipos de cuantizacion | no disponible (pesos consolidados en bf16) |
| Idiomas soportados | no disponible (solo seis instrucciones de tarea en ingles via embeddings T5-11B) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | `.pt` consolidado (net.*, bf16), con `.sha256` y `.export.json` |

## Arquitectura y entrenamiento

El modelo parte de Cosmos-Predict2-2B-Video2World, un modelo generativo video-a-mundo de NVIDIA, y se adapta como politica robotica mediante el framework Cosmos Policy (`nvlabs/cosmos-policy`, commit `18a2acc`). La entrada se organiza en un layout de latentes de 9 slots (blank, proprio, wrist, primary, action, future proprio, future wrist, future primary, value), con 4 duplicados por imagen. Las observaciones son RGB externa y de muneca a 224x224 mas un estado de 17 dimensiones (6 articulaciones del brazo, 2 de la pinza, TCP xyz en el marco base y rotacion6d). La salida es un chunk de 32 objetivos consecutivos a 60 Hz (0,533 s), cada uno un endpoint TCP absoluto de 10 dimensiones normalizado a [-1, 1].

El entrenamiento uso el dataset DynaMani Base-Object v1: 900 demostraciones (6 productos x 50 fuentes de escena x 3 velocidades de cinta), 609.641 filas a 60 Hz y 305.039 capturas emparejadas a 30 Hz. Se ejecuto sobre 4 GPU A40 con FSDP, batch efectivo de 192 (12 por GPU x 4 GPU x 4 pasos de acumulacion), learning rate pico de 1e-4 con warmup de 300 pasos y decaimiento lineal, durante 3.800 de 7.600 pasos (unas 2,4 epocas de anclajes). En el paso 3.800 la perdida total era aproximadamente 0,081 y la L1 de accion sobre demostraciones 0,0245 en unidades normalizadas, ambas aun en descenso. No se uso EMA y no se incluye estado del optimizador.

## Capacidades

- Generacion de acciones de control robotico: produce chunks de 32 comandos TCP absolutos a 60 Hz a partir de observaciones visuales y estado medido.
- Percepcion multimodal limitada: procesa dos camaras RGB (externa y de muneca) a 224x224, solo el frame actual.
- Condicionamiento por lenguaje: acepta una de seis instrucciones de tarea predefinidas mediante embeddings T5-11B.
- Manipulacion pick-and-place sobre cinta en movimiento: entrenado especificamente para recoger productos a tres velocidades de cinta y depositarlos en un contenedor.
- Prediccion de estados futuros: el layout de latentes incluye slots de futuro (proprio, wrist, primary) y de valor, propios del paradigma world-action model.
- No soporta tool calling, function calling, agentes multi-paso, vision general, audio ni razonamiento textual.

## Casos de uso

- Evaluacion de investigacion en politicas robotica: sirve como checkpoint intermedio para medir curvas de aprendizaje y comparar contra el modelo base y contra el checkpoint final de 7.600 pasos.
- Recogida de productos en cinta transportadora: el escenario exacto de entrenamiento (brazo PiperX, tres velocidades de cinta), adecuado para pruebas controladas en laboratorio.
- Benchmark de world-action models: permite evaluar como se comporta un derivado de Cosmos-Predict2-2B en una tarea de manipulacion concreta frente a otras politicas.
- Estudio de representaciones de accion absoluta frente a relativa: el modelo emite endpoints TCP absolutos y el contrato DynaMani remote-policy-v2 espera deltas relativos, lo que permite analizar el coste de esa conversion en el servidor de politica.
- Pruebas de integracion de pipeline Cosmos Policy: valida el flujo completo de carga de checkpoint, estadisticas de normalizacion, embeddings T5 y servidor de inferencia.
- Analisis de robustez a velocidad de cinta: al incluir tres velocidades en el dataset, permite estudiar el rendimiento por regimen de velocidad (sin metricas cerradas publicadas aun).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entrenamiento en el paso 3.800: total aproximada de 0,081 y L1 de accion sobre demostraciones de 0,0245 en unidades normalizadas. No se ha medido tasa de exito en bucle cerrado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en bf16 para los 1,96B parametros, mas overhead de activaciones y del codificador T5-11B (que puede requerir varios GB adicionales si se ejecuta en el mismo dispositivo).
- GPU recomendadas: A40 (usada en entrenamiento), A100, H100 para despliegue comodo; tambien cabe en RTX 4090 y GPUs consumer con 8 GB o mas en bf16.
- Cabe en GPU consumer: si, en RTX 3090, 4090 o equivalentes con al menos 8 GB de VRAM, siempre que se gestione por separado el codificador de texto.
- Opciones de despliegue: el ecosistema `cosmos-policy` de NVIDIA con `checkpoint.load_path` apuntando al `.pt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo genera chunks de 0,533 s de acciones, pero no se reportan tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| DynaMani-3800 | 1,96B | Frame actual + estado 17D + instruccion | Pick-and-place en cinta (PiperX) | NVIDIA Open Model License | Checkpoint intermedio, sin metricas cerradas |
| nvidia/Cosmos-Predict2-2B-Video2World | 2B | Video / imagen | Generacion video-a-mundo | NVIDIA Open Model License | Modelo base publicado |
| Checkpoint final DynaMani (7.600 pasos) | 1,96B | Igual que DynaMani-3800 | Igual que DynaMani-3800 | NVIDIA Open Model License | No disponible publicamente en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Checkpoint intermedio: solo 3.800 de 7.600 pasos planificados, con perdida aun en descenso; no representa el modelo final.
- Sin evaluacion en bucle cerrado: no se ha medido tasa de exito, por lo que no hay evidencia de comportamiento real en robot.
- Dominio muy estrecho: entrenado solo para seis instrucciones, seis productos y tres velocidades de cinta; no generaliza fuera de ese escenario.
- Entrada limitada: usa unicamente el frame actual, sin historial de camara, lo que puede degradar el control ante oclusiones o dinamicas rapidas.
- Desajuste de contrato: emite endpoints TCP absolutos mientras el contrato DynaMani remote-policy-v2 espera deltas relativos en el marco base; requiere conversion en el servidor.
- Riesgo de alucinacion de acciones: como modelo generativo de acciones, puede producir comandos fisicamente invalidos o inseguros; requiere limites de seguridad en el robot.
- Sesgos: no documentados, pero el dataset de 900 demostraciones en un entorno controlado limita la variabilidad de escenas, iluminacion y objetos.
- Licencia: NVIDIA Open Model License, con terminos especificos de NVIDIA que deben revisarse antes de cualquier uso comercial.
- El archivo `t5_embeddings_v1.pkl` es un pickle y debe cargarse solo desde fuentes de confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vdongre2/dynamani-3800
- Modelo base: https://huggingface.co/nvidia/Cosmos-Predict2-2B-Video2World
- Repositorio Cosmos Policy: https://github.com/NVlabs/cosmos-policy
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
