# SLAM3R/SLAM3R-V2

## Resumen

SLAM3R-V2 es un modelo de reconstruccion densa de escenas y localizacion simultanea (SLAM) que opera sobre video monoculo RGB en modo puramente feed-forward. Lo desarrolla el equipo SLAM3R, con Yuzheng Liu, Siyan Dong, Jincheng Han, Yi Ma, Yanchao Yang y Baoquan Chen como autores del articulo asociado (arXiv 2612.05911). El modelo unifica el seguimiento de camara, la reconstruccion de la escena y el cierre de bucle (loop closure) mediante backbones transformer compartidos, eliminando la necesidad de optimizacion geometrica iterativa en tiempo de inferencia.

La relevancia del modelo reside en que sustituye el pipeline clasico de SLAM (deteccion de features, matching, bundle adjustment) por un esquema de inferencia directa que produce mapas densos y globalmente consistentes. Se distribuye en dos variantes construidas sobre backbones distintos: SLAM3R-V2 (DA3), derivada de DA3-GIANT y orientada a mayor precision, y SLAM3R-V2 (Omega), derivada de VGGT-Omega y orientada a menor latencia.

El repositorio ocupa 11,1 GB e incluye los pesos del backbone base junto con los parametros entrenados de SLAM3R-V2, ademas de sumas de verificacion SHA256. No se publican en la informacion disponible el numero de parametros, la longitud de contexto ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer feed-forward para SLAM denso (backbones DA3-GIANT y VGGT-Omega) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen checkpoints .pth en precision de entrenamiento) |
| Idiomas soportados | no disponible (entrada visual, no textual) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pth) con checksums SHA256 |
| Entrada | Video monoculo RGB |
| Resoluciones de entrenamiento (DA3) | 504x504, 504x392, 504x336, 504x322, 504x280, 504x252 |
| Resoluciones de entrenamiento (Omega) | 416x416, 480x368, 512x336, 512x320, 512x288 |
| Tamano del repositorio | 11,1 GB |

## Arquitectura y entrenamiento

SLAM3R-V2 se apoya en backbones transformer preentrenados de reconstruccion 3D (DA3-GIANT y VGGT-Omega) a los que se anaden parametros especificos de SLAM entrenados para la tarea. La inferencia es feed-forward: a partir de una secuencia de fotogramas monoculares, el modelo estima poses de camara y geometria densa de la escena en una sola pasada, sin optimizacion por par de fotogramas ni refinamiento iterativo. El cierre de bucle se integra en el mismo esquema de backbones compartidos, lo que aporta consistencia global al mapa a lo largo de la trayectoria.

El entrenamiento utiliza un conjunto de resoluciones de entrada multiple (hasta seis resoluciones por variante), lo que permite intercambiar precision por velocidad en funcion de la resolucion elegida en inferencia. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (poco probables en un modelo de vision geometrica).

## Capacidades

- Reconstruccion densa de escenas 3D a partir de video monoculo RGB.
- Seguimiento de camara (estimacion de poses) en secuencias de video.
- Cierre de bucle (loop closure) integrado para consistencia global del mapa.
- Inferencia puramente feed-forward, sin optimizacion geometrica en tiempo de ejecucion.
- Dos modos de compromiso precision/velocidad segun la variante (DA3 frente a Omega).
- Soporte de multiples resoluciones de entrada entrenadas.
- No se documentan capacidades de tool calling, agentes, texto, vision semantica ni audio.

## Casos de uso

- Digitalizacion 3D de interiores: grabando un recorrido con una camara monocular, el modelo genera una reconstruccion densa y globalmente consistente de la habitacion, adecuada para planos o modelos de realidad aumentada.
- Robotica movil y navegacion: integrado como modulo de odometria visual y mapeo, permite a un robot estimar su trayectoria y construir un mapa denso del entorno sin sensores de profundidad dedicados.
- Inspeccion industrial y de infraestructuras: captura con dron o camara en mano de estructuras (puentes, tuberias, naves) para generar modelos 3D que sirvan de base a analisis dimensional.
- Reconstruccion para produccion audiovisual y VFX: generacion de geometria de escena a partir de metraje existente para composicion, seguimiento de camara y sustitucion de fondos.
- Patrimonio y arqueologia: documentacion 3D de yacimientos u objetos mediante video, con cierre de bucle que evita deriva en recorridos largos alrededor de una pieza.
- Simulacion y gemelos digitales: creacion de mallas densas de entornos reales para entrenar agentes en simuladores o para mantener replicas digitales actualizadas.
- Navegacion asistida y realidad aumentada: estimacion de pose de camara en tiempo real (variante Omega) para anclar contenido virtual de forma estable sobre el mundo fisico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe cualitativamente las dos variantes: DA3 ofrece mayor precision con inferencia ligeramente mas lenta, y Omega ofrece inferencia mas rapida con precision ligeramente inferior. No se aportan cifras de ATE, precision de reconstruccion, FPS ni consumo de memoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 11,1 GB e incluye pesos del backbone y de SLAM3R-V2; la huella en VRAM depende de la variante y la resolucion.
- GPU recomendadas: no disponibles de forma explicita. Por el tamano del backbone, es razonable esperar GPU de datacenter (A100, H100) para las resoluciones mas altas, pero el autor no lo confirma.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: la model card solo documenta descarga de checkpoints .pth y uso con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. Solo se indica comparativamente que la variante Omega es mas rapida que DA3.

## Comparativa con modelos similares

| Modelo | Enfoque | Backbone | Resoluciones de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLAM3R-V2 (DA3) | SLAM denso feed-forward | DA3-GIANT | 6 resoluciones hasta 504x504 | no disponible | Hugging Face |
| SLAM3R-V2 (Omega) | SLAM denso feed-forward | VGGT-Omega | 5 resoluciones hasta 512x336 | no disponible | Hugging Face |
| SLAM3R (v1, CVPR 2025) | Reconstruccion densa en tiempo real | no disponible en la informacion | no disponible | no disponible | publicacion CVPR 2025 |
| VGGT-Omega | Reconstruccion 3D feed-forward (backbone base) | propio | no disponible | no disponible | referenciado como base |
| DA3-GIANT | Reconstruccion 3D feed-forward (backbone base) | propio | no disponible | no disponible | referenciado como base |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo acepta entrada de video monoculo RGB; no se documenta soporte de profundidad, IMU ni multiples camaras.
- La precision depende de la variante y la resolucion elegidas; Omega prioriza velocidad a costa de exactitud.
- No se especifica la licencia, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- No se detallan sesgos del dataset de entrenamiento ni su composicion, lo que impide evaluar sesgos de dominio (interiores frente a exteriores, iluminacion, materiales).
- Riesgo de deriva o fallo en secuencias con movimiento rapido, escenas sin textura o cambios drasticos de iluminacion no documentado.
- No se publican cifras de benchmarks, VRAM ni latencia, lo que dificulta planificar despliegues en produccion.
- El modelo no es de lenguaje: no admite prompts de texto, tool calling ni razonamiento multimodal semantico.
- Al ser una version reciente (repositorio creado en noviembre de 2026), la comunidad y el ecosistema de herramientas alrededor del modelo son practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLAM3R/SLAM3R-V2
- Articulo SLAM3R-V2 (arXiv 2612.05911): https://arxiv.org/abs/2612.05911
- Articulo SLAM3R original (CVPR 2025): https://arxiv.org/abs/2501.14646 (referencia de la cita; verificar disponibilidad)
