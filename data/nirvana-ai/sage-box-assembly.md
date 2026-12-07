# Nirvana-AI/sage-box-assembly

## Resumen

Sage Box Assembly es un modelo de política robótica (policy) especializado en una tarea concreta de ensamblaje bimanual: montar una caja de cartón tipo mailer. Lo desarrolla Nirvana-AI mediante fine-tuning del modelo base Verne V0.5 de Verne Robotics, y se publica como pesos de acción específicos de tarea sobre el transformer de acciones completo (1.820 millones de parámetros). El modelo base de vídeo, el VAE, la memoria de episodios y los codificadores de texto y propiocepción permanecen congelados durante el ajuste.

El problema que resuelve es acotado pero técnicamente interesante: convertir observaciones multimodales (RGB de ambas muñecas, poses medidas de las herramientas bimanuales y anchuras de pinza) en una secuencia de 32 estados objetivo a 30 Hz (aproximadamente 1,07 segundos de trayectoria). Se entrena con aprendizaje por imitación sobre 101 tomas reales (381.770 fotogramas) capturadas con el sistema UMI (Universal Manipulation Interface), usando un objetivo de rectified flow sobre las acciones normalizadas.

Su relevancia es doble: por un lado, demuestra un flujo de trabajo reproducible para adaptar un modelo fundacional robótico a una tarea industrial concreta con pocos datos; por otro, expone de forma transparente las métricas de error (ADE, FDE, rotación, pinza) y controles negativos (mantener quieto, velocidad constante), algo poco habitual en el ecosistema. La licencia es restrictiva (Verne V0.5 Model License) y los pesos base requieren solicitud de acceso, lo que limita su uso directo en producción sin aprobación del proveedor upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de acciones (action transformer) sobre base Verne V0.5; base de vídeo, VAE, memoria de episodios y codificadores de texto/propiocepción congelados |
| Parametros totales | 1.820.376.606 en el transformer de acciones ajustado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de episodio gestionada por la memoria de episodios del modelo base; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (instrucción fija `box assembly`) |
| Licencia | Verne V0.5 Model License, versión 1.0 (licencia "other" en Hugging Face) |
| Formato de pesos | no disponible (repo de 7,3 GB; se ejecuta con PyTorch + CUDA) |

## Arquitectura y entrenamiento

El modelo se construye sobre Verne V0.5, un modelo fundacional robótico con un transformer de acciones acoplado a un transformer de vídeo, un VAE, una memoria de episodios y codificadores de texto y propiocepción. En este fine-tuning solo se actualiza el transformer de acciones completo (1.820 millones de parámetros); el resto de componentes permanece congelado. La observación de entrada incluye RGB de muñeca izquierda y derecha, un slot de cabeza en negro (sin cámara de cabeza), poses medidas de las herramientas bimanuales en un marco de seguimiento compartido y anchuras de pinza. La salida son 32 estados objetivo a 30 Hz, cada uno con posición XYZ en metros, orientación en cuaternión XYZW y anchura de pinza en metros, para cada brazo.

El entrenamiento usa un objetivo de rectified flow: se interpola la acción normalizada con ruido gaussiano según el schedule desplazado del modelo base y se minimiza el MSE entre la velocidad predicha y la diferencia ruido-acción limpia en los primeros 20 canales (XYZ de ambos brazos, rotación 6D y pinza). El dataset son 101 tomas bimanuales de tipo mailer (381.770 fotogramas) con RGB de muñeca y estado TCP emparejados a 30 Hz, divididas por source ID en 91 de entrenamiento, 5 de validación y 5 de test. Se usó AdamW con batch efectivo 4 (microbatch 1, cuatro acumulaciones de gradiente), semilla 42, weight decay 0,01, clip de norma de gradiente 1, warm-up de 100 actualizaciones y decaimiento coseno. El pico de LR fue 2e-5 en la fase de cribado y 5e-6 en la continuación de acción completa. La pérdida registrada en la actualización 250 seleccionada fue 0,06381. La selección de checkpoint priorizó la fracción de errores de contacto por debajo de 1 mm y después los errores medios a uno y ocho fotogramas.

## Capacidades

