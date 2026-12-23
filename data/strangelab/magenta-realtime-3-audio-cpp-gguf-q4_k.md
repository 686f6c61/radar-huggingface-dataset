# strangelab/Magenta-RealTime-3-audio.cpp-GGUF-Q4_K

## Resumen

Magenta RealTime 3 Q4_K para audio.cpp es una cuantización en formato GGUF del modelo google/magenta-realtime-3, publicada por el usuario strangelab. Se trata de un modelo de generación musical en tiempo real orientado a tareas de audio-a-audio, en concreto acompañamiento instrumental: a partir de una grabación de guitarra genera una línea de bajo. El paquete incluye el códec y el codificador de texto, por lo que puede ejecutarse de forma autónoma en local.

El modelo base tiene 2.582.965.736 parámetros (aproximadamente 2,58 mil millones) y esta versión cuantizada ocupa 2,46 GB en disco, lo que supone un ahorro de 1,13 GB respecto a la versión Q8_0 del proyecto audio.cpp. Está pensado para inferencia offline en Apple Silicon (probado en Apple M4 con 24 GB de memoria y backend Metal), con un pipeline de audio-a-audio y licencia CC-BY-4.0.

Su relevancia actual radica en que permite generar acompañamiento musical de forma local y sin conexión en hardware de consumo, con un coste de memoria y de cómputo reducido gracias a la cuantización Q4_K. No obstante, el propio autor advierte de que la velocidad es inferior al tiempo real en el M4 probado y de que las salidas pueden incluir sonidos percusivos no deseados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/magenta-realtime-3) |
| Parametros totales | 2.582.965.736 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (esta versión); el proyecto audio.cpp dispone también de Q8_0 |
| Idiomas soportados | no disponible (modelo de audio; admite prompts de texto en inglés en los ejemplos) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (audio.cpp) |

## Arquitectura y entrenamiento

No se proporciona información detallada sobre la arquitectura interna del modelo base google/magenta-realtime-3 en la información disponible. Se sabe que es un modelo de audio-a-audio para generación musical en tiempo real, que el paquete GGUF incluye el códec de audio y el codificador de texto, y que el pipeline declarado es audio-to-audio. El número total de parámetros es de 2.582.965.736.

Tampoco se detallan los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas específicas como decodificación especulativa o atención lineal. La cuantización Q4_K se aplicó sobre los pesos del modelo base; el autor advierte de que convertir de F16 a Q4_K en el arranque produce muestras distintas a las de la versión original, tanto en un clip de guitarra como en un prompt solo de texto.

## Capacidades

- Generación de acompañamiento musical audio-a-audio: a partir de una grabación de guitarra genera una línea de bajo estéreo.
- Control mediante prompt de texto (por ejemplo, "Warm electric bass guitar") para orientar el timbre o el rol instrumental.
- Control del rol objetivo mediante opciones de petición (`target_role=bass`) y de semilla (`seed`) para reproducibilidad.
- Salida de audio a 48 kHz; cada entrada de ocho segundos devuelve 7,96 segundos de audio (el cliente descarta el primer fotograma de 40 ms).
- Funcionamiento completamente offline en local.
- No dispone de capacidades de visión, tool calling, agentes ni razonamiento multi-paso; es un modelo especializado exclusivamente en audio.

## Casos de uso

- Acompañamiento de bajo para grabaciones de guitarra: el modelo toma un WAV de guitarra a 48 kHz y devuelve una pista de bajo estéreo que se importa como pista separada en el DAW. Es adecuado porque está entrenado específicamente para generar partes de acompañamiento a partir de audio real.
- Producción musical casera en Apple Silicon: permite generar pistas de acompañamiento sin conexión en un Mac con M4 y 24 GB de memoria, sin depender de servicios en la nube ni de GPU dedicadas.
- Prototipado rápido de arreglos: con prompts de texto como "Warm electric bass guitar" se pueden explorar variantes de timbre y rol instrumental antes de grabar la versión definitiva.
- Generación de clips instrumentales mediante ACE Music: el GGUF se integra en el servicio ACE Music 0.3.4 con un recetario JSON (`family: magenta_realtime_3`, `kind: music`, `mode: offline`, `backend: metal`) para producir clips instrumentales desde línea de comandos.
- Docencia e investigación sobre modelos generativos de audio: al ser un modelo pequeño (2,58 mil millones de parámetros) y con licencia CC-BY-4.0, es útil para estudiar generación musical condicionada por audio y texto en entornos académicos.
- Evaluación de cuantización en audio: el propio autor publica un banco de pruebas (GuitarSet) que permite comparar Q4_K frente a Q8_0 en métricas de contenido armónico y tiempo de ejecución, útil para estudiar el impacto de la cuantización en modelos de audio.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo sobre seis interpretaciones de GuitarSet (un extracto de ocho segundos por intérprete, 192 intervalos de un cuarto de segundo, proxy espectral únicamente), ejecutados en Apple M4, Metal, audio.cpp v0.9.8, en modo offline y un proceso por clip:

| Métrica | Q8_0 (stock) | Q4_K (este) |
|---|---:|---:|
| Descarga del GGUF (bytes) | 3.594.652.384 | 2.460.582.048 |
| Intervalos en el acorde (de 192) | 101 | 116 |
| Intervalos en la raíz del acorde (de 192) | 44 | 48 |
| Tiempo para seis clips, incluyendo arranque (s) | 160,40 | 118,68 |
| Audio estéreo devuelto (s) | 47,76 | 47,76 |
| Muestras con amplitud absoluta ≥ 0,9999 | 0 | 0 |

El autor indica además que ambos ficheros funcionaron más lentos que el tiempo real en el Mac probado, que Q4_K terminó antes en los seis clips y que las salidas incluyeron sonidos percusivos. La métrica de acorde es un proxy espectral que compara la frecuencia más fuerte entre 35 y 180 Hz con el acorde anotado, y se ve afectada por armónicos y notas de paso. No hay otros benchmarks publicados en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el fichero Q4_K ocupa 2,46 GB; con el códec y el codificador de texto incluidos, se ejecutó en un Apple M4 con 24 GB de memoria unificada.
- GPU recomendadas: el autor probó el backend Metal en Apple M4. No se especifican GPU NVIDIA ni AMD en la información disponible.
- Cabe en GPU de consumo: sí, al menos en Apple Silicon (M4 con 24 GB). No hay datos para tarjetas gráficas de consumo de NVIDIA o AMD.
- Opciones de despliegue: audio.cpp v0.9.8 (binario arm64 Metal para Mac) mediante `audiocpp_cli`; servicio ACE Music 0.3.4 con el motor audio.cpp y un recetario JSON. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 118,68 segundos para seis clips de ocho segundos (47,76 segundos de audio devuelto) en M4 con Metal y cuatro hilos de CPU, incluyendo el arranque de proceso. Es decir, más lento que el tiempo real en ese hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magenta RealTime 3 Q4_K (este) | 2.582.965.736 | no disponible | 116/192 intervalos en acorde; 118,68 s en seis clips (M4) | CC-BY-4.0 | GGUF para audio.cpp |
| Magenta RealTime 3 Q8_0 (audio.cpp) | 2.582.965.736 (mismo base) | no disponible | 101/192 intervalos en acorde; 160,40 s en seis clips (M4) | CC-BY-4.0 (según el proyecto audio.cpp) | GGUF para audio.cpp |
| google/magenta-realtime-3 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos sobre otros modelos comparables de generación musical audio-a-audio en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de que las salidas pueden incluir sonidos percusivos; recomienda escuchar antes de mezclar.
- La nueva parte de bajo puede sonar distinta incluso con la misma semilla.
- El rendimiento es inferior al tiempo real en el Apple M4 probado (118,68 s para 47,76 s de audio).
- La conversión de F16 a Q4_K durante el arranque produce muestras distintas a las de la versión original.
- El binario para Mac necesitó libsoxr para remuestrear grabaciones a 44,1 kHz y se detuvo sin ella; es necesario convertir las entradas a 48 kHz previamente.
- La métrica de evaluación de acordes es solo un proxy espectral y no determina qué versión suena mejor.
- El modelo es exclusivamente de audio-a-audio; no soporta texto generativo, visión, tool calling ni agentes.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; no se indican restricciones adicionales.
- La CLI requiere selección manual de fichero con `--model`; no hay detección automática.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Magenta-RealTime-3-audio.cpp-GGUF-Q4_K
- Modelo base: https://huggingface.co/google/magenta-realtime-3
- Versión Q8_0 de audio.cpp: https://huggingface.co/audio-cpp/Magenta-RealTime-3-GGUF
- Release de audio.cpp v0.9.8 para Mac arm64 Metal: https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8-mr3-acemusic
- Release de ACE Music 0.3.4: https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/tag/v0.3.4
- Documentación de audio.cpp en ACE Music: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/v0.3.4/docs/AUDIOCPP.md
- Catálogo de modelos de ACE Music: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/v0.3.4/docs/catalog/models.md
- GuitarSet 1.1.0 (dataset): https://doi.org/10.5281/zenodo.3371780
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
