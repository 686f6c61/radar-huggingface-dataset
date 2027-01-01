# Saystroke/speech-models

## Resumen

Saystroke/speech-models es un repositorio agregador de copias GGUF sin modificar de modelos de reconocimiento automático del habla (ASR), pensado para inferencia local. No es un modelo propio: el autor, Saystroke, recopila conversiones GGUF realizadas por terceros (principalmente handy-computer) y las publica conservando los nombres originales y los créditos de conversión. Cada archivo incluido mantiene su licencia original, detallada en el directorio `licenses` del repositorio.

El repositorio cubre una gama amplia de ASR: desde variantes pequeñas como Canary 180M Flash o los Parakeet de 0,6B hasta modelos multilingües como Whisper Medium, Voxtral Mini 4B Realtime, Qwen3-ASR 0.6B, Cohere Transcribe 2.0 y sus variantes nano y 03-2026, Nemotron 3.5 ASR Streaming 0.6B, Parakeet Ultra y las variantes Base/Tiny de Moonshine para árabe, japonés, coreano, ucraniano, vietnamita y chino. El tamaño total del repositorio es de 94,3 GB, coherente con la acumulación de múltiples pesos en cuantización Q8_0.

Su relevancia es práctica: reúne en un único punto de descarga conversiones GGUF listas para motores de inferencia local, con hashes SHA-256 publicados para cada archivo. Sin embargo, la información disponible no documenta arquitecturas, parámetros totales, longitudes de contexto ni benchmarks, por lo que la ficha refleja únicamente los datos verificables del repositorio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio agregador de múltiples modelos ASR) |
| Parametros totales | no disponible por modelo; los nombres de archivo indican tamaños que van de 180M a 4B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única cuantización publicada) |
| Idiomas soportados | no disponible (según la model card, Moonshine Base/Tiny cubren árabe, japonés, coreano, ucraniano, vietnamita y chino; el resto no se detalla) |
| Licencia | per-model; cada archivo tiene su propia licencia en `licenses/` (incluye CC BY-NC 4.0 y CC BY-NC-SA 4.0 para Canary 1B y Granite Speech 5.0 470M TurboCTC NC) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 94,3 GB |
| Hashes SHA-256 | publicados por archivo en la model card |

Modelos incluidos (según la model card): `cohere-transcribe-2.0-Q8_0.gguf`, `cohere-transcribe-2.0-nano-Q8_0.gguf`, `parakeet-unified-en-0.6b-Q8_0.gguf`, `nemotron-3.5-asr-streaming-0.6b-Q8_0.gguf`, `canary-180m-flash-Q8_0.gguf`, `cohere-transcribe-03-2026-Q8_0.gguf`, `whisper-medium-Q8_0.gguf`, `Voxtral-Mini-4B-Realtime-2602-Q8_0.gguf`, `parakeet-ultra-Q8_0.gguf`, `parakeet-tdt-0.6b-v3-Q8_0.gguf`, `parakeet-tdt-0.6b-v2-Q8_0.gguf`, `Qwen3-ASR-0.6B-Q8_0.gguf` y `Fun-ASR-MLT-Nano-2512-Q8_0.gguf` (listado parcial: la model card queda truncada tras este último). Además se mencionan variantes Moonshine Base y Tiny y Canary 1B bajo licencias no comerciales.

## Arquitectura y entrenamiento

No disponible. El repositorio no contiene arquitecturas propias ni entrena modelos: distribuye copias GGUF sin modificar de modelos ASR desarrollados por terceros (Cohere, NVIDIA Parakeet, Moonshine AI, Qwen, Mistral Voxtral, OpenAI Whisper, entre otros). La model card indica explícitamente que Saystroke no ha realizado cambios adicionales en los pesos y que las conversiones GGUF provienen de handy-computer, con créditos y NOTICE asociados a cada archivo.

Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) para ninguno de los modelos incluidos. La única información técnica relevante es el formato GGUF con cuantización Q8_0, que permite inferencia local en CPU o GPU según el motor utilizado.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en distintos grados de tamaño y especialización según el archivo elegido.
- Modelos multilingües y por idioma: Whisper Medium (multilingüe genérico), Voxtral Mini 4B Realtime (transcripción en tiempo real, según el nombre), Qwen3-ASR 0.6B, Fun-ASR-MLT-Nano, Cohere Transcribe y variantes indicadas para árabe, japonés, coreano, ucraniano, vietnamita y chino (Moonshine Base y Tiny).
- Streaming: `nemotron-3.5-asr-streaming-0.6b` y `Voxtral-Mini-4B-Realtime-2602` apuntan a transcripción en streaming o casi en tiempo real según su nomenclatura.
- Modelos compactos: `canary-180m-flash` y los Parakeet de 0,6B, orientados a dispositivos con recursos limitados.
- No se documentan capacidades de tool calling, generación de texto libre, visión, razonamiento o agentes: son modelos ASR dedicados en formato GGUF.
- La cuantización Q8_0 permite su uso con motores compatibles con GGUF.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: elegir `whisper-medium-Q8_0.gguf` o `cohere-transcribe-2.0-Q8_0.gguf` para procesar grabaciones sin enviar audio a servicios externos, con el coste de mantener los datos en la propia máquina.
- Subtitulado de vídeo y podcasts: usar modelos multilingües como Whisper Medium o Qwen3-ASR 0.6B en un pipeline de generación de subtítulos por lotes, dado que la cuantización Q8_0 reduce el espacio en disco frente a los pesos originales.
- Asistentes de voz con baja latencia: `nemotron-3.5-asr-streaming-0.6b` y `Voxtral-Mini-4B-Realtime-2602` están orientados por nombre a transcripción en streaming, adecuados para dictado o interfaces conversacionales.
- Integración en dispositivos de borde: `canary-180m-flash` y `parakeet-unified-en-0.6b` son las opciones más pequeñas del repositorio, aptas para equipos con poca memoria o sin GPU dedicada.
- Reconocimiento de idiomas específicos: las variantes Moonshine Base y Tiny para árabe, japonés, coreano, ucraniano, vietnamita y chino cubren casos multilingües no habituales en modelos pequeños.
- Evaluación y prototipado de modelos ASR: el repositorio permite comparar varios modelos GGUF con la misma cuantización (Q8_0) en el mismo entorno de inferencia, útil para selección de modelo antes de pasar a producción.
- Uso offline en aplicaciones de escritorio: al ser archivos GGUF con hashes SHA-256 publicados, se pueden verificar y empaquetar para aplicaciones que deben funcionar sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El recuento de parámetros no está verificado y la model card advierte de no inferir tamaño de pesos ni VRAM a partir del tamaño del repositorio. Como referencia orientativa, los nombres de archivo sugieren modelos de 180M, 0,6B, 4B y un modelo "medium" (Whisper), pero los requisitos reales dependen de cada archivo y motor.
- GPU recomendadas: no disponibles. No hay indicaciones del autor sobre A100, H100, RTX 4090 u otras.
- GPU de consumo: no disponible; la cuantización Q8_0 y el hecho de ser GGUF apuntan a compatibilidad con motores locales, pero no hay datos de rendimiento ni de memoria.
- Opciones de despliegue: inferencia local mediante motores que soporten GGUF (el repositorio no especifica un motor concreto ni ofrece instrucciones de ejecución). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio agrega varios modelos ASR entre sí (Whisper, Parakeet, Moonshine, Voxtral, Qwen3-ASR, Cohere Transcribe, Canary) bajo la misma cuantización Q8_0, pero no se ofrecen datos de rendimiento que permitan una comparación cuantitativa con alternativas externas.

