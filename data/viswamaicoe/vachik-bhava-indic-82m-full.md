# viswamaicoe/vachik-bhava-indic-82M-full

## Resumen

Vachik Bhava Indic 82M full es un modelo de síntesis de voz (text-to-speech) derivado por fine-tuning de hexgrad/Kokoro-82M, publicado por el autor viswamaicoe bajo la serie Vachik (Bhava, भाव, "expresión"). Resuelve la generación de voz natural en siete lenguas indias —telugu, kannada, malayalam, tamil, hindi, marathi y bengalí— además de inglés indio, un hueco tradicionalmente mal cubierto por los modelos TTS multilingües de gran tamaño. Con 81.777.868 parámetros y un repositorio de 0,3 GB, está pensado para despliegues ligeros en CPU.

La innovación principal es el vector de estilo aprendido ("bhava"): cada una de las 21 voces y estilos incluye una representación de expresividad que modula la prosodia. Esta versión "full" conserva los pesos en float32 con el layout estándar de Kokoro-82M y la normalización de pesos plegada, mientras que la red de prosodia se entrenó con cuantización de 4 bits en el bucle y se almacena con esos valores, de modo que la ruta de sonido queda sin cuantizar. Frente a la variante de 42 MB, obtiene puntuaciones ligeramente mejores (CER en hindi de 1,15 % frente a 1,37 %).

