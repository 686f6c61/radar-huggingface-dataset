# rsxdalv/vocos-mel-24khz-safetensors

## Resumen

Vocos-mel-24khz-safetensors es una conversión de formato del vocoder neuronal Vocos, publicado originalmente por Charactr Inc. (ahora Gemelo AI) bajo licencia MIT. El modelo original, `charactr/vocos-mel-24khz`, transforma espectrogramas mel de 24 kHz en formas de onda de audio, actuando como la etapa final de un pipeline de síntesis de voz (TTS). Esta versión, mantenida por rsxdalv, simplemente convierte los pesos de `pytorch_model.bin` a `model.safetensors` sin reentrenar ni modificar ningún tensor, lo que elimina la dependencia de `pickle` y mejora la seguridad al cargar el modelo.

Vocos es relevante porque cierra la brecha entre los vocoders de dominio temporal y los basados en Fourier: en lugar de predecir muestras de audio directamente, predice coeficientes de la transformada de Fourier de tiempo corto (STFT) y aplica una iSTFT para reconstruir la señal. Esto permite una síntesis de alta calidad con un coste computacional muy inferior al de los vocoders autoregresivos o de difusión, lo que lo hace idóneo para despliegue en tiempo real.

El modelo tiene 13,58 millones de parámetros y un tamaño de repositorio de 0,1 GB, lo que lo sitúa en la categoría de modelos ligeros aptos para CPU y GPU de consumo. No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling; su única función es la conversión mel-espectrograma a audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vocoder neuronal basado en Fourier (predice coeficientes STFT y aplica iSTFT); backbone ConvNeXt |
| Parametros totales | 13.584.998 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (independiente del idioma; depende del modelo TTS que genere el mel) |
| Licencia | MIT (Copyright (c) 2023 Charactr Inc.) |
| Formato de pesos | safetensors (`model.safetensors`), convertido desde `pytorch_model.bin` |
| Frecuencia de muestreo | 24 kHz (según nombre del modelo) |
| Entrada | espectrograma mel de 24 kHz |
| Salida | forma de onda de audio a 24 kHz |

## Arquitectura y entrenamiento

Vocos emplea una arquitectura que opera en el dominio de la frecuencia. El modelo recibe un espectrograma mel y predice los coeficientes complejos de la STFT, que después se convierten en audio mediante una iSTFT. El backbone es una red ConvNeXt adaptada, con bloques convolucionales y activaciones GELU, que procesa la representación mel de forma eficiente. Esta aproximación evita la generación secuencial de muestras y reduce drásticamente la latencia frente a vocoders autoregresivos como WaveNet o HiFi-GAN en configuraciones de alta fidelidad.

El entrenamiento del modelo original se describe en el paper "Vocos: Closing the gap between time-domain and Fourier-based neural vocoders" (arXiv:2306.00814). No se dispone en la información proporcionada del número exacto de tokens, horas de audio ni composición del dataset de entrenamiento. Esta versión concreta no ha sido reentrenada: la model card indica que cada tensor se verificó bit-idéntico al original tras la conversión, y que `config.yaml` se copió sin modificaciones.

## Capacidades

