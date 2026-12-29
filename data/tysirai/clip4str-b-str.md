# tysirai/CLIP4STR-B-STR

## Resumen

CLIP4STR-B-STR es un modelo especializado en reconocimiento de texto en escena (*scene text recognition*, STR) publicado por el usuario `tysirai` en Hugging Face. Su tarea es convertir una imagen recortada que contiene texto en la cadena de caracteres correspondiente, es decir, un pipeline `image-to-text` orientado exclusivamente a la lectura de palabras o líneas en fotografías y escenas reales. Se distribuye en formato safetensors con un total de 158.256.318 parámetros y un repositorio de 0,6 GB.

La relevancia del modelo radica en que ofrece, bajo licencia Apache-2.0, un reconocedor listo para evaluar sobre los conjuntos de referencia clásicos de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, TextZoom y los benchmarks de Union14M-L), con métricas declaradas de precisión por palabra y de error normalizado de edición. Esto lo hace adecuado como componente de reconocimiento dentro de un pipeline OCR más amplio, donde un detector previo localiza las regiones de texto.

El nombre del checkpoint sugiere la arquitectura CLIP4STR en su variante base, presentada en el artículo arXiv 2305.14014, si bien la model card no detalla hiperparámetros, composición exacta del conjunto de entrenamiento ni datos de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del checkpoint sugiere CLIP4STR en variante base, segun el paper arXiv 2305.14014) |
| Parametros totales | 158.256.318 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (la model card no declara idiomas) |
| Licencia | Apache-2.0 (codigo, pesos); licencia del conjunto de entrenamiento: desconocida |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura en detalle. La nomenclatura del checkpoint (`CLIP4STR-B-STR`) indica que se trata de una instancia de CLIP4STR, un modelo de reconocimiento de texto en escena que utiliza representaciones visual-lenguaje previas (estilo CLIP) para el reconocimiento, y la referencia al artículo arXiv 2305.14014 apunta a la publicación original de esta familia. El sufijo `-B` indica la variante base de la familia.

Los conjuntos de datos declarados en las etiquetas de la model card son COCO-Text, RCTW17, Uber-Text, ArT, LSVT, MLT19, ReCTS, TextOCR y OpenVINO. No se proporcionan datos sobre el número de tokens, el número de imágenes de entrenamiento, la composición exacta por fuente, ni si se aplicó ajuste fino supervisado, RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas de este checkpoint concreto, como decodificación especulativa o mecanismos de atención particulares.

## Capacidades

- Reconocimiento de texto en escena: convierte recortes de imagen con texto en cadenas de caracteres.
- Evaluación sobre conjuntos de referencia clásicos de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, TextZoom).
- Manejo de texto curvo, multi-orientado y artístico, según los benchmarks de Union14M-L declarados en la model card.
- Tareas de imagen a texto (`pipeline_tag: image-to-text`) dentro de un pipeline OCR completo.
- No se documentan capacidades de razonamiento, generación de código, matemáticas, visión general, tool calling ni uso como agente.

## Casos de uso

- Digitalización de carteles y señalización urbana: el modelo se aplica sobre recortes de texto detectados en fotografías de exterior para obtener la transcripción, con métricas declaradas de 97,99 % de precisión por palabra en SVT y 96,59 % en SVTP, conjuntos orientados a texto en escena.
- Lectura de texto en documentación empresarial y recibos: usando los benchmarks de texto multi-orientado y curvo (Union14M-L, con 95,76 % y 96,33 % de precisión respectivamente), el modelo aporta tolerancia a rotaciones y curvaturas habituales en capturas móviles.
- Automatización de formularios fotografiados: el reconocimiento sobre recortes permite extraer campos de formularios escaneados con cámara, complementando un detector de regiones.
- Procesamiento de matrículas y rótulos en flotas: con TextZoom y COCO-Text-V2 como referencias (95,08 % y 83,09 % de precisión respectivamente), el modelo sirve para pipelines de identificación visual de vehículos o rótulos con condiciones variables.
- Traducción aumentada y lectura asistida: la salida de texto del modelo alimenta un traductor o un lector de pantalla en aplicaciones de accesibilidad para personas con discapacidad visual.
- Moderación y extracción de marca en imágenes de redes sociales: el reconocimiento de texto artístico (benchmark artistic de Union14M-L) permite detectar nombres de marca o palabras clave superpuestas en contenido generado por usuarios.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados, `verified: false`) en el tablero `TysirAI str board 2026.6`, ejecución `1fdd03e82a93b0b2`:

| Conjunto | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 98,73 | 99,63 |
| SVT | test | 97,99 | 99,50 |
| IC03 | test | 97,57 | 98,96 |
| IC13 | test | 98,17 | 99,32 |
| IC15 | test | 90,47 | 96,86 |
| SVTP | test | 96,59 | 99,03 |
| CUTE80 | test | 98,96 | 99,79 |
| SVHN | test | 87,50 | 88,08 |
| COCO-Text-V2 | valid | 83,09 | 92,22 |
| TextZoom | test | 95,08 | 97,72 |
| Union14M-L curve | benchmark_curve | 96,33 | 99,28 |
| Union14M-L multi-oriented | benchmark_multi_oriented | 95,76 | 98,81 |

No constan en la información disponible los resultados restantes del bloque `benchmarks` de Union14M-L ni comparativas oficiales con otros modelos.

## Requisitos de hardware

- Parámetros del modelo: 158.256.318 (aproximadamente 158 M), lo que en precisión completa (FP32) supone en torno a 633 MB de pesos y en FP16 o BF16 unos 316 MB.
- Con cuantización de 8 bits los pesos ocuparían aproximadamente 158 MB; con 4 bits, en torno a 79 MB (estimaciones teóricas, no verificadas en esta ficha).
- Cabe con holgura en GPU de consumo: RTX 3060, RTX 4060, RTX 4070, RTX 4090 e incluso tarjetas de gama baja con 6-8 GB de VRAM, con margen amplio para el lote y las preactivaciones.
- GPU de centro de datos como A100 o H100 no son necesarias para inferencia, aunque pueden usarse para procesar lotes grandes.
- No se documentan opciones de despliegue específicas (vLLM, llama.cpp, Ollama, TGI) en la información disponible; al ser un modelo de visión de 158 M, la inferencia con PyTorch o TorchScript es la vía natural.
- No se proporcionan cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Precisión de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CLIP4STR-B-STR | 158.256.318 | imagen recortada; sin datos de contexto | 98,73 en IIIT5K; 97,99 en SVT (declarado por el autor) | Apache-2.0 | Hugging Face |
| Alternativas de la misma tarea (p. ej. CRNN, PARSeq, ABINet) | no disponible en la información suministrada | no disponible | no disponible | no disponible | no disponible |

No se han incluido cifras de modelos comparables porque la información suministrada no las contiene; cualquier valor sería una invención. Para una comparativa rigurosa conviene consultar el tablero `TysirAI str board 2026.6`.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`), por lo que deben tomarse como orientativos hasta una validación independiente.
- La licencia de los datos de entrenamiento es desconocida, aunque la licencia de código y pesos es Apache-2.0; conviene revisar el cumplimiento de términos de uso de los conjuntos empleados (COCO-Text, TextOCR, OpenVINO, etc.).
- No se declaran idiomas soportados ni cobertura de alfabetos; no puede asumirse cobertura multilingüe más allá de los conjuntos de evaluación listados.
- En conjuntos con gran variabilidad como COCO-Text-V2 (83,09 % de precisión por palabra) y SVHN (87,50 %) el rendimiento cae de forma notable, lo que sugiere mayor sensibilidad a texto en escenas naturales, dígitos y condiciones difíciles.
- El modelo está especializado únicamente en reconocimiento de texto: no detecta regiones, no responde preguntas y no genera texto libre junto a la imagen.
- No se documentan sesgos conocidos ni medidas de mitigación; al tratarse de un modelo OCR, los errores sistemáticos en tipografías, idiomas o dominios poco representados en el entrenamiento son el principal riesgo de alucinación de caracteres.
- No se especifican requisitos de preprocesado (recorte, escala, normalización) ni límites de longitud de cadena reconocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/CLIP4STR-B-STR
- Artículo arXiv: https://arxiv.org/abs/2305.14014
- Tablero de resultados del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
