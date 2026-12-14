# simg-un/separavoz-unet

## Resumen

Separavoz-UNet es un modelo de separación de fuentes de audio (audio-to-audio) desarrollado por el grupo simg-un, orientado específicamente a la separación de voz cantada (singing-voice separation) del resto de la mezcla musical. Está construido sobre una arquitectura U-Net con componentes de autoencoder, lo que lo sitúa en la familia de modelos de dominio de la señal que operan directamente sobre espectrogramas o representaciones de audio en lugar de sobre texto.

El modelo cuenta con 26.182.018 parámetros (aproximadamente 26 M), un tamaño de repositorio de 0,2 GB y se distribuye en formato PyTorch con pesos en safetensors. Está etiquetado para los idiomas español e inglés, aunque en un modelo de separación de audio la noción de "idioma" es residual (probablemente refleja el idioma de la documentación o de los datasets de entrenamiento) y no implica capacidades lingüísticas en el sentido habitual.

Su relevancia es acotada pero concreta: cubre una tarea de nicho (separación de voz cantada) con un modelo pequeño, desplegable en hardware modesto, y con una licencia de investigación restrictiva (musdb18-research-only) que condiciona su uso comercial. El acceso está restringido (gated) en Hugging Face, por lo que requiere aceptar condiciones antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con componentes de autoencoder (audio-to-audio) |
| Parametros totales | 26.182.018 (~26 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch/safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | es, en (etiquetado en metadatos; relevancia limitada en separación de audio) |
| Licencia | musdb18-research-only (uso restringido a investigación) |
| Formato de pesos | PyTorch, safetensors |
| Pipeline | audio-to-audio |
| Tamano del repositorio | 0,2 GB |
| Acceso | Restringido (gated) en Hugging Face |

## Arquitectura y entrenamiento

La arquitectura es una U-Net con componentes de autoencoder, un diseño clásico en separación de fuentes de audio. La U-Net opera sobre representaciones tiempo-frecuencia (típicamente espectrogramas de magnitud o complejos), con un encoder que reduce la resolución y un decoder que la reconstruye mediante conexiones de salto (skip connections). Este esquema permite capturar tanto estructura global (contexto temporal amplio) como detalles finos (armónicos y transitorios), lo que resulta adecuado para aislar la voz cantada del acompañamiento instrumental.

No se dispone de información detallada sobre el número de tokens de audio, la composición exacta del dataset de entrenamiento, ni si se emplearon técnicas de aumento de datos, pérdidas específicas (L1, MSE, pérdida espectral) o entrenamiento adversarial. La licencia musdb18-research-only sugiere que el entrenamiento o la evaluación se apoyan en el dataset MUSDB18, un corpus estándar de mezclas musicales con pistas separadas (voces, batería, bajo, otros). No se documenta el uso de RLHF/DPO, algo esperable en un modelo de audio-to-audio. Tampoco se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Separación de voz cantada (vocals) del resto de la mezcla musical (audio-to-audio).
- Procesamiento de audio en formato tiempo-frecuencia mediante U-Net.
- Operación sobre mezclas musicales estéreo o mono (según el pipeline estándar de separación).
- Etiquetado multilingüe (es, en) en metadatos, sin implicaciones claras en la tarea de audio.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a este tipo de modelo).
- No se documentan capacidades de visión, audio-texto ni modo "thinking".

## Casos de uso