- Síntesis de audio a partir de espectrogramas mel de 24 kHz (vocoder).
- Reconstrucción de forma de onda de alta fidelidad mediante predicción de coeficientes STFT e iSTFT.
- Integración como etapa final en pipelines de TTS (texto a voz).
- Compatible con cargadores que prefieren safetensors y recurren a `pytorch_model.bin` como fallback (por ejemplo, `tts_webui_extension.vocos`).
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües propias (la lengua depende del TTS que produce el mel).
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz en tiempo real: al predecir coeficientes STFT en lugar de muestras, el modelo permite generar audio a 24 kHz con baja latencia, adecuado para asistentes conversacionales y lectura de texto en vivo.
- Integración en pipelines TTS de código abierto: se usa como vocoder final tras un modelo acústico (por ejemplo, VITS, FastSpeech o modelos basados en difusión) que produce espectrogramas mel, completando la cadena texto-a-audio.
- Clonación de voz y TTS personalizado: combinado con modelos de embedding de hablante, permite generar audio con la identidad vocal deseada a partir del mel correspondiente.
- Sistemas de accesibilidad: lectura de pantalla y narración automática de documentos con calidad de audio superior a vocoders clásicos, en entornos con recursos limitados.
- Doblaje y producción de contenido: generación de pistas de voz para vídeos, audiolibros y pódcast donde se requiere audio a 24 kHz y el coste computacional debe ser contenido.
- Despliegue en CPU o GPU de consumo: con 13,58 M de parámetros y 0,1 GB, puede ejecutarse en portátiles y servidores modestos, lo que facilita prototipos y demos sin infraestructura dedicada.
- Investigación en vocoders: sirve como referencia reproducible en formato safetensors para comparar arquitecturas basadas en Fourier frente a las de dominio temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta conversión no incluye métricas (MOS, PESQ, RTF) ni comparaciones numéricas; solo indica que los pesos son bit-idénticos al modelo original `charactr/vocos-mel-24khz`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (13,58 M de parámetros ≈ 54 MB de pesos, más buffers de activación y la iSTFT); en la práctica, menos de 0,5 GB con overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 4090, A100, H100 y también en GPUs integradas.
- Cabe en GPU de consumo: sí, en todas las GPU modernas (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: carga directa con `safetensors` + PyTorch; integración vía `tts_webui_extension.vocos`; el código original de Vocos (github.com/gemelo-ai/vocos) admite inferencia en CPU y GPU. No se documentan soportes específicos para vLLM, llama.cpp, Ollama ni TGI (no aplican a un vocoder).
- Latencia y throughput estimados: no disponible en la información proporcionada; el paper original reporta ventajas de velocidad frente a vocoders de dominio temporal, pero no se incluyen cifras concretas en esta ficha.

## Comparativa con modelos similares

| Modelo | Parámetros | Frecuencia | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vocos-mel-24khz-safetensors (este) | 13,58 M | 24 kHz | Fourier (STFT) + iSTFT | MIT | Hugging Face (safetensors) |
| charactr/vocos-mel-24khz (original) | 13,58 M | 24 kHz | Fourier (STFT) + iSTFT | MIT | Hugging Face (pytorch_model.bin) |
| HiFi-GAN (referencia) | variable (≈13-14 M en V1) | 22,05 kHz | Dominio temporal (GAN) | MIT / otras | Múltiples repositorios |
| WaveNet (referencia) | variable (mayor) | variable | Autoregresivo temporal | variable | Investigación |

No se dispone de datos de rendimiento comparativo (MOS, PESQ, RTF) en la información proporcionada para establecer una comparación numérica rigurosa. La comparativa se limita a parámetros, frecuencia y enfoque arquitectónico.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no responde preguntas ni soporta tool calling; cualquier uso en ese sentido es un error de categoría.
- Depende de un espectrograma mel de entrada: la calidad del audio final está acotada por la calidad del modelo acústico que genere el mel.
- No se documentan sesgos específicos, pero al ser un vocoder puede heredar sesgos acústicos del dataset de entrenamiento original (no detallado en la información disponible).
- Riesgo de artefactos y alucinaciones acústicas: como todo vocoder neuronal, puede introducir ruido, zumbidos o artefactos en regiones espectrales mal condicionadas.
- Limitación de frecuencia: entrenado para 24 kHz; no está pensado para 44,1 kHz o 48 kHz sin reentrenamiento.
- Licencia MIT: permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de copyright de Charactr Inc.
- Esta conversión no ha sido reentrenada ni validada con métricas de audio; la única garantía es la identidad bit a bit de los tensores respecto al original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/rsxdalv/vocos-mel-24khz-safetensors
- Modelo original: https://huggingface.co/charactr/vocos-mel-24khz
- Código original: https://github.com/gemelo-ai/vocos
- Paper: https://arxiv.org/abs/2306.00814
- Cargador que prefiere este repo: https://github.com/rsxdalv/tts_webui_extension.vocos
