# tysirai/VGG-CTC-STR

## Resumen

VGG-CTC-STR es un modelo de reconocimiento de texto en escenas (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. Resuelve la tarea de image-to-text aplicada a recortes de palabras en imágenes naturales: recibe una imagen y devuelve la cadena de texto que contiene. Es relevante porque combina una arquitectura VGG (extractor de características convolucional) con una cabeza CTC (Connectionist Temporal Classification), un enfoque clasico pero eficiente, muy usado como linea base en pipelines de OCR.

El modelo es extremadamente compacto: 5.570.853 parametros totales, con pesos en formato safetensors y licencia Apache-2.0. Su creador reporta resultados en un tablero propio (TysirAI str board 2026.6) sobre diez conjuntos de evaluacion STR estandar mas benchmarks de Union14M-L, con una traduccion a texto exacta (word accuracy) del 81,55 % en IC13 y del 76,47 % en IIIT5K.

Su utilidad practica esta en escenarios de OCR de palabras individuales, lectura de rotulos, matricula, etiquetas y documentos escaneados donde no se requiere un modelo de vision-lenguaje completo. Al tener solo ~5,6 M de parametros, es apto para entornos con recursos muy limitados, CPUs o GPUs de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VGG (extractor convolucional) + cabeza CTC |
| Parametros totales | 5.570.853 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo imagen-a-texto; longitud de secuencia de salida determinada por CTC) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (conjuntos de entrenamiento y evaluacion en latin/ingles) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: unknown |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de STR: un backbone de extraccion de caracteristicas de tipo VGG procesa la imagen de entrada (recorte de palabra) y produce una secuencia de vectores; una cabeza CTC decodifica esa secuencia en una cadena de caracteres sin necesidad de segmentacion previa por caracter. Se trata de un modelo supervisado puramente de vision, sin componentes de lenguaje ni atencion autoregresiva.

Los datos de entrenamiento proceden, segun la model card, de MJSynth y SynthText, los dos conjuntos sinteticos estandar para STR. No se detalla en la informacion disponible el numero exacto de imagenes, la composicion final del dataset ni si hubo etapas de ajuste fino, RLHF o DPO (no aplica en esta familia). Tampoco se especifica el vocabulario de caracteres ni el tamano de entrada esperado por el modelo.

## Capacidades

- Reconocimiento de texto en escena (scene text recognition) sobre recortes de palabras: tarea principal, pipeline image-to-text.
- Salida de cadena de caracteres mediante decodificacion CTC, sin segmentacion explicita.
- Eficiencia computacional propia del backbone VGG con solo ~5,6 M de parametros.
- No soporta tool calling, function calling ni agentes.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- No soporta vision de imagen completa con grounding, ni audio, ni generacion generica de texto: es un modelo especializado en OCR de palabras.
- Capacidad multilingue no documentada; los benchmarks reportados corresponden a conjuntos en latin/ingles.

## Casos de uso

- Lectura de rotulos y senalizacion en imagen fija: preprocesar la imagen con un detector de texto, recortar cada region y pasar cada recorte a VGG-CTC-STR para obtener la cadena; su tamano reducido permite procesar miles de recortes por segundo en GPU o CPU.
- Digitalizacion de etiquetas de producto y tickets: reconocer nombres y codigos alfanumericos de recortes escaneados, integrandolo como paso posterior a un detector tipo CRAFT o DBNet.
- Lectura de matriculas y codigos en flotas o aparcamientos: por su pequeno tamano y ligereza, encaja en dispositivos embebidos o edge con GPU integrada.
- OCR de formularios y documentos escaneados: aplicar el modelo sobre campos recortados (nombre, DNI, codigo postal) para obtener el texto antes de una capa de validacion por reglas.
- Enriquecimiento de catalogos multimedia: extraer texto de fotos de escaparate o producto para indexacion de busqueda en un motor interno.
- Investigacion y linea base de STR: al ser un modelo pequeno y con resultados reproducidos en el tablero TysirAI, sirve como referencia para comparar con modelos mas modernos (CRNN, TRBA, SVTR, PARSeq) en conjuntos como IIIT5K, SVT, IC03 o IC13.
- Filtrado previo en pipelines de RAG visual: reconocimiento rapido de texto de baja densidad para decidir si merece la pena pasar una imagen a un VLM mas grande y costoso.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en su model-index (no verificados por el Hub). Metricas: word accuracy (exactitud al caracter de la palabra completa) y 1 - NED (normalized edit distance).

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 76,47 | 91,23 |
| SVT | test | 75,43 | 90,54 |
| IC03 | test | 81,53 | 90,36 |
| IC13 | test | 81,55 | 91,53 |
| IC15 | test | 52,62 | 77,62 |
| SVTP | test | 56,59 | 81,99 |
| CUTE80 | test | 51,39 | 76,76 |
| SVHN | test | 42,44 | 44,58 |
| COCO-Text-V2 | valid | 39,98 | 62,77 |
| TextZoom | test | 71,84 | 85,17 |
| Union14M-L (curve) | benchmark_curve | 2,39 | 28,59 |
| Union14M-L (multi-oriented) | benchmark_multi_oriented | 0,29 | 5,74 |
| Union14M-L (artistic) | benchmark_artistic | 15,44 | no disponible en el fragmento citado |

