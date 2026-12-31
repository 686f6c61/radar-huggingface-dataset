# vamskrish/shamverse-native-text-to-dance

## Resumen

ShamVerse Native Text-to-Dance (Motion R1) es un prototipo de investigacion publicado por el usuario vamskrish en Hugging Face el 30 de diciembre de 2026. Se trata de una red neuronal entrenada desde cero con 2.987 parametros que traduce una instruccion de texto controlada de cuatro tokens (energia, ritmo, direccion y movimiento) junto con una fase temporal a 11 canales de raiz y angulos articulares, que despues un renderizador de cinematica directa fijo convierte en un esqueleto 2D estilizado. No se utilizo ningun modelo externo en su construccion.

El modelo es relevante unicamente como artefacto de investigacion reproducible: demuestra un flujo completo de pre-registro, entrenamiento en CPU con dos brazos emparejados y evaluacion sobre datos sinteticos, pero no resuelve generacion de baile en produccion. La model card es explicita al respecto: no se ha evaluado con baile humano real ni con instrucciones en lenguaje natural abierto, y no existe endpoint de inferencia alojado.

El repositorio incluye tambien un segundo brazo experimental, R2, con una MLP de 11.591 parametros que reconstruye 18 canales dinamicos sobre un avatar 3D con rigging y texturas a partir de dos clips autorizados con licencia CC0. El tamano del repositorio es de 0,0 GB segun los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal nativa desde cero (MLP condicionada por texto y fase) con renderizador de cinematica directa fijo |
| Parametros totales | 2.987 (R1); 11.591 (R2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la condicion es una instruccion de 4 tokens y una fase) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el prompt sigue un formato estricto en ingles con 4 campos: energy, pace, direction, movement) |
| Licencia | No disponible (la model card indica que no se ha concedido licencia de reutilizacion separada para el codigo ni los pesos originales) |
| Formato de pesos | NumPy `.npz` (`weights.npz` en R1, `motion_r2_weights.npz` en R2) |

## Arquitectura y entrenamiento

R1 es una red neuronal pequena entrenada desde cero que mapea una instruccion de texto controlada de cuatro tokens y una fase a 11 canales de raiz y angulos articulares. La salida se pasa por un renderizador de cinematica directa fijo que produce un esqueleto 2D estilizado. El espacio de prompts completo cuenta con 72 combinaciones (energia: gentle, steady, bold; ritmo: slow, medium, quick; direccion: left, right; movimiento: sway, reach, step, open), divididas por grupo en 48 de ajuste, 12 de validacion y 12 reservados para test, con 64 fases por grupo. Se ejecutaron dos brazos emparejados de 1.600 actualizaciones Adam cada uno, con la misma inicializacion y muestreo; el checkpoint recargado de forma exacta y se rechazaron ocho instrucciones malformadas. Todo el entrenamiento se realizo en CPU, sin GPU de Kaggle en R1.

R2 amplia el enfoque a un avatar humano 3D con rigging y texturas: una MLP condicionada por fase y texto de 11.591 parametros aprende 18 canales dinamicos a partir de dos clips originales con licencia CC0, con 1.600 actualizaciones de optimizador emparejadas en CPU. La model card aclara que se trata de reconstruccion dentro del mismo clip, no de coreografia nueva ni de generacion abierta realista. El brazo R2B anade una transicion tipada de movimiento de seis segundos con una planificacion de condicion y fase disenada al efecto, distinta de los clips de referencia; a 30 fps, la interpolacion suave de condicion alcanzo un cambio articular local maximo de 7,24 grados frente a 91,32 grados con conmutacion abrupta.

