# TeamParadox/parallax-team-number-reader

## Resumen

Parallax team-number reader (S1) es un modelo de reconocimiento de texto en escena (scene text recognition) especializado en leer el numero de equipo impreso en el parachoques (bumper) de un robot de la competicion FRC (FIRST Robotics Competition). Lo desarrolla TeamParadox, el equipo 2102 de FIRST, dentro de su sistema abierto de scouting por vision llamado Parallax. No es un OCR de proposito general: en lugar de transcribir libremente lo que ve, puntua cada numero del roster del combate (obtenido de The Blue Alliance) y elige uno o se abstiene, lo que reduce drasticamente las lecturas erroneas.

Tecnicamente es un PARSeq-base (encoder ViT de 12 capas y 384 dimensiones, decoder de 1 capa) afinado desde el checkpoint preentrenado de PARSeq, con vocabulario restringido a digitos y entrada de 32x128 pixeles. La innovacion esta en la capa de decision: calcula log P(digitos del equipo | recorte) para cada equipo del roster, aplica softmax sobre el roster con umbrales de absteccion y un prior opcional de color de parachoques que penaliza a los equipos de la alianza contraria.

Es relevante para quien construya sistemas de analitica deportiva o vision aplicada a robotica competitiva: demuestra un patron de diseno (clasificacion restringida a un conjunto cerrado con absteccion explicita) que evita el fallo tipico de los OCR generativos, que alucinan digitos plausibles. El modelo es muy pequeno y rapido (unos 0,2 ms por recorte en una RTX 3090), lo que permite procesar muchos robots por fotograma en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PARSeq-base (encoder ViT de 12 capas, 384-d; decoder de 1 capa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo image-to-text, entrada de imagen 32x128) |
| Tipos de cuantizacion | no disponible (checkpoint en `torch.save`, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (vocabulario restringido a digitos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | diccionario `torch.save` (`s1_digits.pt`), cargable con `weights_only=True` |

## Arquitectura y entrenamiento

El modelo parte de PARSeq, un reconocimiento de texto en escena basado en un encoder ViT y un decoder autorregresivo con permutacion de secuencias. Aqui el vocabulario se limita a digitos y la entrada se fija en 32x128 pixeles, lo que reduce el coste computacional a un nivel de milisegundos. Sobre esa base se anade una capa de decision especifica del dominio: dado un recorte del parachoques, se calcula la verosimilitud de los digitos de cada equipo del roster del combate, se normaliza con softmax sobre ese conjunto cerrado y se aplican umbrales de absteccion; opcionalmente, un prior de color (rojo/azul) reduce el peso de los equipos de la alianza contraria.

El entrenamiento uso 40.436 recortes de parachoques procedentes de 13 eventos de las temporadas 2024, 2025 y 2026, etiquetados por un modelo de vision alojado y verificados contra un conjunto de referencia juzgado manualmente; un 30% de los recortes son parachoques sinteticos. El script de entrenamiento es `scripts/teacher/students/digits.py`. No se documentan en la informacion disponible detalles sobre el numero total de tokens, la composicion exacta del dataset ni el uso de RLHF o DPO (no aplicables en un modelo de reconocimiento).

## Capacidades

- Reconocimiento de numeros de equipo FRC sobre recortes de parachoques (digitos blancos o negros sobre fondo rojo o azul).
- Clasificacion restringida a un roster cerrado con absteccion explicita cuando la confianza es baja.
- Prior opcional de color de alianza para descartar equipos de la alianza contraria.
- Salida con probabilidad asociada a cada lectura (`out[i]["p"]`).
- Integracion con un detector de parachoques previo (`parallax-bumper-detector`) que proporciona el recorte de entrada.
- Inferencia muy rapida (aproximadamente 0,2 ms por recorte en RTX 3090).
- No soporta tool calling, agentes, razonamiento multi-paso, vision general, audio ni generacion de texto libre.

## Casos de uso

- Scouting automatizado en directo: procesar los recortes de parachoques de cada fotograma del livestream del evento y asignar identidades a los robots en pista, usando el roster del combate como restriccion para evitar confusiones entre equipos.
- Analitica post-partido: reconstruir trayectorias y estadisticas por equipo a partir de grabaciones, etiquetando cada robot con su numero leido y su probabilidad para filtrar lecturas dudosas.
- Arbitraje asistido: detectar que robot esta en una zona o comete una infraccion, con la absteccion como salvaguarda para no atribuir acciones a un equipo equivocado.
- Entrenamiento de modelos mayores: usar las lecturas de alta confianza como pseudoetiquetas para ampliar el dataset de un sistema de vision mas grande, tal como se hizo en el propio pipeline de Parallax.
- Sistemas de puntuacion en tiempo real: alimentar un marcador o panel de estadisticas con la identidad de cada robot, aprovechando la latencia sub-milisegundo para procesar muchos recortes por fotograma.
- Investigacion en reconocimiento de texto restringido: servir de referencia para estudiar el patron de clasificacion sobre conjunto cerrado con absteccion frente a OCR generativo, midiendo la tasa de lecturas erroneas en dominios con vocabulario conocido.

## Benchmarks y rendimiento

Evaluacion sobre eventos no vistos durante el entrenamiento (2025casd y 2026alhu), con el prior de color activado:

| Conjunto de prueba | Recortes | Correctos | Erroneos (de los nombrados) | Absteccion |
|---|---|---|---|---|
| Recortes legibles por el modelo etiquetador | 7.845 | 92,3% | 0,41% | 7,3% |
| Recortes de referencia juzgados a mano | 123 | 115 | 0 | 8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de PARSeq-base se espera un consumo bajo, aunque la cifra exacta no aparece en la informacion proporcionada.
- GPU recomendadas: RTX 3090 como referencia medida (0,2 ms por recorte); cualquier GPU con suficiente memoria para un ViT-base deberia servir.
- Cabe en GPU de consumo: si, previsiblemente en modelos como RTX 3060 o superiores, aunque no se documenta el requisito minimo exacto.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=True`) a traves de `DigitReader`; no se publican variantes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 0,2 ms por recorte en RTX 3090 (unos 5.000 recortes por segundo en el mejor caso, sin contar el preprocesado).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Enfoque | Licencia |
|---|---|---|---|---|---|
| Parallax team-number reader (S1) | PARSeq-base afinado | no disponible | 32x128 | Clasificacion sobre roster con absteccion | AGPL-3.0 |
| PARSeq (original) | Scene text recognition | no disponible | variable | Transcripcion libre | Apache-2.0 |
| OCR generativos (p. ej. TrOCR) | Transformer encoder-decoder | no disponible | variable | Transcripcion libre | variable |

La diferencia clave frente a PARSeq u otros OCR es la restriccion al roster y la absteccion, que reducen los errores a costa de no poder leer numeros fuera del conjunto conocido.

## Limitaciones y advertencias

- Requiere el roster del combate (de The Blue Alliance); sin el, el modelo no puede operar segun su diseno.
- Se abstiene con frecuencia en recortes pequenos, borrosos o con entrelazado, lo que puede dejar robots sin identificar.
- Entrenado solo con parachoques de las temporadas 2024-2026 (digitos blancos o negros sobre rojo o azul); no se garantiza su comportamiento con otros disenos.
- Riesgo de lectura erronea bajo aunque no nulo (0,41% de los nombrados en la evaluacion); conviene filtrar por probabilidad en produccion.
- Licencia AGPL-3.0: el uso en servicios en red puede obligar a liberar el codigo derivado; revisar implicaciones antes de integrarlo en productos propietarios.
- No se documentan sesgos demograficos ni linguisticos porque el modelo no procesa lenguaje natural, pero si puede heredar sesgos del modelo etiquetador usado para generar el dataset.
- No hay variantes cuantizadas ni formatos alternativos publicados, lo que limita el despliegue fuera de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeamParadox/parallax-team-number-reader
- Detector de parachoques: https://huggingface.co/TeamParadox/parallax-bumper-detector
- Repositorio Parallax: https://github.com/Paradox2102/frc-vision-scorer
- The Blue Alliance (rosters): https://www.thebluealliance.com
