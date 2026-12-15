# ViuAI/TTS_10M

## Resumen

Murli V1.0 (identificador en el Hub `ViuAI/TTS_10M`) es un sistema de síntesis de voz (TTS) en hindi desarrollado por ViuAI. Se presenta como un motor compacto, de unos 8,17 millones de parámetros acústicos, que combina un codificador de texto tipo transformer con RoPE, un predictor de duración entrenado con Monotonic Alignment Search (MAS) y un modelo acústico de flow matching condicional con transporte óptimo (OT-CFM), al que se añade un vocoder neuronal Vocos a 24 kHz cargado por separado. El sistema completo, incluyendo el vocoder, suma 21,70 millones de parámetros.

El modelo se entrenó durante 500 épocas sobre 49,28 horas de voz de estudio en hindi de un único hablante, procedente del conjunto `ViuAI/ViuAI_Hindi_TTS_50h`. Su relevancia radica en la eficiencia: con menos de 22 millones de parámetros totales y una inferencia de 4 a 10 pasos ODE, aspira a ofrecer TTS de calidad razonable en hardware muy modesto, lo que lo hace atractivo para despliegues en CPU o GPU de consumo.

El repositorio incluye el código completo de entrenamiento e inferencia (estructura modular con `train.py`, `infer.py`, `app.py` y utilidades), una interfaz Gradio lista para Hugging Face Spaces y scripts de exportación a safetensors y al Hub. No obstante, la ficha del modelo en el Hub no declara licencia, idiomas, pipeline ni resultados de benchmarks, y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS híbrido: text encoder transformer con RoPE + duration predictor con MAS + modelo acústico OT-CFM (flow matching) + vocoder Vocos 24 kHz |
| Parametros totales | 21.701.835 (~21,70 M) extremo a extremo; 8.170.185 (~8,17 M) acústicos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (entrenamiento principal); el tokenizador se describe como multilingüe con soporte hindi/inglés |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoints); salida de audio en WAV PCM a 24.000 Hz |

## Arquitectura y entrenamiento

El sistema se descompone en cuatro módulos acústicos y un vocoder. El text encoder es un transformer moderno con embeddings RoPE de 2.765.312 parámetros (~2,77 M). El predictor de duración, de 395.009 parámetros (~0,40 M), emplea Monotonic Alignment Search (MAS) para alinear texto y audio. La proyección de prior mel aporta 25.700 parámetros (~0,03 M). El campo vectorial OT-CFM, de 4.984.164 parámetros (~4,98 M), resuelve la generación acústica mediante flow matching con transporte óptimo y solucionadores ODE de 4 a 10 pasos. El vocoder Vocos a 24 kHz, cargado de forma independiente, añade 13.531.650 parámetros (~13,53 M) y convierte el mel-espectrograma en forma de onda.

El entrenamiento se realizó durante 500 épocas totales sobre 49,28 horas de voz de estudio en hindi de un único hablante, del conjunto `ViuAI/ViuAI_Hindi_TTS_50h`. El pipeline de entrenamiento usa AdamW, precisión mixta (AMP) y salvaguardas "Anti-Beep" y de NaN (`utils/audio_sanity.py`) para evitar artefactos y divergencias numéricas. No se documenta en la información disponible el uso de RLHF, DPO ni datos adicionales fuera del corpus citado.

La inferencia por defecto utiliza 48 pasos de muestreo midpoint con `cfg_scale=1.5`, `temperature=0.667`, `sway=-1.0` y un procedimiento de de-buzzing de fase cero. El script `infer.py` admite reducir los pasos (por ejemplo, a 8) y reporta métricas de latencia y RTF (real-time factor).

## Capacidades

- Síntesis de voz en hindi a partir de texto, con salida WAV PCM a 24 kHz.
- Control de duración y alineamiento monotónico texto-audio mediante MAS.
- Generación acústica por flow matching con número de pasos configurable (4 a 10 pasos ODE en el campo vectorial).
- Tokenizador descrito como multilingüe con soporte hindi e inglés en la limpieza de texto.
- Modo diagnóstico con pesos aleatorios (`--allow-random-weights`) para verificar el pipeline sin checkpoint entrenado.
- Interfaz web Gradio (`app.py`) desplegable en Hugging Face Spaces sin cambios de código.
- Scripts de entrenamiento con reanudación mid-epoch (`--resume`) y warm start solo de pesos (`--init_from`).
- Exportación de checkpoints a safetensors y publicación al Hub (`export_hf.py`).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada (ASR) ni modo de razonamiento.

