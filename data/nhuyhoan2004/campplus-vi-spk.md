# nhuyhoan2004/campplus-vi-spk

## Resumen

CAM++ speaker embedding para vietnamita es un modelo de verificación de hablante (speaker verification) y generación de embeddings de voz, desarrollado por el usuario nhuyhoan2004 y publicado en Hugging Face. Se trata de un fine-tune del checkpoint `iic/speech_campplus_sv_zh-cn_16k-common` (ModelScope) sobre datos de voz en vietnamita, con el objetivo de mejorar la discriminación entre hablantes en ese idioma frente al modelo original entrenado en mandarín.

El modelo emplea la arquitectura CAM++ (Context-Aware Masking++) del proyecto 3D-Speaker, con 6,85 millones de parámetros y una salida de embedding de 192 dimensiones. Procesa audio mono a 16 kHz y genera un vector por enunciado que puede usarse para verificación (comparación de pares) y para diarización de hablantes (clustering de segmentos).

La relevancia actual radica en que la mayoría de modelos de speaker verification de código abierto están entrenados en chino o inglés, y el soporte para vietnamita es escaso. Este fine-tune reporta mejoras de EER del 31,5 % en VIVOS y del 12,7 % en Vietnam-Celeb respecto al checkpoint preentrenado, aunque con limitaciones importantes en audio ruidoso y con una licencia no declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAM++ (Context-Aware Masking++, DTDNN) de 3D-Speaker |
| Parametros totales | 6,85 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa enunciados completos; en Vietnam-Celeb se truncan a 60 s) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, `campplus_vi.bin`) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | `.bin` (state_dict de PyTorch de `CAMPPlus`) |
| Entrada de audio | 16 kHz mono, fbank Kaldi de 80 dimensiones |
| Dimension del embedding | 192 |
| Metrica de similitud | coseno entre embeddings, sin score-norm ni calibración |
| Modelo base | iic/speech_campplus_sv_zh-cn_16k-common |
| Libreria | pytorch |

## Arquitectura y entrenamiento

El modelo se basa en CAM++, una red neuronal profunda de tipo TDNN (Time-Delay Neural Network) con módulos de enmascaramiento contextual (Context-Aware Masking) diseñada específicamente para extraer embeddings de hablante. La entrada es un fbank Kaldi de 80 dimensiones calculado sobre audio mono a 16 kHz, con normalización por media de la frase y dither a 0. La salida es un vector de 192 dimensiones que se normaliza L2 y se compara mediante similitud coseno.

El fine-tune parte del checkpoint `iic/speech_campplus_sv_zh-cn_16k-common` y se entrena sobre un conjunto de 450 hablantes en vietnamita (según se indica en la model card, sin especificar el número de tokens ni horas). No se aplicaron aumentos de datos con ruido ni reverberación, lo que explica que la mejora sea mucho mayor en audio limpio (VIVOS, test interno) que en audio "in the wild" (Vietnam-Celeb). No se documenta el uso de RLHF ni DPO, algo esperable en un modelo discriminativo de embeddings. El checkpoint publicado corresponde a la época 20, elegida por su rendimiento en test interno y VIVOS aunque la época 5 era la mejor en validación interna.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio de 16 kHz.
- Verificación de hablante (speaker verification): comparación de pares de enunciados mediante similitud coseno.
- Diarización de hablantes (speaker diarization): clustering de segmentos por similitud de embeddings.
- Funciona con enunciados de duración variable; en Vietnam-Celeb se truncan a 60 s y la mediana de duración es de 6,0 s.
- Especializado en vietnamita; no se documenta soporte multilingüe.
- No soporta tool calling, function calling, agentes ni generación de texto: es un modelo puramente de representación de audio.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Verificación biométrica de voz en vietnamita: dado un par de grabaciones, comparar sus embeddings con similitud coseno y aplicar un umbral para aceptar o rechazar la identidad. Adecuado por su EER de 1,61 % en VIVOS, aunque debe calibrarse el umbral por dominio.
- Diarización de reuniones y entrevistas: extraer embeddings por segmento y agruparlos con clustering (por ejemplo, spectral clustering) para separar hablantes. El modelo es ligero (6,85 M de parámetros) y permite procesar horas de audio en CPU.
- Transcripción con etiquetado de hablante en pipelines ASR: combinar el modelo con un ASR vietnamita para atribuir cada turno a un hablante en actas de reuniones o subtitulado.
- Anonimización y control de acceso en call centers: indexar embeddings de clientes para detectar reincidencias o verificar identidad en atención telefónica, con la cautela de la licencia no declarada.
- Investigación en reconocimiento de hablante en vietnamita: servir como baseline reproducible con scripts de evaluación incluidos en `bench/` para comparar nuevos fine-tunes sobre VIVOS y Vietnam-Celeb.
- Segmentación de contenido multimedia: separar intervenciones de presentadores e invitados en podcasts o programas de entrevistas en vietnamita para edición automática.
- Detección de cambios de hablante en streaming: por su bajo coste computacional, puede ejecutarse en tiempo real sobre ventanas cortas y alimentar un motor de diarización online.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados). EER en % (menor es mejor); minDCF con C_miss = C_fa = 1.

