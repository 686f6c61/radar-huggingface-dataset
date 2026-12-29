# tysirai/VGG-BiLSTM-CTC-STR

## Resumen

VGG-BiLSTM-CTC-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. Convierte recortes de imagen que contienen una palabra en la cadena de texto correspondiente, resolviendo el problema clasico de leer texto en fotografias, senales, etiquetas o capturas, donde la tipografia, la perspectiva y la iluminacion son muy variables.

El modelo combina un extractor de caracteristicas convolucional de tipo VGG, una capa recurrente bidireccional BiLSTM y una cabeza de decodificacion CTC, un esquema clasico y eficiente para transcripcion secuencial sin segmentacion previa de caracteres. Cuenta con 8.453.669 parametros y un tamano de repositorio practicamente nulo (0,0 GB en el Hub), lo que lo hace muy ligero en comparacion con los enfoques actuales basados en transformers de vision y lenguaje.

Su relevancia actual radica en que ofrece un punto de partida maduro y de bajo coste computacional para pipelines de OCR de palabras, con licencia Apache-2.0 para codigo y pesos, y con resultados publicados en una docena de benchmarks de STR, desde los clasicos IIIT5K o SVT hasta los conjuntos mas dificiles de Union14M-L.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VGG (extractor convolucional) + BiLSTM + CTC |
| Parametros totales | 8.453.669 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, no autoregresivo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); licencia de los datos de entrenamiento desconocida |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema reconocido de reconocimiento de texto en escena: una red convolucional VGG procesa la imagen de entrada y produce un mapa de caracteristicas secuencial; sobre esa secuencia se aplica una BiLSTM bidireccional que modela el contexto en ambos sentidos, y finalmente una capa CTC realiza la transcripcion, permitiendo alinear la secuencia de caracteres con la imagen sin necesidad de etiquetas a nivel de caracter. El modelo tiene 8.453.669 parametros.

Los datasets declarados en la model card son MJSynth y SynthText, conjuntos sinteticos que se utilizan habitualmente para preentrenar modelos de STR antes del ajuste fino en datos reales. No se especifican en la informacion disponible el numero total de tokens equivalentes, la composicion exacta del dataset, ni si se empleo RLHF o DPO (no aplicables en este tipo de modelo). Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Reconocimiento de texto en escena (STR) a nivel de palabra: recibe un recorte de imagen y devuelve la cadena de texto.
- Salida mediante decodificacion CTC, sin requerir segmentacion previa de caracteres.
- Modelado de contexto bidireccional gracias a la BiLSTM, util para palabras con caracteres ambiguos.
- Tarea de pipeline `image-to-text`.
- No dispone de generacion de texto general, razonamiento, codigo, matematicas, vision generativa, audio ni tool calling.
- Capacidades multilingues y sets de caracteres: no disponibles en la informacion proporcionada.
- No hay modo de razonamiento ni etiquetas think asociadas.

## Casos de uso

- Digitalizacion de etiquetas y senales: el modelo permite transcribir directamente recortes de palabras obtenidos de fotografias, recibos o carteles, siendo adecuado por su bajo coste de inferencia y por su entrenamiento sobre conjuntos sinteticos que cubren multiples tipografias.
- OCR de palabras en capturas y documentos escaneados: integrado en un pipeline previo de deteccion de cajas de texto, el modelo transcribe cada caja de forma independiente, con 8,45 millones de parametros que caben en memoria de CPU y GPU modesta.
- Anonimizacion o indexacion de contenido textual en imagenes: util para extraer texto de fotos de usuario en plataformas sociales o comercios electronicos antes de indexarlo o filtrarlo.
- Lectura de matriculas, carteles y numeros de serie en tareas de vision industrial: el modelo funciona como clasificador de recortes ya localizados, donde su latencia baja en hardware convencional es una ventaja.
- Procesamiento de patrimonio documental o prensa historica digitalizada: permite extraer palabras de recortes de escaneos con tipografias variadas y sin necesidad de segmentacion manual.
- Prototipado educativo y de investigacion en STR: sirve como linea base reproducible para comparar tecnicas modernas de transformer de vision frente a arquitecturas CNN-BiLSTM-CTC clasicas, con benchmarking publico en IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2 y TextZoom.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor del modelo en el model-index de la model card; no estan verificados de forma independiente.

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 83,40 | 94,17 |
| SVT | test | 81,45 | 93,09 |
| IC03 | test | 88,92 | 94,34 |
| IC13 | test | 85,21 | 93,34 |
| IC15 | test | 63,22 | 83,58 |
| SVTP | test | 69,77 | 88,35 |
| CUTE80 | test | 64,93 | 82,94 |
| SVHN | test | 61,07 | 62,18 |
| COCO-Text-V2 | valid | 52,83 | 70,40 |
| TextZoom | test | 78,81 | 89,82 |
| Union14M-L (curve) | benchmark_curve | 4,70 | 33,75 |
| Union14M-L (multi-oriented) | benchmark_multi_oriented | 0,51 | 8,97 |
| Union14M-L (artistic) | benchmark_artistic | 26,67 | no disponible |

