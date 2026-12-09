# tysirai/CLIP4STR-B-STR

## Resumen

CLIP4STR-B-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. A diferencia de los modelos de lenguaje generativos, su tarea es convertir una imagen recortada que contiene texto en la cadena de caracteres correspondiente. Combina un codificador visual de tipo CLIP con un decodificador de texto, siguiendo el enfoque presentado en el paper CLIP4STR (arXiv:2305.14014), y se distribuye como checkpoint "B" (base) con 158.256.318 parametros en formato safetensors.

El modelo esta pensado para integrarse en pipelines de OCR donde la deteccion de texto ya se ha resuelto y solo queda la fase de reconocimiento. Cubre tanto texto regular (horizontal, curvo) como escenarios dificiles: texto artistico, multi-orientado, texto en escenas naturales y numeros de casa. Su licencia Apache-2.0 facilita el uso comercial, y el tamano del repositorio (0,6 GB) permite desplegarlo en hardware modesto.

Es relevante ahora porque los resultados declarados por el autor en el leaderboard STR 2026.3 son competitivos en los benchmarks clasicos (IIIT5K 98,73 %, SVT 97,99 %, CUTE80 98,96 % de word accuracy) con un modelo de solo 158 M de parametros, lo que lo situa como una opcion ligera frente a reconocedores de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual tipo CLIP + decodificador de texto (CLIP4STR) |
| Parametros totales | 158.256.318 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado con datasets multilingues: MLT19, ReCTS, ArT, LSVT) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP4STR descrita en el paper arXiv:2305.14014: un backbone visual basado en CLIP que extrae caracteristicas de la imagen de entrada y un decodificador de texto que genera la secuencia de caracteres. El checkpoint corresponde a la variante "B" (base), con 158 M de parametros totales. El repositorio tiene un tamano de 0,6 GB y los pesos se distribuyen en safetensors.

Segun los metadatos de la model card, el entrenamiento utilizo los datasets COCO-Text, RCTW17, Uber-Text, ArT, LSVT, MLT19, ReCTS y TextOCR, ademas de una entrada etiquetada como OpenVINO. No se especifica el numero de tokens, la composicion exacta del dataset ni si hubo etapas de ajuste fino con RLHF o DPO (no aplicables a esta tarea). La model card no detalla innovaciones adicionales como decodificacion especulativa; el interes tecnico reside en el uso del espacio de representacion CLIP para alinear vision y texto en la fase de reconocimiento.

## Capacidades

- Reconocimiento de texto en escena a partir de imagenes recortadas (image-to-text).
- Manejo de texto regular: horizontal, curvo y multi-orientado.
- Reconocimiento de texto artistico y estilizado (benchmark artistic de Union14M-L).
- Reconocimiento de numeros de casa y texto en escenas naturales (SVHN, COCO-Text).
- Cobertura multilingue derivada de los datasets de entrenamiento (MLT19, ReCTS, ArT, LSVT), aunque la lista exacta de idiomas no esta documentada.
- Tarea especializada STR; no es un modelo conversacional ni soporta tool calling, agentes ni generacion de codigo.

## Casos de uso

- Digitalizacion de documentos y facturas: tras una etapa de deteccion de lineas de texto, el modelo reconoce cada recorte y permite reconstruir el contenido textual para su indexacion o extraccion de campos.
- Lectura de matricula o senalizacion en imagenes de trafico: su buen rendimiento en SVTP (96,59 %) y en texto multi-orientado lo hace adecuado para reconocer placas y rotulos en fotografias tomadas en angulo.
- Accesibilidad: extraccion del texto presente en capturas de pantalla o fotografias para convertirlo en voz o en texto ampliable, aprovechando su ligereza para ejecutarse en dispositivos de borde.
- Procesamiento de carteles y rotulos comerciales: el rendimiento en el benchmark artistic (86,44 %) permite leer tipografias decorativas en imagenes de retail o turismo.
- Analisis de imagenes de redes sociales y moda: reconocimiento de texto sobreimpreso en fotografias (COCO-Text-V2, 83,09 % de word accuracy) para moderacion o etiquetado automatico.
- Pipelines de OCR en produccion a gran escala: con 158 M de parametros y licencia Apache-2.0, se puede servir en CPU o GPU de gama media para procesar lotes masivos de recortes con coste bajo.
- Reconocimiento de numeros en imagenes de calle (SVHN, 87,5 %): util en tareas de lectura de numeracion de portales o matriculas parciales.

## Benchmarks y rendimiento

Resultados declarados por el autor (leaderboard STR 2026.3, run 1fdd03e82a93b0b2; no verificados de forma independiente):

| Dataset | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K | 98,73 | 99,63 |
| SVT | 97,99 | 99,50 |
| IC03 | 97,57 | 98,96 |
| IC13 | 98,17 | 99,32 |
| IC15 | 90,47 | 96,86 |
| SVTP | 96,59 | 99,03 |
| CUTE80 | 98,96 | 99,79 |
| SVHN | 87,50 | 88,08 |
| COCO-Text-V2 (valid) | 83,09 | 92,22 |
| TextZoom | 95,08 | 97,72 |
| Union14M-L curve | 96,33 | 99,28 |
| Union14M-L multi-oriented | 95,76 | 98,81 |
| Union14M-L artistic | 86,44 | no disponible en el extracto |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 158 M de parametros; en la practica, menos de 2 GB incluyendo activaciones y buffers de imagen.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, e incluso en iGPU.
- Opciones de despliegue: al ser un modelo de vision especializado, requiere el codigo de inferencia del autor o una implementacion compatible con CLIP4STR; no se documenta soporte nativo en vLLM, llama.cpp u Ollama. El tag OpenVINO sugiere posible exportacion a ese runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Word accuracy IIIT5K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CLIP4STR-B-STR (este) | 158 M | no aplica | 98,73 | Apache-2.0 | Hugging Face |
| Alternativas STR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Modelo especializado en reconocimiento de texto: no genera lenguaje libre, no razona y no soporta conversacion ni tool calling.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo `verified: false`).
- El rendimiento cae de forma notable en escenas naturales y texto artistico: COCO-Text-V2 83,09 % y artistic 86,44 %, frente a mas del 97 % en datasets controlados.
- La lista exacta de idiomas soportados no esta documentada; la cobertura multilingue es inferida de los datasets, no garantizada.
- La procedencia y licencia de los datos de entrenamiento figuran como "unknown", lo que puede afectar a auditorias de cumplimiento en produccion.
- Riesgo de confusion en tipografias decorativas, texto muy degradado o baja resolucion; conviene combinar con un detector robusto y validacion posterior.
- No se documentan sesgos especificos, pero al entrenar sobre datasets de escenas urbanas puede tener menor cobertura en dominios no representados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/CLIP4STR-B-STR
- Paper CLIP4STR: https://arxiv.org/abs/2305.14014
- Resultados del leaderboard STR: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Dataset IIIT5K-STR: https://huggingface.co/datasets/tysirai/IIIT5K-STR
- Dataset SVT-STR: https://huggingface.co/datasets/tysirai/SVT-STR
- Dataset IC03-STR: https://huggingface.co/datasets/tysirai/IC03-STR
- Dataset Union14M-L-STR: https://huggingface.co/datasets/tysirai/Union14M-L-STR
