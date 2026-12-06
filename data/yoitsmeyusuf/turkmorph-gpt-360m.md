# yoitsmeyusuf/turkmorph-gpt-360m

## Resumen

turkmorph-gpt-360m es un modelo de lenguaje base en turco de 364,3 millones de parámetros desarrollado por el usuario yoitsmeyusuf, entrenado sobre tokens morfológicos generados por turkmorph, un tokenizador turco sin pérdida que descompone el texto en raíces, sufijos y marcas de capitalización en lugar de usar piezas BPE. El modelo se distribuye como un `GPT2LMHeadModel` estándar con pesos en bfloat16 y safetensors, y su interés principal reside en demostrar empíricamente que un tokenizador morfológico supera a BPE en eficiencia de modelado del turco con el mismo presupuesto de vocabulario.

La propuesta es relevante para investigadores interesados en tokenización morfológica y en lenguas aglutinantes: el autor reporta mejoras de entre el 7,2 % y el 12,2 % en bits por carácter (BPC) frente a BPE en comparaciones controladas, con un desglose de ablación que atribuye la ganancia a la segmentación en fronteras de morfema, la normalización de mayúsculas, dígitos y apóstrofos, y los identificadores de sufijos archifonémicos. Es un checkpoint de investigación, no un asistente: no está ajustado por instrucciones ni alineado en seguridad.

El contexto es de 2.048 tokens (unos 5.900 caracteres) y el vocabulario de 58.667 tokens turkmorph más un token BOS adicional. El entrenamiento consumió 344 millones de tokens en una sola pasada sobre 1.000 millones de caracteres, en una única H100 durante 54 minutos, lo que lo convierte en un artefacto reproducible y de bajo coste para experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 style pre-LN decoder, 24 capas, d=1024, 16 cabezas, GELU exacta, embeddings atados, sin biases |
| Parametros totales | 364.484.608 (304,2M no-embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (aprox. 5.900 caracteres) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en bfloat16) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer estilo GPT-2 con normalización pre-LN, 24 capas, dimensión oculta de 1024, 16 cabezas de atención, activación GELU exacta, embeddings atados entre entrada y salida y sin términos de bias. La peculiaridad no está en la arquitectura sino en la tokenización: el texto se convierte en una secuencia de raíces, sufijos y marcas de caso mediante turkmorph, un tokenizador morfológico sin pérdida (`decode(encode(text)) == text` para cualquier entrada), con un vocabulario de 58.667 tokens más un identificador BOS extra (id 58667). Cualquier secuencia de ids que emita el modelo es decodificable.

El entrenamiento usó 1.000 millones de caracteres: 300 millones de la Wikipedia turca (dump 20231101, CC BY-SA 4.0) y 700 millones de FineWeb-2 en la variante `tur_Latn` (ODC-By 1.0), con shuffle, deduplicación contra valid/test y segmentación en tramos de como máximo 2.048 tokens y 5.000 caracteres. Se realizó una sola pasada de 344 millones de tokens en 13.343 pasos, con batch de 16 × 2.048, AdamW (β 0,9/0,95, weight decay 0,1), learning rate 8e-4, warmup de 300 pasos y decaimiento coseno hasta el 10 %. Todo el entrenamiento se ejecutó en bf16 sobre una única H100 en 54 minutos. No hay ajuste por instrucciones, RLHF ni DPO.

## Capacidades

- Generación de texto en turco con morfología fluida, incluyendo aglutinación correcta de sufijos.
- Modelado de lenguaje base: continuación de texto, no diálogo ni respuesta a instrucciones.
- Codificación y decodificación exacta mediante el tokenizador turkmorph (sin pérdida de información).
- Representación explícita de raíces, sufijos, marcas de caso, dígitos y apóstrofos como tokens.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al turco; el vocabulario y los datos son exclusivamente turcos.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Generación de longitud fija: no se entrenó token de fin de texto, por lo que la generación se detiene por número de tokens, no por criterio del modelo.

## Casos de uso

- Investigación en tokenización morfológica: reproducir la comparación controlada contra BPE con el mismo tamaño de vocabulario (58.667) y el mismo texto, midiendo BPC en valid y test para verificar las ganancias reportadas (10,7 % en valid, 12,2 % en test en el experimento de 130M).
- Generación de texto turco de dominio general: continuación de artículos, descripciones o párrafos con morfología correcta, útil como baseline en experimentos de generación en turco.
- Estudio de ablaciones de tokenizador: el modelo sirve como referencia para aislar el efecto de la segmentación en morfemas, la normalización de mayúsculas/dígitos/apóstrofos y los sufijos archifonémicos (57 %, 27 % y 16 % de la ganancia, respectivamente).
- Preentrenamiento base para fine-tuning posterior: al ser un `GPT2LMHeadModel` estándar con licencia Apache 2.0, puede ajustarse para tareas concretas (clasificación, extracción, resumen) partiendo de un modelo que ya modela bien la morfología turca.
- Evaluación de eficiencia de entrenamiento: comparar el coste (54 minutos en una H100, 344M tokens) frente a la calidad BPC obtenida, como referencia para presupuestos de investigación pequeños.
- Análisis lingüístico asistido: generar y analizar producciones que reflejan la estructura morfológica del turco, útil para estudios de sufijación y armonía vocálica.
- Comparación con la variante hourglass: evaluar el compromiso entre calidad (2,9 % peor en BPC) y velocidad de entrenamiento (19 % más rápida) del modelo `turkmorph-hourglass-360m`.