La caida de rendimiento en los subconjuntos dificiles de Union14M-L (texto curvo, multi-orientacion y artistico) indica que este modelo esta pensado para texto relativamente recto y limpio, no para escenas salvajes con deformaciones severas.

## Requisitos de hardware

- Al tener 8.453.669 parametros, el peso en precision FP32 ocupa aproximadamente 34 MB; en FP16 unos 17 MB; en INT8 unos 8,5 MB.
- Inferencia en CPU perfectamente viable para lotes pequenos, con latencia por recorte en el orden de decenas de milisegundos en un nucleo moderno.
- GPU recomendadas: cualquier GPU con 2 GB o menos de VRAM es suficiente, incluidas GTX 1050, RTX 2060, RTX 3050 y RTX 4090; en centros de datos, T4, L4, A100 o H100 estan sobredimensionadas, aunque aportan mayor throughput en lotes grandes.
- Cabe en cualquier GPU de consumo actual y tambien en dispositivos embebidos tipo Raspberry Pi con aceleracion de CPU.
- Opciones de despliegue: al no ser un modelo autoregresivo, no es aplicable vLLM ni TGI; se puede servir mediante una API propia (FastAPI, TorchServe) o exportando a ONNX y usando ONNX Runtime u OpenVINO. No se dispone de pesos GGUF documentados para llama.cpp ni Ollama.
- Latencia y throughput exactos: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Los modelos de STR ligero comparaples son clasicos CNN-BiLSTM-CTC como los de las implementaciones de referencia de STR, o modelos basados en atencion y transformers como SATRN, ABINet o PARSeq. Dado que no se dispone de especificaciones comparables publicas en la informacion proporcionada, la comparativa se limita a los datos del propio modelo.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| tysirai/VGG-BiLSTM-CTC-STR | 8,45 M | imagen de recorte de palabra | Apache-2.0 | Hugging Face |
| SATRN | no disponible | no disponible | no disponible | no disponible |
| ABINet | no disponible | no disponible | no disponible | no disponible |
| PARSeq | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmark estan declarados por el autor y marcados como `verified: false`; conviene validarlos antes de usarlos como referencia en produccion.
- Rendimiento bajo en texto curvo (word accuracy 4,70), multi-orientado (0,51) y artistico (26,67) sobre Union14M-L: el modelo no esta disenado para escenas deformadas.
- SVHN obtiene 61,07 de word accuracy y 1 - NED de 62,18, lo que indica dificultades con digitos en escenas reales.
- Clasificador de palabras recortadas: no realiza deteccion de texto, de modo que necesita un detector previo para funcionar sobre imagenes completas.
- Idioma y juego de caracteres: no disponibles; no se garantiza cobertura mas alla del alfabeto latino de MJSynth y SynthText.
- Riesgo de alucinacion: en CTC no aplica el concepto de generacion libre, pero si puede producir transcripciones incorrectas en imagenes fuera de distribucion sin indicar incertidumbre.
- Licencia Apache-2.0 en codigo y pesos; la licencia de los datos de entrenamiento es desconocida, lo que puede ser relevante para auditores de cumplimiento.
- El uso de MJSynth y SynthText, ambos sinteticos, implica un posible dominio shift frente a fotos reales con ruido, desenfoque o iluminacion adversa.
- No se documentan sesgos ni evaluaciones de robustez fuera de los benchmarks de STR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/VGG-BiLSTM-CTC-STR
- Resultados del leaderboard del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Paper de referencia citado en los tags (arxiv:1904.01906): https://arxiv.org/abs/1904.01906
- Dataset MJSynth: https://huggingface.co/datasets/MJSynth
- Dataset SynthText: https://huggingface.co/datasets/SynthText