- Generación de trayectorias de acción bimanual: produce chunks de 32 estados a 30 Hz (aprox. 1,07 s) para ambos brazos con posición, orientación y pinza.
- Ensamblaje de cajas mailer: tarea específica entrenada con la instrucción fija `box assembly`; no se documenta generalización a otras instrucciones.
- Percepción visual de muñeca: consume RGB de muñeca izquierda y derecha; el slot de cabeza se entrena en negro, por lo que no espera cámara cenital.
- Integración de propiocepción: usa poses TCP medidas y anchuras de pinza en un marco de seguimiento compartido.
- Control de contacto fino: el checkpoint se selecciona por precisión de contacto sub-milimétrica, con errores medios de 2,16-2,35 mm a 33 ms de adelanto.
- Servidor de inferencia local: incluye `box_server.py` con endpoint `/openapi.json` y cliente `box_client.py` que envía TCPs y RGB y recibe el chunk.
- No soporta tool calling, function calling, agentes multi-paso, visión general, audio ni razonamiento simbólico: es un modelo de política robótica, no un LLM.

## Casos de uso

- Ensamblaje automatizado de cajas mailer en línea de empaquetado: el modelo recibe RGB de muñecas y poses TCP y devuelve el siguiente chunk de 32 acciones a 30 Hz; es adecuado porque está entrenado exactamente en esta tarea con 91 fuentes reales y un error de contacto de 2,16 mm a 33 ms en test.
- Investigación en aprendizaje por imitación bimanual: sirve como referencia reproducible de fine-tuning de un modelo fundacional robótico con datos UMI, con splits por source ID y controles negativos (hold, velocidad constante) publicados.
- Benchmark de políticas robóticas: sus métricas ADE/FDE/rotación/pinza sobre test original permiten comparar arquitecturas o estrategias de aumento de datos en igualdad de condiciones.
- Prototipado de celdas de manipulación con UMI: al usar poses TCP en un marco de seguimiento compartido, se puede desplegar sobre un setup UMI estándar sin recalibrar el espacio de acciones.
- Evaluación de estrategias de selección de checkpoint: el criterio de priorizar contacto sub-milimétrico frente a error medio a 1 y 8 fotogramas es directamente reutilizable en otros pipelines de políticas.
- Docencia y formación en robótica de manipulación: el par servidor/cliente incluido (`box_server.py`, `box_client.py`) permite montar una demo funcional de inferencia con CUDA y PyTorch en pocos pasos.
- Estudio de límites de horizonte: los datos a 33 ms, 267 ms y 1067 ms de adelanto permiten analizar empíricamente el trade-off entre precisión de contacto y error a horizonte largo en tareas de ensamblaje.

## Benchmarks y rendimiento

Evaluación sobre grabaciones originales (320 ventanas de test, 64 por toma):

| Split real | Mano | ADE mm | FDE mm | Rotación ° | Pinza MAE mm |
|---|---|---|---|---|---|
| validación | izquierda | 31,08 | 55,67 | 7,22 | 3,97 |
| validación | derecha | 35,20 | 64,85 | 7,07 | 5,39 |
| test | izquierda | 42,98 | 72,25 | 9,49 | 4,55 |
| test | derecha | 49,12 | 78,48 | 9,91 | 4,32 |

Evaluación de contacto (una pinza visiblemente establecida por fuente):

| Split real | Adelanto | Error medio mm | Por debajo de 1 mm | Hold mm | Velocidad constante mm |
|---|---|---|---|---|---|
| validación | 33 ms | 2,35 | 1/5 | 5,08 | 2,61 |
| validación | 267 ms | 33,91 | 0/5 | 24,60 | 47,11 |
| validación | 1067 ms | 87,33 | 0/5 | 80,53 | 284,64 |
| test | 33 ms | 2,16 | 0/5 | 4,08 | 2,55 |
| test | 267 ms | 26,24 | 0/5 | 30,90 | 49,46 |
| test | 1067 ms | 116,12 | 0/5 | 117,55 | 322,00 |

Ablaciones publicadas:

| Condición de entrenamiento | Pesos entrenables | Actualización seleccionada | ADE test real mm |
|---|---|---|---|
| Originales, dos últimos bloques de acción + cabeza | 119,7M | 1500 | 49,04 |
| Originales, acción completa desde ese padre | 1,820B | 250 | 46,05 |

