# Superstar111/pi05-yam-sharpa-spoon-scoop-run2

## Resumen

π0.5 two-skill student es una política de visión-lenguaje-acción (VLA) derivada de π0.5, el modelo base de Physical Intelligence, y ajustada mediante la herramienta openpi por el usuario Superstar111. El modelo resuelve una tarea robótica concreta de dos habilidades secuenciales sobre un brazo YAM Ultra 2 con mano Sharpa Wave de 28 articulaciones: primero "pick up the spoon" (coger la cuchara) y después "scoop the beans" (sacar judías de una bandeja). Se entrenó exclusivamente en simulación (Isaac Lab) a partir de demostraciones generadas por un profesor planificador, y no se ha ejecutado todavía en el robot real.

El interés de esta ficha es acotado: no es un modelo de propósito general, sino un checkpoint de investigación de robótica con un fallo conocido documentado por el propio autor (las mallas de colisión de los dedos se atraviesan en el simulador, algo que en la mano real es imposible). El repositorio pesa 12,4 GB e incluye el checkpoint de openpi, el código fuente en el commit de entrenamiento, el tokenizador, un script de servicio por websocket y un test de respuesta conocida (golden) para verificar el despliegue.

El modelo corresponde al paso 5999 de la ejecución 2 (semilla de entrenamiento 2) con la configuración `pi05_maggie_2skill_hcw_nojit`. Su relevancia actual es la de un artefacto reproducible de investigación en manipulación diestra con manos antropomórficas, más que la de un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5, fine-tuning de `pi05_base` con openpi |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en formato openpi; el servicio requiere unos 10 GB libres de VRAM) |
| Idiomas soportados | no disponible (prompts de entrenamiento en inglés: "pick up the spoon", "scoop the beans") |
| Licencia | no disponible (sujeta a los términos de openpi y del modelo base `pi05_base`) |
| Formato de pesos | checkpoint openpi (`params/` + norm stats en `assets/local/main_hcw_nom_n300/`), empaquetado en `openpi_src.tar.gz` y `openpi_data.tar.gz` |

## Arquitectura y entrenamiento

Se trata de una política π0.5, es decir, un modelo de visión-lenguaje-acción que mapea observaciones (tres cámaras: cabeza, muñeca derecha y extremo de la mesa) más el estado de 28 articulaciones y el comando previo aceptado a una secuencia de 10 acciones a 10 Hz. Las seis columnas del brazo son desplazamientos relativos al último objetivo aceptado; las 22 columnas de la mano son posiciones absolutas. La entrada visual son imágenes uint8 de (160, 284, 3) tras una compresión JPEG de calidad 90.

El entrenamiento se hizo con openpi sobre 300 demostraciones de un profesor planificador en Isaac Lab (simulación), con la configuración `pi05_maggie_2skill_hcw_nojit` y semilla 2, hasta el paso 5999. No se documentan en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable no está en la arquitectura sino en el empaquetado: el repositorio incluye el código fuente exacto del commit de entrenamiento, el tokenizador, un servidor websocket (`serve_vla.sh`) y un par `golden.py`/`golden.npz` con consultas y respuestas grabadas de un servidor recién arrancado para hacer una comprobación de respuesta conocida antes de usar el modelo.

## Capacidades

- Generación de acciones motoras de 28 dimensiones (10 pasos por consulta a 10 Hz) condicionadas por lenguaje e imágenes.
- Ejecución de dos habilidades encadenadas mediante prompt: "pick up the spoon" y "scoop the beans".
- Percepción visual multi-cámara: cámara de cabeza, cámara de muñeca derecha y cámara en el extremo de la mesa.
- Condicionamiento en el estado articular medido (28 ángulos en radianes) y en el último comando aceptado.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso genérico, matemáticas, código ni audio.
- Capacidad multilingüe: no disponible; los prompts documentados son en inglés.
- No se documenta modo de pensamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Investigación en manipulación diestra: reproducir el pipeline completo de openpi (checkpoint, código, tokenizador y test golden) para estudiar cómo una política VLA encadena dos habilidades sobre una mano de 22 grados de libertad.
- Generación de datos sintéticos en Isaac Lab: usar la política como estudiante destilado de un profesor planificador para producir rollouts etiquetados y ampliar el dataset de demostraciones.
- Evaluación de robustez en simulación: medir la tasa de éxito (10/10 en coger la cuchara, 8/10 en sacar judías) sobre variaciones de disposición nominal y analizar los fallos.
- Estudio de seguridad en el traspaso sim-a-real: el fallo documentado de intersección de mallas (9,2 a 9,6 mm de solapamiento en el 67-78 % de los fotogramas) sirve como caso de análisis de discrepancias entre simulador y robot físico antes de desplegar.
- Calibración de montaje de la mano: el modelo documenta cómo corregir la lectura de la articulación 6 (restar 90 grados) cuando la mano se monta en el soporte girado, lo que permite validar rutinas de calibración.
- Verificación de despliegues de servidores VLA: el par golden permite comprobar que un servidor websocket recién levantado devuelve exactamente las acciones esperadas, útil como test de integración en CI.
- Docencia y divulgación: ejemplo autocontenido de fine-tuning de π0.5 con openpi, con instrucciones de descarga, verificación de sumas sha256 y arranque del servicio.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son de evaluación en simulación, sobre 10 disposiciones nominales y ejecutando 2 de las 10 filas predichas por consulta:

| Tarea | Métrica | Resultado |
|---|---|---|
| Coger la cuchara | Éxitos / intentos | 10 / 10 |
| Sacar judías de la bandeja | Éxitos / intentos | 8 / 10 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes de robótica como LIBERO) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10 GB libres, según las instrucciones del propio autor para `serve_vla.sh`.
- GPU recomendadas: no se especifica un modelo concreto; se requiere una GPU NVIDIA. Por el requisito de VRAM, encajan tarjetas de 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, siempre que tengan al menos unos 10 GB libres; una RTX 4090 o una RTX 3090 son opciones holgadas.
- Opciones de despliegue: servidor websocket de openpi mediante `scripts/serve_policy.py` (envuelto en `serve_vla.sh`), con entorno gestionado por `uv`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: la política produce 10 acciones por consulta a 10 Hz; no se publican cifras de latencia del servidor ni de throughput sostenido.
- Almacenamiento: el repositorio ocupa 12,4 GB; el primer arranque compila el entorno de openpi.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| π0.5 two-skill student (este) | VLA fine-tuned | no disponible | no disponible | 2 habilidades sobre YAM Ultra 2 + Sharpa Wave | no disponible | Hugging Face, 0 descargas |
| π0.5 base (`pi05_base`, Physical Intelligence) | VLA base | no disponible | no disponible | propósito general de robótica | términos de openpi | vía openpi |
| Otros checkpoints openpi de la comunidad | VLA fine-tuned | no disponible | no disponible | tareas específicas | variable | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada; la comparación se limita a categoría, procedencia y disponibilidad.

## Limitaciones y advertencias

- Fallo conocido grave: en el simulador de entrenamiento las mallas de colisión de la propia mano se atraviesan y el agarre depende de ello. Medido con las mallas de colisión (tolerancia de 1 mm), hay solapamientos de 9,2 a 9,6 mm en el 67-78 % de los fotogramas, tanto en 30 de 30 episodios del profesor como en 20 de 20 rollouts de la política. En la mano real esto es imposible: el pulgar presiona contra los dedos y las articulaciones se quedan cortas respecto a lo que ordena la política. Hay que vigilar la corriente y la temperatura de los motores de la mano.
- Entrenado solo en simulación (Isaac Lab) y nunca ejecutado en el robot real; la transferencia sim-a-real no está validada.
- Tasa de éxito limitada en la segunda habilidad: 8 de 10 en sacar judías, frente a 10 de 10 en coger la cuchara.
- Dependencia del montaje: con el soporte girado, la articulación 6 lee 90 grados más y hay que corregir la entrada; si no se hace, las acciones del brazo (que son offsets) pueden quedar mal condicionadas.
- Solo dos prompts documentados; no se ha evaluado la generalización a otras instrucciones ni a otros objetos.
- Idiomas: no disponible; los prompts de entrenamiento están en inglés.
- Licencia no disponible en el repositorio; el uso comercial queda sujeto a los términos de openpi y del modelo base `pi05_base`, que deben consultarse por separado.
- Riesgo de alucinación en el sentido de acciones plausibles pero incorrectas: al ser una política, puede generar comandos articulares que no correspondan a la tarea solicitada, sin señal de confianza asociada.
- Repositorio sin descargas ni likes y con licencia sin declarar: no hay evidencia de uso en producción ni de revisión por terceros.
- El checkpoint incluye código fuente y tokenizador empaquetados; conviene verificar las sumas sha256 antes de ejecutar el servidor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-spoon-scoop-run2
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