Es relevante ahora porque demuestra que un modelo de 82M puede cubrir ocho idiomas con calidad de voz aceptable (MOS predicho entre 3,65 y 4,18) a un coste computacional mínimo: factor de tiempo real de 0,33 sobre 8 hilos de CPU. La licencia CC-BY-SA-4.0 y la disponibilidad en safetensors lo hacen apto para experimentación e integración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (StyleTTS2 con red de prosodia y decodificador; pesos con weight norm plegada) |
| Parámetros totales | 81.777.868 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | float32 (pesos completos); red de prosodia almacenada con valores entrenados en 4 bits; existe variante de 42 MB empaquetada a 4 bits |
| Idiomas soportados | telugu (te), kannada (kn), malayalam (ml), tamil (ta), hindi (hi), marathi (mr), bengalí (bn), inglés indio (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Kokoro-82M, basada en StyleTTS2: un codificador de texto, un módulo de prosodia condicionado por un vector de estilo y un decodificador que genera la forma de onda. El autor indica que la red de prosodia se entrenó con cuantización de 4 bits en el bucle y se guarda con esos valores entrenados, lo que preserva el timing y la melodía idénticos a la variante de 42 MB, mientras que la ruta acústica de sonido permanece sin cuantizar. Los pesos se distribuyen en float32 de 32 bits con la normalización de pesos plegada en el layout estándar.

El fine-tuning se realizó sobre datos de las siete lenguas indias y de inglés indio, con 21 voces y estilos que incluyen variantes masculinas y femeninas, estilos de centro de llamadas (`te_ccF`) y estilos de agente (`app_agent_f`, `app_agent_m`). No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona que la variante de 42 MB se obtiene empaquetando los pesos a 4 bits y que esta versión completa "puntúa ligeramente mejor".

## Capacidades

- Síntesis de voz (text-to-speech) en telugu, kannada, malayalam, tamil, hindi, marathi, bengalí e inglés indio.
- 21 voces y estilos predefinidos, con variantes masculinas y femeninas por idioma.
- Estilos específicos de dominio: centro de llamadas (`te_ccF`) y agente conversacional (`app_agent_f`, `app_agent_m`).
- Vector de estilo aprendido ("bhava") que transporta la expresión de cada voz.
- Inglés indio con reglas fonéticas indias (voz `en_alpha_f`).
- Generación de audio de forma local sin dependencia de servicios externos.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento textual: es un modelo exclusivamente TTS.

## Casos de uso

- Atención al cliente automatizada en India: el modelo puede sintetizar respuestas en hindi, telugu, tamil y bengalí dentro de un pipeline IVR, con voces de estilo centro de llamadas (`te_ccF`) diseñadas para ese contexto y una latencia baja (RTF 0,33 en CPU) que permite respuestas casi en tiempo real.
- Audiolibros y contenido educativo multilingüe: con 21 voces y estilos se pueden narrar materiales en siete lenguas indias desde un único modelo de 0,3 GB, sin infraestructura GPU.
- Asistentes de voz para aplicaciones móviles: las voces `app_agent_f` y `app_agent_m` en inglés indio están pensadas para interfaces de agente, y el tamaño reducido permite embeber el modelo en dispositivos con recursos limitados.
- Accesibilidad: lectura en voz alta de textos para usuarios con discapacidad visual en lenguas indias donde los TTS comerciales son escasos o caros.
- Doblaje y localización de vídeo: generar pistas de voz en varias lenguas indias a partir de un guion, con estilos masculinos y femeninos por idioma.
- Pruebas de regresión de pipelines de audio: al ser determinista y ligero, sirve como modelo de referencia para validar sistemas de ASR (los CER reportados se midieron con IndicConformer-600M) y de evaluación de calidad (UTMOS22).
- Investigación en TTS multilingüe de bajo coste: punto de partida para fine-tuning en lenguas indias adicionales gracias a la licencia CC-BY-SA-4.0 y al formato safetensors.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre frases de centro de llamadas no vistas:

| Dataset | Métrica | Valor |
|---|---|---|
| Hindi, 30 frases de centro de llamadas no vistas | CER % (IndicConformer-600M) | 1,15 |
| Hindi, 30 frases de centro de llamadas no vistas | MOS predicho (UTMOS22) | 3,81 |
| Telugu, 30 frases de centro de llamadas no vistas | CER % (IndicConformer-600M) | 0,43 |
| Telugu, 30 frases de centro de llamadas no vistas | MOS predicho (UTMOS22) | 3,65 |
| Inglés indio, 50 frases retenidas, voz `en_ta_f` | WER % (Whisper large-v3) | 3,4 |
| Inglés indio, 50 frases retenidas, voz `en_ta_f` | MOS predicho (UTMOS22) | 4,18 |

El autor indica además que en inglés indio el WER se sitúa en el rango 3,1–4,2 % y el MOS predicho en 3,73–4,18. El MOS es una predicción de UTMOS22 (escala 1–5), no una prueba de escucha humana.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (81,8M de parámetros); la variante de 42 MB ocupa menos de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060 y GPUs integradas.
- Cabe en cualquier GPU de consumo e incluso en CPU: el autor reporta un factor de tiempo real de 0,33 sobre 8 hilos de CPU, idéntico a la variante de 42 MB.
- Opciones de despliegue: el repositorio no documenta integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS); el código de inferencia es el mismo que el de la variante de 42 MB.
- Latencia y throughput: RTF 0,33 en CPU de 8 hilos, lo que equivale a generar un segundo de audio en aproximadamente 0,33 segundos de cómputo.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vachik Bhava Indic 82M full | 81,8M | 7 lenguas indias + inglés indio | no disponible | CC-BY-SA-4.0 | Hugging Face |
| hexgrad/Kokoro-82M (modelo base) | 82M | principalmente inglés | no disponible | no disponible en la información | Hugging Face |
| Vachik Bhava Indic 82M (variante 42 MB) | 81,8M (4 bits) | 7 lenguas indias + inglés indio | no disponible | CC-BY-SA-4.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Los resultados de CER, WER y MOS son declarados por el autor y no están verificados; el MOS es una predicción automática (UTMOS22), no una prueba de escucha subjetiva.
- El conjunto de evaluación es pequeño (30 frases en hindi y telugu, 50 en inglés indio) y de dominio específico (centro de llamadas), por lo que la generalización a otros dominios no está demostrada.
- Riesgo de alucinación acústica: como todo TTS, puede producir pronunciaciones incorrectas en palabras fuera del vocabulario de entrenamiento, especialmente en lenguas con escrituras complejas.
- Solo cubre ocho idiomas; no soporta otras lenguas indias ni variantes dialectales no incluidas.
- La licencia CC-BY-SA-4.0 obliga a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario.
- La red de prosodia almacenada con valores de 4 bits implica que la expresividad está limitada a los estilos entrenados; no se documenta capacidad de clonación de voz.
- No se detalla la composición del dataset de entrenamiento, lo que impide evaluar sesgos de género, acento o registro.
- No se especifican requisitos de contexto ni límites de longitud de texto de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M-full
- Variante de 42 MB: https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio de muestras de audio: https://huggingface.co/viswamaicoe/vachik-tts-sample
