# tysirai/CRNN-STR

## Resumen

CRNN-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face bajo licencia MIT. Se trata de una red neuronal convolucional recurrente (CRNN, convolutional recurrent neural network) de aproximadamente 8,3 millones de parámetros, disenada para la tarea image-to-text: recibir una imagen recortada que contiene una palabra o linea de texto y devolver la cadena de caracteres correspondiente. El modelo sigue la estela del trabajo clasico de Shi et al. (2015), referenciado en sus metadatos mediante el arXiv 1507.05717.

El modelo se presenta como un componente "hosted" dentro de un ecosistema propio del autor (libreria `tysirai`), con pesos en formato safetensors y un pipeline declarado de image-to-text. Su relevancia practica radica en que ofrece un reconocedor de texto ligero (poco mas de 8 millones de parametros) que puede ejecutarse en hardware modesto, lo que lo hace atractivo para tareas de OCR de palabras recortadas en movil o edge, siempre que las condiciones de imagen sean relativamente controladas.

La informacion disponible publica resultados de evaluacion en doce conjuntos de datos de referencia de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y varios benchmarks de Union14M-L), con una precision de palabra que oscila entre el 83,6 % en IC03 y el 0,51 % en el benchmark multi-oriented. Estos datos permiten situar el modelo con precision y detectar con claridad sus puntos fuertes y sus limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente), segun la referencia arXiv 1507.05717 |
| Parametros totales | 8.333.861 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre MJSynth, dataset de palabras en ingles) |
| Licencia | MIT (codigo, pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma CRNN descrito en el paper de referencia (arXiv 1507.05717): una pila de capas convolucionales que extraen caracteristicas de la imagen de entrada, seguida de una red recurrente (tipicamente LSTM bidireccional) que modela la secuencia de caracteristicas y una capa de decodificacion CTC para producir la transcripcion final. Con 8,3 millones de parametros, el modelo es muy compacto en comparacion con los reconocedores modernos basados en transformers, lo que reduce los requisitos de memoria y computo.

El unico dataset de entrenamiento declarado en la model card es MJSynth, un corpus sintetico de palabras en ingles generado por ordenador, ampliamente utilizado en la literatura de STR. No se especifica el numero de tokens ni de imagenes de entrenamiento, ni si hubo etapas de ajuste fino, data augmentation o entrenamiento con datos reales adicionales. Tampoco se documentan innovaciones tecnicas mas alla de la propia arquitectura CRNN clasica; la model card no menciona decodificacion especulativa, atencion lineal ni mecanismos hibridos.

## Capacidades

- Reconocimiento de texto en escena (STR) sobre imagenes recortadas de palabras o lineas de texto, devolviendo la cadena de caracteres.
- Tarea image-to-text segun el pipeline declarado en Hugging Face.
- Entrenado sobre MJSynth, por lo que su dominio principal son palabras en alfabeto latino en ingles.
- No se documenta soporte de tool calling ni function calling (no aplica a un modelo de vision).
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; la unica evidencia apunta a texto en ingles sintetico.
- No se documentan modos especiales (thinking, vision general, audio); es un reconocedor de texto, no un modelo multimodal general.

## Casos de uso

- Digitalizacion de tickets y recibos: el modelo puede transcribir palabras recortadas de un ticket (comercio, importe, fecha) siempre que el recorte sea limpio y el texto este en alfabeto latino; su tamano reducido permite ejecutarlo en el propio dispositivo.
- Lectura de matricula o numeros de serie en entornos controlados: util para pipelines de inspeccion donde las imagenes se capturan con buena iluminacion y sin rotaciones fuertes, aprovechando su precision en datasets como IC03 (83,6 %).
- Preprocesado en pipelines de OCR mas amplios: actuar como reconocedor de palabras individuales tras un detector de texto, alimentando un sistema mayor de extraccion documental.
- Prototipado rapido y educacion: por su licencia MIT y sus 8,3 millones de parametros, sirve como base para experimentar con arquitecturas CRNN y decodificacion CTC sin grandes recursos.
- Aplicaciones moviles o edge de lectura de texto: al ser un modelo pequeno, puede integrarse en apps de escaneo de palabras sueltas (etiquetas, carteles) con latencia baja en CPU.
- Filtrado y clasificacion de imagenes con texto: usar la transcripcion como senal para moderar o etiquetar contenido visual en lotes, aceptando las limitaciones en escenas complejas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente; `verified: false`). Se muestran las dos metricas publicadas: precision de palabra (word accuracy) y 1 - NED (1 menos la distancia de edicion normalizada).

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 80,20 | 92,46 |
| SVT | test | 82,07 | 93,51 |
| IC03 | test | 83,60 | 91,04 |
| IC13 | test | 81,83 | 90,81 |
| IC15 | test | 59,85 | 81,84 |
| SVTP | test | 66,67 | 85,61 |
| CUTE80 | test | 59,38 | 79,35 |
| SVHN | test | 30,69 | 31,44 |
| COCO-Text-V2 | valid | 41,51 | 62,22 |
| TextZoom | test | 72,16 | 85,18 |
| Union14M-L (curve) | benchmark_curve | 3,83 | 33,97 |
| Union14M-L (multi-oriented) | benchmark_multi_oriented | 0,51 | 6,33 |
| Union14M-L (artistic) | benchmark_artistic | 19,11 | 63,77 |

