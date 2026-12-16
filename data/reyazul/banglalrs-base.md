# reyazul/BanglaLRS-Base

## Resumen

BanglaLRS-Base es un modelo de reconocimiento visual del habla (lectura de labios, VSR) para bengalí continuo y con vocabulario abierto, desarrollado por Kazi Reyazul Hasan y publicado bajo el identificador `reyazul/BanglaLRS-Base`. Acompaña al benchmark BanglaLRS, presentado en WACV 2027, que según el autor es el primer benchmark de VSR continuo y de vocabulario abierto para bengalí, construido a partir de noticias de televisión.

El modelo emplea un encoder Conformer con entrenamiento conjunto CTC/atención, derivado de la arquitectura auto_avsr. El encoder se inicializa desde el modelo VSR inglés de LRS3 (`vsr_trlrs3_base.pth`) y el decoder se entrena desde cero para bengalí. La entrada es una región de boca en escala de grises de 96×96 recortada a 88×88 a 25 fps, y la salida es una secuencia de caracteres bengalíes sobre un vocabulario de 62 tokens.

Es relevante porque cubre un idioma y una modalidad poco representados en VSR: no existe audio en la inferencia, solo vídeo, y el modelo sirve como línea base reproducible para investigación en reconocimiento visual del habla en bengalí. El repositorio ocupa 1,4 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) con decoder de atención y entrenamiento conjunto CTC/atención, basado en auto_avsr |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de secuencia de vídeo, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bengalí (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`.ckpt`); vocabulario en `bn_tokens.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura auto_avsr: un encoder Conformer que procesa secuencias de regiones de boca y un decoder autorregresivo, entrenados conjuntamente con una pérdida combinada de CTC y atención. El encoder parte de pesos preentrenados en inglés sobre LRS3 (`vsr_trlrs3_base.pth`), mientras que el decoder se inicializa aleatoriamente y se entrena para el vocabulario bengalí de 62 tokens. La entrada es un ROI de boca en escala de grises de 96×96 píxeles recortado a 88×88, muestreado a 25 fps con el preprocesamiento estilo AV-HuBERT.

El entrenamiento se realizó sobre 100 horas de datos de entrenamiento de BanglaLRS. La model card reporta una comparativa de inicialización: con encoder preentrenado en LRS3 se obtiene CER 36,0 % y WER 57,0 %, frente a CER 59,0 % y WER 76,0 % entrenando desde cero. El paper incluye además una escalera de escalado de datos (1,3 h / 10 h / 30 h / 100 h) y un barrido del peso de decodificación CTC/atención; el resultado principal se reporta con `ctc_weight = 0.1`.

## Capacidades

- Reconocimiento visual del habla (lectura de labios) en bengalí continuo y con vocabulario abierto.
- Funciona exclusivamente con vídeo: no utiliza audio en ningún punto de la inferencia.
- Salida a nivel de carácter bengalí mediante un vocabulario de 62 tokens.
- Decodificación con búsqueda por haz (beam search; el ejemplo de la model card usa `--beam-size 20`).
- Entrada de vídeo con ROI de boca en escala de grises a 25 fps, con pipeline de detección facial y recorte de boca.
- No dispone de soporte de tool calling, agentes, visión general ni modo de razonamiento: es un modelo especializado de VSR.

## Casos de uso

- Investigación en VSR para idiomas de bajos recursos: sirve como línea base reproducible para comparar nuevos modelos de lectura de labios en bengalí sobre el benchmark BanglaLRS.
- Transcripción de vídeo sin audio o con audio degradado: en grabaciones donde la pista de audio falta o está corrupta, el modelo puede recuperar texto a partir del movimiento labial.
- Accesibilidad en contenidos en bengalí: generación de subtítulos automáticos para vídeo en bengalí cuando no hay pista de audio disponible o como complemento a un sistema ASR.
- Indexación y búsqueda de archivo de televisión: transcripción de emisiones de noticias en bengalí para hacer búsqueda por texto sobre el archivo, aprovechando que el entrenamiento se hizo con datos de broadcast news.
- Sistemas de verificación multimodal: combinación con ASR de audio para detectar discrepancias entre lo que se dice y lo que se articula (por ejemplo, en control de calidad de doblaje o sincronización).
- Evaluación de robustez de pipelines de lectura de labios: el modelo permite medir el impacto de condiciones de grabación, estilos de habla y temáticas distintas a las de entrenamiento.
- Prototipos de interfaces silenciosas: entrada de comandos o texto mediante vídeo de la boca en entornos donde el audio no es viable, siempre que el dominio se acerque al de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados), sobre el conjunto de test completo de BanglaLRS con `ctc_weight = 0.1`:

| Datos de entrenamiento | Inicialización del encoder | CER (%) | WER (%) |
|---|---|---|---|
| 100 h | LRS3-pretrained | 36,0 | 57,0 |
| 100 h | from scratch | 59,0 | 76,0 |

El paper reporta además una escalera de escalado de datos (1,3 h / 10 h / 30 h / 100 h) y un barrido del peso de decodificación CTC/atención, pero los valores concretos de esas curvas no están incluidos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 1,4 GB, lo que da una cota superior aproximada del peso del checkpoint, pero no se especifica el consumo en inferencia.
- GPU recomendadas: no disponible. Al tratarse de un encoder Conformer sobre secuencias de vídeo, se espera que una GPU con al menos 8-12 GB de VRAM sea suficiente para inferencia por lotes pequeños, aunque el autor no lo documenta.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño del checkpoint sugiere que cabría en GPUs de consumo modernas, pero no hay datos oficiales.
- Opciones de despliegue: inferencia con PyTorch mediante el script `bn_decode.py` del repositorio de GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Modalidad | Idioma | Arquitectura | CER / WER reportados | Licencia |
|---|---|---|---|---|---|
| BanglaLRS-Base | Vídeo (solo labios) | Bengalí | Conformer + CTC/atención (auto_avsr) | 36,0 % CER / 57,0 % WER en BanglaLRS test | Apache 2.0 |
| Modelo VSR de LRS3 (auto_avsr, `vsr_trlrs3_base.pth`) | Vídeo (solo labios) | Inglés | Conformer + CTC/atención | No disponible en esta ficha | No disponible |
| AV-HuBERT | Audio + vídeo | Inglés principalmente | Transformer con representaciones auto-supervisadas | No disponible en esta ficha | No disponible |

La comparación directa con alternativas en bengalí no está disponible: según el autor, BanglaLRS es el primer benchmark de VSR continuo y de vocabulario abierto para bengalí, por lo que no hay modelos comparables publicados en la información disponible.

## Limitaciones y advertencias

- Entrenado solo con noticias de televisión: se espera una precisión menor en otras condiciones de grabación, estilos de habla y temáticas.
- Es un modelo solo visual: no usa audio, por lo que no puede aprovechar pistas acústicas cuando están disponibles.
- La mayoría de los errores son léxicos (palabra distinta); una fracción menor son casi-aciertos de flexión sobre la raíz correcta.
- El CER del 36 % y el WER del 57 % son altos en términos absolutos; el modelo es una línea base de investigación, no un sistema listo para producción sin ajuste.
- Requiere el mismo pipeline de detección facial y recorte de boca usado en entrenamiento; diferencias en el preprocesamiento degradan el rendimiento.
- Los resultados de benchmarks están marcados como no verificados en el model-index.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- No hay información sobre sesgos demográficos, de género o de acento en los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/reyazul/BanglaLRS-Base
- Repositorio de código: https://github.com/kreyazulh/BanglaLRS
- Repositorio de la arquitectura base: https://github.com/mpc001/auto_avsr
- Paper: *BanglaLRS: A Continuous, Open-Vocabulary Benchmark for Bangla Visual Speech Recognition* (WACV 2027), citado en la model card; no se proporciona URL directa en la información disponible.
