# OzanMhrc/turkish-diacritics-restorer

## Resumen

`turkish-diacritics-restorer` es un modelo de restauración de diacríticos para turco desarrollado por OzanMhrc. Su función es convertir texto escrito en ASCII (sin caracteres turcos) a su forma correcta con diacríticos: `cok guzel bir gun` pasa a `çok güzel bir gün`. El modelo no genera texto nuevo: para cada una de las letras candidatas `c g i o s u C G I O S U` decide si debe transformarse en `ç ğ ı ö ş ü Ç Ğ İ Ö Ş Ü`, y copia el resto de caracteres sin modificar. Esta restricción estructural elimina por completo el riesgo de alucinación textual.

Se trata de una CNN a nivel de carácter entrenada desde cero, con 1.540.801 parámetros (aproximadamente 1,5 millones), lo que la sitúa en un orden de magnitud muy inferior al de los modelos generativos habituales. El artefacto ONNX ocupa 6,2 MB y está pensado para ejecutarse en CPU o directamente en el navegador, sin necesidad de GPU.

El modelo resulta relevante para el procesado de texto turco en entornos donde la entrada llega sin diacríticos: teclados ASCII, datos heredados, mensajes de redes sociales o pipelines de normalización. Frente al enfoque clásico de diccionario de formas más frecuentes, mejora la precisión en palabras ambiguas y, frente a alternativas neuronales como ByT5-small, ofrece una precisión comparable o superior con un coste computacional muy inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN a nivel de carácter (character-level), entrenada desde cero |
| Parametros totales | 1.540.801 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el artefacto distribuido es ONNX de 6,2 MB) |
| Idiomas soportados | turco (tr) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo es una red convolucional a nivel de carácter que opera sobre una ventana local de caracteres y emite, para cada posición correspondiente a una letra candidata, una decisión de transformación. No es un transformer ni un modelo generativo: no produce tokens nuevos, sino que aplica una clasificación por carácter sobre un alfabeto restringido de doce letras candidatas. Esta naturaleza determinista del mapeo es la que garantiza que el texto no pueda sufrir inserciones, omisiones o reescrituras ajenas a la tarea.

El entrenamiento se realizó sobre aproximadamente 600.000 frases en turco, según se desprende de la comparación con la línea base de diccionario descrita en la model card. Los conjuntos de evaluación declarados son artículos reservados de Wikipedia en turco (configuración `20231101.tr`) y el conjunto WMT24++ turco (configuración `en-tr_TR`), este último empleado como prueba fuera de dominio. No se detallan en la información disponible la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO, algo esperable por otra parte en un modelo de esta naturaleza y tamaño.

## Capacidades

- Restauración de diacríticos turcos en texto ASCII: convierte `c g i o s u C G I O S U` en `ç ğ ı ö ş ü Ç Ğ İ Ö Ş Ü` según el contexto.
- Preservación íntegra del resto del texto: los caracteres no candidatos se copian sin modificar, lo que impide la generación de contenido nuevo.
- Procesamiento a nivel de carácter, independiente de la tokenización: funciona con cualquier cadena de texto, incluidas palabras fuera de vocabulario.
- Ejecución en CPU y en navegador mediante el artefacto ONNX de 6,2 MB.
- Capacidad de procesar texto fuera de dominio (redes sociales, literatura, noticias, transcripciones de voz) con una precisión declarada del 97,52 % en palabras ambiguas sobre WMT24++.
- No dispone de tool calling, function calling, razonamiento multi-paso, modo thinking, visión ni audio; su alcance es exclusivamente la normalización ortográfica del turco.

## Casos de uso

- Normalización de datos heredados: limpiar corpus turcos almacenados en ASCII antes de indexarlos o entrenar otros modelos, usando el restaurador como paso previo de preprocesado.
- Procesado de entradas de teclado sin caracteres turcos: en formularios, chats o APIs donde el usuario escribe sin diacríticos, el modelo restaura la forma correcta antes de almacenar o mostrar el texto.
- Enriquecimiento de mensajes de redes sociales: los textos informales suelen prescindir de diacríticos; el modelo los recupera para análisis de sentimiento, moderación o búsqueda, con buen rendimiento fuera de dominio según los datos de WMT24++.
- Búsqueda y recuperación de información: normalizar las consultas y los documentos a una forma con diacríticos mejora la coincidencia en motores de búsqueda sobre corpus turcos.
- Accesibilidad y corrección ortográfica: asistir a hablantes que escriben en ASCII ofreciendo la forma correcta de las palabras ambiguas, con una precisión del 98,22 % en palabras ambiguas sobre Wikipedia.
- Despliegue en el navegador o en el edge: al ejecutarse como ONNX de 6,2 MB en CPU, puede integrarse en aplicaciones web o dispositivos sin GPU para normalizar texto en tiempo real.
- Preprocesado para pipelines de traducción automática: restaurar diacríticos en el lado turco antes de alimentar un sistema de traducción o de evaluación, reduciendo el ruido ortográfico.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo. La precisión de palabras ambiguas se mide sobre palabras que contienen al menos una letra candidata; la precisión de letras se calcula sobre esas letras candidatas.