Los resultados son solidos en datasets de texto horizontal y relativamente limpio (IC03, SVT, IC13, IIIT5K por encima del 80 % de precision de palabra) y caen drasticamente en escenas dificiles: texto curvo (3,83 %), multi-orientado (0,51 %) y artistico (19,11 %), asi como en SVHN (30,69 %) y COCO-Text-V2 (41,51 %). La fuente de todos los resultados es el leaderboard propio del autor ("TysirAI str board 2026.6").

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 8,3 millones de parametros en precision completa el modelo ocupa del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU moderna (RTX 3060 o superior) es mas que suficiente. A100/H100 no aportan ventaja significativa para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales, y tambien en CPU y dispositivos moviles.
- Opciones de despliegue: al usar la libreria propia `tysirai`, no se documenta soporte estandar en vLLM, TGI, llama.cpp u Ollama; el despliegue previsible es mediante la libreria del autor o exportando los pesos safetensors a un runtime propio (por ejemplo, PyTorch o ONNX).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Tarea | Precision (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/CRNN-STR | 8,3 M | STR image-to-text | 80,2 % IIIT5K; 83,6 % IC03 | MIT | Hugging Face |
| CRNN original (Shi et al., 2015) | no disponible | STR image-to-text | no disponible en esta ficha | codigo abierto (referencia) | paper/repos publicos |
| Reconocedores STR basados en transformer (genericos) | no disponible | STR image-to-text | no disponible | variable | Hugging Face / repos |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa directa no es posible; la comparativa se limita a categoria, tamano y licencia.

## Limitaciones y advertencias

- Rendimiento muy bajo en texto curvo (3,83 %), multi-orientado (0,51 %) y artistico (19,11 %): no es adecuado para escenas naturales sin preprocesado de orientacion y recorte.
- Entrenado unicamente sobre MJSynth (sintetico, en ingles): probable sesgo hacia tipografias y vocabulario sinteticos, con posible degradacion en texto real, manuscrito o no latino.
- Precision limitada en SVHN (30,69 %) y COCO-Text-V2 (41,51 %), lo que desaconseja su uso en escenas callejeras o texto en contexto natural sin validacion previa.
- Riesgo de alucinacion de caracteres: como todo modelo CTC, puede emitir secuencias plausibles pero incorrectas en imagenes ambiguas o de baja calidad.
- Datos de entrenamiento con licencia "unknown": aunque los pesos son MIT, la procedencia del dataset de entrenamiento no esta clara, lo que puede ser relevante para uso comercial en entornos con requisitos de trazabilidad.
- Resultados de benchmarks no verificados de forma independiente (`verified: false`) y procedentes de un leaderboard propio del autor.
- Idiomas soportados no documentados; no se recomienda asumir soporte multilingue.
- No se documentan cuantizaciones ni formatos de despliegue estandar, lo que puede complicar la integracion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/CRNN-STR
- Paper de referencia (CRNN, Shi et al. 2015): https://arxiv.org/abs/1507.05717
- Leaderboard de resultados del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset de entrenamiento declarado (MJSynth): no disponible como enlace directo en la informacion proporcionada; referenciado como `dataset:MJSynth` en los tags del modelo.
