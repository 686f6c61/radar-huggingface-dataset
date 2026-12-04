# VerbalJungle/FUTO-Transformer-DE

## Resumen

FUTO-Transformer-DE es un modelo de lenguaje alemán ultraligero de aproximadamente 40 millones de parámetros, desarrollado por VerbalJungle para integrarse en el teclado FUTO Keyboard de Android. Su propósito no es la generación de texto conversacional, sino la predicción de la siguiente palabra, la autocompletación en tiempo real y la corrección ortográfica durante la escritura, todo ello de forma completamente local y sin conexión a internet. La arquitectura es de tipo LLaMA con 8 capas y un tamaño oculto de 512, con una cabeza de salida separada, y emplea un tokenizador SentencePiece-BPE compatible con FUTO de 15.008 tokens.

El modelo resuelve un problema muy concreto: ofrecer asistencia de escritura predictiva con latencia mínima en dispositivos móviles de gama baja, donde no cabe un modelo de mayor tamaño. Con variantes GGUF de entre 27 y 42 MB, resulta viable su ejecución en CPU sin aceleración hardware dedicada, con latencias declaradas de entre 5 y 10 ms por predicción. La versión 1.5 introduce mejoras notables en precisión sobre la 1.0, especialmente en autocompletado y corrección de errores tipográficos.

Es relevante en el contexto actual de IA open source porque demuestra que un modelo de 40M de parámetros, entrenado específicamente para una tarea acotada, puede superar a alternativas genéricas mucho mayores en su dominio de aplicación, con un coste computacional y de almacenamiento ínfimo. Su licencia MIT facilita la integración en aplicaciones comerciales y proyectos derivados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo LLaMA (8 capas, 512 de dimensión oculta) con cabeza de salida separada |
| Parámetros totales | 40.673.792 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF q5_k_m, q8_0, q4_k_m; también disponible F32 sin cuantizar |
| Idiomas soportados | Alemán |
| Licencia | MIT |
| Formato de pesos | GGUF (variantes cuantizadas); safetensors para los pesos originales |
| Tokenizador | SentencePiece-BPE, 15.008 tokens, `treat_whitespace_as_suffix`, byte-fallback, `split_digits` |
| Tokens especiales | `<XBU>`, `<XBC>`, `<XEC>`, `<CHAR_A>`–`<CHAR_Z>` |
| Tamaño del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo LLaMA con 8 capas y una dimensión oculta de 512, a la que se añade una cabeza de salida separada. Esta configuración, poco habitual en modelos de propósito general, está pensada para tareas de predicción de siguiente token a nivel de palabra y carácter. El tokenizador es un SentencePiece-BPE de 15.008 tokens diseñado para ser compatible con el teclado FUTO, con tratamiento del espacio como sufijo, fallback a bytes y separación de dígitos, además de tokens especiales para caracteres individuales (`<CHAR_A>`–`<CHAR_Z>`) y para el manejo de coordenadas táctiles.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona variantes específicas del modelo (`base_v1`, `inverted_space`, `xbu_char_autocorrect_v1`, `char_embed_mixing_v1`) que sugieren un entrenamiento orientado a tareas concretas de teclado: predicción de siguiente palabra, autocompletado con corrección de errores tipográficos, y mezcla de coordenadas táctiles ponderadas procedentes de la propia interfaz del teclado. La versión 1.5, según los benchmarks publicados, mejora de forma sustancial a la 1.0 en todas las métricas de precisión.

## Capacidades

- Predicción de la siguiente palabra a partir del contexto de la frase (`base_v1`, `inverted_space`).
- Autocompletado en vivo de palabras ya empezadas, tras solo unos pocos caracteres.
- Corrección de errores tipográficos, letras transpuestas y caracteres omitidos durante la escritura (`xbu_char_autocorrect_v1`).
- Procesamiento de probabilidades ponderadas de teclas procedentes de la interfaz FUTO (`char_embed_mixing_v1`).
- Restauración automática de diéresis y eszett alemanes (`ä`, `ö`, `ü`, `ß`).
- Gestión contextual de mayúsculas y minúsculas.
- Ejecución 100 % local y offline en dispositivos Android.
- No soporta swipe typing (variante `xc0_swipe_typing_v1` no incluida).
- No es un modelo conversacional ni de generación libre de texto; no se ha documentado soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Predicción de siguiente palabra en teclados Android: el modelo se integra en FUTO Keyboard y sugiere la siguiente palabra según el contexto, con latencias de 5-10 ms en CPU, lo que permite actualizar las sugerencias sin retardo perceptible mientras el usuario escribe.
- Autocompletado de palabras en tiempo real: completa palabras a partir de las primeras letras tecleadas, reduciendo el número de pulsaciones necesarias; adecuado para dispositivos de gama baja donde un modelo mayor no cabría en memoria.
- Corrección ortográfica durante la escritura: detecta y corrige letras transpuestas, caracteres omitidos y errores tipográficos comunes en alemán, integrándose directamente en el flujo de entrada del teclado.
- Restauración de caracteres especiales alemanes: recupera automáticamente `ä`, `ö`, `ü` y `ß` cuando el usuario teclea la vocal base, algo útil en teclados sin distribución alemana completa.
- Aplicaciones de accesibilidad: al ejecutarse completamente offline y con un consumo de memoria mínimo (27-42 MB), puede desplegarse en dispositivos con recursos limitados o en entornos sin conectividad, ayudando a usuarios con dificultades motoras a escribir con menos pulsaciones.
- Integración en teclados personalizados o apps de terceros: la licencia MIT y el formato GGUF permiten incorporar el modelo en proyectos propios de entrada de texto en Android, con la API de importación de modelos de FUTO o mediante llama.cpp.
- Corrección contextual de mayúsculas: ajusta el uso de mayúsculas según el contexto de la frase, útil en aplicaciones de mensajería y correo donde el usuario escribe rápido y descuida la capitalización.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjuntos curados de 165 ejemplos y conjuntos held-out):

