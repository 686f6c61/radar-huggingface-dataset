# TeamParadox/parallax-robot-embedder

## Resumen

Parallax robot embedder (S4) es un modelo de extraccion de caracteristicas visuales desarrollado por TeamParadox (FRC Team 2102, Team Paradox) para re-identificacion de robots en competiciones FIRST Robotics Competition (FRC). Convierte un recorte de imagen de un robot en un vector de 128 dimensiones normalizado en L2, de forma que recortes del mismo robot quedan proximos en el espacio de embeddings independientemente del evento, el angulo de camara o la variacion de iluminacion. El modelo parte de un DINOv3 ViT-S/16 (timm/vit_small_patch16_dinov3.lvd1689m) afinado de extremo a extremo.

El modelo resuelve un problema concreto del sistema de scouting visual Parallax: mantener la identidad de cada robot cuando las pegatinas de los bumpers no son legibles o estan ocluidas. Se integra en un pipeline que detecta y sigue robots en el directo del evento y lee los bumpers para nombrarlos; el embedder aporta la senal de re-identificacion cuando esa lectura falla.

Es un modelo pequeno y especializado (ViT-S, 12 bloques, contexto de imagen 256x256) con inferencia muy rapida (unos 0,5 ms por recorte en una RTX 3090 con lote de 64). No es un modelo generativo ni multilingue: su unica salida es un embedding visual de 128 dimensiones. Su relevancia radica en que demuestra una aplicacion practica de metric learning sobre DINOv3 en un dominio muy restringido, con mejoras sustanciales frente al backbone congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-S/16 afinado de extremo a extremo (12 bloques), attention pooling por partes superior/inferior, cabeza BNNeck, salida de 128 dimensiones |
| Parametros totales | no disponible (backbone ViT-S/16; el numero exacto no se indica en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 256x256) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | DINOv3 License (licencia "other", con restricciones de control de comercio y uso) |
| Formato de pesos | checkpoint `torch.save` (`s4_embedder.pt`), libreria PyTorch |

## Arquitectura y entrenamiento

El modelo es un ViT-S/16 de DINOv3 afinado de extremo a extremo con decaimiento de learning rate por capas. Sobre el backbone se anade un attention pooling que distingue parte superior e inferior del robot, una cabeza BNNeck y una proyeccion final a 128 dimensiones con normalizacion L2. La entrada es la caja del robot con un 10% de padding por lado, aplicada sobre un cuadrado gris mediante letterboxing, redimensionada a 256x256 y normalizada con estadisticas de ImageNet.

El entrenamiento usa identidades (evento, equipo) extraidas de aproximadamente 128.000 recortes de robots recogidos de 13 eventos de entrenamiento de las temporadas 2024-2026, con etiquetas de equipo propagadas a lo largo de tracklets verificados. La funcion de perdida combina SupCon, ArcFace con sub-centros y KoLeo. Se aplican aumentos especificos del dominio: borrado de bumpers (bumper-erasing) e inversion de alianza (alliance-flip). El script de entrenamiento es `scripts/teacher/students/embedder.py` y el de inferencia `web/students/s4_embedder.py`, ambos en el repositorio de Parallax.

## Capacidades

- Extraccion de embeddings visuales de 128 dimensiones, normalizados en L2, a partir de recortes de robots FRC.
- Re-identificacion de robots entre partidos y entre vistas de camara distintas.
- Discriminacion de identidad dentro de un mismo partido (mismo robot frente a robots distintos).
- Seleccion del robot correcto en una alineacion de 6 robots (top-1).
- Robustez parcial a la ausencia de bumpers legibles (evaluado con bumpers borrados).
- Procesamiento por lotes eficiente (unos 0,5 ms por recorte en RTX 3090 con lote de 64).
- No soporta tool calling, agentes, generacion de texto, vision general, audio ni capacidades multilingues.

## Casos de uso

