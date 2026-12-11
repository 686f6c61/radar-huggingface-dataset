# tysirai/MORAN-STR

## Resumen

MORAN-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR), es decir, un sistema image-to-text especializado en extraer la cadena de caracteres contenida en una imagen de texto natural (rótulos, señales, matrículas, carteles). Lo publica el usuario tysirai bajo el identificador tysirai/MORAN-STR, con licencia MIT tanto para código como para pesos. El nombre remite a MORAN, la arquitectura de reconocimiento de texto basada en redes multi-objeto y atención propuesta en el paper arXiv:1901.03003, de la que este modelo parece derivar.

El modelo es deliberadamente pequeño: 20.359.635 parámetros totales y un repositorio de 0,1 GB en formato safetensors. No es un modelo de lenguaje ni un VLM generativo, sino un reconocedor de texto acotado a la tarea str/recognition. Está entrenado sobre los datasets sintéticos MJSynth y SynthText, lo que explica su comportamiento: muy sólido en texto horizontal, limpio y bien recortado, y mucho más débil en texto curvado, multi-orientado o artístico.

Su relevancia práctica está en que ofrece un reconocedor compacto, con licencia permisiva y métricas publicadas en el leaderboard propio del autor (TysirAI str board 2026.6), lo que permite desplegarlo en CPU o GPU modesta para tareas de OCR de texto en escena sin depender de modelos propietarios. Las cifras de benchmark, eso sí, están declaradas por el autor y no verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MORAN (reconocimiento de texto en escena con atención multi-objeto); detalles exactos no disponibles |
| Parametros totales | 20.359.635 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (código y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |
| Pipeline | image-to-text |
| Librería | tysirai |
| Tamaño del repositorio | 0,1 GB |
| Datasets de entrenamiento | MJSynth, SynthText |

## Arquitectura y entrenamiento

La model card identifica el modelo como una implementación de tipo MORAN dentro de la familia STR (scene text recognition), con la etiqueta str/recognition y el pipeline image-to-text. MORAN, según el paper referenciado (arXiv:1901.03003), es una arquitectura de reconocimiento de texto en escena que combina una etapa de rectificación/atención con una red de reconocimiento basada en atención, pensada para manejar texto con transformaciones geométricas. No se dispone de detalles sobre el backbone concreto, el número de capas, la resolución de entrada ni el esquema exacto de atención empleado en esta implementación.

El entrenamiento se realizó sobre dos datasets sintéticos estándar en la literatura STR: MJSynth (texto renderizado sobre fondos variados) y SynthText (texto sintético incrustado en escenas naturales). No hay información sobre número de tokens, épocas, aumentos de datos, ni sobre si se aplicó ajuste fino supervisado, RLHF o DPO (no aplica en un reconocedor). La model card tampoco documenta innovaciones técnicas adicionales más allá de las propias de MORAN.

## Capacidades

- Reconocimiento de texto en escena a partir de una imagen recortada de una palabra o línea de texto (image-to-text).
- Salida de la cadena de caracteres reconocida; las métricas publicadas incluyen word accuracy y 1 − NED (distancia de edición normalizada).
- Buen rendimiento en texto horizontal, limpio y bien delimitado, coherente con el entrenamiento en MJSynth y SynthText.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-step: no disponible.
- Capacidades multilingües: no disponibles; los idiomas soportados no están documentados.
- Capacidades especiales (modo thinking, visión general, audio): no disponibles; la única modalidad es imagen de texto a cadena.

## Casos de uso

- Digitalización de rótulos y carteles: dado un recorte de una señal o cartel horizontal, el modelo devuelve el texto; su accuracy superior al 90 % en IIIT5K e IC03 lo hace adecuado para esta tarea cuando las imágenes están bien encuadradas.
- Lectura de matrículas y placas en condiciones controladas: con texto horizontal y limpio, el modelo puede integrarse en un pipeline de OCR previo recorte; conviene validar antes en el dominio concreto, dado su bajo rendimiento en SVHN (49,23 % de word accuracy).
- Indexación de documentos escaneados con texto impreso: para recortes de palabras o líneas en documentos digitalizados, el modelo ofrece una alternativa ligera (20 M de parámetros) que cabe en CPU.
- Preprocesado en pipelines de visión: usar MORAN-STR como etapa de reconocimiento tras un detector de texto, aprovechando su tamaño reducido para desplegarlo en dispositivos con recursos limitados.
- Anotación asistida de datasets STR: el modelo puede generar etiquetas preliminares sobre imágenes sintéticas o de dominio similar a MJSynth/SynthText, que luego se revisan manualmente.
- Prototipado e investigación en reconocimiento de texto: al ser MIT y de pequeño tamaño, sirve como baseline reproducible para comparar con otros reconocedores en el leaderboard del autor.
- Aplicaciones móviles o edge: con 0,1 GB de pesos en safetensors, es viable empaquetarlo en aplicaciones donde no cabe un OCR basado en modelos grandes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el leaderboard TysirAI str board 2026.6 (run c386dc9336b39db6). No verificados de forma independiente.

| Dataset | Split | Word accuracy | 1 − NED |
|---|---|---|---|
| IIIT5K | test | 91,10 | 97,08 |
| SVT | test | 84,54 | 94,00 |
| IC03 | test | 91,17 | 95,01 |
| IC13 | test | 88,77 | 94,20 |
| IC15 | test | 69,23 | 85,30 |
| SVTP | test | 75,50 | 89,03 |
| CUTE80 | test | 79,51 | 90,24 |
| SVHN | test | 49,23 | 51,66 |
| COCO-Text-V2 | valid | 55,21 | 72,01 |
| TextZoom | test | 82,59 | 90,56 |
| Union14M-L (curve) | benchmark_curve | 16,41 | 54,47 |
| Union14M-L (multi-oriented) | benchmark_multi_oriented | 1,24 | 14,76 |
| Union14M-L (artistic) | benchmark_artistic | 32,33 | 72,22 |

El patrón es claro: rendimiento alto en benchmarks clásicos de texto horizontal (IIIT5K, IC03, IC13, SVT) y caída severa en los benchmarks difíciles de Union14M-L, especialmente en texto multi-orientado (1,24 % de word accuracy) y curvado (16,41 %). Esto es coherente con un entrenamiento exclusivamente sintético y sin aumentos de orientación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 20,36 M de parámetros en fp32 los pesos ocupan aproximadamente 81 MB, y en fp16 unos 41 MB, más el coste de activaciones y del backbone de visión, que no está documentado.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, con total seguridad dado el tamaño (menos de 0,1 GB de pesos); también es viable en CPU.
- Opciones de despliegue: la librería declarada es tysirai, por lo que el despliegue estándar pasa por esa librería; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI (no aplican a un reconocedor de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/MORAN-STR | 20,36 M | no aplica | Word accuracy 91,10 en IIIT5K (declarado) | MIT | Hugging Face |
| Otros reconocedores STR de la familia MORAN | no disponible | no aplica | no disponible | no disponible | no disponible |
| CRNN / ASTER / SAR (baselines clásicos STR) | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificados de modelos alternativos en la información proporcionada; la comparación con baselines clásicos de la literatura STR queda como no disponible.

## Limitaciones y advertencias

- Entrenado solo con datos sintéticos (MJSynth, SynthText): el salto a imágenes reales complejas es grande, como muestran los resultados en Union14M-L (1,24 % en multi-orientado, 16,41 % en curvado).
- Rendimiento muy bajo en texto multi-orientado, curvado y artístico; no es apto para escenas naturales sin preprocesado o rectificación.
- Word accuracy de 49,23 % en SVHN y 55,21 % en COCO-Text-V2: no recomendable para texto en escenas no controladas ni para dígitos en contextos tipo matrícula sin validación previa.
- Sesgos conocidos: no documentados; al entrenar con datos sintéticos, puede heredar sesgos de las fuentes de renderizado (tipografías, idiomas, estilos).
- Riesgo de alucinación: en un reconocedor se traduce en sustituciones o inserciones de caracteres; la métrica 1 − NED (por debajo de la word accuracy en varios datasets) refleja errores parciales.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe ni de alfabetos no latinos.
- Licencia MIT para código y pesos, permisiva para uso comercial; los datos de entrenamiento figuran como "unknown", lo que puede ser un caveat en auditorías de procedencia.
- Métricas declaradas por el autor y no verificadas de forma independiente (verified: false en el model-index).
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-step, pese a que la ficha estándar contemple esas filas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/MORAN-STR
- Leaderboard de resultados STR del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Paper de referencia MORAN: https://arxiv.org/abs/1901.03003
- Dataset MJSynth: no disponible como enlace directo en la información proporcionada
- Dataset SynthText: no disponible como enlace directo en la información proporcionada
