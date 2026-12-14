# WeightLabs/Scaler-Inkling-2-Mini-LoRA

## Resumen

Scaler 0 es un adaptador LoRA publicado por WeightLabs sobre el modelo base Inkling-2-Mini de Thinking Machines Lab. Su proposito es especializar al modelo en una tarea poco habitual: la programacion en el espacio de pesos (weight-space programming), es decir, leer los pesos de una red neuronal, deducir que computan y escribir una edicion que modifique su comportamiento de forma controlada. El adaptador se entrena para operar como agente: recibe un espacio de trabajo con ficheros de pesos y una descripcion de tarea, escribe codigo Python que se ejecuta en un sandbox, lee la salida y itera hasta guardar los pesos editados, momento en el que un evaluador puntua el resultado.

El modelo es relevante porque aborda una capacidad emergente de los agentes de codigo aplicada a la manipulacion directa de pesos, un area con pocos adaptadores publicos y con un banco de evaluacion reproducible (WeightSpaceGym). El adaptador mejora de forma medible al modelo base en tareas de auditoria espectral de LoRA, compilacion y prueba formal, y edicion en forma cerrada, con ganancias pareadas estadisticamente significativas en regimenes de cinco y diez turnos.

A diferencia de un ajuste instructivo convencional, el entrenamiento se basa en episodios exitosos generados por el propio modelo base (auto-destilacion), sin datos de otros modelos. La licencia del adaptador es Apache 2.0 y hereda las condiciones de uso aceptable del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre proyecciones de atencion del modelo base Inkling-2-Mini |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no especifica cifra en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (configuracion de evaluacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base se carga en bfloat16 en el ejemplo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (adaptador); modelo base bajo Apache 2.0 y Model Acceptable Use Policy |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0,05 aplicado sobre las proyecciones de atencion q, k, v, bias de posicion relativa y o del modelo base Inkling-2-Mini. El entrenamiento uso tasa de aprendizaje 5e-5 con schedule coseno y 3 pasos de calentamiento, 2 epocas y 28 pasos totales, con batch efectivo de 8 secuencias empaquetadas de hasta 8.192 tokens y un split de validacion del 5%, semilla 42, sobre una unica NVIDIA H200.

La innovacion metodologica esta en la construccion del dataset: se ejecuto Inkling-2-Mini sobre las tareas de entrenamiento de WeightSpaceGym (semillas 0 a 25), se recogieron 400 episodios candidatos y se conservaron 204 que superaron el evaluador con puntuacion igual o superior a 0,85. Esos episodios cubren 185 tareas distintas y 26 de ellos incluyen recuperacion tras un error de codigo a mitad de episodio. El ajuste se hizo sobre cada turno del asistente en esos episodios, sin usar salidas de ningun otro modelo. El resultado es un adaptador que refuerza las trayectorias de exito del propio base en tareas de lectura y edicion de pesos.

## Capacidades

- Generacion de codigo Python para inspeccion y manipulacion de tensores de pesos (lectura, analisis y edicion).
- Razonamiento agentico multi-turno con bucle de accion-observacion: escribir codigo, ejecutarlo en sandbox, leer la salida y revisar.
- Recuperacion de errores de codigo dentro del episodio (el dataset de entrenamiento incluye explicitamente casos de recuperacion).
- Tareas de auditoria espectral de LoRA, edicion en forma cerrada, compilacion y prueba formal, empalme y compresion de pesos, saneamiento de troyanos y control de dinamicas.
- Edicion de pesos de transformadores con LoRA (familia transformer_lora_edit), con la mayor mejora relativa observada.
- Capacidades heredadas del modelo base Inkling-2-Mini (procesamiento de imagen y texto segun la clase AutoModelForImageTextToText), no documentadas especificamente para este adaptador.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria de seguridad de adaptadores LoRA: el adaptador puede leer los pesos de un LoRA sospechoso, calcular su espectro y detectar modificaciones anomalas, aprovechando su mejora en la familia transformer_lora_edit y en auditoria espectral.
- Saneamiento de modelos comprometidos: en tareas de blind_trojan_sanitize el adaptador localiza y neutraliza pesos troyanizados, con puntuaciones de 0,746 (5 turnos) y 0,989 (10 turnos) frente a 0,661 y 0,994 del base.
- Verificacion formal de ediciones de pesos: en compile_and_prove el adaptador alcanza 0,889 con cinco turnos y 1,000 con diez, util para pipelines que exigen demostrar que una edicion preserva invariantes.
- Fusion y compresion de modelos: en stitch_and_compress obtiene 0,570 y 0,701 (5 y 10 turnos), aplicable a tareas de empalme de subredes y reduccion de parametros con criterios medibles.
- Edicion controlada de comportamiento en transformers: en transformer_lora_edit pasa de 0,278 a 0,667 con cinco turnos, adecuado para modificar la conducta de un modelo pequeno mediante edicion directa de pesos en lugar de reentrenamiento.
- Investigacion en interpretabilidad mecanicista: el bucle agente con sandbox permite automatizar experimentos de lectura de pesos y contraste de hipotesis sobre lo que computa una red.
- Generacion de trayectorias de entrenamiento para otros adaptadores: los episodios resueltos pueden servir como datos de auto-destilacion para modelos de menor capacidad, replicando el metodo usado por WeightLabs.

## Benchmarks y rendimiento

Evaluacion sobre 252 tareas retenidas de WeightSpaceGym (semillas 6000 a 6011, disjuntas de las de entrenamiento). Temperatura 0,2, hasta 2.048 tokens por turno, contexto de 8.192 tokens, reasoning effort none, semilla 42.

| Metrica | Inkling-2-Mini | Scaler 0 |
|---|---:|---:|
| Puntuacion media en espacio de pesos, 5 turnos | 0,443 | 0,571 |
| Tareas resueltas (puntuacion >= 0,85), 5 turnos | 112 / 252 | 144 / 252 |
| Puntuacion media en espacio de pesos, 10 turnos | 0,765 | 0,845 |
| Tareas resueltas (puntuacion >= 0,85), 10 turnos | 193 / 252 | 214 / 252 |

Ganancia pareada: +0,128 con cinco turnos (intervalo del 95%: +0,064 a +0,193) y +0,081 con diez turnos (intervalo: +0,026 a +0,135). Con cinco turnos Scaler 0 resolvio 52 tareas que el base fallo y el base resolvio 20 que Scaler 0 fallo; con diez turnos, 38 y 17 respectivamente.

| Familia de tarea | Base (5) | Scaler 0 (5) | Base (10) | Scaler 0 (10) |
|---|---:|---:|---:|---:|
| compile_and_prove | 0,722 | 0,889 | 0,944 | 1,000 |
| transformer_lora_edit | 0,278 | 0,667 | 0,556 | 0,833 |
| closed_form_edit | 0,577 | 0,737 | 0,896 | 0,932 |
| stitch_and_compress | 0,444 | 0,570 | 0,573 | 0,701 |
| blind_trojan_sanitize | 0,661 | 0,746 | 0,994 | 0,989 |
| dynamics_control | 0,278 | 0,250 | 0,611 | 0,682 |
| gauge_forensics | 0,139 | 0,139 | 0,778 | 0,778 |

Cada familia tiene 36 tareas. Las mayores ganancias con cinco turnos se dan en transformer_lora_edit y compile_and_prove; con diez turnos, en auditoria espectral de LoRA. El adaptador sucesor, Scaler 1, resuelve 151 de 252 con cinco turnos en las mismas tareas.

## Requisitos de hardware

- El adaptador se entreno en una unica NVIDIA H200; el ejemplo de uso carga el modelo base en bfloat16 con device_map="cuda".
- VRAM estimada: no disponible en la informacion proporcionada; depende del tamano del modelo base Inkling-2-Mini, que no se detalla.
- GPU recomendadas: no disponibles. El ejemplo oficial asume una GPU CUDA con capacidad para cargar el base en bfloat16.
- Cabe en GPU de consumo: no disponible; no se especifica el tamano del base ni su huella en memoria.
- Opciones de despliegue: transformers con peft (PeftModel.from_pretrained) segun el ejemplo oficial; vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles. La evaluacion limita a 2.048 tokens por turno y 8.192 de contexto, con hasta 5 o 10 turnos por episodio.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Rendimiento (5 turnos) | Licencia |
|---|---|---|---|---|---|
| Scaler 0 (este) | Inkling-2-Mini | no disponible | 8.192 | 0,571 media; 144/252 resueltas | Apache 2.0 |
| Scaler 1 | Inkling-2-Mini | no disponible | no disponible | 151/252 resueltas | no disponible |
| Inkling-2-Mini (sin adaptador) | - | no disponible | 8.192 | 0,443 media; 112/252 resueltas | Apache 2.0 |

No se dispone de datos de otros adaptadores o modelos comparables en la misma categoria fuera de la familia Scaler.

## Limitaciones y advertencias

- El adaptador esta especializado en weight-space programming; su utilidad fuera de ese dominio no esta evaluada y podria degradar capacidades generales del modelo base.
- En dynamics_control con cinco turnos rinde ligeramente peor que el base (0,250 frente a 0,278), y en gauge_forensics no mejora en ningun regimen (0,139 y 0,778 en ambos).
- En blind_trojan_sanitize con diez turnos hay un descenso marginal frente al base (0,989 frente a 0,994).
- La evaluacion usa reasoning effort none, temperatura 0,2 y un maximo de 2.048 tokens por turno; el rendimiento fuera de esa configuracion no esta medido.
- El modelo base resuelve 20 tareas con cinco turnos que Scaler 0 falla, lo que indica que la especializacion no es uniformemente superior.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- Uso comercial permitido por Apache 2.0 en el adaptador, sujeto a la Model Acceptable Use Policy del modelo base de Thinking Machines Lab.
- El adaptador requiere cargar el modelo base con la revision fijada fcd43a4241eb71e9f56f5f4d4bb125438cc613d9 para reproducir los resultados.
- Entrenado sobre solo 204 episodios y 28 pasos; el riesgo de sobreajuste al formato del sandbox y al evaluador de WeightSpaceGym es plausible.
- El repo tiene 0,0 GB y 47 descargas en el momento de la consulta; ecosistema de terceros muy limitado.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/WeightLabs/Scaler-Inkling-2-Mini-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del harness de evaluacion: https://github.com/WeightLabs/Scaler
- Dataset de episodios de entrenamiento: https://huggingface.co/datasets/WeightLabs/Scaler-Training-Episodes
- Dataset de tareas retenidas: https://huggingface.co/datasets/WeightLabs/WeightSpaceGym-Heldout
- Dataset de evaluaciones y transcripciones: https://huggingface.co/datasets/WeightLabs/Scaler-Evals
- Adaptador sucesor Scaler 1: https://huggingface.co/WeightLabs/Scaler-1-Inkling-2-Mini-LoRA
- Politica de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