| Modelo | Tamaño | Curado Top-1 | Curado Top-3 | Curado NW T1 | Curado XBU T1 | Held-out NW T1 / T3 | Held-out MRR | KSR @1 / @3 | Held-out XBU T1 (1T / 2T / Uml / Präf+T) | Latencia media (CPU) |
|---|---|---|---|---|---|---|---|---|---|---|
| German-v1-q5km | 29,8 MiB | 71,5 % | 80,6 % | 56,0 % | 84,4 % | 16,4 % / 26,4 % | 0,2062 | 36,1 % / 48,6 % | 72,6 % / 57,6 % / 67,9 % / 24,1 % | 7,8 ms |
| German-v1-q80 | 42,0 MiB | 70,3 % | 80,6 % | 54,7 % | 83,3 % | 16,4 % / 26,1 % | 0,2057 | 36,1 % / 49,1 % | 73,6 % / 56,6 % / 67,2 % / 25,3 % | 4,2 ms |
| German-v1.5-q5km | 29,8 MiB | 80,6 % | 87,3 % | 62,7 % | 95,6 % | 20,0 % / 31,7 % | 0,2532 | 49,8 % / 62,5 % | 81,2 % / 64,7 % / 85,5 % / 43,7 % | 10,0 ms |
| German-v1.5-q80 | 42,0 MiB | 79,4 % | 87,3 % | 60,0 % | 95,6 % | 20,7 % / 31,4 % | 0,2540 | 49,7 % / 62,6 % | 81,7 % / 65,7 % / 84,0 % / 42,5 % | 5,3 ms |

La versión 1.5 mejora a la 1.0 en todas las métricas: por ejemplo, el Top-1 curado pasa del 71,5 % al 80,6 %, y el XBU T1 curado del 84,4 % al 95,6 %. La variante q8_0 ofrece menor latencia (5,3 ms frente a 10,0 ms de q5_k_m) a costa de mayor tamaño.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está diseñado para ejecutarse en CPU. En memoria, las variantes GGUF ocupan entre 27 MB (q4_k_m) y 42 MB (q8_0), más el overhead del runtime.
- GPU recomendadas: no aplica; el modelo se ejecuta en CPU de dispositivos Android. Cualquier GPU moderna podría ejecutarlo, pero no es el caso de uso previsto.
- Cabe en cualquier dispositivo consumer: sí, en cualquier móvil Android actual e incluso en dispositivos con recursos muy limitados.
- Opciones de despliegue: FUTO Keyboard (importación de archivos GGUF desde la app), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput: latencias medias declaradas de 5,3 ms (q8_0) y 10,0 ms (q5_k_m) en CPU, adecuadas para predicción en tiempo real durante la escritura.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| FUTO-Transformer-DE | ~40M | No disponible | Alemán | MIT | GGUF, safetensors | Predicción de teclado |
| Modelos de teclado genéricos (p. ej. diccionarios n-grama) | No aplica | No aplica | Multilingüe | Variable | No aplica | Predicción estadística |
| Modelos de lenguaje pequeños de propósito general (p. ej. ~100M) | ~100M | Variable | Multilingüe | Variable | GGUF, safetensors | Generación de texto |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada. La comparación más directa es con los sistemas de predicción basados en n-gramas o diccionarios que emplean los teclados convencionales, frente a los cuales este modelo ofrece predicción contextual basada en transformer con un coste de almacenamiento similar (decenas de MB).

## Limitaciones y advertencias

- Modelo especializado exclusivamente en alemán; no soporta otros idiomas.
- No es un modelo conversacional ni de generación libre; su uso fuera de tareas de predicción y corrección de teclado no está previsto ni documentado.
- No soporta swipe typing (la variante `xc0_swipe_typing_v1` no está incluida).
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre la composición de los datos.
- Riesgo de alucinación en el sentido de sugerencias incorrectas o inapropiadas; al ser un modelo de predicción, los errores se manifiestan como sugerencias erróneas, no como texto inventado extenso.
- Longitud de contexto no documentada; probablemente limitada, adecuada solo para el contexto inmediato de escritura.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar la procedencia de los datos de entrenamiento, no documentada.
- El modelo se distribuye principalmente en GGUF; los pesos safetensors originales están en el repo, pero el formato recomendado para producción es GGUF.
- Sin datos publicados sobre robustez frente a dominios especializados (medicina, legal, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/VerbalJungle/FUTO-Transformer-DE
- Repositorio GitHub: https://github.com/VerbalJungle/FUTO-Transformer-DE
- FUTO Keyboard: https://keyboard.futo.org/
