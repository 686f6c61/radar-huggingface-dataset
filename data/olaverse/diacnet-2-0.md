# olaverse/diacnet-2.0

## Resumen

diacnet-2.0 es un modelo de restauración de diacríticos, marcas tonales y vocales árabes (tashkeel) desarrollado por Olaverse. Se trata de un encoder-decoder a nivel de byte afinado a partir de google/byt5-base, con 582 millones de parámetros, que resuelve un problema muy concreto: texto escrito sin acentos ni marcas (lo habitual en redes sociales, mensajes y muchos corpus digitales) puede recuperar su forma diacritizada correcta en once idiomas desde un único modelo.

El modelo cubre yoruba, igbo, hausa, vietnamita, polaco, turco, portugués, español, francés, italiano y árabe, además de un modo de autodetección de idioma. Frente a su predecesor diacnet-1.1, reduce la tasa de error en yoruba de 0,174 a 0,070 (2,5 veces menor) y añade diacritización completa del árabe clásico con una tasa de error de diacríticos (DER) de 0,095.

Su relevancia actual radica en que combina cobertura multilingüe amplia con una innovación práctica de producción: un helper de alineación que garantiza que el texto de entrada nunca se modifica, tomando únicamente las marcas del modelo. Esto lo hace apto para pipelines donde la integridad del texto original es un requisito estricto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ByT5-base: encoder-decoder byte-level, 18 capas de encoder + 6 de decoder, d_model 1536, 12 cabezas |
| Parámetros totales | 581.653.248 (582M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | aproximadamente 300 caracteres por llamada; el helper divide textos más largos |
| Tipos de cuantización | no disponible (pesos publicados en fp32 safetensors); se menciona bf16 para GPU y float32 para CPU |
| Idiomas soportados | yo, ig, ha, vi, pl, tr, pt, es, fr, it, ar (más modo `<auto>`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (2,3 GB en fp32; repo de 3,5 GB) |

## Arquitectura y entrenamiento

diacnet-2.0 parte de google/byt5-base, un transformer encoder-decoder que opera a nivel de byte en lugar de tokens de subpalabra. Esta elección es especialmente adecuada para diacríticos: los caracteres combinantes (marcas tonales del yoruba, signos diacríticos del vietnamita, vocales árabes) se representan de forma nativa sin depender de la cobertura del vocabulario del tokenizador. La arquitectura conserva las 18 capas de encoder y 6 de decoder de ByT5-base con d_model 1536 y 12 cabezas de atención.

El entrenamiento se realizó sobre los datasets olaverse/diacnet-1.1-train y olaverse/diacbench. La model card no detalla el número exacto de tokens ni la composición completa del dataset, ni especifica si hubo fases de RLHF o DPO. La innovación técnica destacable no está en la arquitectura sino en el postprocesado: el helper de alineación basado en difflib compara la secuencia de letras de entrada y salida y transfiere únicamente las marcas a las letras originales, de modo que la conformidad de la salida con el texto de entrada es del 100 % por construcción. Además, el modelo admite pistas de significado mediante la sintaxis `[g: palabra=significado]`, que eleva la precisión en palabras ambiguas del vietnamita de 0,63 a 0,90, y conserva las marcas ya presentes en la entrada (99,9-100 %).

## Capacidades

- Restauración de diacríticos y marcas tonales en once idiomas desde un único modelo de 582M.
- Diacritización completa del árabe clásico mediante la etiqueta `<ara>` y modo sin terminaciones de caso con `<ara-nocase>`.
- Autodetección de idioma con `<auto>`, con una tasa de error a 0,0005 de la etiqueta explícita.
- Pistas de significado para desambiguar palabras cuyas marcas dependen del sentido (`[g: palabra=significado]`).
- Entrada parcial: mantiene las marcas ya presentes en el texto y completa el resto.
- Alineación de salida que preserva íntegramente las letras del texto de entrada.
- Corrección de erratas en la salida en bruto (sin alineación), si se desea ese comportamiento.
- Procesamiento por fragmentos para textos largos mediante el helper de troceado a 300 caracteres.
- Soporte de generación con beam search y decodificación estándar de transformers; no se documenta tool calling ni modo de razonamiento extendido.

## Casos de uso

- Normalización de corpus lingüísticos: restaurar diacríticos en textos de redes sociales, foros o transcripciones antes de usarlos para entrenar modelos de lengua, garantizando que las letras originales no cambien gracias a la alineación.
- Subtitulado y transcripción automática: pipelines de ASR que producen texto sin acentos pueden pasar la salida por diacnet-2.0 para obtener subtítulos correctamente acentuados en vietnamita, turco o español.
- Publicación editorial y corrección: revisión de textos en yoruba, igbo o hausa donde la omisión de marcas tonales cambia el significado de las palabras; el modelo las restaura sin alterar el contenido léxico.
- Procesamiento de textos árabes históricos o religiosos: diacritización de manuscritos o corpus clásicos sin tashkeel, con el modo `<ara-nocase>` para contextos donde las terminaciones de caso no son relevantes.
- Búsqueda y recuperación de información: indexar documentos con su forma diacritizada para mejorar la coincidencia en buscadores y sistemas de recuperación que distinguen palabras acentuadas.
- Localización y control de calidad: verificación automática de que las traducciones o los textos generados conservan los diacríticos correctos en lenguas con marcas tonales o acentos obligatorios.
- Enriquecimiento de datasets para TTS: preparar texto de entrada correctamente diacritizado para síntesis de voz en yoruba, vietnamita o árabe, donde la prosodia depende de las marcas.

## Benchmarks y rendimiento

| Métrica | diacnet-2.0 | Referencia |
|---|---|---|
| Tasa de error yoruba | 0,070 | diacnet-1.1: 0,174 |
| Frases yoruba exactamente correctas | 12 % | diacnet-1.1: 0,8 % |
| DER árabe clásico (`<ara>`) | 0,095 | no disponible |
| DER árabe sin terminaciones de caso (`<ara-nocase>`) | 0,072 | no disponible |
| Precisión palabras ambiguas vietnamita con pistas | 0,90 | 0,63 sin pistas |
| Desviación con `<auto>` frente a etiqueta explícita | ≤ 0,0005 | no disponible |
| Conservación de marcas ya presentes en la entrada | 99,9-100 % | no disponible |

La model card indica que diacnet-2.0 es el diacritizador de Olaverse más preciso en 8 de 10 idiomas frente a diactag-2.0 (yoruba, hausa, polaco, turco, portugués, español, francés e italiano), aunque no se publican las cifras concretas de esa comparación.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB en bf16 para los pesos, más memoria de activaciones; en la práctica cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 y H100 son válidas. En CPU funciona en float32 con latencia mayor.
- Cabe en GPU consumer: sí, en todas las GPU consumer recientes (GTX 1650 en adelante con 4 GB o más).
- Opciones de despliegue: transformers con AutoModelForSeq2SeqLM, text-generation-inference (el modelo declara endpoints compatibles), y servicio gestionado mediante la API de Olaverse (`POST /v1/diacritize`).
- Latencia y throughput: no se publican cifras concretas; la model card recomienda agrupar entradas de longitud similar con `padding="longest"` y ejecutar en GPU en bf16 para mejorar el rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| diacnet-2.0 | 582M | 11 (+ auto) | ~300 caracteres por llamada | apache-2.0 | Alineación que preserva el texto; árabe completo |
| diacnet-1.1 | no disponible | no disponible | no disponible | no disponible | Predecesor; error yoruba 0,174 |
| diactag-2.0 | no disponible | no disponible | no disponible | no disponible | Alternativa de Olaverse; peor en 8 de 10 idiomas según la model card |
| google/byt5-base | 582M | multilingüe por bytes | no disponible | apache-2.0 | Modelo base sin afinado para diacríticos |

No se dispone de datos de benchmarks ni especificaciones completas de diacnet-1.1 y diactag-2.0 en la información proporcionada.

## Limitaciones y advertencias

- Ventana de aproximadamente 300 caracteres por llamada; los textos más largos requieren troceado, lo que puede introducir inconsistencias en los límites entre fragmentos.
- La model card no documenta sesgos lingüísticos específicos ni evaluación de equidad entre variedades dialectales.
- Riesgo de alucinación limitado por la tarea, pero la salida en bruto puede corregir erratas o alterar letras; para producción se recomienda usar siempre el helper de alineación.
- La cobertura se limita a los once idiomas declarados; otros idiomas con diacríticos no están soportados.
- No se detallan los volúmenes ni la composición del dataset de entrenamiento, lo que dificulta evaluar la representatividad de las variedades dialectales.
- Licencia apache-2.0, que permite uso comercial con atribución; conviene revisar los términos de la API gestionada de Olaverse si se usa el servicio en lugar de los pesos.
- El modo `<ara-nocase>` omite las terminaciones de caso, adecuado para texto moderno pero no para reproducción filológica exacta del árabe clásico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/diacnet-2.0
- Modelo base: https://huggingface.co/google/byt5-base
- Predecesor: https://huggingface.co/olaverse/diacnet-1.1
- Alternativa de Olaverse: https://huggingface.co/olaverse/diactag-2.0
- Dataset de entrenamiento: https://huggingface.co/datasets/olaverse/diacnet-1.1-train
- Benchmark: https://huggingface.co/datasets/olaverse/diacbench
- Consola de desarrollador: https://console.olaverselab.com
- Documentación de la API: https://docs.olaverselab.com/api/diacritics/
