# pt825123/b169-internal-test

## Resumen

B169 es una familia de ocho checkpoints de ajuste fino derivados del modelo fundacional de robotica `nvidia/GR00T-N1.7-3B`. El autor, identificado como `pt825123`, lo publica como repositorio de pruebas internas, no como un modelo destinado a uso general. El objetivo declarado es la comparacion de distintas estrategias de recogida de datos (demostraciones base, datos emparejados, correcciones de intervencion humana y mezclas completas) sobre una tarea concreta de manipulacion bimanual con un brazo robotico y una pinza.

El modelo resuelve una tarea de politica visomotora: recibe una imagen de cabecera de 672x376 y un vector de estado de 16 dimensiones (dos brazos de 7 grados de libertad mas dos pinzas de 1 grado de libertad) y emite secuencias de 32 acciones. La relevancia es limitada: el propio autor advierte que la tasa de exito en hardware real ronda el 20% y desaconseja explicitamente su uso. Su interes es documental, como ejemplo de iteracion sobre GR00T con datos de correccion tipo DAgger.

El repositorio ocupa 65,7 GB y contiene todos los pesos necesarios para inferencia, pero no incluye configuracion de entrenamiento ni registros. La arquitectura heredada del modelo base es la de GR00T N1.7, un modelo vision-language-action (VLA) de 3B parametros; no se detalla en la model card la composicion interna ni el numero de tokens de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de nvidia/GR00T-N1.7-3B; detalles internos no disponibles |
| Parametros totales | 3B (heredados del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors de precision completa) |
| Idiomas soportados | no disponible (la interfaz de instrucciones usa 4 frases fijas en el idioma del dataset interno) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del VLA `nvidia/GR00T-N1.7-3B`, con una modificacion explicita: el parametro `shortest_image_edge` se reduce a 360, lo que implica un preprocesado de imagen distinto al del modelo base. La entrada visual es una unica camara `head` a 672x376 (16:9, sin compresion adicional). La accion se representa en 16 dimensiones en radianes, con brazos en coordenadas relativas y pinzas en absolutas; el servidor de inferencia convierte a absolutas antes de enviar la orden. Cada paso genera 32 acciones.

El entrenamiento se organizo en cinco conjuntos de datos etiquetados con codigos internos: A (grabaciones del 3 y 4 de noviembre con variantes de color), A+ (A mas grabaciones del 2 de noviembre), P (posicionamiento emparejado del 9 de noviembre con tres posiciones reservadas para test), D1 (correcciones de intervencion del 11 de noviembre) y D2 (correcciones del 13 de noviembre con correccion de desplazamiento de imagen). Se generaron ocho checkpoints con distintas combinaciones y numero de pasos: tres entrenados desde el modelo base (30000, 15000, 20000 y 25000 pasos) y uno con ajuste adicional sobre `pair169-30000` (7500 y 10000 pasos con learning rate 3e-5). El resto uso learning rate 1e-4, batch 32 efectivo (8 x acumulacion 4) y solo la camara `head`.

No se documenta el uso de RLHF ni DPO. La innovacion tecnica destacable es el uso de correcciones de intervencion humana (D1 y D2) sobre las trayectorias del propio modelo, un esquema equivalente a DAgger, y la inclusion de datos emparejados (P) para forzar que el modelo distinga instrucciones que solo difieren en una palabra clave.

## Capacidades

- Generacion de secuencias de accion de 32 pasos para control bimanual de un robot con dos brazos de 7 grados de libertad y dos pinzas.
- Percepcion visual a partir de una unica imagen de cabecera de 672x376.
- Seguimiento de instrucciones entre un conjunto fijo de 4 frases exactas del dataset interno; fuera de ese conjunto no hay garantia de comportamiento.
- Seleccion entre opciones de posicionamiento emparejado (tarea de eleccion 1 / eleccion 2).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No dispone de modo thinking, vision multi-camara, audio ni capacidades multilingues documentadas.
- No se ha validado para ninguna tarea fuera del entorno de laboratorio del autor.

## Casos de uso

- Investigacion sobre esquemas DAgger en robotica: el repositorio permite comparar checkpoints entrenados con y sin correcciones de intervencion (D1, D2) sobre el mismo modelo base, lo que sirve para estudiar como afecta la mezcla de datos al exito en hardware real.
- Estudio de preprocesado de imagen en VLA: la modificacion de `shortest_image_edge` a 360 permite analizar el impacto de la resolucion de entrada en la precision del punto de agarre.
- Reproduccion de experimentos de ajuste fino sobre GR00T N1.7: los ocho checkpoints completos permiten reanudar el entrenamiento o evaluar el efecto de cada conjunto de datos por separado.
- Analisis de curvas de aprendizaje: comparar `full169-15000`, `-20000`, `-25000` y `-30000` ofrece una vision del efecto del numero de pasos sobre la precision de seleccion y la tasa de exito.
- Referencia para el diseno de interfaces de accion: la convencion de brazos relativos y pinzas absolutas en 16 dimensiones es un ejemplo reutilizable en pipelines propios de manipulacion bimanual.
- Evaluacion de robustez ante cambios de color: el conjunto A incluye variantes de color, lo que permite medir la sensibilidad del modelo a cambios de apariencia en el objeto.
- No se recomienda su uso en produccion, atencion al cliente, generacion de codigo ni ninguna aplicacion de texto: el modelo no es un LLM de proposito general.

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas internas reportadas por el autor, no comparables con benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no realiza esas tareas.