## Casos de uso

- Locución de contenidos en hindi para vídeo o pódcast: el modelo sintetiza texto en hindi a 24 kHz con un único hablante de referencia, adecuado para narraciones de duración media donde no se requiere cambio de voz.
- Sistemas de aviso y megafonía en comercios o transporte: al ser un modelo de ~22 M de parámetros totales, puede ejecutarse en CPU o en dispositivos embebidos para generar mensajes pregrabados dinámicamente.
- Integración en asistentes de voz en hindi: el pipeline texto-a-WAV con RTF medible permite encadenar ASR, un LLM y este TTS en un bucle conversacional de baja latencia si se usan pocos pasos ODE.
- Accesibilidad y lectura de textos: conversión de documentos o noticias en hindi a audio para usuarios con discapacidad visual, con control de duración mediante el predictor MAS.
- Prototipado e investigación en TTS eficiente: la estructura modular (encoder RoPE, MAS, OT-CFM, Vocos) y el código de entrenamiento permiten experimentar con flow matching y alineamiento monotónico en corpus pequeños.
- Aplicaciones educativas de idiomas: generación de ejemplos de pronunciación en hindi a partir de listas de vocabulario, con la ventaja de que el modelo cabe en hardware de consumo.
- Doblaje de bajo coste de material formativo: dado que el corpus es de un único hablante, encaja en proyectos donde la voz es fija y el volumen de texto es moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona métricas operativas de inferencia (latencia y RTF reportadas por `infer.py`) y comprobaciones espectrales y numéricas durante la evaluación, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 21,70 M de parámetros totales en fp32 el peso ronda los 87 MB, y en fp16 unos 43 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de MB de VRAM libre; el modelo no requiere A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: sí, cabe holgadamente en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superior) e incluso en GPUs integradas.
- Ejecución en CPU: viable dado el tamaño del modelo; el script `infer.py` reporta latencia y RTF para medir el rendimiento en cada entorno.
- Opciones de despliegue: scripts propios (`infer.py`, `app.py` con Gradio), despliegue en Hugging Face Spaces y exportación a safetensors; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; dependen del número de pasos ODE (4 a 10 en el campo vectorial, 48 por defecto en el muestreador midpoint) y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Murli V1.0 (`ViuAI/TTS_10M`) | 21,70 M totales (8,17 M acústicos) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, código incluido |
| Piper TTS | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |
| Coqui XTTS v2 | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |
| Kokoro TTS | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificables en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría (motores TTS ligeros). Los modelos citados se incluyen como referencia de categoría, pero sus cifras no están confirmadas en las fuentes consultadas.

## Limitaciones y advertencias

- Entrenado con un único hablante en hindi: no soporta cambio de voz ni otros idiomas de forma fiable, pese a que el tokenizador se describa como multilingüe.
- Corpus de entrenamiento de 49,28 horas: puede presentar cobertura limitada de estilos, emociones y dominios léxicos.
- Riesgo de alucinación acústica y artefactos (beeps, NaN) en entradas fuera de distribución; el propio pipeline incorpora salvaguardas Anti-Beep y de NaN, lo que sugiere que el problema se ha observado durante el desarrollo.
- Licencia no declarada: no hay autorización explícita para uso comercial; es imprescindible contactar con el autor antes de desplegarlo en producción.
- Sin resultados de benchmarks ni métricas objetivas de calidad (MOS, WER) publicadas.
- El repositorio no registra descargas ni likes, y la model card mezcla hindi, inglés y castellano con fragmentos en hindi romanizado; la documentación no está consolidada.
- El vocoder Vocos se carga por separado, lo que añade una dependencia adicional al despliegue.
- La fecha de creación del repositorio (2026-11-20) y la ausencia de pipeline declarado en el Hub dificultan verificar el estado de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ViuAI/TTS_10M
- Conjunto de datos citado en la model card: `ViuAI/ViuAI_Hindi_TTS_50h` (referencia textual, sin URL verificada en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
