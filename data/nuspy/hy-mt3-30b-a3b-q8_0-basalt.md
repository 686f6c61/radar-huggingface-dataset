# nuspy/Hy-MT3-30B-A3B-Q8_0-Basalt

## Resumen

Hy-MT3-30B-A3B-Q8_0-Basalt es una cuantización a Q8_0 del modelo de traducción Hy-MT3-30B-A3B de Tencent, empaquetada en el formato propietario Basalt (versión 2) por el usuario nuspy. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 30.000 millones de parámetros totales y 3.000 millones activos por token, diseñado específicamente para traducción automática en 102 idiomas, de los cuales la ficha declara 12 (inglés, italiano, húngaro, alemán, francés, español, portugués, chino, japonés, coreano, ruso y árabe).

El empaquetado conserva los pesos originales de Tencent en BF16 convertidos a Q8_0 en todas las matrices de pesos (expertos enrutados y compartidos, proyecciones de atención, MLP denso de la primera capa y cabeza de salida), manteniendo el embedding en BF16 y las normas, el router y su sesgo de corrección en F32. El archivo ocupa 30,0 GiB (32.234.837.326 bytes) y está pensado para ejecutarse en GPU NVIDIA Blackwell (serie RTX 50) con unos 30 GiB de RAM, ya que los expertos enrutados (28 GiB) residen en RAM y la tarjeta mantiene copias de tantos como le permita su memoria (114 de 128 expertos por capa en una tarjeta de 32 GB).

