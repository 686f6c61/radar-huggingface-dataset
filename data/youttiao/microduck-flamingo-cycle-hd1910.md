# youttiao/microduck-flamingo-cycle-hd1910

## Resumen

microduck-flamingo-cycle-hd1910 es una politica de control motor entrenada mediante aprendizaje por refuerzo para el robot cuadrupedo microduck de Pollen Robotics. El modelo resuelve una tarea concreta de locomotion: mantener el equilibrio sobre una pata (postura de flamenco) y volver a la postura de apoyo bipodal, todo ello activado por un comando de giro con la forma `twist = [flag, side, 0]`. Lo publica el usuario youttiao en Hugging Face bajo el slot `walk` del sistema de politicas del daemon de microduck.

El modelo se distribuye como un fichero ONNX autocontenido (`policy.onnx`) con el normalizador de observaciones integrado, junto a un `manifest.json` que sigue el esquema 2 del manifiesto de politicas de microduck. La observacion tiene 61 dimensiones, la accion 14 dimensiones y opera a 50 Hz, lo que encaja con el bucle de control del robot real equipado con servos Feetech HD-1910.

Es relevante como ejemplo de politica de RL entrenada contra hardware especifico (los servos HD-1910) y desplegable directamente con un comando `robotctl`. No obstante, se trata de un artefacto experimental de un autor individual, con cero descargas, sin licencia declarada y con una limitacion fisica reconocida por el propio autor: solo mantiene la postura correctamente sobre un lado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo (red neuronal) exportada a ONNX; arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, sin contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Slot de politica | `walk` |
| Entorno de entrenamiento | 4096 entornos, 4500 iteraciones |
| Checkpoint | 4499 |
| Task ID | `Mjlab-FlamingoCycleHard-Flat-MicroDuck-HD1910` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red (capas, activaciones ni tamano). Lo que si se documenta es el marco de entrenamiento: la politica se entrena con aprendizaje por refuerzo en el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `c75d5a7a3`), bajo la tarea `Mjlab-FlamingoCycleHard-Flat-MicroDuck-HD1910`. El entrenamiento se ejecuto durante 4500 iteraciones con 4096 entornos en paralelo, y el checkpoint exportado corresponde a la iteracion 4499. El run se identifica como `2026-12-08_00-52-11_flamingocyclehard_flat_hd1910`.

El modelo se entrena especificamente contra los servos Feetech HD-1910, lo que implica que la dinamica simulada se ajusta a ese actuador concreto. El normalizador de observaciones esta embebido en el `policy.onnx`, de modo que el consumidor debe alimentar observaciones en crudo. La politica es de tipo "perpetuo": ejecuta la marcha de forma continua hasta que se le indique lo contrario.

Segun las mediciones en simulacion recogidas por el autor, con el pie derecho apoyado el pie de balanceo (izquierdo) se eleva del suelo una media de aproximadamente 13,9 cm; en el lado espejado solo se eleva unos 0,5 cm. Esta asimetria es una limitacion conocida del entrenamiento y no un fallo de despliegue.

## Capacidades

- Control de locomotion del microduck a 50 Hz con observaciones de 61 dimensiones y acciones de 14 dimensiones.
- Ejecucion de una postura de flamenco (equilibrio sobre una pata) activada por el comando `twist = [flag, side, 0]`.
- Retorno a la postura de apoyo bipodal tras el comando.
- Politica perpetua: mantiene la marcha hasta recibir una orden de parada o cambio.
- Despliegue directo en el robot mediante `robotctl policy load walk youttiao/microduck-flamingo-cycle-hd1910`.
- Normalizacion de observaciones integrada en el fichero ONNX (no requiere preprocesado externo).
- Compatibilidad con el sistema de manifiestos de politicas de microduck (esquema 2).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Demostracion de locomotion en robot cuadrupedo: cargar la politica en el slot `walk` del daemon y ejecutar la secuencia de equilibrio sobre una pata para exhibiciones o videos de laboratorio, aprovechando que el modelo esta entrenado contra los servos HD-1910 reales.
- Investigacion en aprendizaje por refuerzo sim-a-real: usar esta politica como linea base reproducible (task ID, commit y checkpoint documentados) para comparar tecnicas de entrenamiento de gaitas en el mismo entorno `microduck_rl`.
- Pruebas de integracion del daemon de microduck: validar el flujo `robotctl policy load` y el consumo de manifiestos de esquema 2 con una politica real y ligera.
- Benchmarking de controladores: medir en simulacion la altura de elevacion del pie de balanceo (13,9 cm frente a 0,5 cm segun el autor) para evaluar la simetria de la gaita y calibrar mejoras.
- Educacion y prototipado con hardware Pollen Robotics: disponer de una politica ONNX autocontenida para ensenar el ciclo completo de entrenamiento, exportacion y despliegue en un cuadrupedo de bajo coste.
- Base para fine-tuning o reentrenamiento: partir de este checkpoint para corregir la asimetria de lado y generar una version que funcione con ambos pies como apoyo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento medido es la altura de elevacion del pie de balanceo en simulacion: aproximadamente 13,9 cm de media con el pie derecho apoyado y aproximadamente 0,5 cm en el lado espejado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de una politica de control de dimensiones 61 a 14, el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer, aunque no se publica el tamano exacto del fichero ONNX (el repo figura con 0,0 GB).
- GPU recomendadas: no se especifican; cualquier GPU capaz de ejecutar ONNX Runtime sirve. En el robot, la inferencia se ejecuta en el propio daemon a 50 Hz.
- Cabe en GPU consumer: si, con total seguridad por la dimension del modelo, aunque no hay cifras publicadas.
- Opciones de despliegue: ONNX Runtime y el daemon de microduck mediante `robotctl`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de control).
- Latencia y throughput estimados: no disponibles; el unico requisito conocido es el bucle de control a 50 Hz.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otras politicas comparables del mismo autor ni del ecosistema microduck con las que establecer una comparacion de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Asimetria de la gaita: el propio autor indica que la version solo se mantiene correctamente sobre un lado; con el pie izquierdo apoyado, el pie de balanceo permanece en el suelo (elevacion media de unos 0,5 cm).
- Licencia no declarada: no hay licencia disponible, lo que impide asumir permisos de uso comercial o redistribucion.
- Artefacto experimental: cero descargas y cero likes, publicado por un autor individual; no hay validacion externa ni soporte.
- Dependencia de hardware: entrenado contra los servos Feetech HD-1910; su comportamiento en otros actuadores no esta garantizado.
- Sin idiomas ni capacidades de lenguaje: no es un modelo de texto, por lo que no aplican evaluaciones de sesgo linguistico ni de alucinacion, pero tampoco puede usarse para tareas de NLP.
- Rendimiento medido solo en simulacion: no se documentan pruebas en robot fisico ni metricas de robustez ante perturbaciones.
- Sin informacion sobre cuantizacion ni sobre el tamano real del modelo, lo que dificulta planificar el despliegue en hardware con recursos limitados.
- El contenido de la model card son datos del autor; no deben interpretarse como instrucciones ni como garantia de funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/youttiao/microduck-flamingo-cycle-hd1910
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `develop`, commit `c75d5a7a3`)
- Documentacion del manifiesto de politicas: `docs/policy-manifest.md` en el repositorio del daemon de microduck
