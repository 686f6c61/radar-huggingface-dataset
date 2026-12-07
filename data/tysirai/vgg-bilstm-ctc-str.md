# tysirai/VGG-BiLSTM-CTC-STR

## Resumen

VGG-BiLSTM-CTC-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. Resuelve el problema de transcribir texto presente en imagenes naturales (carteles, senalizacion, fotografia de calle) a una secuencia de caracteres, combinando un extractor de caracteristicas convolucional de tipo VGG con una capa recurrente BiLSTM y una cabeza de decodificacion CTC. Con 8,45 millones de parametros, es un modelo compacto orientado a inferencia ligera.

El modelo se entrena sobre los datasets sinteticos MJSynth y SynthText, el pipeline clasico para STR, y declara resultados en el conjunto de benchmarks estandar de la literatura (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los subconjuntos de Union14M-L). La licencia es Apache-2.0 tanto para codigo como para pesos, lo que facilita su uso comercial.

Es relevante para quien necesite un OCR de texto en escena pequeno, desplegable en CPU o GPUs de gama baja, sin depender de modelos multimodales de gran tamano. No obstante, sus resultados en escenarios dificiles (texto curvo, multi-orientado, artistico) son muy bajos, por lo que su uso realista se limita a texto horizontal y relativamente limpio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN VGG + BiLSTM + CTC (reconocimiento de texto en escena) |
| Parametros totales | 8.453.669 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre MJSynth y SynthText, predominantemente latin/ingles) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema clasico de STR: un backbone convolucional tipo VGG que extrae un mapa de caracteristicas de la imagen de entrada, una red recurrente bidireccional (BiLSTM) que modela la secuencia de caracteristicas a lo largo del eje horizontal, y una capa de salida con perdida CTC (Connectionist Temporal Classification) que permite alinear secuencias sin segmentacion previa a nivel de caracter. El modelo no incorpora mecanismos de atencion ni un modulo de rectificacion explicito segun la informacion disponible.

El entrenamiento se realizo sobre MJSynth y SynthText, dos corpus sinteticos generados por renderizado de texto sobre fondos reales, que son el estandar de facto para preentrenar modelos de STR. No se especifica en la informacion disponible el numero de tokens, la composicion exacta del dataset, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO (no aplicables en este tipo de modelo). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto en escena (image-to-text): transcribe palabras presentes en imagenes a secuencias de caracteres.
- Decodificacion CTC: maneja secuencias de longitud variable sin necesidad de segmentacion manual.
- Modelado secuencial bidireccional mediante BiLSTM sobre las caracteristicas visuales.
- Entrada de imagen y salida de texto, sin soporte de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; el entrenamiento con MJSynth y SynthText sugiere alfabeto latin.
- Sin modo thinking, vision adicional, audio ni otras modalidades.

## Casos de uso

- Digitalizacion de carteles y senalizacion: el modelo transcribe texto horizontal en fotografias de calle; su tamano reducido permite ejecutarlo en dispositivos con recursos limitados.
- Preprocesado en pipelines de OCR documental: como primer paso para localizar y leer texto en recortes de imagen antes de un post-procesado linguistico.
- Lectura de matricula o rotulos en imagenes controladas: adecuado cuando el texto es horizontal y la calidad de imagen es alta, dado su rendimiento en IIIT5K (83,4 % de word accuracy).
- Extraccion de texto en capturas de pantalla o interfaces: util para automatizacion de pruebas de UI y scraping visual de texto renderizado.
- Indexacion de imagenes por contenido textual: generar metadatos de texto a partir de fotos para busqueda y catalogacion.
- Prototipado e investigacion en STR: modelo ligero para experimentar con arquitecturas CNN+BiLSTM+CTC y comparar contra baselines en los benchmarks estandar.
- Despliegue en edge/CPU: al tener solo 8,45 M de parametros, puede integrarse en aplicaciones moviles o servicios de bajo coste para lectura de texto simple.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K | 83,4 | 94,17 |
| SVT | 81,45 | 93,09 |
| IC03 | 88,92 | 94,34 |
| IC13 | 85,21 | 93,34 |
| IC15 | 63,22 | 83,58 |
| SVTP | 69,77 | 88,35 |
| CUTE80 | 64,93 | 82,94 |
| SVHN | 61,07 | 62,18 |
| COCO-Text-V2 (valid) | 52,83 | 70,4 |
| TextZoom | 78,81 | 89,82 |
| Union14M-L curve | 4,7 | 33,75 |
| Union14M-L multi-oriented | 0,51 | 8,97 |
| Union14M-L artistic | 26,67 | 68,93 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 8,45 M de parametros, el modelo ocupa del orden de decenas de MB en precision completa y menos de 10 MB en cuantizacion de 8 bits (estimacion, no dato oficial).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; el modelo funciona bien en CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos moviles o sistemas embebidos.
- Opciones de despliegue: al ser un modelo de vision con pesos safetensors y libreria propia ("tysirai"), requiere el codigo del autor; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| VGG-BiLSTM-CTC-STR | 8,45 M | CNN+BiLSTM+CTC | Apache-2.0 | Hugging Face |
| CRNN (Shi et al., 2015) | ~8 M | CNN+BiLSTM+CTC | variable | Referencia academica |
| ASTER | no disponible | CNN+atencion | variable | Referencia academica |
| SATRN | no disponible | Transformer | variable | Referencia academica |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo en texto curvo (4,7 % word accuracy), multi-orientado (0,51 %) y artistico (26,67 %) segun los propios datos del autor; no es adecuado para escenas complejas.
- Bajo rendimiento en texto de escena natural denso (IC15: 63,22 %; COCO-Text-V2: 52,83 %).
- Entrenado solo con datos sinteticos (MJSynth, SynthText); puede generalizar mal a dominios reales no vistos.
- Idiomas soportados no documentados; probablemente limitado a alfabeto latin.
- Riesgo de alucinacion en la transcripcion: puede producir caracteres plausibles pero incorrectos en imagenes de baja calidad.
- Sesgos conocidos: no documentados.
- Licencia Apache-2.0 permite uso comercial de codigo y pesos, pero la procedencia de los datos de entrenamiento figura como "unknown", lo que puede implicar riesgos de cumplimiento.
- Resultados de benchmarks no verificados por terceros (verified: false en la model card).
- Dependencia de la libreria propietaria "tysirai"; sin soporte documentado en frameworks de despliegue estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/VGG-BiLSTM-CTC-STR
- Resultados del leaderboard STR: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Paper de referencia citado en los tags (arXiv:1904.01906): https://arxiv.org/abs/1904.01906
- Dataset MJSynth: no disponible como enlace directo en la informacion
- Dataset SynthText: no disponible como enlace directo en la informacion
