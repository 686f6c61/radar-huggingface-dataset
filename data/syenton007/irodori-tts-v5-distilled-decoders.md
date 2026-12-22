# syenton007/Irodori-TTS-v5-Distilled-Decoders

## Resumen

Irodori-TTS v5 Distilled Decoders es un experimento de destilación de decodificadores (vocoders) para el sistema de síntesis de voz Irodori-TTS v5, publicado por el usuario syenton007. El repositorio contiene cuatro variantes destiladas del decodificador original Semantic-DACVAE-Japanese-32dim (desarrollado por Aratako), que transforma latentes acústicos de 32 dimensiones en forma de onda de audio a 48 kHz. El objetivo es reducir el coste computacional del decodificador final, que en su versión original consume 54,8 GMAC por segundo de audio con 65,3 millones de parámetros.

Las cuatro variantes exploran compromisos distintos entre fidelidad y eficiencia: desde una arquitectura Vocos ligera de 5,5 millones de parámetros y 0,15 GMAC/s hasta una versión recortada del decodificador original de 57,95 millones de parámetros y 18,1 GMAC/s. El propio autor advierte de que ninguna de las cuatro alcanza la calidad del decodificador original, y recomienda usar la alternativa de DeNA (Semantic-DACVAE-Japanese-32dim-Distilled-Decoder) si se busca un uso real en producción.

El modelo está orientado exclusivamente al idioma japonés, se distribuye bajo licencia MIT y su relevancia radica como referencia técnica para quien investigue destilación de vocoders y compromisos calidad-coste en decodificación de audio neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vocos (variantes 1 y 2), híbrida DACVAE+Vocos (variante 3), DACVAE recortada (variante 4) |
| Parametros totales | 5,5 M (`1-vocos`); 12,01 M (`2-vocos2`); 58,81 M (`3-headswap`); 57,95 M (`4-slim`); 65,31 M (decodificador original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre latentes de audio) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro decodificadores que convierten latentes de audio de 32 dimensiones en forma de onda a 48 kHz. La variante `1-vocos` es una arquitectura Vocos que realiza la mayor parte del cálculo a 25 tramas por segundo (0,15 GMAC/s, 5,5 M de parámetros). `2-vocos2` mejora el diseño Vocos calculando a 100 tramas por segundo e incorporando una pérdida de fase (1,06 GMAC/s, 12,01 M). `3-headswap` mantiene la primera etapa del decodificador DACVAE original y sustituye el resto por una arquitectura Vocos (6,8 GMAC/s, 58,81 M). `4-slim` adelgaza las etapas 2 a 4 del decodificador original sin emplear Vocos (18,1 GMAC/s, 57,95 M).

El entrenamiento se realizó destilando el decodificador original Semantic-DACVAE-Japanese-32dim. Los datos proceden de hacer leer a Irodori-TTS-v5-Small-MF seis obras de Natsume Sōseki de Aozora Bunko (Botchan, Sanshirō, Kokoro, Sorekara, Yume Jūya y Kusamakura), unas 3,6 horas en total, generando pares de latente y onda de salida del decodificador original. No se emplearon grabaciones humanas. La validación se hizo con "Wagahai wa Neko de Aru". Las voces se sintetizaron sin audio de referencia, variando la voz en cada frase. El entrenamiento se ejecutó en la GPU de un MacBook Pro con chip M1 Pro y 16 GB de memoria.

## Capacidades

- Decodificación de latentes acústicos de 32 dimensiones a forma de onda de audio a 48 kHz.
- Integración con el códec `DACVAECodec` de Irodori-TTS mediante la sustitución de `decode_latent`.
- Cuatro variantes con distintos compromisos entre calidad y coste computacional.
- Operación en CPU y GPU (el ejemplo de uso ejecuta en CPU).
- No dispone de generación de texto, razonamiento, código, visión ni tool calling: es un componente de audio, no un modelo de lenguaje.
- No soporta agentes ni razonamiento multi-paso.
- Soporte multilingüe limitado al japonés.

## Casos de uso

- Investigación en destilación de vocoders: las cuatro variantes permiten comparar arquitecturas (Vocos, híbrida, recortada) frente a un decodificador DACVAE de referencia con métricas objetivas (error mel) y subjetivas.
- Prototipado de TTS en hardware limitado: `1-vocos` (0,15 GMAC/s, 5,5 M de parámetros) permite experimentar con el pipeline de Irodori-TTS en equipos sin GPU dedicada, aunque con calidad degradada.
- Evaluación de compromisos calidad-coste: `2-vocos2` (1,47 dB de error mel, 1,06 GMAC/s) y `3-headswap` (1,64 dB, 6,8 GMAC/s) sirven para estudiar la curva calidad/computación en decodificación de audio.
- Integración en el pipeline de Irodori-TTS como decodificador alternativo para pruebas de concepto, sustituyendo `decode_latent` en `DACVAECodec`.
- Referencia para entrenamiento de decodificadores con datos sintéticos: el repositorio documenta un flujo completo (síntesis con v5-Small-MF, pares latente-onda, validación con texto no visto) reproducible en hardware de consumo.
- Benchmarking de vocoders: los ficheros de audio de muestra permiten comparar subjetivamente las cuatro variantes frente al decodificador original y frente a la alternativa de DeNA `w768-48k`.

