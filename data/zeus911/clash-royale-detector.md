# zeus911/clash-royale-detector

## Resumen

Clash Royale detector es un paquete de modelos de vision por computador publicados por el usuario zeus911 en Hugging Face, orientado a la deteccion de unidades y cartas dentro de la arena del juego Clash Royale para alimentar un bot experimental de arquetipo Hog 2.6. El repositorio combina dos etapas: detectores YOLOv8 (variantes v5 a v10) que localizan unidades sobre un recorte de arena de 568x896 a imgsz 800, y un clasificador de segunda etapa basado en DINOv2 ViT-S/14 que identifica la carta concreta a partir del recorte devuelto por el detector, con una clase adicional `drop` para descartar falsos positivos.

El modelo resuelve un problema de vision especifico y de dominio cerrado: reconocer en tiempo real que tropas, edificios, hechizos, evoluciones, heroes y campeones aparecen en pantalla. La version actual del conjunto de etiquetas cubre 208 clases (todas las cartas a 9 de octubre de 2026), aunque los detectores publicados trabajan con 187 clases y el clasificador de recortes con 170 mas `drop`. Es relevante porque documenta un pipeline completo de anotacion semi-automatica, filtrado manual y entrenamiento en cascada sobre datos de gameplay real, un enfoque poco frecuente en proyectos de vision para videojuegos.

El proyecto es de fan, no esta afiliado a Supercell, y se publica bajo licencia "other" no detallada. El tamano del repositorio es de 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (v5-v9) y YOLOv8s (v10) para deteccion; DINOv2 ViT-S/14 con cabeza lineal para clasificacion de recortes |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | `best.pt` (PyTorch); clasificador con pesos DINOv2 y cabeza lineal |

## Arquitectura y entrenamiento

La etapa de deteccion emplea YOLOv8 sobre recortes de arena de 568x896 pixeles a imgsz 800. Se publican cinco generaciones de detectores (v5 a v9 con YOLOv8n y v10 con YOLOv8s), cada una con 187 clases; la version v8 se ofrece tambien ensanchada a la lista de 185 clases en `v8/best_185.pt` con predicciones identicas. La etapa de clasificacion es un DINOv2 ViT-S/14 con los ultimos 4 bloques afinados y una cabeza lineal, entrada 112x112, entrenado con muestreo balanceado por clase, label smoothing de 0,1 y 12 epocas en CPU.

Los datos de entrenamiento proceden del dataset SudhishNeel/clash-royale-detection: 18.995 pistas de YouTube verificadas manualmente mas 8.505 pistas casi identicas autocumplimentadas; 173 de las 208 clases tienen etiquetas de partidas reales y se anaden 30.000 fotogramas sinteticos de arena real con unidades recortadas y superposiciones de hechizos, mas de un tercio con combates solapados. Solo pasa a entrenamiento una etiqueta que supera un filtro auditado a mano.

Para la etapa de clasificacion, la version publicada el 9 de octubre de 2026 se entrena con 24.421 pistas etiquetadas; las cifras de precision reportadas se midieron en la primera version, con 11,4k etiquetas. No hay informacion sobre RLHF ni DPO (no aplica a un modelo de vision).

## Capacidades

- Deteccion de objetos en imagenes de arena de Clash Royale con 187 clases en los detectores publicados.
- Clasificacion de recortes de unidad en 170 clases mas la clase de rechazo `drop`.
- Reconocimiento diferenciado de heroes frente a sus cartas base (`<card>-hero`).
- Cobertura del conjunto de etiquetas disenado para 208 clases, incluidas Evo Electro Giant, Hero Electro Wizard, Hero Ice Wizard, Hero Musketeer, Hero Giant, Hero Ice Golem, Hero Magic Archer, Hero Berserker, Ronin y Minion Giant.
- Salida con confianza utilizable: por debajo de 0,5 el clasificador suele fallar y recomienda usarse la confianza como filtro.
- No soporta texto, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Vision de estado en tiempo real para bots de juego: el detector localiza unidades y el clasificador identifica la carta, permitiendo construir un estado jugable a partir de capturas de pantalla.
- Alimentacion de un bot de arquetipo Hog 2.6: el repositorio declara explicitamente esta aplicacion, usando deteccion y clasificacion en cascada para decidir acciones.
- Etiquetado asistido de nuevas partidas: el clasificador propone etiquetas con confianza y encola sus llamadas seguras para verificacion humana, retroalimentando el siguiente reentrenamiento.
- Filtrado de calidad de datos para entrenamiento: se usa el clasificador para decidir que pistas de video son fiables y entrenar el detector, descartando pistas no fiables.
- Analisis post-partida de composiciones y apariciones: extraer por fotograma que cartas y heroes aparecen para estadistica o analisis competitivo.
- Investigacion sobre deteccion en dominios cerrados: el pipeline documenta anotacion manual, datos sinteticos y clasificacion en cascada como referencia metodologica.
- Prototipos de automatizacion sobre capturas de escena: deteccion de unidades, hechizos y edificios en imagenes fijas o secuencias de video.