- **Karaoke automatizado**: el modelo aísla la pista vocal de una mezcla musical, permitiendo generar versiones instrumentales para karaoke sin necesidad de stems originales. Su tamaño de ~26 M parámetros lo hace viable en servidores modestos o incluso en dispositivos con GPU integrada.
- **Producción musical y remezclas**: ingenieros de sonido pueden extraer la voz cantada para remezclar, aplicar efectos o reutilizar la interpretación en nuevas composiciones. La separación vocal es una operación previa habitual en flujos de remasterización.
- **Transcripción de letras y análisis vocal**: como paso previo a sistemas de reconocimiento de voz o de transcripción de letras, aislar la voz mejora la relación señal-ruido y facilita el trabajo de modelos ASR o de alineamiento de letras.
- **Investigación en MIR (Music Information Retrieval)**: evaluación de algoritmos de separación, comparación de métricas SDR/SIR/SAR sobre MUSDB18 y desarrollo de nuevas arquitecturas, dado que la licencia está explícitamente orientada a investigación.
- **Educación musical y práctica de canto**: generación de pistas de acompañamiento para estudiantes que quieren cantar sobre la base instrumental sin la voz original.
- **Preprocesado para datasets de audio**: limpieza de corpus musicales para entrenar otros modelos (clasificación de género, detección de emociones, etc.) eliminando la voz cantada cuando no es relevante.
- **Accesibilidad y adaptación de contenido**: creación de versiones instrumentales para entornos donde la voz cantada interfiere (locuciones, audiodescripción, doblaje).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con ~26 M parámetros en precisión FP32, el modelo ocupa aproximadamente 100 MB de pesos; en FP16, unos 50 MB. La VRAM efectiva depende del tamaño de los segmentos de audio procesados y del buffer de espectrogramas, pero en cualquier caso es inferior a 1-2 GB para segmentos típicos.
- **GPU recomendadas**: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU para segmentos cortos, aunque con mayor latencia.
- **Cabe en GPU consumer**: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- **Opciones de despliegue**: PyTorch nativo (librería declarada), exportación a ONNX o TorchScript para inferencia optimizada. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de audio-to-audio).
- **Latencia y throughput estimados**: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| separavoz-unet (simg-un) | ~26 M | No disponible | Separación de voz cantada | musdb18-research-only | Gated en HF |
| Demucs (Meta) | ~80-300 M según variante | No aplica (audio) | Separación de fuentes (4 stems) | MIT (variantes) | Público en GitHub/HF |
| Spleeter (Deezer) | ~20-80 M | No aplica (audio) | Separación de fuentes (2/4/5 stems) | MIT | Público en GitHub |
| Open-Unmix (UMX) | ~10-30 M | No aplica (audio) | Separación de fuentes | MIT | Público en GitHub |

Los datos de parámetros de los modelos comparables son aproximados y orientativos; no se dispone de una comparativa de rendimiento (SDR/SIR/SAR) en la información proporcionada. La principal diferencia de separavoz-unet frente a Demucs, Spleeter u Open-Unmix es su licencia restrictiva (musdb18-research-only) y su acceso gated, lo que limita su uso comercial y su adopción directa en producción.

## Limitaciones y advertencias

- **Licencia restrictiva**: musdb18-research-only implica que el uso comercial no está permitido sin autorización explícita; cualquier despliegue en producto requiere revisar los términos o contactar con el autor.
- **Acceso gated**: la descarga requiere aceptar condiciones en Hugging Face, lo que añade fricción a pipelines automatizados.
- **Riesgo de artefactos de separación**: como todo modelo de separación de fuentes, puede introducir artefactos espectrales, "bleeding" (restos de instrumentos en la pista vocal) o pérdida de armónicos en pasajes complejos.
- **Dependencia del dominio**: entrenado presumiblemente sobre MUSDB18, su rendimiento puede degradarse en géneros musicales subrepresentados (música clásica, electrónica experimental, voces corales densas).
- **Sin benchmarks publicados**: no hay métricas objetivas (SDR, SIR, SAR) en la información disponible, por lo que la evaluación cualitativa es obligatoria antes de adoptarlo.
- **Idiomas**: el etiquetado es/en no debe interpretarse como capacidad multilingüe en el sentido de modelos de lenguaje; la separación vocal es independiente del idioma.
- **Documentación escasa**: 6 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.
- **Sesgos**: no documentados, pero plausibles sesgos hacia voces y estilos presentes en el dataset de entrenamiento (probablemente pop/rock occidental).

## Enlaces

- Hugging Face: https://huggingface.co/simg-un/separavoz-unet
- MUSDB18 (dataset de referencia sugerido por la licencia): https://sigsep.github.io/datasets/musdb.html
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