| Checkpoint | Pasos | Datos | Seguimiento de instrucciones | Exito en hardware (16/11) |
|---|---|---|---|---|
| head169-30000 | 30000 | A | 34,2% | no disponible |
| pair169-30000 | 30000 | A+ 58%, P 42% | 28,0% | no disponible |
| dagger169b-7500 | 7500 (LR 3e-5) | A+ 32,6%, P 29,8%, D1 5,5%, D2 32,1% | 38,0% | 18% (23/125), primer intento 29% |
| dagger169b-10000 | 10000 | idem | 34,4% | no disponible |
| full169-15000 | 15000 | A+ 37,3%, P 34,1%, D1 4,2%, D2 24,5% | 28,2% | no disponible |
| full169-20000 | 20000 | idem | 20,6% | no disponible |
| full169-25000 | 25000 | idem | 36,0% | no disponible |
| full169-30000 | 30000 | idem | 35,4% | 24% (13/55), primer intento 16% |

Metricas adicionales reportadas:

| Metrica | full169-30000 | dagger169b-7500 | Referencia interna monobrazo |
|---|---|---|---|
| Error de punto de agarre, fragmentos entrenados (mediana) | 2,26 cm | 2,13 cm | 0,74 cm |
| Error de punto de agarre, fragmentos no vistos (mediana) | 2,82 cm | 2,46 cm | 0,91 cm |
| Precision eleccion 1 / eleccion 2 (posiciones de test P) | 77% / 66% | 70% / 69% | no disponible |

La demostracion humana alcanza un 58,8% en la prueba de seguimiento de instrucciones, frente al 38,0% del mejor checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo VLA de 3B parametros en safetensors de precision completa requiere del orden de 6-8 GB solo para pesos, mas el estado del planificador y el buffer de imagen; el repositorio total de 65,7 GB incluye los ocho checkpoints.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU con al menos 16 GB de VRAM (RTX 4090, A100, H100) seria suficiente para cargar un checkpoint individual en precision completa.
- Cabe en GPU de consumo: probablemente si en RTX 4090 o RTX 3090 para un unico checkpoint, aunque no hay confirmacion del autor.
- Opciones de despliegue: el autor menciona un "servidor" interno con el modo correspondiente y la configuracion `head169` de doble brazo del repositorio interno; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo emite 32 acciones por paso, pero no se reporta frecuencia de inferencia ni tiempo por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| B169 (este) | 3B | no disponible | VLA bimanual, 4 instrucciones fijas | NVIDIA Open Model License | Publico en HF, solo test interno |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | VLA generalista de robotica | NVIDIA Open Model License | Publico en HF |
| Otros VLA de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con alternativas de la misma categoria no puede completarse con la informacion proporcionada. El unico comparable directo es el modelo base, del que B169 hereda arquitectura y parametros pero del que se diferencia por el preprocesado de imagen y por el ajuste fino a una tarea concreta con un conjunto cerrado de instrucciones.

## Limitaciones y advertencias

- El autor advierte explicitamente que el modelo es solo para pruebas internas y comparacion, con una tasa de exito en hardware real de aproximadamente el 20%, y desaconseja su uso.
- El error de punto de agarre es de 2-3 cm incluso en fragmentos entrenados, frente a 0,74-0,91 cm de la referencia interna monobrazo; el autor lo atribuye a entrenamiento insuficiente.
- En los checkpoints `full169`, uno de los brazos se mueve cuando deberia permanecer quieto.
- El modelo solo responde a 4 frases exactas del dataset interno; cualquier variacion de redaccion invalida el comportamiento.
- Solo acepta una camara (`head`); no hay soporte multi-camara documentado.
- Sesgos conocidos: no documentados. Al estar entrenado con un conjunto pequeno y especifico, es probable que generalize mal a objetos, colores o posiciones fuera de la distribucion de entrenamiento, pero no se aportan mediciones.
- Riesgo de alucinacion: no aplica en el sentido de texto generado, pero si en la generacion de trayectorias plausibles pero incorrectas; el error de agarre reportado es evidencia de ello.
- Restricciones de licencia: NVIDIA Open Model License; es necesario revisar sus terminos para uso comercial, redistribucion y despliegue en produccion.
- No se publican configuracion de entrenamiento, registros ni codigo de evaluacion, lo que limita la reproducibilidad.
- El repositorio esta marcado como `internal-test` y no tiene descargas ni likes; no hay evidencia de validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pt825123/b169-internal-test
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
