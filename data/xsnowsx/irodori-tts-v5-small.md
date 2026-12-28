# xSnowsx/Irodori-TTS-v5-Small

## Resumen

Irodori-TTS-v5-Small es un modelo de síntesis de voz (text-to-speech) en japonés desarrollado por xSnowsx como ajuste fino de Aratako/Irodori-TTS-v4.1-Small. Emplea una arquitectura Rectified Flow Diffusion Transformer (RF-DiT) sobre latentes continuos, con aproximadamente 1.190 millones de parámetros en total y un tamaño de repositorio de 4,8 GB. El modelo está especializado en el idioma japonés y se distribuye bajo licencia MIT.

La propuesta diferencial de esta versión es el control fino de la locución en tres niveles: una Voice caption o audio de referencia determina el hablante; una Style caption describe la forma de hablar; y etiquetas escritas directamente en el texto controlan la entrega local y los sonidos no verbales. Todo ello en un único modelo que admite clonación de voz zero-shot, diseño de voz a partir de texto, control de estilo y continuación de una grabación existente.

Es relevante ahora porque introduce capacidades nuevas respecto a v4.1 (control por etiquetas, captions separadas de voz y estilo, continuación y generación de hasta 60 segundos por pasada) y porque integra marcado de agua de audio mediante SilentCipher, orientado a un uso responsable de la generación de voz sintética.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rectified Flow Diffusion Transformer (RF-DiT) con codificadores ModernBERT y DACVAE |
| Parametros totales | 1.187.037.745 (aproximadamente 1,19B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (generacion de hasta 60 segundos de audio por pasada; continuacion para textos mas largos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo consta de seis componentes principales: un codificador de texto basado en un backbone ModernBERT en japonés ajustado fino con un proyector aprendido; un codificador de captions con un segundo backbone ModernBERT con pesos propios, que codifica por separado la Voice caption y la Style caption con proyectores independientes; un codificador de referencia de hablante que codifica latentes de audio de referencia en parches, con soporte de hasta 120 segundos de audio de referencia combinado; un codificador de prefijo que procesa los latentes del audio precedente para la continuación; un Diffusion Transformer con bloques DiT de atención conjunta que atiende a los fotogramas objetivo y a las cinco condiciones, con Low-Rank AdaLN, half-RoPE y MLP SwiGLU; y un predictor de duración que estima la longitud de salida como suma de duraciones por token.

El audio se representa como secuencias de latentes continuos mediante el códec Aratako/Semantic-DACVAE-Japanese-32dim (32 dimensiones, 25 fotogramas por segundo), que permite reconstrucción de forma de onda a 48 kHz. Las etiquetas con alcance se añaden al vocabulario del codificador de texto como tokens de control. Según la model card, v5 se entrenó con un conjunto de datos de voz en japonés más grande y de mayor calidad que la versión anterior; la información disponible no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo integra SilentCipher para aplicar marcados de agua de audio invisibles en las salidas generadas.

## Capacidades

- Síntesis de voz en japonés de alta calidad a partir de texto, con generación de hasta 60 segundos por pasada.
- Diseño de voz (Voice Design): generación de una voz sin audio de referencia a partir de una descripción libre de la Voice caption, en japonés o inglés.
- Clonación de voz zero-shot condicionada a uno o varios clips de referencia, con hasta 120 segundos de audio de referencia combinado.
- Control de estilo global mediante Style caption (emoción, ritmo y manera de la locución), aplicable tanto a voces diseñadas como clonadas.
- Control local por etiquetas escritas en el texto: etiquetas libres como `[soft breathy giggle]` o `[calm, matter-of-fact]` y etiquetas con alcance como `<whisper>...</whisper>`, con una escala de guiado (CFG) propia para la intensidad de las etiquetas.
- Continuación de grabación: dado un audio existente y su transcripción, genera la continuación con la misma voz y condiciones de grabación.
- Sonidos no verbales y control de ritmo mediante el predictor de duración consciente de etiquetas.
- Marcado de agua de audio integrado (SilentCipher).

## Casos de uso

- Doblaje y locución de contenido en japonés: el modelo genera hasta 60 segundos de audio por pasada y permite encadenar continuaciones, lo que encaja con la producción de narraciones y vídeos. Las Style captions permiten ajustar emoción y ritmo sin reentrenar.
- Personajes de videojuego y asistente virtual: con Voice Design se define una voz propia del personaje mediante una descripción, y con etiquetas incrustadas en el diálogo se controlan susurros, risas y cambios de tono en el punto exacto del guion.
- Audiolibros y podcasts: la clonación con hasta 120 segundos de referencia permite mantener una voz estable a lo largo de capítulos, y la continuación permite retomar una grabación existente sin cortes evidentes.
- Localización de materiales formativos: el control por etiquetas facilita adaptar el ritmo de la locución a la longitud de cada segmento, útil en cursos y tutoriales.
- Prototipado de voces para investigación acústica: el diseño de voz y los parámetros separados de guiado (voz, estilo y etiquetas) permiten realizar barridos controlados sobre la variabilidad de la locución.
- Accesibilidad y lectura de contenidos: la síntesis de voz en japonés con marcado de agua resulta aplicable a sistemas de lectura de textos largos, donde el marcado invisible ayuda a detectar contenido generado.
- Producción de avisos y mensajes cortos: la inferencia de clips breves con control de estilo mediante captions simplifica la generación de identificadores y mensajes de voz coherentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamaño del repositorio es de 4,8 GB en safetensors, lo que da una referencia del orden de magnitud de los pesos (unos 1,19B de parámetros).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos alternativos en la informacion proporcionada, por lo que no es posible realizar una comparativa cuantitativa. Se indica un modelo de referencia directa:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small | 1,19B | no disponible | no disponible | MIT | Hugging Face |
| Irodori-TTS-v4.1-Small (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: propio de los modelos generativos de audio; pueden aparecer artefactos o locuciones inconsistentes con el texto, aunque la información disponible no lo cuantifica.
- Limitaciones de contexto e idioma: el modelo está orientado solo al japonés (etiqueta `ja`); la generación se limita a 60 segundos por pasada y requiere continuación para textos más largos.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial; conviene revisar asimismo las licencias de los componentes: codec Semantic-DACVAE-Japanese-32dim, backbones ModernBERT y SilentCipher.
- Restricciones de control: la voz procede de una única fuente, por lo que no se pueden combinar audio de referencia y Voice caption en la misma petición; para cambiar la locución de una voz clonada hay que combinar audio de referencia con Style caption y etiquetas. Desde v5 las etiquetas sustituyen a los emojis como tokens de control.
- Uso responsable: el marcado de agua integrado (SilentCipher) está pensado para detectar audio generado; la clonación de voz exige contar con permisos de las voces de referencia.
- Advertencias de producción: la model card no documenta procedimiento de despliegue, requisitos de hardware ni métricas de calidad; esta versión tiene 0 descargas y 0 likes en el Hub en la fecha de la información, lo que supone señales de madurez y exposición limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xSnowsx/Irodori-TTS-v5-Small
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Repositorio de código (GitHub): https://github.com/Aratako/Irodori-TTS
- Documentación de arquitectura: https://github.com/Aratako/Irodori-TTS/blob/main/docs/architecture.md
- Demo Space: https://huggingface.co/spaces/Aratako/Irodori-TTS-v5-Small-Demo
- Paper (arXiv:2612.20156): https://arxiv.org/abs/2612.20156
- SilentCipher (marcado de agua de audio): https://github.com/sony/silentcipher
- Codec de audio: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Modelo de referencia para el formato de etiquetas: https://huggingface.co/fishaudio/drama-3