## Benchmarks y rendimiento

El autor reporta bits por carácter (BPC) sobre texto retenido de las mismas fuentes. BPC no depende del tokenizador, por lo que es comparable con modelos BPE de cualquier vocabulario.

| Split | Caracteres | BPC |
|---|---:|---:|
| valid | 2,01M | 1,1850 (pesos bf16 exportados: 1,1854) |
| test | 2,00M | 1,1577 |

Comparación controlada contra BPE (repo turkmorph, BellaTurca, 300M caracteres de entrenamiento, mismo vocabulario de 58.667, mismo texto y batch/lr ajustados):

| Modelo | Parametros | Valid BPC | Test BPC |
|---|---:|---:|---:|
| Morph | 130M | 1,146 | 1,505 |
| BPE | 130M | 1,283 | 1,714 |

La ventaja morfológica es del 10,7 % en valid y del 12,2 % en test a 130M de parámetros. Con más datos la ventaja se reduce: 11,3 % a 300M caracteres de entrenamiento y 7,2 % a 1B. La variante hourglass del mismo tamaño y datos es un 2,9 % peor en BPC y un 19 % más rápida de entrenar. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 364,5M de parámetros ocupan aproximadamente 0,73 GB de pesos; con overhead de activaciones y caché KV para 2.048 tokens, el consumo cabe holgadamente en 2-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizó en una H100, pero la inferencia es viable en GPUs consumer.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU para pruebas puntuales.
- Opciones de despliegue: `transformers` con `GPT2LMHeadModel` (requiere el paquete `turkmorph==0.2.*` para tokenizar); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints de Hugging Face, aunque la tokenización personalizada exige integrar turkmorph en el pipeline.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por tamaño, la inferencia en una RTX 4090 debería ser de milisegundos por token, pero no hay cifras medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizador | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| turkmorph-gpt-360m | 364,3M | 2.048 | turkmorph (58.667) | Apache 2.0 | Hugging Face |
| turkmorph-hourglass-360m | 360M (aprox.) | no disponible | turkmorph | Apache 2.0 | Hugging Face |
| Baseline BPE del repo turkmorph | 130M | no disponible | BPE (58.667) | no disponible | repo turkmorph |
| GPT-2 original | 124M-1.5B | 1.024 | BPE inglés | MIT | Hugging Face |

La comparación más directa es con el baseline BPE del propio repo turkmorph, que con 130M de parámetros obtiene 1,283 en valid y 1,714 en test frente a 1,146 y 1,505 del modelo morfológico del mismo tamaño. Frente a GPT-2, la diferencia clave es el idioma y el tokenizador: GPT-2 no está entrenado en turco y su BPE no captura morfemas. No se dispone de comparación con modelos turcos de gran escala (por ejemplo,家族 de modelos turcos de 1B+ parámetros) en la información proporcionada.

## Limitaciones y advertencias

- Una sola ejecución y una sola semilla: no hay fine-tuning ni filtrado de seguridad más allá del filtrado propio de las fuentes.
- Sesgos del texto web: FineWeb-2 arrastra sesgos propios que el modelo reproduce; no se ha realizado auditoría de sesgo.
- Riesgo de alucinación: el autor advierte explícitamente de que el modelo "se inventa hechos"; es un LM base, no un asistente.
- Generación de longitud fija: al no haberse entrenado un token de fin de texto, la generación no se detiene de forma natural y requiere un límite de tokens.
- Contexto limitado a 2.048 tokens (unos 5.900 caracteres), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo turco: no soporta otros idiomas ni cambio de código.
- Dependencia del tokenizador: requiere `turkmorph==0.2.*` y el `turkmorph_vocab.json` exacto; `generate.py` se niega a ejecutarse si el vocabulario instalado difiere.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación sin alineación, no es apto para producción orientada a usuarios sin evaluación y salvaguardas adicionales.
- No hay datos de benchmarks estándar ni evaluación de robustez, toxicidad o sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoitsmeyusuf/turkmorph-gpt-360m
- Variante hourglass: https://huggingface.co/yoitsmeyusuf/turkmorph-hourglass-360m
- Repositorio turkmorph (tokenizador y resultados): https://github.com/yoitsmeyusuf/turkmorph
- Dataset Wikipedia turca: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
