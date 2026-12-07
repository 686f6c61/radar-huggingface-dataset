# Nirvana-AI/sage-towel-folding

## Resumen

Sage Towel Folding es un modelo de política robótica (action transformer) especializado en una única tarea de manipulación bimanual: doblar una toalla. Lo desarrolla Nirvana-AI mediante un ajuste fino completo del transformer de acciones del modelo base Verne V0.5 de Vernerobotics, sobre demostraciones UMI (Universal Manipulation Interface) bimanuales originales. El problema que resuelve es la generación de trayectorias de control de alta frecuencia para dos brazos robóticos con pinzas, a partir de observaciones visuales y propioceptivas.

El modelo actualiza los 1.820.376.606 parámetros del transformer de acciones, mientras mantiene congelados el transformer de vídeo base, el VAE, la memoria de episodios y los codificadores de texto y propiocepción. La salida son 32 estados objetivo a 30 Hz (aproximadamente 1,07 s de horizonte), con posición en metros, orientación XYZW y apertura de pinza en metros para cada mano.

Es relevante como ejemplo de ajuste fino de un modelo fundacional robótico para una tarea concreta con evaluación rigurosa sobre tomas reales, incluyendo métricas de error de trayectoria, error de contacto y ablaciones de receta de entrenamiento. La instrucción de texto entrenada es exactamente "Fold the towel." y el modelo solo se distribuye como pesos de acción específicos de tarea, requiriendo acceso aprobado a los pesos base para inferencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de acciones (action transformer) sobre base Verne V0.5 con transformer de vídeo, VAE, memoria de episodios y codificadores de texto y propiocepción congelados |
| Parametros totales | 1.820.376.606 (transformer de acciones ajustado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | verne-v0.5-model-license (Verne V0.5 Model License, version 1.0) |
| Formato de pesos | no disponible (repo de 7,3 GB; formato no especificado en la model card) |

## Arquitectura y entrenamiento

El modelo es un transformer de acciones que opera sobre una pila multimodal de Verne V0.5. Las observaciones incluyen RGB de muñeca izquierda y derecha, un slot de cabeza en negro (sin cámara de cabeza activa) y poses medidas de herramientas bimanuales y anchuras de pinza. La salida son 32 estados objetivo a 30 Hz, con posición de herramienta en metros, orientación XYZW y apertura de pinza en metros para cada mano. El ajuste fino actualiza el transformer de acciones completo; el resto de componentes (transformer de vídeo, VAE, memoria de episodios, codificadores de texto y propiocepción) permanece congelado.

El entrenamiento usa el conjunto original fusionado de 790 tomas distintas (592 del equipo de anotación y 198 del propietario), con partición por toma original: 743 de entrenamiento, 24 de validación y 23 de test. La continuación de acción completa usó 186 tomas originales a 30 Hz del propietario, con 24 ventanas distintas por toma (4.464 ventanas y 4.608 muestras hasta la actualización 1.152). La pérdida combina un término de flujo (error cuadrático medio sobre la velocidad de flujo normalizada de 20 canales de brazo bimanual) y un término auxiliar de error XYZ denoised a 1, 2 y 6 fotogramas de antelación, con pesos 0,65, 0,25 y 0,10. Se usa AdamW de 8 bits, betas 0,9/0,99, weight decay 0,01, batch efectivo 4, warm-up de 24 actualizaciones, LR pico 1,5e-5, decaimiento coseno y recorte de norma de gradiente 1. Para la receta residual seleccionada, se resta un prior de movimiento ajustado sobre poses de entrenamiento de los dos primeros objetivos de posición y se vuelve a sumar durante la decodificación.

## Capacidades

- Generación de trayectorias de control bimanual a 30 Hz para doblar una toalla, con horizonte de 32 estados objetivo (aproximadamente 1,07 s).
- Control de posición, orientación y apertura de pinza para ambas manos de forma simultánea.
- Condicionamiento por instrucción de texto, limitado a la instrucción entrenada "Fold the towel.".
- Percepción visual desde cámaras de muñeca izquierda y derecha.
- Uso de propiocepción medida (poses de herramientas y anchuras de pinza).
- Inferencia con muestreo de cuatro pasos, con ruido inicial cero y sin mezcla de salida en la receta seleccionada.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües más allá del inglés.

## Casos de uso

- Doblado automatizado de toallas en entornos de laboratorio: el modelo genera trayectorias bimanuales a 30 Hz condicionadas a la instrucción "Fold the towel.", adecuado para bancos de pruebas con pinzas paralelas y cámaras de muñeca.
- Investigación en imitación bimanual: sirve como referencia de ajuste fino completo de un action transformer sobre demostraciones UMI, con particiones y métricas reproducibles para comparar recetas.
- Evaluación de error de contacto: sus métricas de error de contacto a 33, 67 y 200 ms permiten estudiar la precisión de agarre en tareas de manipulación fina.
- Benchmark de políticas robóticas: al publicar ADE, FDE, error de rotación y MAE de apertura sobre tomas reales, puede usarse como línea base en comparativas de políticas de manipulación.
- Estudio de recetas de entrenamiento: las ablaciones publicadas (bloques superiores frente a acción completa, directo frente a residual, distintas LR) sirven para analizar el impacto de decisiones de ajuste fino.
- Prototipado de control de pinza: la salida incluye apertura de pinza en metros, útil para validar controladores de agarre en simulación o hardware antes de desplegar políticas más generales.

## Benchmarks y rendimiento

Evaluación sobre grabaciones originales. ADE es la distancia media 3D de posición de herramienta sobre las muestras evaluadas y ambas manos; FDE es el error de posición en el objetivo final; rotación es error geodésico; apertura es el error absoluto medio de anchura de pinza.

| Split real | Tomas / ventanas | ADE mm | FDE mm | Rotación ° | Jaw MAE mm | Hold ADE mm |
|---|---|---|---|---|---|---|
| validation | 24 / 48 | 63,57 | 109,62 | 9,96 | 8,48 | 99,21 |
| test | 23 / 46 | 64,70 | 105,25 | 9,68 | 5,96 | 94,87 |

Error de contacto (posición 3D de la mano en contacto visible):

| Split real | Lead | Contact mean mm | P90 mm | Within 1,8 mm | Hold mean mm |
|---|---|---|---|---|---|
| validation | 33 ms | 2,08 | 3,10 | 5/12 | 6,51 |
| validation | 67 ms | 4,22 | 9,28 | 2/12 | 11,33 |
| validation | 200 ms | 15,37 | 28,20 | 0/12 | 28,81 |
| test | 33 ms | 2,86 | 5,08 | 2/5 | 11,53 |
| test | 67 ms | 3,95 | 5,04 | 0/5 | 20,98 |
| test | 200 ms | 19,21 | 24,86 | 0/5 | 49,98 |

Ablaciones:

| Elección de entrenamiento / muestreo | Update | Contacto validación 33 ms (mm) | ADE validación (mm) |
|---|---|---|---|
| Dos bloques de acción superiores + cabeza, directo, LR 5e-6 | 192 | 2,52 | 74,45 |
| Acción completa, directo, LR 5e-6 | 192 | 2,33 | 72,39 |
| Acción completa, residual, LR 5e-6, primeros dos pasos mezclados | 64 | 2,41 | 74,89 |
| Acción completa, residual, LR 1,5e-5, seleccionado | 1152 | 2,08 | 63,57 |

La mejora sobre el padre de cribado fue de 0,94 mm, con intervalo bootstrap pareado del 95 % para seleccionado menos padre de −2,07 a +0,14 mm (5.000 remuestreos a nivel de grabación). En metraje de test original, el padre de cribado con el mismo muestreador tuvo 3,41 mm de error de contacto a 33 ms y 71,64 mm de ADE.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repo ocupa 7,3 GB, pero el modelo requiere además los pesos base de Verne V0.5, cuyo tamaño no se detalla.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; es un modelo robótico, no un LLM de texto).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El modelo base Verne V0.5 (vernerobotics/v0.5-base) es el referente directo, pero no se detallan sus especificaciones completas ni las de otras políticas bimanuales comparables.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sage Towel Folding | 1.820.376.606 (action transformer) | no disponible | verne-v0.5-model-license | Pesos de acción públicos; pesos base con acceso aprobado |
| Verne V0.5 base | no disponible | no disponible | no disponible | Acceso bajo solicitud |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado para una única instrucción e tarea: "Fold the towel."; no generaliza a otras tareas ni instrucciones.
- Requiere acceso aprobado a los pesos base de Verne V0.5 para inferencia; los pesos publicados son solo de acción específicos de tarea.
- La licencia verne-v0.5-model-license (version 1.0) es de tipo "other"; deben revisarse las condiciones para uso comercial antes de desplegar.
- Las tomas de validación del equipo pueden compartir sesión de captura con tomas de entrenamiento, lo que puede inflar ligeramente las métricas de validación.
- El error de contacto a 200 ms es alto (15,37 mm en validación, 19,21 mm en test), lo que limita su uso en tareas que requieran precisión de contacto a largo plazo.
- El intervalo bootstrap de mejora sobre el padre de cribado incluye el cero (−2,07 a +0,14 mm), por lo que la mejora no es concluyente estadísticamente.
- El modelo solo soporta inglés y no dispone de tool calling, agentes ni capacidades multimodales más allá de la visión de muñeca.
- Riesgo de alucinación de trayectorias fuera de la distribución de entrenamiento; no se han publicado evaluaciones de robustez ante cambios de iluminación, fondo u objetos distintos.
- No se especifican sesgos conocidos ni limitaciones de contexto en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nirvana-AI/sage-towel-folding
- Modelo base Verne V0.5: https://huggingface.co/vernerobotics/v0.5-base
- Revisión del modelo base referenciada: https://huggingface.co/vernerobotics/v0.5-base/tree/ada1bfecc3b88664686417466e3e0d7e3119836e
- Dataset UMI towel folding anotado (nishankgite): https://huggingface.co/datasets/nishankgite/umi-towel-folding-annotated
- Dataset UMI towel folding anotado (aditya2997): https://huggingface.co/datasets/aditya2997/umi-towel-folding-annotated
- Dataset UMI towel folding (aditya2997): https://huggingface.co/datasets/aditya2997/umi-towel-folding
