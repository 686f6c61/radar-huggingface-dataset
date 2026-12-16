# RainyBot/SeGo-pi-RealMan-RightHandBottle

## Resumen

SeGo-pi-RealMan-RightHandBottle es una política robótica de tipo vision-language-action (VLA) basada en PI0 (pi0), ajustada por el autor RainyBot a partir de los pesos base de PI0 en PyTorch. El modelo resuelve una tarea concreta de manipulación: agarrar una botella de agua y entregarla con el brazo derecho sobre una plataforma RealMan. No es un modelo de lenguaje general, sino un checkpoint de inferencia robótica empaquetado con su tokenizador, estadísticas de normalización, configuración de inferencia y código de carga.

El ajuste se realizó durante 60 épocas y 37.140 pasos de optimizador sobre ocho DCU de Hygon con batch global de 64 en bfloat16, usando 100 grabaciones y 39.674 fotogramas divididos en 108 segmentos continuos independientes, sin partición de validación. La pérdida media de entrenamiento registrada en la última época fue de 0,003434 y no se realizó ninguna evaluación de tasa de éxito en el robot real.

Su relevancia es acotada pero técnica: sirve como referencia reproducible de adaptación de PI0 a un robot específico con un contrato de interfaces muy detallado (estado medido de 19 dimensiones y acción de 20 dimensiones). El repositorio histórico se mantiene para reproducibilidad, mientras el autor ha publicado una colección canónica posterior llamada adaptor2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA derivada de PI0 (pi0), pesos en PyTorch; arquitectura interna detallada no disponible |
| Parametros totales | 3.238.048.528 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada por imagen 360x480x3 redimensionada con padding a 224x224; estado de 19 dimensiones; salida de 32 pasos x 20 dimensiones) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ajuste se hizo en bfloat16) |
| Idiomas soportados | en |
| Licencia | apache-2.0-and-gemma-terms (OpenPI Apache-2.0; componentes derivados de Gemma sujetos a Gemma Terms of Use) |
| Formato de pesos | safetensors (repo de 6,5 GB) |

## Arquitectura y entrenamiento

El modelo es una política PI0 ajustada desde los pesos base de PI0 en PyTorch, pese a que el repositorio del dataset de origen tiene "pi05" en el nombre; el autor aclara explícitamente que se trata de PI0. El entrenamiento se llevó a cabo durante 60 épocas, 37.140 pasos de optimizador, con batch global de 64 y precisión bfloat16 sobre ocho DCU de Hygon. El dataset consta de 100 grabaciones y 39.674 fotogramas repartidos en 108 segmentos continuos independientes, sin split de validación. La pérdida media de entrenamiento registrada en la última época fue 0,003434.

La innovación técnica destacable no está en la arquitectura, sino en el contrato de interfaz y el empaquetado. El estado medido tiene 19 dimensiones: 7 articulaciones del brazo izquierdo, 7 del derecho, dos pinzas medidas, dos articulaciones de cabeza y una articulación de plataforma. La acción tiene 20 dimensiones, primero izquierda y luego derecha, con cada brazo codificado como `[x_m, y_m, z_m, r00, r10, r20, r01, r11, r21, gripper_command]`, donde la rotación 6d codifica las dos primeras columnas de la matriz. Las acciones son objetivos absolutos de efector final, de modo que estado y acción ocupan espacios distintos. Las imágenes se redimensionan con padding que preserva el aspecto a 224x224, estado y acción se rellenan a 32, y la salida es de 32 pasos x 20 tras desnormalización inversa con media y desviación estándar. Las marcas de tiempo sintéticas a 30 Hz no garantizan una temporización física uniforme.

## Capacidades