Su relevancia radica en que ofrece una alternativa de inferencia local para un modelo de traducción multilingüe de gran escala, con verificación de identidad greedy frente a la ejecución BF16 original en transformers y velocidades de decodificación de 74 a 77 tokens/s en una RTX 5090 a 600 W. No obstante, requiere una build de Basalt con soporte para la arquitectura `hyv3`, que aún no está en una release pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención grouped-query, normas q/k por cabeza, primera capa densa, expertos con enrutamiento sigmoide y un experto compartido (arquitectura `hyv3`) |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q8_0 (pesos), BF16 (embedding), F32 (normas, router y sesgo de corrección) |
| Idiomas soportados | 102 idiomas según el modelo base; la ficha declara 12: en, it, hu, de, fr, es, pt, zh, ja, ko, ru, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`, versión 2), archivo de 30,0 GiB |

## Arquitectura y entrenamiento

El modelo base Hy-MT3-30B-A3B emplea una arquitectura MoE con 30B parámetros totales y 3B activos por token. La arquitectura `hyv3` que requiere Basalt se caracteriza por atención grouped-query con normas q/k por cabeza, una primera capa densa, expertos enrutados mediante función sigmoide y un experto compartido adicional. La cuantización Q8_0 se aplica de forma uniforme a todas las matrices de pesos (expertos enrutados y compartidos, proyecciones de atención, MLP denso de la primera capa y cabeza de salida), mientras que el embedding permanece en BF16 y los componentes de normalización y enrutamiento en F32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del empaquetado indica explícitamente que los pesos son los de Tencent sin modificaciones más allá de la cuantización, y que no se han medido perplejidad ni divergencia KL frente al modelo BF16 original.

## Capacidades

- Traducción automática multilingüe en 102 idiomas (12 declarados en la ficha): inglés, italiano, húngaro, alemán, francés, español, portugués, chino, japonés, coreano, ruso y árabe.
- Traducción bidireccional entre los idiomas soportados, verificada en inglés-italiano, italiano-inglés, inglés-húngaro, italiano-húngaro y húngaro-italiano.
- Soporte de prompts específicos para terminología, estilo, delimitadores y datos estructurados, según la model card del modelo original.
- Generación de texto con instrucciones vía API compatible con OpenAI (`/v1/chat/completions`).
- Muestreo configurado con temperatura 0.7, top-p 1.0, sin top-k ni penalización de repetición, hasta 4.096 tokens.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Traducción de documentación técnica multilingüe: el modelo puede traducir manuales y guías entre los 12 idiomas declarados usando los prompts de terminología y estilo de Tencent, lo que permite mantener consistencia terminológica en corpus técnicos.
- Localización de contenido web y aplicaciones: integrado en un servidor con API compatible con OpenAI, puede traducir cadenas de interfaz y contenido dinámico en tiempo real con una latencia de decodificación de 74-77 tokens/s en RTX 5090.
- Traducción de correos y comunicaciones empresariales: el ejemplo de la model card (traducción de un correo sobre una reunión reprogramada) ilustra el uso para comunicaciones multi-idioma con instrucciones de formato estricto ("solo el resultado traducido").
- Procesamiento de datos estructurados: la model card menciona prompts para datos estructurados, lo que permite traducir contenido tabular o con delimitadores preservando la estructura.
- Atención al cliente multilingüe: el modelo puede gestionar traducciones de conversaciones en los idiomas soportados, aunque no se documentan capacidades de diálogo multi-turno ni de tool calling.
- Traducción de artículos y contenido editorial: con hasta 4.096 tokens de salida y prompts de estilo, es adecuado para traducir textos largos entre pares de idiomas como inglés-húngaro o italiano-inglés, verificados en la model card.
- Investigación en traducción automática: al ser una cuantización Q8_0 con identidad greedy verificada frente al BF16, sirve como banco de pruebas para estudiar el impacto de la cuantización en calidad de traducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han medido perplejidad, divergencia KL ni puntuaciones de traducción (FLORES, WMT) para este empaquetado, y que las cifras de la model card de Tencent corresponden al modelo BF16, no a esta cuantización.

Los únicos datos de rendimiento disponibles son:

| Metrica | Valor |
|---|---|
| Identidad greedy vs. BF16 (transformers, CPU) | 84 tokens generados idénticos en 3 prompts (49, 59 y 982 tokens de prompt) |
| Velocidad de decodificación (RTX 5090, 600 W, 1 petición) | 74-77 tokens/s en prompts cortos; 66 tokens/s a 982 posiciones |
| Lectura de prompt de 982 tokens | 3,1 s |

## Requisitos de hardware

- VRAM/RAM: aproximadamente 30 GiB de RAM; los expertos enrutados (28 GiB) residen en RAM y la GPU mantiene copias de tantos expertos como quepan (114 de 128 por capa en una tarjeta de 32 GB).
- GPU recomendadas: NVIDIA Blackwell (serie RTX 50), según la model card. Se ha probado en RTX 5090 a 600 W.
- Compatibilidad con GPU consumer: sí, en RTX 5090 (32 GB) con 30 GiB de RAM del sistema; no se documenta compatibilidad con otras GPU consumer.
- Opciones de despliegue: servidor Basalt (`basalt serve`) con API compatible con OpenAI (`/v1/chat/completions`). Requiere una build de Basalt con la arquitectura `hyv3`, que no está en una release pública (se usó una build Basalt-Plus).
- Latencia y throughput: 74-77 tokens/s de decodificación en prompts cortos, 66 tokens/s a 982 posiciones, 3,1 s para leer un prompt de 982 tokens (RTX 5090, 600 W, una petición).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. El modelo base es Tencent Hy-MT3-30B-A3B (BF16), del que esta ficha es una cuantización Q8_0 en formato Basalt; la única comparación documentada es la identidad greedy de 84 tokens frente a la ejecución BF16 en transformers. No se conocen alternativas comparables con datos verificables en la información disponible.

## Limitaciones y advertencias

- Requiere una build de Basalt con soporte para la arquitectura `hyv3`, que no está incluida en ninguna release pública; el empaquetado se convirtió y ejecutó con una build Basalt-Plus.
- Requiere GPU NVIDIA Blackwell (serie RTX 50) y unos 30 GiB de RAM; no se documenta funcionamiento en otras GPU.
- No se han medido perplejidad, divergencia KL ni puntuaciones de traducción (FLORES, WMT) para esta cuantización; la calidad de traducción tras Q8_0 no está cuantificada.
- La verificación de identidad greedy se limita a 84 tokens en 3 prompts, lo que la model card describe explícitamente como "no es una medida de calidad".
- La ficha declara 12 idiomas, aunque el modelo base soporta 102; no se detalla el rendimiento en los idiomas no listados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni diálogo multi-turno, por lo que no se recomienda su uso en esos escenarios sin validación previa.
- Riesgo de alucinación y sesgos: no se proporciona información específica en la documentación disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base de Tencent y del formato Basalt (jesdga95).
- El archivo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 20 de diciembre de 2026; es un empaquetado reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/nuspy/Hy-MT3-30B-A3B-Q8_0-Basalt
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Repositorio de Basalt: https://github.com/jesdga95/basalt