| Benchmark | Trials | Pretrained EER | Fine-tune EER | Mejora relativa |
|---|---|---|---|---|
| Vietnam-Celeb test, all-pairs | 8.551.180 | 11,06 | 9,66 | −12,7 % |
| Vietnam-Celeb test, balanced | 15.652 | 9,23 | 8,84 | −4,2 % |
| VIVOS, all | 19.500 | 2,35 | 1,61 | −31,5 % |
| VIVOS, hard (mismo género) | 19.500 | 3,29 | 2,27 | −31,0 % |
| Test interno (100 hablantes no vistos) | 38.188 | 6,82 | 1,45 | −78,7 % |

Detalle de minDCF en Vietnam-Celeb (all-pairs): pretrained 0,4079 (p=0,01) y 0,3520 (p=0,05); fine-tune época 20: 0,3991 y 0,3391. En VIVOS (all): pretrained 0,1973 y 0,1358; fine-tune: 0,1939 y 0,1192. El autor señala que en el régimen de umbral estricto (p_target = 0,01) la mejora sobre el preentrenado es marginal en Vietnam-Celeb y VIVOS.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 6,85 M de parámetros y los pesos en `.bin` ocupan del orden de decenas de MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo e incluso puede ejecutarse en CPU para lotes moderados.
- Opciones de despliegue: PyTorch nativo con el código de `speakerlab.models.campplus.DTDNN` del repositorio 3D-Speaker; exportación a ONNX no documentada; no hay soporte declarado en vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Embedding | Idioma | Licencia | EER declarado |
|---|---|---|---|---|---|
| campplus-vi-spk (este) | 6,85 M | 192 | vi | no disponible | 1,61 % VIVOS; 9,66 % Vietnam-Celeb |
| iic/speech_campplus_sv_zh-cn_16k-common | 6,85 M | 192 | zh | no disponible | 2,35 % VIVOS; 11,06 % Vietnam-Celeb (evaluado por el autor) |
| Modelos de 3D-Speaker (familia CAM++, ERes2Net, etc.) | variable | 192 | zh/en principalmente | Apache 2.0 en el repositorio de código | no disponible para vietnamita |

El checkpoint preentrenado es el comparable más directo, ya que comparte arquitectura y solo difiere en el fine-tune. Para vietnamita no se han identificado en la información disponible otros modelos de speaker embedding específicos con los que comparar.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica permiso de uso comercial; debe consultarse con el autor antes de integrarlo en producción.
- El modelo se entrenó con solo 450 hablantes y sin aumentos de ruido ni reverberación, por lo que su rendimiento cae en audio "in the wild" (Vietnam-Celeb all-pairs EER 9,66 %).
- En el régimen de umbral estricto (minDCF a p_target = 0,01) la mejora frente al preentrenado es marginal en VIVOS y Vietnam-Celeb.
- No se comparan los resultados con las particiones oficiales Vietnam-Celeb-E/H del artículo original; los protocolos all-pairs y balanced son definidos por el autor y no son directamente comparables con la literatura.
- Los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no hay validación independiente.
- Riesgo de sesgo por género y dominio: el propio autor reporta diferencias en el conjunto "hard" de mismo género (EER 2,27 % frente a 1,61 % en el conjunto general).
- El modelo solo cubre vietnamita; no se documenta comportamiento en otros idiomas ni en code-switching.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.
- Los conjuntos de evaluación Vietnam-Celeb y VIVOS tienen licencias CC BY-NC 4.0 y CC BY-NC-SA 4.0 respectivamente, lo que restringe su uso a fines no comerciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nhuyhoan2004/campplus-vi-spk
- Modelo base: https://huggingface.co/iic/speech_campplus_sv_zh-cn_16k-common
- Repositorio 3D-Speaker: https://github.com/modelscope/3D-Speaker
- Dataset Vietnam-Celeb: https://huggingface.co/datasets/hustep-lab/Vietnam-Celeb
- Dataset VIVOS: https://zenodo.org/records/7068130
- Paper Vietnam-Celeb (Pham et al., Interspeech 2023): no disponible en la información proporcionada
- Demo: no disponible