## Benchmarks y rendimiento

| Variante | Parámetros | Cómputo (GMAC/s de audio) | Error mel (0,25 h de lectura no vista) | Puntuación subjetiva del autor (original = 10) |
|---|---:|---:|---:|---:|
| Decodificador original (DACVAE) | 65,31 M | 54,8 | — | 10 |
| `1-vocos` | 5,5 M | 0,15 | 3,31 dB | 0 |
| `2-vocos2` | 12,01 M | 1,06 | 1,47 dB | ~5 |
| `3-headswap` | 58,81 M | 6,8 | 1,64 dB | ~5 |
| `4-slim` | 57,95 M | 18,1 | 2,15 dB | ~5 |

El error mel se midió frente a la salida del decodificador original sobre 0,25 horas de lectura no usada en entrenamiento. El autor indica que un error mel menor no garantiza mejor calidad percibida. La puntuación subjetiva se obtuvo escuchando voces no vistas en entrenamiento. `1-vocos` produce una señal aproximadamente 15 dB más baja que el original (sin normalizar volumen) y genera voces robóticas que no reproducen el tono.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el rango de parámetros (5,5 M a 58,81 M) implica requisitos muy bajos, del orden de decenas a cientos de MB en fp32.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en la GPU integrada de un M1 Pro con 16 GB de memoria unificada.
- Cabe en GPU de consumo: sí, todas las variantes son aptas para GPUs de consumo e incluso CPU; el ejemplo de la model card ejecuta en CPU.
- Opciones de despliegue: PyTorch con `safetensors` y `huggingface_hub`; se integra en Irodori-TTS mediante `DACVAECodec.decode_latent`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un vocoder).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Cómputo (GMAC/s) | Error mel | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Semantic-DACVAE-Japanese-32dim (original) | 65,31 M | 54,8 | — | MIT | Hugging Face (Aratako) |
| Semantic-DACVAE-Japanese-32dim-Distilled-Decoder (DeNA) | No disponible | No disponible | No disponible | No disponible | Hugging Face (dena-ai) |
| `1-vocos` | 5,5 M | 0,15 | 3,31 dB | MIT | Hugging Face (syenton007) |
| `2-vocos2` | 12,01 M | 1,06 | 1,47 dB | MIT | Hugging Face (syenton007) |
| `3-headswap` | 58,81 M | 6,8 | 1,64 dB | MIT | Hugging Face (syenton007) |
| `4-slim` | 57,95 M | 18,1 | 2,15 dB | MIT | Hugging Face (syenton007) |

El autor recomienda explícitamente el decodificador destilado de DeNA frente a estas cuatro variantes para uso real, ya que ninguna alcanza la calidad del original. No se dispone de métricas de DeNA en la información proporcionada.

## Limitaciones y advertencias

- Calidad inferior al decodificador original en las cuatro variantes, según el propio autor.
- `1-vocos` no reproduce el tono de voz y genera un timbre robótico; además su salida es unos 15 dB más baja que la del original.
- Entrenado únicamente con latentes de Irodori-TTS-v5-Small-MF; no se ha verificado con v5-Small ni con otros modelos.
- Los datos de entrenamiento son principalmente lectura tranquila; con voces agudas o enérgicas la diferencia frente al original puede aumentar.
- Solo japonés.
- Riesgo de uso indebido: el autor prohíbe imitar o suplantar la voz de personas reales sin consentimiento y generar audio engañoso o desinformación.
- Licencia MIT, pero el modelo base Semantic-DACVAE-Japanese-32dim es MIT y su origen facebook/dacvae-watermarked es Apache 2.0; conviene revisar el fichero `LICENSE` para cumplir todas las condiciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación externa.
- Sin datos publicados de latencia, throughput ni requisitos de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/syenton007/Irodori-TTS-v5-Distilled-Decoders
- Repositorio Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- Modelo base Semantic-DACVAE-Japanese-32dim: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Alternativa recomendada por el autor (DeNA): https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder
- Muestras de audio: https://huggingface.co/syenton007/Irodori-TTS-v5-Distilled-Decoders/tree/main/samples
