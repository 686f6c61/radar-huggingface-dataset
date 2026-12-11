# simg-un/separavoz-unet

## Resumen

Separavoz-unet es un modelo de separación de fuentes de audio orientado específicamente a la extracción de voz cantada (singing voice separation), desarrollado por el grupo SIMG de la Universidad de Navarra (simg-un). El modelo toma como entrada una mezcla musical y devuelve la pista vocal separada del acompañamiento instrumental, resolviendo un problema clásico en producción musical, karaoke automatizado, remasterización y análisis musicológico.

Técnicamente se trata de una U-Net convolucional que opera sobre representaciones tiempo-frecuencia del audio, con 26.182.018 parámetros (aproximadamente 26,2 M) y un tamaño de repositorio de 0,1 GB. Se distribuye en formato safetensors bajo PyTorch y se integra en el pipeline `audio-to-audio` de Hugging Face.

Es relevante por su especialización: frente a separadores genéricos de cuatro tallos (voces, batería, bajo, otros), este modelo se centra en el binomio voz/instrumental, lo que permite arquitecturas más ligeras y despliegue en entornos con recursos limitados. Su licencia derivada de MUSDB18 restringe el uso a investigación, y el acceso está condicionado (gated) en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net convolucional sobre representación tiempo-frecuencia (autoencoder) |
| Parámetros totales | 26.182.018 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de audio; longitud de ventana no especificada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | es, en |
| Licencia | musdb18-research-only (uso restringido a investigación) |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de autoencoder tipo U-Net aplicado a la separación de fuentes: la señal de audio se transforma a un dominio tiempo-frecuencia (presumiblemente espectrograma de magnitud) y la red aprende una máscara o una reconstrucción directa del componente vocal. La elección de U-Net es habitual en esta tarea porque permite combinar contexto global (camino descendente) con resolución fina en frecuencia y tiempo (conexiones skip), algo crítico para preservar la inteligibilidad y el timbre de la voz.

No se dispone de información detallada sobre el volumen de datos de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos, RLHF o ajuste fino específico. La licencia declarada (musdb18-research-only) sugiere que el entrenamiento se apoya en MUSDB18 o derivados, el corpus de referencia para separación musical. El tamaño del repositorio (0,1 GB) es coherente con un modelo compacto de 26 M de parámetros en safetensors.

## Capacidades

- Separación de voz cantada frente a acompañamiento instrumental en mezclas musicales.
- Procesamiento de audio en pipeline `audio-to-audio` (entrada de audio, salida de audio).
- Soporte declarado de los idiomas es y en, lo que sugiere entrenamiento con material vocal en castellano e inglés.
- Arquitectura compacta apta para inferencia en CPU o GPU de gama baja.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No se documentan capacidades de visión, audio-texto ni transcripción.

## Casos de uso

- Producción de karaoke y pistas de acompañamiento: el modelo aísla la voz principal para generar versiones instrumentales de canciones, útil en estudios pequeños que no disponen de stems originales.
- Remasterización y remezcla: separar la voz permite reequilibrar niveles, aplicar compresión o reverb sobre la pista vocal sin afectar al resto de la mezcla.
- Análisis musicológico y music information retrieval: extraer la línea vocal facilita tareas posteriores como estimación de tono, alineación letra-audio o análisis melódico.
- Creación de datasets vocales: generar corpus de voz cantada a partir de grabaciones mezcladas para entrenar otros sistemas (síntesis, conversión de voz).
- Edición de audio para podcast y vídeo: eliminar o atenuar música de fondo cuando no se dispone de la pista original, aunque el modelo está orientado a voz cantada y no a voz hablada.
- Docencia e investigación en procesamiento de audio: modelo ligero y de referencia para experimentar con arquitecturas U-Net en separación de fuentes con recursos limitados.
- Preprocesado en pipelines de transcripción de letras: aislar la voz antes de un sistema ASR mejora la relación señal-ruido y la precisión de la transcripción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los pesos en precisión nativa (26 M de parámetros, ~105 MB en fp32); el consumo real depende de la longitud de las ventanas de audio procesadas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de memoria; una RTX 3060 o superior es más que suficiente. Para lotes grandes de audio, A100 o H100 aportan throughput, pero no son necesarias.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU.
- Opciones de despliegue: PyTorch nativo (transformers/`audio-to-audio`), exportación a ONNX o TorchScript para producción; no se documenta soporte directo en llama.cpp, Ollama o vLLM (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simg-un/separavoz-unet | 26,2 M | Separación voz/instrumental | no disponible | musdb18-research-only | Gated en HF |
| Demucs (Meta) | ~80 M (v4 htdemucs) | Separación 4 tallos | no disponible | MIT | Pública |
| Spleeter (Deezer) | ~20 M (2 stems) | Separación 2/4/5 tallos | no disponible | MIT | Pública |
| Open-Unmix (SigSep) | ~10-30 M | Separación 4 tallos | no disponible | MIT | Pública |

La comparativa se basa en características públicas de modelos de referencia del sector; no se dispone de métricas de calidad comparadas (SDR, SIR) para separavoz-unet en la información proporcionada. Frente a Demucs, este modelo es más ligero y especializado en un único par de tallos; frente a Spleeter y Open-Unmix, su licencia restringida limita el uso comercial.

## Limitaciones y advertencias

- Licencia `musdb18-research-only`: el uso comercial está prohibido o gravemente restringido; debe revisarse el texto completo de la licencia antes de cualquier despliegue en producción.
- Acceso condicionado (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos, lo que añade fricción a pipelines automatizados.
- Sesgos potenciales derivados del corpus de entrenamiento: si MUSDB18 está dominado por música occidental, el rendimiento puede degradarse en géneros no representados (flamenco, música tradicional, etc.).
- Riesgo de artefactos y sangrado instrumental en la pista vocal, especialmente en mezclas densas o con reverberación elevada.
- El soporte de idiomas (es, en) se refiere al material vocal de entrenamiento; no implica capacidades lingüísticas del modelo.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento; cualquier expectativa en ese sentido es incorrecta.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, por lo que se recomienda una evaluación propia con el corpus objetivo.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simg-un/separavoz-unet
- Grupo SIMG, Universidad de Navarra: no disponible en la información proporcionada
- Paper asociado: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