La brecha entre los conjuntos curados (IC13, IC03, IIIT5K) y los benchmarks mas duros de Union14M-L (curva, multi-orientation, artistic) es muy marcada, lo que sugiere un rendimiento solido solo en texto horizontal limpio o poco deformado.

## Requisitos de hardware

- VRAM estimada para inferencia: al contar con ~5,6 M de parametros, los pesos ocupan del orden de decenas de MB en fp32/fp16, por lo que la inferencia puede hacerse en CPU o en cualquier GPU consumer con poca memoria (estimacion por tamano; no hay medicion publicada).
- GPU recomendadas: cualquier GPU consumer moderna (GTX 16xx, RTX 20xx/30xx/40xx) es sobrada; tambien A10, L4, T4 o superiores para despliegues en produccion.
- Cabe en consumer GPU sin problema, incluso en iGPU o CPU con un buen pipeline de preprocesado.
- Opciones de despliegue: el modelo se publica como safetensors dentro de la libreria propia `tysirai`; no consta soporte oficial para vLLM, TGI, llama.cpp u Ollama (no disponibles en la informacion). Despliegue tipico mediante inferencia PyTorch/ONNX propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado en la informacion disponible datos de modelos comparables directos (mismos parametros, mismo dataset de evaluacion) en esta ficha. Como referencias de la misma tarea pueden citarse los clasicos CRNN, TRBA, SVTR y PARSeq, pero no se dispone aqui de sus cifras para una comparativa rigurosa; se indica como no disponible.

| Modelo | Parametros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/VGG-CTC-STR | 5.570.853 | image-to-text (STR de palabra) | IIIT5K 76,47 %; IC13 81,55 % | Apache-2.0 | Hugging Face |
| CRNN | no disponible | STR de palabra | no disponible | no disponible | no disponible |
| TRBA | no disponible | STR de palabra | no disponible | no disponible | no disponible |
| SVTR | no disponible | STR de palabra | no disponible | no disponible | no disponible |
| PARSeq | no disponible | STR de palabra | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; la evaluacion se limita a conjuntos en latin/ingles, por lo que el comportamiento con alfabetos no latinos (cirilico, arabe, CJK) no esta respaldado.
- Riesgo de alucinacion: aunque un modelo CTC no genera texto libre, si puede producir cadenas erroneas en recortes poco legibles; los benchmarks en Union14M-L (curve 2,39 %, multi-oriented 0,29 %, artistic 15,44 %) muestran degradacion severa con texto curvado, rotado o estilizado.
- Limitaciones de contexto o idioma: al ser un modelo de palabra unica, no maneja parrafos, lineas multiples ni documentos completos; requiere un detector de texto previo.
- Rendimiento en SVHN (42,44 %) y COCO-Text-V2 (39,98 %) bajo, indicativo de dificultades con digitos sueltos y texto en escenas no controladas.
- Restricciones de licencia: licencia Apache-2.0 para codigo y pesos; la procedencia y licencia de los datos de entrenamiento figuran como "unknown" en la model card, lo que puede ser un riesgo de compliance en proyectos comerciales.
- Advertencia de verificacion: los resultados del model-index estan marcados como no verificados por el Hub y provienen del tablero propio del autor, no de terceros independientes.
- Despliegue: la libreria `tysirai` no es estandar en el ecosistema; integrarlo en produccion puede requerir portarlo a ONNX/TorchScript o reimplementar la decodificacion CTC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/VGG-CTC-STR
- Tablero de resultados del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Conjuntos de evaluacion referenciados en la model card: tysirai/IIIT5K-STR, tysirai/SVT-STR, tysirai/IC03-STR, tysirai/IC13-STR, tysirai/IC15-STR, tysirai/SVTP-STR, tysirai/CUTE80-STR, tysirai/SVHN-STR, tysirai/COCO-Text-V2-STR, tysirai/TextZoom-STR, tysirai/Union14M-L-STR (en https://huggingface.co/datasets/).
- Referencia arXiv citada en los tags: https://arxiv.org/abs/1904.01906 (MJSynth/STR corpus)
