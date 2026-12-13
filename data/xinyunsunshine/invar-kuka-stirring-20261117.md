# xinyunsunshine/invar-kuka-stirring-20261117

## Resumen

Invar-kuka-stirring-20261117 es un paquete de politicas de robotica (no un modelo de lenguaje) publicado por el usuario xinyunsunshine en Hugging Face. Contiene candidatos de despliegue para una tarea de remover con cuchara (stirring) sobre un robot KUKA equipado con manos Sharpa, entrenados mediante aprendizaje por imitacion con destilacion de un profesor (teacher) a un alumno (student) con media exponencial de pesos (EMA). El repositorio incluye seis politicas originales seleccionadas, dos checkpoints adicionales con retardo de camara de 8 ± 2 pasos, tres codificadores visuales emparejados (DINO, INVAR, CAIP), codigo de inferencia portatil y utilidades de mapeo de observaciones y acciones.

El modelo resuelve un problema muy concreto: ejecutar una politica de control visuomotor de una sola tarea (remover en un bol pequeno con trayectoria circular de 30 mm de radio en sentido horario) a partir de una camara de cabeza calibrada y propiocepcion de 87 dimensiones, sin necesidad de video objetivo ni condicionamiento humano en inferencia. Es relevante para la comunidad de robotica porque documenta de forma reproducible el contrato de entrada/salida, la seleccion de checkpoints por condicion de evaluacion (limpia y con domain randomization visual) y el manejo explicito del retardo de captura.

La arquitectura subyacente es una politica visuomotora con codificador visual congelado o ajustado y cabeza de accion que emite un vector de 29 dimensiones (7 canales KUKA + 22 Sharpa) con horizonte H=1. El tamano del repositorio es de 2,1 GB y la licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica visuomotora (student EMA) con codificador visual DINO/INVAR/CAIP y cabeza de accion; architecture_version=2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en .pt de PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | .pt (PyTorch, state dict student_ema); codificadores en .pth |

## Arquitectura y entrenamiento

Se trata de una politica de control visuomotor entrenada por destilacion de un profesor (teacher) hacia un alumno (student) con EMA. La entrada es una imagen RGB calibrada de la camara de cabeza en float [0,1] con forma Bx3x90x160 mas una mascara de cuchara Bx1x90x160, y un vector de propiocepcion de 87 dimensiones en orden canonico de articulaciones: 29 posiciones normalizadas en [-1,1], 29 velocidades y 29 objetivos de posicion comandados previamente en radianes. La salida es un vector de accion de 29 dimensiones (7 KUKA + 22 Sharpa) con horizonte H=1, que no son angulos articulares sino acciones de profesor recortadas que requieren el mapeo, escalado y suavizado del adaptador del robot.

El entrenamiento se realizo con receta de profesor v5, fisica aleatorizada, ruido de pose de camara y de inicio de cuchara, y mascaras. DINO y CAIP se entrenaron con domain randomization visual activada; INVAR sin ella. DINO esta ajustado finamente (fine-tuned) mientras que INVAR y CAIP permanecen congelados. Los checkpoints originales se entrenaron y evaluaron con retardo de camara de 6 ± 1 pasos de control a 60 Hz y colas de accion/propiocepcion de longitud 3; los checkpoints adicionales usan retardo de 8 ± 2 pasos. DINO e INVAR completaron 200 000 actualizaciones; la seleccion de CAIP es interina hasta 80 000.

## Capacidades

- Control visuomotor de una unica tarea: remover en sentido horario con cuchara estandar en un bol pequeno, con inicio de brazo alto.
- Inferencia sin video objetivo, sin condicionamiento humano y sin estimacion de pose del objeto.
- Tres variantes de codificador visual intercambiables (DINO, INVAR, CAIP) con preprocesado propio; no se debe aplicar normalizacion ImageNet o CLIP externa.
- Tolerancia a retardo de camara mediante checkpoints especificos (6 ± 1 y 8 ± 2 pasos de control).
- Robustez a variaciones visuales en las variantes entrenadas con domain randomization (DINO y CAIP).
- Carga estricta de checkpoints con validacion de SHA256 del codificador emparejado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Despliegue de remover en laboratorio: cargar `policies/invar/dr_140000_student_ema.pt` con `encoders/invar.pth` y conectar la salida de 29 dimensiones al adaptador del robot KUKA+Sharpa para ejecutar la tarea sobre hardware real.
- Evaluacion de robustez visual: comparar los checkpoints limpios y con domain randomization de DINO y CAIP para medir la degradacion ante cambios de iluminacion o textura en la camara de cabeza.
- Estudio de latencia de control: usar los checkpoints delay8j2 para pipelines con retardo de captura medido de 8 ± 2 pasos a 60 Hz, ajustando las colas de accion en lugar de anadir latencia artificial.
- Benchmark de codificadores visuales: entrenar o evaluar las tres variantes (DINO ajustado, INVAR congelado, CAIP congelado) bajo el mismo contrato de observacion para comparar coste y rendimiento.
- Verificacion offline de integracion: ejecutar `load_policy.py` con inferencia dummy en CPU para validar formatos, congelaciones y hashes antes de conectar el robot.
- Reproduccion de investigacion: reutilizar `reference/obs_utils.py` y `reference/action_utils.py` como especificacion de normalizacion y semantica de acciones en simulacion.
- Base para nuevas tareas: emplear la estructura de student EMA y el pipeline de destilacion como plantilla para otras tareas de manipulacion con KUKA+Sharpa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (tasas de exito, MMLU, HumanEval u otros) en la informacion disponible. La model card menciona registros de evaluacion y ficheros de evaluacion referenciados en `delay8j2/manifest.json`, pero no incluye cifras en el texto proporcionado. No se ha realizado validacion fisica del robot con estos checkpoints sin objetivo.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 2,1 GB e incluye pesos de politicas y codificadores, pero no se detalla el consumo en inferencia.
- GPU recomendadas: no disponible en la model card; al ser una politica visuomotora de vision y control, es probable que quepa en GPU de consumo, pero no se confirma.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: carga mediante `load_policy.py` con PyTorch y las versiones fijadas en `configs/inference_versions.json`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a robotica).
- Latencia y throughput: no disponibles; el control opera a 60 Hz con colas de accion de longitud 3.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (politicas visuomotoras para KUKA+Sharpa en tareas de stirring) ni datos de rendimiento para establecer una comparacion.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Una unica tarea y configuracion: bol pequeno, trayectoria circular de 30 mm, sentido horario, cuchara estandar e inicio de brazo alto.
- Sin validacion fisica del robot para los checkpoints sin objetivo; solo se valido la existencia, el formato y la inferencia dummy en CPU.
- La salida son acciones de profesor, no angulos articulares; el adaptador del robot debe implementar mapeo, escalado, suavizado, orden de articulaciones y limites.
- El retardo de camara debe medirse y compensarse con el checkpoint adecuado; no se deben anadir colas de forma ciega sobre la latencia fisica.
- Riesgo de sobreajuste al entorno de entrenamiento; las variantes sin domain randomization (INVAR) pueden ser menos robustas a cambios visuales.
- CAIP tiene seleccion interina hasta 80 000 actualizaciones y puede no estar finalizada.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, matematicas ni razonamiento general.
- El codificador DINO requiere el encoder original para validacion de hash e inicializacion; no se debe activar `config.dino_freeze=True` antes de cargar.

## Enlaces

- Hugging Face: https://huggingface.co/xinyunsunshine/invar-kuka-stirring-20261117
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