El ADE de chunk completo en test original fue 46,05 mm, frente a 44,68 mm de mantener quieto; el resultado de contacto a 33 ms y el promedio a horizonte largo favorecen opciones distintas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repo pesa 7,3 GB y requiere PyTorch con CUDA, pero no se especifica el consumo en inferencia.
- GPU recomendadas: no disponible; el autor no publica recomendaciones de GPU.
- ¿Cabe en GPU consumer?: no disponible; sin datos de VRAM no se puede confirmar.
- Opciones de despliegue: servidor local incluido (`python box_server.py . --port 8765`) con endpoint `/openapi.json` y cliente `box_client.py`; requiere `requirements.txt` con PyTorch CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de política robótica).
- Latencia y throughput: no disponible; solo se documenta la frecuencia de salida de 30 Hz de la política, no el tiempo de cómputo del servidor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage Box Assembly (Nirvana-AI) | 1,820B en transformer de acciones | 32 estados a 30 Hz (aprox. 1,07 s) | Ensamblaje bimanual de cajas mailer | Verne V0.5 Model License 1.0 | Pesos de acción públicos; pesos base bajo solicitud |
| Verne V0.5 base (Verne Robotics) | no disponible | no disponible | Política robótica general | Verne V0.5 Model License 1.0 | Acceso bajo solicitud |
| Ablación 119,7M (mismo autor) | 119,7M entrenables | 32 estados a 30 Hz | Ensamblaje bimanual de cajas mailer | Verne V0.5 Model License 1.0 | No publicada como release independiente |

No se dispone de datos de otros modelos comparables de la misma categoría (políticas bimanuales de ensamblaje) en la información proporcionada.

## Limitaciones y advertencias

- Tarea única: entrenado con la instrucción fija `box assembly`; no se documenta generalización a otras tareas, objetos o instrucciones.
- Rendimiento a horizonte largo limitado: ADE de chunk completo 46,05 mm frente a 44,68 mm de mantener quieto; a 1067 ms el error medio de contacto sube a 116,12 mm en test.
- Contacto sub-milimétrico escaso: 0/5 fuentes por debajo de 1 mm en test a 33 ms (1/5 en validación), pese al error medio bajo.
- Slot de cabeza en negro: el modelo no usa cámara cenital; desplegarlo con esa cámara podría degradar el rendimiento.
- Dependencia de poses TCP medidas: requiere un marco de seguimiento compartido y propiocepción precisa; errores de calibración afectan directamente a la acción.
- Licencia restrictiva: Verne V0.5 Model License 1.0, con pesos base bajo solicitud de acceso y cuenta aprobada; revisar términos antes de uso comercial.
- Idiomas: solo inglés en la instrucción; no hay soporte multilingüe.
- Sin datos de cuantización ni de VRAM: no se puede planificar despliegue en hardware limitado sin pruebas propias.
- Riesgo de sobreajuste al dataset: 91 fuentes de entrenamiento y 5 de test; la varianza de las métricas en test es alta.
- Aumento de datos no validado: la ablación con "cousins" visuales/mundiales no establece beneficio; la calidad de los cousins está bajo revisión.
- Ajuste conjunto vídeo+acción no probado en este split: el efecto sobre precisión de contacto y chunk completo es desconocido.
- Sin datos de sesgos sociales: no aplica en el sentido de un LLM, pero no se documentan sesgos de política (p. ej., sesgo hacia configuraciones de la mesa vistas en entrenamiento).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nirvana-AI/sage-box-assembly
- Modelo base Verne V0.5: https://huggingface.co/vernerobotics/v0.5-base
- Revisión del modelo base usada: https://huggingface.co/vernerobotics/v0.5-base/tree/ada1bfecc3b88664686417466e3e0d7e3119836e
- Dataset original anotado: https://huggingface.co/datasets/aditya2997/umi-box-assembly-annotated
- Revisión del dataset usada: `aditya2997/umi-box-assembly-annotated@904f4c682b0b226ffb17f45008c3ae992ab5a5ff`
- Licencia: archivo `LICENSE` incluido en el repositorio del modelo
