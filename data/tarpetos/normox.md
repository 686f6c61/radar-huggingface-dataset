# tarpetos/normox

## Resumen

Normox es un modelo de normalización de texto orientado a la síntesis de voz (text-to-speech, TTS), desarrollado por el usuario de Hugging Face tarpetos. Su función es convertir a palabras, de forma gramaticalmente correcta para la frase, elementos que los motores TTS no saben pronunciar: números, símbolos, unidades, fechas, números romanos y abreviaturas. El modelo se distribuye como un conjunto de modelos pequeños, uno por idioma, de aproximadamente 2,5 millones de parámetros y 2,5 MB cada uno, almacenados en carpetas nombradas con el código ISO del idioma.

Normox cubre más de 60 idiomas, aunque el autor señala que en árabe, asamés, baskir, euskera, bielorruso, bengalí, bosnio, búlgaro, birmano, cantonés, catalán, chino, croata, danés, neerlandés, estonio, finés, gallego, georgiano, griego, guyaratí, hebreo, hindi, húngaro, islandés, indonesio, japonés, canarés, kazajo, jemer, coreano, lao, letón, lituano, macedonio, malayo, malabar, maltés, maratí, mongol, nepalí, noruego, odia, persa, punyabí, rumano, serbio, eslovaco, esloveno, suajili, sueco, tagalo, tamil, telugu, tailandés, urdu, uzbeko, vietnamita y galés basta con el programa y las tablas, sin necesidad de modelo neuronal. El repositorio ocupa 0,1 GB y se publica bajo licencia MIT.

Es relevante porque la normalización de texto es una etapa crítica y a menudo descuidada en pipelines TTS: un fallo al expandir "15/3" o "10:30" produce audio incorrecto aunque el modelo acústico sea bueno. La propuesta de Normox es ligera (2,5 MB por idioma) y desplegable en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo neuronal por idioma; el autor no detalla la arquitectura) |
| Parametros totales | ~2,5 millones por idioma |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | más de 60 (ar, as, ba, be, bg, bn, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fr, gl, gu, he, hi, hr, hu, id, is, it, ja, ka, kk, km, kn, ko, lo, lt, lv, mk, ml, mn, mr, ms, mt, my, ne, nl, no, or, pa, pl, pt, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, uz, vi, yue, zh) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio ocupa 0,1 GB) |

## Arquitectura y entrenamiento

El autor describe Normox como un modelo pequeño de 2,5 millones de parámetros y 2,5 MB por idioma, con una carpeta por código de idioma. No se especifica en la información disponible si se trata de un transformer, una red recurrente o una arquitectura híbrida, ni se detallan hiperparámetros, número de capas o dimensión de embeddings.

Los datasets citados en la model card son HuggingFaceFW/fineweb y HuggingFaceFW/fineweb-2, lo que sugiere que el entrenamiento se basó en corpus web multilingües de gran escala. No se indica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. El autor menciona que para un subconjunto amplio de idiomas no se necesita modelo neuronal y basta con el programa y las tablas de normalización, lo que indica un enfoque híbrido entre reglas y modelo.

## Capacidades

- Normalización de números cardinales y ordinales a palabras en el contexto de la frase.
- Expansión de fechas (por ejemplo, "15/3" a "el quince de marzo") y horas ("10:30" a "las diez y media").
- Conversión de números romanos a palabras ("Henry VIII" a "Henry the eighth").
- Expansión de abreviaturas y tratamientos ("Dr." a "Doctor", "Sr." a "Señor").
- Expansión de unidades y símbolos monetarios ("5 km" a "cinco kilómetros", "200 r.s." a "doscientos riales saudíes").
- Normalización sensible al contexto gramatical: el mismo número puede leerse de forma distinta según la frase (por ejemplo, "1er" en francés como "premier").
- Cobertura multilingüe de más de 60 idiomas, con modelos independientes por idioma.
- Integración previa a motores TTS para mejorar la pronunciación.
- No se documentan capacidades de generación de texto libre, razonamiento, código, tool calling ni agentes.

## Casos de uso

- Preprocesado en pipelines TTS: insertar Normox antes del modelo acústico para que frases con fechas, horas y unidades se pronuncien correctamente, evitando errores de lectura en asistentes de voz y audiolibros.
- Sistemas de atención al cliente por voz: normalizar direcciones, importes y plazos en respuestas generadas dinámicamente antes de sintetizarlas, con especial utilidad en entornos multilingües.
- Lectura automática de noticias y documentos: convertir cifras, porcentajes y años en texto hablado para servicios de accesibilidad y locución automatizada.
- Navegación y avisos en vehículo: expandir "salida 15 a las 10:30" o "200 m" a palabras para que el sintetizador embarcado los pronuncie con la forma adecuada al idioma del conductor.
- Localización de contenidos: aplicar el modelo del idioma destino antes de generar audio localizado, manteniendo coherencia en la expansión de unidades y formatos de fecha.
- Despliegue en dispositivos con recursos limitados: al ocupar 2,5 MB por idioma, puede ejecutarse en Raspberry Pi, altavoces inteligentes o móviles sin GPU, integrándose en cadenas TTS locales.
- Normalización previa en sistemas de lectura de pantalla: convertir abreviaturas y símbolos en texto legible por voz para usuarios con discapacidad visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en la mayoría de configuraciones; el modelo por idioma ocupa 2,5 MB, por lo que puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, GTX 1050 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en dispositivos sin GPU.
- Opciones de despliegue: no se documentan frameworks concretos; al ser modelos pequeños por idioma, pueden servirse con Python, ONNX Runtime o cualquier runtime de inferencia ligero. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Normox | ~2,5 M por idioma | no disponible | Normalización de texto para TTS, más de 60 idiomas | MIT | Hugging Face |
| Modelos de normalización basados en reglas (por ejemplo, motores TTS con tablas) | no aplica | no aplica | Reglas y diccionarios por idioma | variable | Integrados en motores TTS |
| Normalizadores neuronales multilingües genéricos | no disponible | no disponible | Expansión de texto a palabras | variable | Hugging Face |

No se dispone de una comparativa cuantitativa con alternativas concretas en la información proporcionada. La principal diferencia de Normox frente a enfoques basados solo en reglas es el uso de un modelo neuronal pequeño por idioma, y frente a normalizadores neuronales más grandes, su tamaño reducido (2,5 MB por idioma) y su licencia MIT.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre FineWeb y FineWeb-2 pueden heredarse sesgos de los corpus web.
- Riesgo de alucinación: al ser un modelo de normalización, el riesgo se manifiesta como expansiones incorrectas de números, fechas o abreviaturas ambiguas; no se han publicado tasas de error.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada. Aunque se listan más de 60 idiomas, el autor indica que para muchos de ellos basta con reglas y tablas, lo que sugiere que el modelo neuronal puede tener cobertura desigual.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución.
- Caveats para producción: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia pública de uso en producción. No se documentan formatos de pesos, arquitectura ni procedimiento de evaluación, lo que dificulta auditar su fiabilidad antes de desplegarlo.
- El pipeline declarado en Hugging Face es text-to-speech, pero el modelo realiza normalización de texto previa al TTS, no síntesis de voz; conviene no confundir ambos roles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tarpetos/normox
- Miniatura del proyecto: https://tarpetos.github.io/mimvox-normalizer/preview.png
- Dataset HuggingFaceFW/fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset HuggingFaceFW/fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