| Criterio | Saystroke/speech-models | Alternativas externas |
|---|---|---|
| Tipo | Repositorio agregador de GGUF ASR | Modelos ASR individuales |
| Parámetros | No documentados por archivo (nombres indican 180M-4B) | No disponible |
| Contexto | No disponible | No disponible |
| Benchmarks | No disponibles | No disponibles |
| Licencia | Per-model (varias, algunas no comerciales) | No disponible |
| Disponibilidad | Hugging Face, repositorio público | No disponible |

## Limitaciones y advertencias

- No es un modelo único, sino una colección; cualquier uso en producción exige revisar la licencia individual de cada archivo en `licenses/` y el NOTICE correspondiente.
- Varias licencias son no comerciales: Canary 1B (CC BY-NC 4.0), Granite Speech 5.0 470M TurboCTC NC (CC BY-NC-SA 4.0) y las variantes Moonshine Base/Tiny bajo Moonshine AI Community License, que exige revisar condiciones de uso, registro y atribución.
- Los pesos no han sido modificados por Saystroke; los problemas de precisión, sesgos o alucinaciones son los de los modelos originales, que no se documentan aquí.
- No hay información sobre sesgos, idiomas exactos por archivo (salvo los Moonshine mencionados), longitudes de audio soportadas ni calidad de transcripción.
- La model card visible está truncada tras `Fun-ASR-MLT-Nano-2512`, por lo que el inventario completo de archivos y licencias puede ser mayor que el listado.
- El recuento de parámetros no está verificado; no deben extraerse conclusiones de tamaño o VRAM a partir del tamaño del repositorio.
- Riesgo de alucinación en transcripción: no evaluado ni documentado para ningún modelo incluido.
- No hay garantía de mantenimiento ni de actualizaciones; el repositorio se creó y actualizó el 2027-01-01 según los metadatos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Saystroke/speech-models
- Licencias por modelo: https://huggingface.co/Saystroke/speech-models/tree/main/licenses
- Conversión GGUF de cohere-transcribe-2.0: https://huggingface.co/handy-computer/cohere-transcribe-2.0-gguf
- Conversión GGUF de cohere-transcribe-2.0-nano: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- Conversión GGUF de parakeet-unified-en-0.6b: https://huggingface.co/handy-computer/parakeet-unified-en-0.6b-gguf
- Conversión GGUF de nemotron-3.5-asr-streaming-0.6b: https://huggingface.co/handy-computer/nemotron-3.5-asr-streaming-0.6b-gguf
- Conversión GGUF de canary-180m-flash: https://huggingface.co/handy-computer/canary-180m-flash-gguf
- Conversión GGUF de cohere-transcribe-03-2026: https://huggingface.co/handy-computer/cohere-transcribe-03-2026-gguf
- Conversión GGUF de whisper-medium: https://huggingface.co/handy-computer/whisper-medium-gguf
- Conversión GGUF de Voxtral-Mini-4B-Realtime-2602: https://huggingface.co/handy-computer/Voxtral-Mini-4B-Realtime-2602-gguf
- Conversión GGUF de parakeet-ultra: https://huggingface.co/handy-computer/parakeet-ultra-gguf
- Conversión GGUF de parakeet-tdt-0.6b-v3: https://huggingface.co/handy-computer/parakeet-tdt-0.6b-v3-gguf
- Conversión GGUF de parakeet-tdt-0.6b-v2: https://huggingface.co/handy-computer/parakeet-tdt-0.6b-v2-gguf
- Conversión GGUF de Qwen3-ASR-0.6B: https://huggingface.co/handy-computer/Qwen3-ASR-0.6B-gguf
- CC BY-NC 4.0 (Canary 1B): https://creativecommons.org/licenses/by-nc/4.0/
- CC BY-NC-SA 4.0 (Granite Speech 5.0 470M TurboCTC NC): https://creativecommons.org/licenses/by-nc-sa/4.0/
