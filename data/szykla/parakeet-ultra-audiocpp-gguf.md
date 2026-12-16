# Szykla/parakeet-ultra-audiocpp-gguf

## Resumen

Parakeet Ultra GGUF para audio.cpp es una conversión cuantizada del modelo de reconocimiento automático del habla (ASR) `moondream/parakeet-ultra` al formato GGUF que carga la librería audio.cpp bajo la familia `parakeet_tdt`. El autor de la conversión es Szykla y el modelo original pertenece a Moondream, que a su vez se apoya en NVIDIA Parakeet TDT 0.6B v3. No se ha entrenado ni modificado nada: solo se han cuantizado los pesos a 8 bits (`q8_0`) y empaquetado en un único fichero de 751.244.064 bytes (aproximadamente 0,7 GB).

Se trata de un modelo de reconocimiento de voz extremadamente ligero, pensado para transcripción de audio en CPU o en hardware modesto sin necesidad de GPU, gracias al formato GGUF y a la cuantización de 8 bits. Su relevancia radica en que permite desplegar un ASR de calidad cercana al estado del arte en entornos locales, con licencia permisiva CC-BY-4.0 y compatible con el servidor de audio.cpp como reemplazo directo del GGUF de Parakeet TDT 0.6B v3.

La información disponible sobre arquitectura interna, número exacto de parámetros, contexto o idiomas no está detallada en la model card; se infiere que hereda la arquitectura Parakeet TDT de NVIDIA, pero los datos concretos se marcan como no disponibles cuando no aparecen explícitamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer), familia `parakeet_tdt` en audio.cpp; detalles internos no disponibles |
| Parámetros totales | No disponible explícitamente (el modelo base NVIDIA es de 0,6B; el GGUF ocupa 751.244.064 bytes en q8_0) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | q8_0 (8 bits) |
| Idiomas soportados | No disponibles en la model card (el modelo base NVIDIA Parakeet TDT 0.6B v3 es multilingüe; la comparación menciona húngaro, inglés y alemán) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (`parakeet-ultra-q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo es una conversión directa de `moondream/parakeet-ultra` (revisión `73175eb7aeb0d82f1e2a6b53b3aabc10a90bcd0b`) al layout GGUF que carga audio.cpp. Según la model card, `config.json` y `tokenizer.json` son idénticos byte a byte a los de `nvidia/parakeet-tdt-0.6b-v3`, y `processor_config.json` se tomó del repositorio de NVIDIA porque el repositorio de Ultra no lo incluía. La arquitectura subyacente es, por tanto, la de Parakeet TDT (Token-and-Duration Transducer) de NVIDIA, un modelo de transcripción de voz de tipo transducer.

No se realizó ningún entrenamiento ni ajuste en esta conversión: únicamente se cuantizaron los pesos a 8 bits y se empaquetaron con el conversor `audiocpp_gguf` de la release v0.9.7 de audio.cpp, usando los parámetros `--type q8_0 --family parakeet_tdt --model-spec model_specs`. La conversión es reproducible: una segunda ejecución produjo el mismo sha256 (`09d098a17d9d577df499317b788576065bbaf2a5944ec9f4ed1b2699f9cf911d`). No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio en formato que audio.cpp pueda procesar.
- Transcripción de voz leída (read speech), según las pruebas realizadas por el autor.
- Multilingüe en la práctica: la comparación del autor incluye húngaro, inglés y alemán, aunque la model card no enumera oficialmente los idiomas soportados.
- Compatible como reemplazo directo del GGUF de Parakeet TDT 0.6B v3 en un servidor audio.cpp con configuración `family: parakeet_tdt` y `task: asr`.
- Carga verificada en audio.cpp v0.9.2 y v0.9.7.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo, modo thinking ni razonamiento multi-paso.

## Casos de uso

- Transcripción local en CPU: el modelo en q8_0 ocupa unos 0,7 GB y está pensado para ejecutarse en audio.cpp sin GPU, lo que permite transcribir audio en portátiles, servidores sin acelerador o dispositivos embebidos.
- Servidor de ASR autoalojado: se puede integrar en un servidor audio.cpp con `family: parakeet_tdt` y `task: asr` para ofrecer transcripción vía API en infraestructura propia, sustituyendo al GGUF de Parakeet TDT 0.6B v3 sin cambiar la configuración.
- Subtitulado y actas de reuniones: al ser un modelo de voz leída con buen rendimiento en inglés, alemán y húngaro según las pruebas del autor, es adecuado para generar transcripciones de grabaciones de voz claras y posteriormente pasarlas a texto estructurado.
- Procesamiento por lotes de audio: el reducido tamaño del fichero y la ejecución en CPU facilitan pipelines que transcriban muchos clips en paralelo o en serie en máquinas sin GPU.
- Prototipado e investigación en ASR: al ser un GGUF ligero y reproducible, sirve para experimentar con audio.cpp, comparar cuantizaciones o validar flujos de ASR antes de pasar a modelos mayores.
- Integración en aplicaciones de accesibilidad: transcripción de voz a texto en tiempo casi real en equipos de usuario final con requisitos de privacidad, ya que la inferencia puede hacerse completamente en local.

## Benchmarks y rendimiento

El autor publica una comparación propia frente al GGUF q8_0 de Parakeet TDT 0.6B v3 de `audio-cpp/audio.cpp-gguf`, sobre clips de FLEURS dev, en CPU, un clip por frase. La tasa de error de palabras (WER) es aproximada (minúsculas, sin puntuación, números sin normalizar), por lo que ambas columnas son superiores a las cifras publicadas y solo la diferencia entre ellas es significativa.

| Idioma | Clips | v3 | Ultra |
|---|---|---|---|
| Húngaro | 100 | 17,3 % | 14,9 % |
| Inglés | 80 | 5,4 % | 4,6 % |
| Alemán | 80 | 6,1 % | 4,6 % |

La velocidad fue la misma en ambos modelos según el autor. Limitaciones declaradas de esta comparación: solo voz leída, conjuntos pequeños y una única máquina. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el fichero GGUF q8_0 ocupa 751.244.064 bytes (aproximadamente 0,7 GB), por lo que la memoria RAM necesaria es del orden de 1 GB o algo más contando buffers de audio y runtime.
- GPU recomendadas: no se especifican; el modelo está orientado a ejecución en CPU mediante audio.cpp. No hay datos de rendimiento en GPU.
- Cabe en GPU consumer: no hay datos específicos, pero por tamaño cabría en cualquier GPU con 1-2 GB de VRAM si audio.cpp lo soportara; no se documenta.
- Opciones de despliegue: audio.cpp (versiones v0.9.2 y v0.9.7 verificadas), como servidor con `family: parakeet_tdt` y `task: asr`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles; el autor solo indica que la velocidad fue la misma que la del GGUF de Parakeet TDT 0.6B v3 en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (WER aprox. en FLEURS dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet Ultra GGUF (este) | No disponible (base 0,6B) | No disponible | Húngaro 14,9 %; inglés 4,6 %; alemán 4,6 % | CC-BY-4.0 | GGUF para audio.cpp |
| Parakeet TDT 0.6B v3 GGUF (audio-cpp/audio.cpp-gguf) | 0,6B | No disponible | Húngaro 17,3 %; inglés 5,4 %; alemán 6,1 % | CC-BY-4.0 | GGUF para audio.cpp |
| NVIDIA Parakeet TDT 0.6B v3 (original) | 0,6B | No disponible | No disponible en la información proporcionada | CC-BY-4.0 | Safetensors en Hugging Face |

La comparativa se limita a los tres modelos mencionados en la model card; no se dispone de datos de otras alternativas ASR en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha evaluado con voz leída (read speech); el rendimiento en voz espontánea, ruido de fondo, acentos marcados o audio telefónico no está documentado.
- La comparación de WER es aproximada (minúsculas, sin puntuación, números sin normalizar) y se hizo sobre conjuntos pequeños y una sola máquina; no debe tomarse como una evaluación rigurosa.
- No se enumeran oficialmente los idiomas soportados; la evidencia disponible se limita a húngaro, inglés y alemán.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede inventar palabras en segmentos de silencio o audio degradado; no hay datos específicos sobre este comportamiento.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial, pero exige atribución a Moondream y NVIDIA; el autor pide crédito explícito a ambos.
- Es una conversión cuantizada a 8 bits: puede haber una ligera pérdida de precisión frente al modelo original en safetensors, aunque no se cuantifica en la model card.
- La carga solo está verificada en audio.cpp v0.9.2 y v0.9.7; versiones distintas pueden no ser compatibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.

## Enlaces

- Hugging Face del GGUF: https://huggingface.co/Szykla/parakeet-ultra-audiocpp-gguf
- Modelo base (Moondream Parakeet Ultra): https://huggingface.co/moondream/parakeet-ultra
- Modelo NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio audio.cpp: https://github.com/0xShug0/audio.cpp
- GGUF de referencia de audio.cpp: https://huggingface.co/audio-cpp/audio.cpp-gguf