- Generación de acciones robóticas de efector final para ambos brazos en una única pasada, con 32 pasos de horizonte y 20 dimensiones por paso.
- Condicionamiento multimodal: tres cámaras RGB (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`) más estado medido de 19 dimensiones.
- Acepta un `prompt` opcional en texto; el prompt por defecto es "Grasp the water bottle and hand it over."
- Tarea especializada: agarre y entrega de una botella de agua con el brazo derecho sobre plataforma RealMan.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, razonamiento general ni visión fuera del pipeline robótico.
- Capacidad multilingüe limitada al inglés en el prompt.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Automatización de una celda de pick-and-place con RealMan: el modelo recibe las tres cámaras y el estado de 19 dimensiones y devuelve 32 pasos de objetivos absolutos de efector final para ambos brazos, lo que permite ejecutar una trayectoria completa de agarre y entrega sin planificación externa.
- Reproducción de experimentos de ajuste fino de PI0: el repositorio conserva el checkpoint final, las estadísticas de normalización, el tokenizador, `inference_config.json`, la procedencia del checkpoint y el código del adaptador, lo que permite replicar exactamente el pipeline de entrenamiento e inferencia.
- Banco de pruebas de integración de interfaces robóticas: el contrato explícito de estado de 19 dimensiones y acción de 20 dimensiones con rotación 6d en columnas sirve para validar conversores de espacio de estados y acciones en un stack de control real.
- Evaluación de adaptadores específicos de robot: el código `RealManInputs` y la configuración `pi0_realman_right_hand_bottle_20261122` sirven como plantilla para adaptar PI0 a otras plataformas con articulaciones de cabeza y plataforma.
- Investigación en políticas VLA con datos limitados: con 100 grabaciones y 39.674 fotogramas se puede estudiar el efecto de 60 épocas de ajuste sobre un modelo base de 3.238 millones de parámetros sin split de validación.
- Integración en pipelines de inferencia con `load_policy.py`: el helper apunta explícitamente al tokenizador y a las estadísticas empaquetadas, lo que evita dependencias de rutas locales de entrenamiento y facilita el despliegue en un entorno de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se realizó ninguna evaluación de tasa de éxito en el robot real. El único dato de rendimiento publicado es la pérdida media de entrenamiento de la última época: 0,003434.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un checkpoint de 3.238 millones de parámetros en bfloat16 ocupa aproximadamente 6,5 GB en pesos, a los que hay que sumar activaciones y memorias intermedias del pipeline de visión y del decodificador de acciones.
- GPU recomendadas: no disponibles. El entrenamiento se realizó sobre ocho DCU de Hygon, no sobre GPU NVIDIA.
- Cabe en GPU de consumo: no confirmado; el tamaño de pesos en bfloat16 (unos 6,5 GB) es compatible con GPUs de 16 GB o superiores, pero no hay datos publicados de despliegue.
- Opciones de despliegue: el autor solo documenta carga mediante `load_policy.py` con `device="cuda:0"` y un checkout compatible de OpenPI que incluya `pi0_realman_right_hand_bottle_20261122` y `RealManInputs`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Las marcas de tiempo sintéticas a 30 Hz del dataset no garantizan una temporización física uniforme.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeGo-pi-RealMan-RightHandBottle | 3.238.048.528 | Salida de 32 pasos x 20 dimensiones | Agarre y entrega de botella con brazo derecho en RealMan | apache-2.0-and-gemma-terms | Hugging Face, repo de 6,5 GB |
| PI0 base (PyTorch) | no disponible | no disponible | Política VLA general | Apache-2.0 con términos de Gemma | Pesos base referenciados por el autor |
| RainyBot/adaptor2 | no disponible | no disponible | Colección unificada con right-hand bottle y cube_rank en épocas 40, 50 y 60 | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos entre sí.

## Limitaciones y advertencias

- No se realizó ninguna evaluación de tasa de éxito en el robot real, por lo que el rendimiento en producción es desconocido.
- El entrenamiento no usó split de validación; no hay métricas de generalización fuera de la pérdida de entrenamiento.
- Requiere un checkout de OpenPI con la configuración personalizada `pi0_realman_right_hand_bottle_20261122` y `RealManInputs`; el OpenPI estándar sin esa configuración es insuficiente.
- Estado y acción ocupan espacios distintos (19 frente a 20 dimensiones) y las acciones son objetivos absolutos de efector final; mezclarlos o alterar los marcos de coordenadas y las unidades de la pinza produce resultados inválidos.
- La rotación 6d codifica las dos primeras columnas de la matriz, no las filas; un orden incorrecto corrompe la orientación.
- Las marcas de tiempo sintéticas a 30 Hz no garantizan una temporización física uniforme.
- El prompt está en inglés y el modelo solo declara soporte para ese idioma.
- La licencia combina Apache-2.0 con Gemma Terms of Use para los componentes derivados de Gemma; hay que revisar ambas antes de un uso comercial.
- El repositorio es histórico y el autor remite a la colección canónica RainyBot/adaptor2 para nuevos usuarios.
- El nombre del dataset de origen contiene "pi05", pero el modelo es PI0; confundirlos puede llevar a cargar la configuración equivocada.
- No hay información publicada sobre sesgos, tasas de alucinación ni comportamiento fuera de la tarea de agarre de botella.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RainyBot/SeGo-pi-RealMan-RightHandBottle
- Colección canónica adaptor2: https://huggingface.co/RainyBot/adaptor2
- Licencia Gemma: https://huggingface.co/RainyBot/SeGo-pi-RealMan-RightHandBottle/blob/main/LICENSE_GEMMA.txt
- Dataset de origen: `Yyyyyyffffffff/pi05-realman-right-hand-bottle-20261122-lerobot`, revisión fijada `6b16d38f698ac70b8eb5bf236f4043557db83d4a` (no se proporciona URL directa en la información disponible)
- Repositorio OpenPI: no se proporciona URL en la información disponible
