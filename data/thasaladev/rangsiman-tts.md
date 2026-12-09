# thasaladev/rangsiman-tts

## Resumen

Rangsiman TTS es un ajuste fino (fine-tune) en tailandés del modelo Supertone/supertonic-3, un sistema de síntesis de voz (text-to-speech) diseñado para ejecutarse en dispositivo mediante ONNX. Lo desarrolla el usuario thasaladev y su objetivo es dotar a un modelo TTS ligero y ya existente de una capacidad sólida de lectura en tailandés, un idioma con dificultades específicas por su sistema tonal y su escritura sin separación de palabras. La relevancia actual radica en que permite síntesis de voz tailandesa de calidad aceptable en CPU, sin GPU, con un tamaño de repositorio de 0,1 GB.

El modelo conserva la arquitectura, las entradas/salidas y el runtime originales de Supertonic-3, de modo que el paquete estándar `supertonic` puede cargarlo sin modificaciones. La innovación principal es la incorporación de un front-end G2P (grafema a fonema) que convierte el texto tailandés en fonemas con tonos, mapeados a puntos de código no usados de la tabla de caracteres original, evitando así cambiar el grafo ONNX. Ofrece diez voces tailandesas con nombre propio y mantiene los idiomas originales del modelo base.

La licencia es openrail, pero la model card restringe explícitamente el uso a fines no comerciales, lo que condiciona su adopción en producción. El modelo se publicó en diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni interacciones en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neuronal basada en Supertonic-3 (campos vectoriales con latentes de 144 canales, codificador de texto, predictor de duración y vocoder congelado); exportada a ONNX |
| Parámetros totales | no disponible (el ajuste fino entrena 14,8 M de parámetros en la etapa B, pero no se indica el total del modelo) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (modelo liberado y evaluado en int8); otros tipos no disponibles |
| Idiomas soportados | tailandés (th), inglés (en), coreano (ko), vietnamita (vi) |
| Licencia | openrail (con restricción de uso no comercial según la model card) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo parte de Supertonic-3, un TTS neuronal on-device con vocoder y espacio latente de voz congelados durante el ajuste. El entrenamiento se organizó en cuatro etapas: la etapa A ajusta las filas de embedding de caracteres tailandeses y el estilo del hablante; la etapa B entrena el codificador de texto, el predictor de duración y las capas de atención y normalización del campo vectorial (14,8 M de parámetros); la etapa C mezcla datos de tres fuentes (TSync2, 4,1 h de un único hablante de estudio; Porjai central, 21,7 h de origen colaborativo; y latentes de ensayo de 1,5 h generados por Supertonic-3 con sus diez voces predefinidas para preservarlas); y la etapa D entrena el front-end G2P.

La etapa D es la innovación técnica más destacable: el texto tailandés se convierte a IPA con FastThaiG2P (PyThaiTTS, Apache-2.0) y se descompone en 50 unidades (21 consonantes iniciales, 3 oclusivas finales, 21 vocales y 5 tonos), cada una mapeada a un punto de código libre de la tabla de caracteres de Supertonic-3. Así, el grafo ONNX y el runtime permanecen intactos. El entrenamiento continuó 5.000 pasos sobre la misma mezcla de datos; frente a la entrada por letras, la precisión tonal subió de 0,38 a 0,57 y el CER bajó aproximadamente un 20 %. Los objetivos de entrenamiento son latentes de 144 canales calculados con el codificador de voz comunitario de Supertonic.

## Capacidades

- Síntesis de voz en tailandés a partir de texto con normalización de números y abreviaturas, segmentación en frases y conversión a fonemas con tonos.
- Diez voces tailandesas con nombre: mali, fah, dao, pim, nam (femeninas) y tawan, khun, krit, nont, chai (masculinas), más dos estilos aprendidos (TH1 del corpus TSync2 y TH2 del corpus Porjai).
- Conservación de los idiomas originales del modelo base: inglés, coreano y vietnamita, que se procesan igual que en Supertonic-3.
- Ejecución en CPU sin GPU, con un factor de tiempo real de 0,062 (0,19 s por frase en Apple M4 Pro).
- Integración con el paquete estándar `supertonic` y con la clase propia `RangsimanTTS`, que acepta `lang="th"`.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectura de textos tailandeses en aplicaciones de accesibilidad: el modelo convierte artículos o documentos en audio con voces naturales y velocidad ajustada (`speed=1.0`), adecuado para lectores de pantalla en dispositivos sin GPU.
- Asistentes de voz para atención al cliente en tailandés: con diez voces y una latencia de 0,19 s por frase en CPU, puede integrarse en sistemas de respuesta interactiva por voz (IVR) de bajo coste.
- Audiolibros y contenido educativo: la variedad de voces masculinas y femeninas permite narrar materiales didácticos o literarios en tailandés con una inteligibilidad media de CER 0,075.
- Localización de contenidos multilingües: al mantener inglés, coreano y vietnamita, un mismo motor puede generar audio para productos destinados a varios mercados del sudeste asiático.
- Prototipado de interfaces de voz en investigación: su tamaño reducido (0,1 GB) y su formato ONNX facilitan desplegarlo en entornos de experimentación y en dispositivos de borde.
- Generación de avisos y anuncios automatizados: la normalización de números y abreviaturas permite leer precios, fechas y direcciones (por ejemplo, «ราคา 1,250 บาท») de forma correcta en sistemas de megafonía o notificaciones.
- Evaluación comparativa de front-ends G2P: el código y los scripts de prueba de tonos publicados permiten reproducir y ampliar los experimentos sobre precisión tonal en tailandés.