Los datos de entrenamiento de R1 son fixtures sinteticos originales; no se utilizo captura humana real. Existe un activo de movimiento VRMA de un segundo con licencia CC0 identificado para interoperabilidad del cargador, pero no forma parte del conjunto de entrenamiento de R1. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de movimiento esqueletico 2D abstracto a partir de instrucciones de texto con un formato estricto de cuatro campos (energia, ritmo, direccion, movimiento).
- Generacion de movimiento 3D sobre un avatar con rigging y texturas en el brazo R2, limitada a reconstruccion de clips autorizados.
- Rechazo de instrucciones malformadas: ocho instrucciones malformadas rechazadas en R1 y 12 de 12 controles malformados rechazados en la comprobacion del cargador de movimiento.
- Interpolacion de condicion entre fases para transiciones suaves de movimiento (R2B).
- Carga de un activo de movimiento VRMA CC0 con 371 comparaciones de interpolacion en 53 canales.
- Inferencia local por linea de comandos mediante `infer.py`.
- No soporta: lenguaje natural abierto, tool calling, function calling, agentes, razonamiento multi-paso, vision, audio, sincronizacion musical ni generacion de coreografia nueva.

## Casos de uso

- Docencia e investigacion reproducible: el repositorio incluye protocolo pre-registrado, recibos de experimento y fuente completa, lo que permite replicar el entrenamiento en CPU y ensenar el ciclo completo de diseno experimental con brazos emparejados y evaluacion sobre datos sinteticos.
- Validacion de pipelines de texto-a-movimiento en fase temprana: el modelo sirve como caso minimo de extremo a extremo (instruccion tipada, red neuronal, cinematica directa, GIF de salida) antes de invertir en modelos mayores o conjuntos de datos reales.
- Pruebas de integracion de cargadores de movimiento: el cargador VRMA CC0 con 371 comparaciones de interpolacion y 53 canales permite verificar la interoperabilidad de un pipeline de ingesta de movimiento sin depender de un modelo generativo grande.
- Prototipado de interfaces de previsualizacion 2D: los GIF de 640x640 con 64 fotogramas y 3,84 segundos de duracion real permiten evaluar el formato de salida y la reproduccion en un visor web antes de abordar animacion 3D.
- Estudio de transiciones condicionadas: el brazo R2B, que compara interpolacion suave (7,24 grados de cambio local maximo) frente a conmutacion abrupta (91,32 grados), sirve para disenar esquemas de planificacion de condicion y fase en sistemas de animacion.
- Referencia de linea base negativa: los resultados de los brazos aleatorizados (RMSE articular de 0,168586 en el brazo barajado frente a 0,082290 en el nativo) documentan cuanto aprende realmente una red pequena frente a la supervision desordenada, util para calibrar expectativas en proyectos de generacion de movimiento.

## Benchmarks y rendimiento

Metricas de R1 sobre datos sinteticos reservados:

| Metrica | Nativo | Supervision barajada | Media de ajuste |
|---|---:|---:|---:|
| RMSE articular (sin unidades) | 0,082290 | 0,168586 | 0,132380 |
| RMSE de angulos (rad) | 0,090834 | 0,214973 | 0,151194 |
| MAE de raiz | 0,038936 | 0,078276 | 0,065509 |

El modelo nativo supera las puertas sinteticas pre-registradas, con un RMSE articular un 51,2 % inferior al del brazo barajado. La model card aclara que el profesor analitico es exacto por construccion, por lo que esto no constituye una ventaja aprendida sobre movimiento procedural.

Metricas de R2 sobre reconstruccion dentro del mismo clip:

| Metrica | Nativo | Control barajado | Interpolacion lineal |
|---|---:|---:|---:|
| RMSE angular (grados), clip 1 | 1,184 | 38,134 | 0,218 |
| RMSE angular (grados), clip 2 | 0,894 | 38,244 | 0,199 |

No se han publicado resultados de benchmarks sobre baile humano real, lenguaje natural abierto ni conjuntos de referencia estandar de generacion de movimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 2.987 parametros en R1 y 11.591 en R2, el modelo es de tamano trivial y corre en CPU.
- GPU recomendadas: no se especifica ninguna; la model card indica que los entrenamientos se ejecutaron en CPU, sin GPU de Kaggle en R1.
- Cabe en GPU consumer: si, por el tamano minimo de los pesos (archivos `.npz` de pocos parametros); no se publican cifras de consumo.
- Opciones de despliegue: ejecucion local con `python infer.py "gentle slow left sway" --output generated_motion.gif` tras instalar `requirements.txt`; no hay servicio vLLM, llama.cpp, Ollama ni TGI, ni endpoint alojado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / condicion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShamVerse Native Text-to-Dance (R1) | 2.987 | Instruccion tipada de 4 tokens + fase | RMSE articular 0,082290 en datos sinteticos | No disponible | Repositorio publico, sin endpoint |
| ShamVerse Native Dance (R2) | 11.591 | Texto + fase, avatar 3D con rigging | RMSE angular 1,184 / 0,894 grados (mismo clip) | No disponible | Repositorio publico, sin endpoint |
| Modelos generativos de texto-a-movimiento de gran escala | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de comparaciones con modelos de la misma categoria; la model card no cita alternativas externas.