- Scouting automatico en directo: el embedder alimenta el sistema Parallax para mantener la identidad de cada robot a lo largo de un partido cuando la lectura de bumpers falla por oclusion o angulo, usando la similitud entre embeddings de recortes sucesivos.
- Re-identificacion entre partidos: comparar los embeddings de un robot en distintos partidos del mismo evento para agregar estadisticas de rendimiento por equipo sin depender de etiquetas manuales.
- Analisis post-evento: procesar por lotes los recortes de un evento completo y agruparlos por identidad para reconstruir trayectorias y mapas de calor de posicionamiento.
- Verificacion de tracklets: validar o corregir las asociaciones de un tracker multiobjeto comparando la similitud coseno entre el embedding del recorte y el prototipo de identidad acumulado.
- Herramienta de asistencia al arbitraje o a la retransmision: etiquetar automaticamente los robots en el video del directo para superposiciones o grafos en tiempo real.
- Investigacion en metric learning aplicado: servir de referencia para experimentos de re-identificacion en dominios muy restringidos con pocos datos y fuerte sesgo de dominio (robots de kit, cambios de alianza).
- Deteccion de robots reconstruidos: aunque el modelo trata un robot reconstruido entre partidos como una identidad nueva, puede usarse para detectar cambios de configuracion fisica comparando embeddings antes y despues del evento.

## Benchmarks y rendimiento

Evaluacion sobre eventos retenidos 2025casd y 2026alhu: 9.040 recortes, 28 partidos, 85 robots.

| Metrica | DINOv3 ViT-S congelado | Este modelo | Este modelo, bumpers borrados |
|---|---|---|---|
| Mismo robot entre partidos, AUC | 0,617 | 0,896 | 0,782 |
| Mismo robot dentro de un partido, AUC | 0,703 | 0,947 | 0,825 |
| Seleccion del robot en alineacion de 6, top-1 | 0,669 | 0,938 | 0,836 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del backbone ViT-S/16 y la entrada de 256x256, la huella es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: RTX 3090 (medida de referencia del autor, unos 0,5 ms por recorte con lote de 64); cualquier GPU con suficiente memoria para un ViT-S/16.
- Cabe en GPU de consumo: si, aunque el dato concreto de VRAM no se especifica en la informacion proporcionada.
- Opciones de despliegue: PyTorch con el codigo de inferencia `web/students/s4_embedder.py` del repositorio de Parallax; el checkpoint es un dict de `torch.save` descargable via `huggingface_hub`. No se documentan exportaciones a ONNX, TensorRT, vLLM ni llama.cpp (no aplicables a este tipo de modelo).
- Latencia y throughput: aproximadamente 0,5 ms por recorte en RTX 3090 con lote de 64 (dato del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parallax robot embedder (S4) | ViT-S/16 (no disponible el conteo exacto) | 256x256 | 128 dimensiones, L2 | DINOv3 License | Hugging Face, repo Parallax |
| DINOv3 ViT-S/16 (timm/vit_small_patch16_dinov3.lvd1689m) | ViT-S/16 | variable | features de backbone | DINOv3 License | timm, Hugging Face |
| Otros embedders de re-identificacion de personas (p. ej. OSNet, Torchreid) | no disponible | variable | variable | variable | repos publicos |

El unico comparable directo con datos en la informacion proporcionada es el DINOv3 ViT-S/16 congelado, que sirve de linea base en la tabla de evaluacion. No se dispone de comparaciones con otros embedders de re-identificacion en el dominio FRC.

## Limitaciones y advertencias

- Robots visualmente parecidos (disenos kit-bot habituales) siguen siendo dificiles de distinguir.
- Un robot reconstruido entre partidos se considera una identidad nueva para el modelo.
- Entrenado unicamente con robots de las temporadas 2024-2026; puede generalizar mal a disenos de temporadas anteriores o futuras.
- El rendimiento cae de forma notable cuando los bumpers no son visibles (AUC entre partidos de 0,896 a 0,782; top-1 de 0,938 a 0,836).
- Licencia DINOv3: incluye restricciones de control de comercio y de uso; es necesario revisar `LICENSE.md` antes de cualquier uso comercial o redistribucion.
- No es un modelo generativo ni multilingue; no debe evaluarse con criterios de LLM.
- Riesgo de falsos positivos en la re-identificacion cuando dos equipos comparten chasis o librea; conviene combinar el embedding con otras senales (lectura de bumpers, posicion en pista).
- El checkpoint es un `torch.save` plano, no safetensors ni GGUF; requiere el codigo de inferencia del repositorio para cargarse correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeamParadox/parallax-robot-embedder
- Repositorio Parallax (FRC Team 2102): https://github.com/Paradox2102/frc-vision-scorer
- Modelo base en timm: https://huggingface.co/timm/vit_small_patch16_dinov3.lvd1689m
- Licencia DINOv3 (copia en el repo): LICENSE.md dentro del repositorio del modelo