## Benchmarks y rendimiento

Resultados de inteligibilidad en tailandés del modelo int8 liberado, con el runtime estándar `supertonic` a `speed=1.0`, 20 frases de prueba y semilla 0 (CER, menor es mejor):

| Voz | CER |
|---|---|
| mali (F1) | 0,066 |
| fah (F2) | 0,056 |
| dao (F3) | 0,163 |
| pim (F4) | 0,060 |
| nam (F5) | 0,061 |
| tawan (M1) | 0,054 |
| khun (M2) | 0,070 |
| krit (M3) | 0,073 |
| nont (M4) | 0,070 |
| chai (M5) | 0,074 |
| Media | 0,075 |

Datos adicionales publicados en la model card:

| Métrica | Valor |
|---|---|
| CER con entrada por letras (modelo anterior) | 0,112 |
| CER de Supertonic-3 original con escritura tailandesa | 0,88 |
| CER del mejor front-end de romanización sin entrenamiento | 0,36–0,39 |
| Precisión tonal (verificaciones sobre contorno F0) | 0,57 (frente a 0,38 con letras) |
| Retención de inglés (3 frases, voz tawan) | CER 0,00 |
| Velocidad en CPU (Apple M4 Pro) | 0,19 s por frase; factor de tiempo real 0,062 |
| Comparación con MakHam TTS (Kokoro-82M + G2P tailandés) | CER 0,034; MakHam es más inteligible, pero Rangsiman es más pequeño (≈100 MB frente a 325 MB) y unas 2 veces más rápido en CPU |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para inferencia en CPU y su tamaño en disco es de aproximadamente 100 MB.
- GPU recomendadas: no se especifican; al ser ONNX on-device, no requiere GPU dedicada.
- Cabe en cualquier equipo de consumo: se ejecuta en CPU (medido en Apple M4 Pro) y, por su tamaño, en dispositivos de borde.
- Opciones de despliegue: paquete `supertonic` (runtime original) y la clase `RangsimanTTS` incluida en el repositorio; requiere `pythainlp` y `pythaitts` para el front-end tailandés.
- Latencia y throughput: 0,19 s por frase en CPU con factor de tiempo real 0,062; no se publican datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER tailandés | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rangsiman TTS | no disponible (repo ≈100 MB) | no aplica | 0,075 (media, 10 voces) | openrail, solo no comercial | Hugging Face, ONNX |
| MakHam TTS (PyThaiNLP) | 82 M (Kokoro-82M) | no aplica | 0,034 | no disponible en la información | Hugging Face, 325 MB |
| Supertonic-3 original | no disponible | no aplica | 0,88 con escritura tailandesa | no disponible en la información | Hugging Face, base del modelo |

Rangsiman es menos inteligible que MakHam en tailandés, pero es más pequeño, unas dos veces más rápido en CPU, ofrece diez voces y conserva los idiomas adicionales de Supertonic-3. Frente al Supertonic-3 sin ajustar, la mejora en tailandés es muy significativa.

## Limitaciones y advertencias

- La licencia openrail viene acompañada en la model card de una restricción explícita de uso no comercial; verificar los términos antes de cualquier despliegue productivo.
- La voz dao (F3) es claramente la más débil en tailandés (CER 0,163); se recomiendan tawan, fah, pim, nam y mali.
- El tono bajo es el más problemático (precisión 0,32), y la precisión tonal global es solo del 0,57, lo que puede producir errores de significado en tailandés.
- El modelo no acepta letras tailandesas en bruto con el runtime estándar: es necesario usar `RangsimanTTS` con `lang="th"` o convertir previamente a fonemas; de lo contrario, la entrada no es la prevista.
- La velocidad debe fijarse en 1.0 para tailandés; el valor por defecto de 1.05 del runtime es demasiado rápido y eleva el CER.
- No hay datos publicados sobre sesgos, alucinaciones (poco aplicable a TTS) ni rendimiento en dominios distintos de los corpus de entrenamiento (TSync2 y Porjai).
- El modelo tiene cero descargas y cero interacciones, por lo que no existe validación comunitaria independiente.
- No se dispone de información sobre el comportamiento en GPU ni sobre cuantizaciones distintas de int8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thasaladev/rangsiman-tts
- Página del proyecto: https://thasala-dev.github.io/rangsiman-tts
- Repositorio de código: https://github.com/thasala-dev/rangsiman-tts
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Dataset de entrenamiento: https://huggingface.co/datasets/CMKL/Porjai-Thai-voice-dataset-central
- MakHam TTS (comparativa): https://huggingface.co/pythainlp/MakHamTTS
