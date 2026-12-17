# Tabahi/ZerZabar

## Resumen

ZerZabar es un conjunto de modelos de conversión grafema-fonema (G2P, grapheme-to-phoneme) publicado por Tabahi bajo el repositorio `Tabahi/ZerZabar` en Hugging Face. Se trata de un sistema de fonemización que convierte texto ortográfico en transcripción IPA (Alfabeto Fonético Internacional) para 91 idiomas, organizados en nueve grupos lingüísticos: abjad, brahmic, cjk, cirílico, japonés, latino, otras alfabéticas, tailandés-khmer y vietnamita.

Cada grupo dispone de un pequeño Transformer a nivel de carácter entrenado específicamente para ese conjunto de lenguas, acompañado de un léxico de pronunciación embebido en el propio fichero del modelo que se consulta antes de invocar la red neuronal. El paquete se distribuye como librería Python (`pip install ZerZabar`) y el repositorio ocupa 0,5 GB, con pesos almacenados en float16 y ejecutados en float32.

Su relevancia radica en cubrir una tarea de nicho —la fonemización multilingüe de alta cobertura— con un único pipeline y una API sencilla que devuelve palabras, IPA, fonemas individuales, marcas de acento y numeración de palabra, algo útil para síntesis de voz (TTS), reconocimiento automático del habla (ASR) y herramientas de aprendizaje de idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer a nivel de carácter (uno por grupo lingüístico) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | float16 en almacenamiento, float32 en ejecución |
| Idiomas soportados | 91 idiomas en 9 grupos (abjad, brahmic, cjk, cirílico, japonés, latino, otras alfabéticas, tailandés-khmer, vietnamita) |
| Licencia | GPL-3.0 (código y pesos); los léxicos conservan la licencia de sus fuentes |
| Formato de pesos | `.pt` (PyTorch), organizados por grupo en subdirectorios |

## Arquitectura y entrenamiento

La arquitectura consiste en un Transformer pequeño a nivel de carácter por grupo lingüístico. El flujo de fonemización combina dos mecanismos: primero se consulta el léxico de pronunciación embebido en el fichero del modelo (que actúa como diccionario de búsqueda directa), y solo cuando una palabra no está en el léxico se recurre a la red neuronal para predecir su transcripción IPA. La salida del sistema incluye la lista de palabras, su IPA por palabra, la fuente de cada una (`lexicon` o `spelled`), la secuencia de fonemas, las marcas de acento y el índice de palabra de cada fonema.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que los datos de entrenamiento con licencia exclusivamente GPL (KaamelDict, persa) se usaron para entrenar pero se excluyeron de los léxicos distribuidos, y que no se emplearon fuentes con licencia no comercial o sin permiso de redistribución.

## Capacidades

- Conversión grafema-fonema a IPA para 91 idiomas, con salida estructurada por palabra, fonema, acento y numeración.
- Fonemización de texto en varios sistemas de escritura: latino, cirílico, árabe/abjad, brahmic, CJK, japonés, tailandés-khmer, vietnamita y otras alfabéticas (amárico, griego, armenio, georgiano, coreano).
- Manejo de tonos y marcas suprasegmentales en idiomas como chino, vietnamita y tailandés (por ejemplo, `uɔ˨˩˦mən˧` para "我们去学校").
- Segmentación en palabras para escrituras sin separación explícita (caso del chino).
- API Python con métodos `phonemize()` e `ipa()`, y descarga bajo demanda de `manifest.json` y de cada modelo en su primer uso.
- No se documentan capacidades de generación de texto libre, razonamiento, código, visión, tool calling ni agentes; el modelo está especializado exclusivamente en G2P.

## Casos de uso

- Síntesis de voz (TTS) multilingüe: el modelo proporciona la transcripción IPA y las marcas de acento necesarias para alimentar un front-end de TTS en cualquiera de los 91 idiomas soportados, evitando mantener diccionarios de pronunciación por separado.
- Reconocimiento automático del habla (ASR): generar transcripciones fonéticas de referencia para alinear y evaluar modelos ASR, especialmente en idiomas con poca cobertura de diccionarios fonéticos.
- Aprendizaje de idiomas: mostrar la pronunciación IPA de palabras y frases introducidas por el usuario, con desglose por palabra y por fonema, útil en aplicaciones de enseñanza de pronunciación.
- Normalización de texto para pipelines de voz: convertir texto ortográfico en fonemas antes de la síntesis en asistentes de voz, audiolibros o sistemas de navegación.
- Procesamiento de corpus multilingües: fonemizar grandes volúmenes de texto en 91 idiomas con un único pipeline y una salida consistente en formato IPA.
- Investigación lingüística y fonética: obtener transcripciones IPA sistemáticas de corpus para estudios comparativos entre lenguas y familias de escritura.
- Integración en herramientas de accesibilidad: generar representaciones fonéticas de texto para sistemas de lectura o para usuarios con dificultades de lectoescritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 0,5 GB, pero cada grupo lingüístico se descarga bajo demanda, por lo que la huella en disco y en memoria de un uso concreto es una fracción de ese tamaño.
- Pesos en float16 y ejecución en float32; al tratarse de Transformers pequeños a nivel de carácter, la inferencia cabe con holgura en CPU y en cualquier GPU de consumo.
- No se especifican GPU recomendadas ni requisitos mínimos de VRAM en la información disponible.
- Opciones de despliegue: la librería oficial `ZerZabar` (`pip install ZerZabar`) sobre PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZerZabar | G2P (Transformer por grupo + léxico) | 91 | GPL-3.0 | Hugging Face + pip |
| eSpeak NG | G2P basado en reglas | ~100 | GPL-3.0 | Código abierto |
| Phonemizer (espeak/festival backend) | Envoltorio sobre motores G2P | Variable | GPL-3.0 / otras | pip |
| ByT5-based G2P | Transformer a nivel de byte | Variable | Según modelo | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0 para código y pesos: el uso comercial puede verse restringido por las obligaciones de copyleft de la GPL, que exige distribuir el código derivado bajo la misma licencia.
- Los léxicos embebidos conservan la licencia de sus fuentes originales (listadas en `DICT_LICENSES.tsv` y `NOTICE.md`), por lo que el uso de cada léxico puede tener condiciones distintas a las de los pesos.
- Los datos de entrenamiento con licencia exclusivamente GPL (KaamelDict, persa) no están incluidos en los léxicos distribuidos, lo que puede afectar la cobertura del persa en el diccionario.
- No se han publicado benchmarks ni métricas de precisión (por ejemplo, tasa de error de fonema) en la información disponible, lo que dificulta evaluar su calidad frente a alternativas.
- No se especifican sesgos conocidos, riesgo de alucinación ni limitaciones de contexto; al ser un modelo G2P, el riesgo principal es la fonemización incorrecta de palabras fuera del léxico y de nombres propios o extranjerismos.
- El modelo está especializado exclusivamente en G2P: no genera texto, no razona y no soporta tool calling ni agentes.
- La información de idiomas en los metadatos de Hugging Face figura como "no disponibles", aunque la model card detalla 91 idiomas; conviene verificar la cobertura real por grupo.

## Enlaces

- Hugging Face: https://huggingface.co/Tabahi/ZerZabar
- Repositorio GitHub: https://github.com/tabahi/zerzabar
