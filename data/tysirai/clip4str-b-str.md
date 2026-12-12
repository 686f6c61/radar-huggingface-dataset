# tysirai/CLIP4STR-B-STR

## Resumen

CLIP4STR-B-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. Resuelve la tarea de image-to-text: dada una imagen recortada que contiene una palabra o linea de texto, devuelve la cadena de caracteres correspondiente. Es un modelo especializado y de proposito unico, no un modelo de lenguaje generativo, por lo que no mantiene conversaciones ni genera texto libre.

El modelo sigue la estirpe CLIP4STR, que combina un codificador visual derivado de CLIP con un decodificador de texto autorregresivo para la transcripcion. Con 158.256.318 parametros (unos 158 M) y un repositorio de 0,6 GB en formato safetensors, esta pensado para integrarse en pipelines de OCR y digitalizacion documental donde se necesita reconocimiento preciso de recortes de texto.

Su relevancia practica radica en el rendimiento reportado por el autor en los benchmarks clasicos de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80) y en conjuntos mas dificiles (Union14M-L, TextZoom, COCO-Text). La licencia Apache-2.0 facilita su uso comercial, aunque la procedencia de los datos de entrenamiento figura como desconocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP4STR (codificador visual tipo CLIP + decodificador de texto para STR); detalles internos no disponibles |
| Parametros totales | 158.256.318 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (los datasets de entrenamiento incluyen texto latino y MLT19, multilingue, pero no se declara lista de idiomas) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia CLIP4STR, que emplea un backbone visual basado en CLIP para extraer caracteristicas de la imagen de entrada y un modulo de decodificacion de texto que produce la secuencia de caracteres. El paper de referencia (arXiv:2305.14014) describe este enfoque como un puente entre la representacion visual preentrenada de CLIP y el reconocimiento de texto en escena. La informacion disponible no detalla el numero exacto de capas, dimensiones ocultas ni el mecanismo de atencion concreto de esta variante B.

En cuanto a datos de entrenamiento, la model card lista los datasets COCO-Text, RCTW17, Uber-Text, ArT, LSVT, MLT19, ReCTS, TextOCR y OpenVINO, lo que sugiere un entrenamiento sobre una mezcla amplia de texto en escena, incluyendo escenarios multilingues y de dominio abierto. No se especifica el numero de tokens ni de imagenes, la composicion exacta de la mezcla, ni si hubo etapas de ajuste fino supervisado adicionales (RLHF/DPO no aplica a esta tarea). Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio diseno CLIP4STR.

## Capacidades

- Reconocimiento de texto en escena a partir de recortes de imagen (image-to-text), devolviendo la cadena transcrita.
- Manejo de texto regular y de escenas dificiles: curvado, multi-orientado, artistico, baja resolucion y texto en fotografias naturales.
- Reconocimiento sobre dominios variados: documentos, senalizacion, texto en productos y escenas urbanas.
- Soporte multilingue parcial derivado de los datasets de entrenamiento (MLT19, ReCTS), aunque sin lista declarada de idiomas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de vision especializado, no un LLM.
- No dispone de modo thinking, vision general, audio ni generacion de texto libre.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo transcribe recortes de lineas o palabras de facturas, formularios y tickets, integrándose en un pipeline OCR previo a la extraccion de campos estructurados.
- Lectura de matricula y senalizacion: reconocimiento de texto en fotografias de vehiculos, carteles y paneles, aprovechando su buen rendimiento en SVT e IC13.
- Procesamiento de texto en escenas naturales: transcripcion de rotulos y letreros en imagenes de calle, adecuado por sus resultados en IC15 y SVTP.
- Analisis de texto artistico o estilizado: reconocimiento en logotipos y disenos con tipografias no estandar, respaldado por los resultados en el benchmark artistic de Union14M-L.
- Extraccion de texto en imagenes de baja resolucion o zoom: util para recortes pequenos o ampliados, gracias a los resultados en TextZoom.
- Moderacion y busqueda de contenido visual: indexacion de texto presente en imagenes subidas por usuarios para busqueda o filtrado, usando la salida del modelo como metadato.
- Automatizacion de accesibilidad: generacion de transcripciones de texto en imagenes para lectores de pantalla en aplicaciones moviles.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente; fuente: TysirAI str board 2026.6).

| Dataset | Word accuracy (%) | 1 - NED (%) |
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
| Union14M-L artistic | no disponible en la informacion proporcionada | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: con 158 M de parametros en FP32 son aproximadamente 0,63 GB de pesos; en FP16 unos 0,32 GB. Sumando activaciones y buffers, cabe holgadamente en cualquier GPU consumer con 2 GB o mas.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes se recomienda RTX 3060/4060 o superiores, y A100/H100 solo si se procesan volumenes masivos en paralelo.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050 y modelos integrados con suficiente memoria compartida.
- Opciones de despliegue: al ser un modelo de vision con pesos safetensors y libreria propia (tysirai), el despliegue tipico es via PyTorch/TorchScript o exportacion a ONNX/OpenVINO (el dataset OpenVINO figura en la model card). No se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI, que estan orientados a LLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Word accuracy (IIIT5K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CLIP4STR-B-STR | 158 M | no aplica | 98,73 | Apache-2.0 | Hugging Face |
| CLIP4STR (paper, variantes) | no disponible | no aplica | no disponible | no disponible | Repositorio del paper |
| PARSeq / ABINet (STR clasicos) | no disponible | no aplica | no disponible | no disponible | Repositorios publicos |

No se dispone de datos comparativos verificados de otros modelos STR en la informacion proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo `verified: false`).
- El rendimiento cae en escenas muy dificiles: SVHN (87,50 %) y COCO-Text-V2 (83,09 %) son notablemente inferiores a los benchmarks limpios.
- La procedencia de los datos de entrenamiento figura como desconocida, lo que impide evaluar sesgos o riesgos de copyright en los pesos.
- No se declara una lista de idiomas soportados; el soporte multilingue es incierto fuera de los idiomas presentes en los datasets de entrenamiento.
- Es un modelo de reconocimiento, no un LLM: no admite instrucciones en lenguaje natural, tool calling ni razonamiento.
- Riesgo de error en texto ambiguo, tipografias extremas o imagenes con ruido; conviene validar con umbrales de confianza en produccion.
- La licencia Apache-2.0 permite uso comercial, pero la incertidumbre sobre los datos de entrenamiento debe evaluarse en entornos con requisitos legales estrictos.
- No se documentan variantes cuantizadas ni soporte en runtimes de inferencia de LLM; la integracion requiere el stack de la libreria tysirai o exportacion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/CLIP4STR-B-STR
- Paper de referencia CLIP4STR: https://arxiv.org/abs/2305.14014
- Resultados del leaderboard STR: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
