# Simuletic/ppe-detector

## Resumen

Simuletic/ppe-detector es un modelo de detección de objetos basado en una puesta a punto de RF-DETR Small (arquitectura DETR de Roboflow) orientado a la detección de equipos de protección individual (EPI) en imágenes de circuito cerrado de televisión (CCTV). Desarrollado por Simuletic, el modelo detecta cascos y chalecos de seguridad en cuatro clases (`hardhat`, `vest`, `no_hardhat`, `no_vest`) y, combinado con un paso de estimación de pose basado en keypoints COCO de Torchvision, vincula cada casco y chaleco a un trabajador concreto para distinguir si se lleva puesto, se sostiene en la mano o simplemente está presente en la escena.

El modelo cuenta con 28.462.816 parámetros en formato safetensors y un tamaño de repositorio de 0,1 GB, lo que lo sitúa en el rango de detectores ligeros aptos para inferencia en CPU y GPU de consumo. Se entrenó con una mezcla de datos reales y sintéticos del dataset `Simuletic/cctv-ppe-compliance-detection-dataset`; según la model card, sustituir el 50 % de los datos por sintéticos de Simuletic elevó el mAP50 de validación de 34,40 % a 49,11 % en ejecuciones con el mismo presupuesto.

Su relevancia actual radica en que aborda un problema práctico de seguridad laboral con un enfoque de "colocación" (placement) que va más allá de la detección de cajas: evita falsos positivos cuando un casco está en la mano o en un banco y no en la cabeza. La licencia `simuletic-ppe-community-1.0` restringe el uso a investigación y pruebas no comerciales, lo que condiciona su adopción en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (detector transformer DETR; puesta a punto de Roboflow/rf-detr-small) |
| Parámetros totales | 28.462.816 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión para detección de objetos; transformación letterbox de 896 píxeles) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de visión; no procesa texto) |
| Licencia | simuletic-ppe-community-1.0 (licencia "other", uso no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR Small de Roboflow, un detector de objetos de la familia DETR (Detection Transformer) que combina un backbone con un decoder transformer para la predicción de cajas y clases. La puesta a punto se realizó sobre cuatro clases de EPI (`hardhat`, `vest`, `no_hardhat`, `no_vest`) y emplea una transformación letterbox de 896 píxeles junto con umbrales y postprocesado específicos incluidos en el paquete.

El entrenamiento utilizó el dataset `Simuletic/cctv-ppe-compliance-detection-dataset`, que combina datos reales y sintéticos. Los pesos originales se entrenaron con datos mixtos; en ejecuciones separadas con el mismo presupuesto, el uso de un 50 % de datos sintéticos de Simuletic incrementó el mAP50 de validación del 34,40 % al 49,11 %. El paquete añade un módulo de estimación de pose (checkpoint de keypoints COCO_V1 de Torchvision) que asocia cascos y chalecos a cada trabajador mediante reglas de coincidencia, con estados `on_head`, `in_hand`, `no_helmet` o `unknown` para cascos y `on`, `off` o `unknown` para chalecos.

## Capacidades

- Detección de objetos en cuatro clases: casco (`hardhat`), chaleco (`vest`), sin casco (`no_hardhat`) y sin chaleco (`no_vest`).
- Vinculación de EPI a trabajadores mediante estimación de pose: distingue si un casco está en la cabeza, en la mano o sin asociar, y si un chaleco se lleva puesto.
- Procesamiento de imágenes de CCTV en color y de día.
- Detección con transformación letterbox de 896 píxeles y postprocesado incluido.
- Modo de salida configurable: solo cajas (`--boxes-only`), salida completa (`--full`) con cajas de evidencia, puntuaciones, keypoints y conflictos.
- Generación de un registro JSON por imagen mediante CLI (`python -m simuletic_ppe`).
- Uso programático mediante la clase `PPE` del paquete `simuletic_ppe`.
- No dispone de capacidades de texto, razonamiento, código, matemáticas, tool calling, agentes ni audio.

## Casos de uso

- Vigilancia de planta industrial en tiempo real: el modelo analiza fotogramas de CCTV y genera por cada trabajador un estado de casco y chaleco, permitiendo alertar de incumplimientos de EPI en planta sin que un casco en la mano dispare un falso positivo.
- Auditoría posterior de grabaciones: la CLI procesa lotes de imágenes y emite un JSON por fotograma con índices de trabajador, estado de casco y chaleco y conflictos de revisión, útil para informes de cumplimiento.
- Control de acceso en obra o almacén: la detección de `hardhat` y `vest` junto a la vinculación por pose permite verificar el EPI de las personas que cruzan una puerta o torniquete monitorizado.
- Prototipado e investigación en visión por computador: el paquete incluye un notebook (`PPE-Community.ipynb`), código de benchmark y pruebas unitarias (`tests.test_worker`, `tests.test_brim`), lo que facilita reproducir y evaluar el pipeline en entornos académicos.
- Evaluación de modelos sobre datos sintéticos: el dataset y el benchmark incluido permiten estudiar la contribución de datos sintéticos a la detección de EPI en escenas controladas.
- Integración en sistemas de revisión humana asistida: la salida distingue entre estados confirmados y casos `unknown` o conflictos, de modo que un operador solo revisa los fotogramas marcados.
- Detección de cascos portados en mano: la regla experimental de "carry" permite detectar cuándo un trabajador lleva un casco sin puesto, un caso que los detectores de cajas convencionales confunden con un cumplimiento correcto.

## Benchmarks y rendimiento

Resultados publicados en la model card para evaluación sobre datos reales y sintéticos:

| Evaluación | Resultado | Ámbito |
|---|---:|---|
| Estado de casco en almacén real | 122/125 correctos (97,6 %) | Puesto vs. sin casco, 72 fotogramas; tres sin resolver |
| Cajas de casco en puerta real | 16/16 encontradas | Dos trabajadores repetidos en ocho fotogramas |
| Cajas de casco en almacén real | 51/66 encontradas | Recall 77,3 %, precisión 75,0 % |
| Cajas de chaleco amarillo/lima y naranja (real) | 56/64 encontradas | Recall 87,5 %, dos vistas de cámara |
| Chalecos confirmados sobre el portador etiquetado (real) | 32/64 | 18 inciertos, 14 sin coincidencia única de trabajador |
| Escenas sintéticas | 21/25 cascos, 23/25 chalecos | Cuatro portados en mano, uno reconocido; comprobación de desarrollo |
| mAP50 de validación con datos sintéticos al 50 % | 49,11 % (frente a 34,40 % sin ellos) | Ejecuciones con el mismo presupuesto |

La model card advierte de que son medidas separadas, que las personas se repiten entre fotogramas y que una colocación correcta puede coexistir con un solapamiento deficiente de cajas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 28,46 M de parámetros y un repositorio de 0,1 GB, el modelo es apto para inferencia en CPU, como demuestra el comando de referencia `--device cpu`.
- GPU recomendadas: no disponibles de forma específica; por tamaño, cabe en GPU de consumo como RTX 4090, RTX 3090 o inferiores, y en aceleradores de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, aunque la model card no detalla modelos concretos ni consumo de VRAM.
- Opciones de despliegue: paquete Python propio (`simuletic_ppe`), CLI `python -m simuletic_ppe`, librería `transformers`, notebook de Jupyter y benchmark integrado; descarga de pesos con `hf download Simuletic/ppe-detector`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El benchmark puede ejecutarse en CPU con el comando `python -m simuletic_ppe.benchmark --device cpu --out results`, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Simuletic/ppe-detector | 28,46 M | No aplica (visión) | 97,6 % en estado de casco real; mAP50 49,11 % en validación | simuletic-ppe-community-1.0 (no comercial) | Hugging Face, Kaggle |
| Roboflow/rf-detr-small | No disponible | No aplica (visión) | No disponible | No disponible | Hugging Face (modelo base) |
| Otros detectores de EPI (YOLO, DETR genéricos) | No disponible | No aplica (visión) | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer comparativas cuantitativas con alternativas de la misma categoría; el único referencia directa es el modelo base `Roboflow/rf-detr-small`, del que este modelo es una puesta a punto.

## Limitaciones y advertencias

- Licencia no comercial: tanto el código original de Simuletic como los pesos ajustados requieren una licencia escrita separada para uso comercial. Se permite una evaluación técnica interna aislada bajo la licencia Community; antes de una prueba con cliente, integración en producto o despliegue operativo hay que contactar con contact@simuletic.com.
- Alcance limitado a CCTV en color y de día, y a chalecos amarillos, lima o naranja; otros colores, grabación nocturna o térmica requieren pruebas adicionales.
- El modelo no puede verificar ajuste, correas, abrochado ni certificación del EPI.
- No debe usarse para decisiones automatizadas de seguridad o sobre personas.
- La regla de detección de cascos portados en mano es experimental y una pista débil no puede cambiar un estado confirmado.
- Una detección ausente no implica necesariamente falta de EPI: las poses ausentes pueden omitir personas por completo.
- Los identificadores son locales a cada fotograma; los casos sin resolver deben revisarse manualmente.
- Riesgo de falsos positivos y negativos en casos límite: en la escena `benchmark/images/bay.png` el sistema pierde un casco blanco portado en la mano, y en el almacén real hubo 51/66 cajas de casco con 77,3 % de recall y 75,0 % de precisión.
- Pequeñas diferencias en coma flotante pueden alterar detecciones en casos límite.
- El paso de pose descarga por primera vez el checkpoint de keypoints COCO_V1 de Torchvision; para uso offline hay que pasar `--pose` con una ruta local o usar `--boxes-only`.
- La versión Pro está planificada pero no tiene afirmaciones de rendimiento publicadas.
- No se han documentado sesgos específicos ni idiomas soportados, dado que es un modelo de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Simuletic/ppe-detector
- Resultados de CCTV: https://simuletic.com/models/ppe-detection-model#benchmarks
- Guía para probar la cámara: https://simuletic.com/guides/test-ppe-detection-on-cctv
- Modelo en Kaggle: https://www.kaggle.com/models/simuletic/ppe-detector
- Licencia comercial: https://simuletic.com/contact?topic=Model%20access&model=ppe-detection-model
- Dataset sintético de EPI para CCTV: https://simuletic.com/datasets/cctv-ppe-compliance-detection-dataset
- Dataset en Hugging Face: Simuletic/cctv-ppe-compliance-detection-dataset
- Detalles de benchmark: archivo BENCHMARKS.md en el repositorio del modelo
- Notebook: archivo PPE-Community.ipynb en el repositorio del modelo
- Licencia: archivo LICENSE en el repositorio del modelo
- Avisos de componentes: archivo NOTICE.md en el repositorio del modelo
- Contacto: contact@simuletic.com