## Limitaciones y advertencias

- Prototipo de investigacion: la model card declara explicitamente que no es un generador de baile de produccion.
- Sin evaluacion en datos reales: no se ha probado con baile humano ni con instrucciones en lenguaje natural; todas las metricas provienen de datos sinteticos o de reconstruccion de clips autorizados.
- El profesor analitico es exacto por construccion, de modo que la mejora frente al brazo barajado no implica una ventaja aprendida sobre movimiento procedural.
- Salida abstracta en 2D en R1: sin rig 3D, manos, cara, dinamica de contacto, realismo, lenguaje general ni sincronizacion de audio.
- R2 es reconstruccion dentro del mismo clip, no coreografia nueva, entrenamiento con captura de movimiento, generacion abierta realista ni modelo de produccion.
- Restriccion del espacio de prompts: solo 72 combinaciones validas con cuatro campos obligatorios; las instrucciones malformadas se rechazan, lo que limita su integracion con texto libre.
- Licencia: no se ha concedido licencia de reutilizacion separada para el codigo ni los pesos originales por el mero hecho de la publicacion; las dependencias de terceros y los conjuntos referenciados mantienen sus propios terminos.
- Riesgo de sobreinterpretacion: los numeros de R2B (7,24 grados frente a 91,32 grados) son una mejora numerica controlada y no demuestran generacion de baile en lenguaje natural, contacto fisico ni realismo perceptual.
- Datos: no se uso captura humana real en R1 y los conjuntos reales que se consideren en el futuro quedan sujetos a consentimiento individual, derechos y evaluaciones.
- Sesgos: no se documentan sesgos especificos; no disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vamskrish/shamverse-native-text-to-dance
- Informe tecnico de R2 (`MOTION_R2_TECHNICAL_REPORT.md`): archivo incluido en el repositorio
- Fuente de entrenamiento nativo de R2 (`motion_r2_train.py`): archivo incluido en el repositorio
- Pesos aprendidos de R2 (`motion_r2_weights.npz`): archivo incluido en el repositorio
- Resultados exactos de R2 (`motion_r2_receipt.json`): archivo incluido en el repositorio
- Vista previa de movimiento 3D aprendido (`ShamVerse_Native_Dance_R2_Hands_Up.mp4`): archivo incluido en el repositorio
- Clip de baile de ocho segundos (`ShamVerse_Native_Dance_R2_Club_Phrase.mp4`): archivo incluido en el repositorio
- Transicion tipada de seis segundos (`ShamVerse_Native_Dance_R2B_Transition.mp4`): archivo incluido en el repositorio
- Informe de R2B (`MOTION_R2B_REPORT.md`), protocolo pre-registrado (`R2B_PREREGISTRATION.md`), fuente portatil (`motion_r2b_transition.py`) y recibo (`motion_r2b_receipt.json`): archivos incluidos en el repositorio
- Protocolo y resultados de R1 (`PREREGISTRATION.md`, `experiment_receipt.json`, `TECHNICAL_REPORT.md`, `DATA_PROVENANCE.md`): archivos incluidos en el repositorio
- Comprobacion de ingesta de movimiento (`cc0_motion_loader.py`, `LOADER_PREREGISTRATION.md`, `loader_receipt.json`, `motion_source_rights.json`): archivos incluidos en el repositorio
- No se han encontrado enlaces externos adicionales (papers, blogs, demos alojados) en la informacion disponible.