**Wikipedia turca, artículos reservados (en dominio, 5.000 frases)**

| Sistema | Precisión palabras ambiguas | Precisión palabras | Precisión letras | Precisión frases | Velocidad (caracteres/s, CPU) |
|---|---|---|---|---|---|
| identidad (sin cambios) | 51,35 % | 60,94 % | 67,31 % | 0,0 % | 26.557.932 |
| diccionario (forma más frecuente) | 96,77 % | 97,41 % | 97,93 % | 74,1 % | 4.710.475 |
| este modelo (ONNX, CPU) | 98,22 % | 98,57 % | 99,06 % | 84,9 % | 38.422 |

**WMT24++ turco (redes sociales, literatura, noticias, voz; fuera de dominio, 915 frases)**

| Sistema | Precisión palabras ambiguas | Precisión palabras | Precisión letras | Precisión frases | Velocidad (caracteres/s, CPU) |
|---|---|---|---|---|---|
| identidad (sin cambios) | 48,70 % | 57,82 % | 64,46 % | 0,0 % | 23.609.773 |
| diccionario (forma más frecuente) | 93,23 % | 94,43 % | 94,77 % | 32,9 % | 5.758.405 |
| este modelo (ONNX, CPU) | 97,52 % | 97,96 % | 98,64 % | 65,2 % | 42.573 |

**Comparación directa con bite-the-byte/byt5-small-deASCIIfy-TR** (ByT5-small con LoRA, aproximadamente 300 M de parámetros; primeras 400 frases de cada conjunto por su lentitud en CPU):

| Conjunto | Este modelo (palabras ambiguas) | ByT5-small (palabras ambiguas) | Ventaja de velocidad |
|---|---|---|---|
| Wikipedia | 98,05 % | 97,01 % | 80× más rápido |
| WMT24++ | 98,58 % | 98,57 % | 81× más rápido |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para inferencia en CPU. El artefacto ONNX ocupa 6,2 MB y el modelo tiene 1.540.801 parámetros.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. No se han publicado requisitos de GPU en la información disponible.
- GPU de consumo: no necesita ninguna; cabe en cualquier entorno, incluido el navegador.
- Opciones de despliegue: ONNX Runtime (CPU o navegador), y pesos safetensors para integración en frameworks de clasificación de tokens. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: aproximadamente 38.000 a 42.000 caracteres por segundo en la misma CPU de portátil empleada en las mediciones del autor, según los conjuntos de evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Precisión palabras ambiguas (wiki / WMT24++) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turkish-diacritics-restorer (este modelo) | 1,54 M | CNN a nivel de carácter, ONNX | 98,22 % / 97,52 % | CC BY-SA 4.0 | Hugging Face, Space de demo |
| bite-the-byte/byt5-small-deASCIIfy-TR | ~300 M | ByT5-small con LoRA | 97,01 % / 98,57 % (primeras 400 frases) | no disponible en la información | Hugging Face |
| Diccionario de forma más frecuente (línea base) | no aplica | Estadístico | 96,77 % / 93,23 % | no aplica | Implementación propia |

## Limitaciones y advertencias

- Solo cubre el turco; no es aplicable a otros idiomas ni a tareas de generación, razonamiento o código.
- Solo decide sobre doce letras candidatas; cualquier otro error ortográfico del texto de entrada permanece intacto.
- Puede equivocarse en palabras ambiguas: en el ejemplo de la model card confunde `Su` con `Şu` en un título, lo que ilustra que el contexto local no siempre basta para desambiguar.
- La precisión de frases completas es del 84,9 % en dominio y del 65,2 % fuera de dominio, de modo que en textos largos es probable encontrar algún error puntual.
- La licencia CC BY-SA 4.0 impone atribución y compartir igual; conviene revisar las implicaciones para uso comercial y para obras derivadas antes de integrarlo en producción.
- No se han publicado análisis de sesgos ni evaluaciones de robustez más allá de los conjuntos citados.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OzanMhrc/turkish-diacritics-restorer
- Demo en el navegador (Space): https://huggingface.co/spaces/OzanMhrc/turkish-diacritics-restorer
- Modelo comparable ByT5-small deASCIIfy-TR: https://huggingface.co/bite-the-byte/byt5-small-deASCIIfy-TR
- Dataset Wikipedia turca: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset WMT24++: https://huggingface.co/datasets/google/wmt24pp