## Benchmarks y rendimiento

Los resultados publicados se limitan a la tarea de deteccion y clasificacion del propio dominio:

| Modelo | Metrica | Resultado |
|---|---|---|
| Detector v8 | mAP50 en marco de telefono | 0,839 |
| Detector v9 | mAP50 en marco de telefono | 0,825 |
| Detector v10 | mAP50 en marco de telefono | 0,792 |
| Detector v10 | Recall a confianza 0,25 | 92% |
| Clasificador (primera version) | Videos nunca vistos, global | 75,2% |
| Clasificador (primera version) | Videos nunca vistos, confianza >= 0,7 | 93,5% (aproximadamente la mitad de las pistas) |
| DINOv2 congelado kNN + linear probe | Mismos videos | 59,3% |
| Clasificador (primera version) | Etiquetas posteriores fuera de muestra | 82,8% |
| Clasificador (primera version) | Etiquetas fuera de muestra, confianza >= 0,9 | 96,2% |
| Clasificador (primera version) | Acuerdo con etiqueta de agente | 94,0% |
| Clasificador (primera version) | Hechizos cuando la llamada del detector esta en top 3 | 88,8% |

En v10, con confianza 0,25, los errores se reparten en 43% unidades no detectadas, 48% falsos positivos y 9% clase equivocada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 0,2 GB; los pesos YOLOv8n y YOLOv8s son pequenos y el clasificador se basa en DINOv2 ViT-S/14, por lo que la inferencia cabe con holgura en GPU de consumo.
- VRAM estimada para inferencia: no disponible de forma explicita; se espera un consumo bajo a 800 pixeles de entrada para YOLOv8n/s y a 112x112 para el clasificador, pero el autor no publica cifras.
- GPU recomendadas: no disponibles; el clasificador se entreno en CPU, lo que sugiere que el entrenamiento no exige GPU de datacenter.
- Cabe en GPU de consumo: si, dada la arquitectura, aunque no se especifica el modelo minimo.
- Opciones de despliegue: inferencia directa con PyTorch y los ficheros `best.pt`; `predict.py` ejemplifica el formato de entrada del clasificador y `classes.json` fija el orden de etiquetas. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeus911/clash-royale-detector | no disponible (YOLOv8n/s + DINOv2 ViT-S/14) | 187 detectores; 170 + `drop` clasificador; 208 en etiquetas | no aplica | other | Hugging Face, repo 0,2 GB |
| Alternativas de deteccion de arena de Clash Royale | no disponible | no disponible | no aplica | no disponible | no disponible |
| Detectores genericos YOLOv8n/s | no disponible | dependen del dataset | no aplica | AGPL/otros | publicos |

No se identifican en la informacion proporcionada otros modelos comparables especificos del dominio; las filas restantes quedan como no disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el conjunto de entrenamiento se basa en videos de YouTube y fotogramas sinteticos de arena real, con posible sesgo hacia las cartas mas frecuentes en esos videos.
- Riesgo de alucinacion: alto en clasificacion; por debajo de 0,5 de confianza el clasificador a menudo se equivoca y se recomienda usar el umbral de confianza.
- En v10, el 48% de los errores son falsos positivos y el 43% unidades no detectadas, lo que exige umbrales y filtrado posteriores.
- Etiquetas incompletas: los detectores publicados trabajan con 187 clases y el clasificador con 170, mientras el conjunto de etiquetas contempla 208; las clases con pocas cajas reales de entrenamiento presentan peor rendimiento.
- Restricciones de licencia: la licencia figura como "other" sin condiciones detalladas en la informacion disponible; antes de uso comercial hay que verificar la licencia en el repositorio y los derechos sobre el contenido de Clash Royale.
- Es un proyecto de fan no afiliado a Supercell; el uso de imagenes, nombres de cartas y contenido del juego puede estar sujeto a los terminos de la compania.
- Capacidad limitada a vision: no admite texto, tool calling ni agentes; no es apto para tareas generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeus911/clash-royale-detector
- Dataset de entrenamiento: https://huggingface.co/datasets/SudhishNeel/clash-royale-detection
