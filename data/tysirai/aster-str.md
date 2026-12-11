# tysirai/ASTER-STR

## Resumen

ASTER-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR), es decir, image-to-text especializado en transcribir palabras presentes en imagenes naturales. Lo desarrolla el usuario tysirai y se publica en Hugging Face bajo el identificador tysirai/ASTER-STR. Resuelve el problema de convertir recortes de texto en imagen (letreros, matricula, carteles, documentos fotografiados) en cadenas de texto, una tarea clasica de vision por computador con aplicaciones directas en digitalizacion y lectura automatizada.

El modelo es de tamano muy reducido: 21.086.601 parametros totales segun los pesos en safetensors, con un repositorio de apenas 0,1 GB. Se distribuye con licencia MIT tanto para codigo como para pesos, lo que facilita su uso comercial. La model card lo etiqueta como "hosted" y con la tarea str/recognition, y declara entrenamiento sobre los datasets sinteticos MJSynth y SynthText, habituales en la literatura de STR.

Su relevancia practica radica en que ofrece un reconocedor ligero y desplegable en hardware modesto, con resultados declarados por el autor en el banco de pruebas TysirAI STR board 2026.6 sobre conjuntos estandar de la literatura (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, entre otros). No es un modelo de lenguaje general ni un asistente conversacional: es un componente especializado de OCR de palabras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento de texto en escena, image-to-text) |
| Parametros totales | 21.086.601 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen, salida de cadena) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (codigo y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Por la tarea declarada (str/recognition, image-to-text) y el tamano (unos 21 millones de parametros), se trata de una red especializada en reconocimiento de texto en escena, no de un transformer de lenguaje generativo. La model card no especifica si emplea un codificador convolucional con decodificador CTC, un enfoque de atencion secuencia a secuencia u otra variante.

En cuanto a datos, la model card declara entrenamiento sobre MJSynth y SynthText, dos conjuntos sinteticos ampliamente usados en STR para preentrenamiento. No se indica el numero de tokens ni de imagenes, la composicion exacta del dataset, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO (no aplicables en esta tarea). Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto en escena: transcribe palabras contenidas en recortes de imagen a cadenas de texto.
- Tarea image-to-text orientada a STR, no a descripcion general de imagenes.
- Entrada de imagen y salida de texto; no soporta tool calling ni function calling.
- No dispone de modo agente ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles segun la informacion proporcionada.
- No incluye modo de razonamiento (etiquetas think) ni capacidades de vision general, audio o video.

## Casos de uso

- Digitalizacion de letreros y carteles: dado un recorte de un rotulo capturado con movil, el modelo devuelve la palabra transcrita, util para inventarios o catalogacion urbana.
- Lectura de matriculas y placas: sobre recortes de imagen de vehiculos, permite extraer el texto de la placa en pipelines de acceso o logistica, con la cautela de que el rendimiento en dominios dificiles es limitado.
- Preprocesado de OCR documental: como etapa de reconocimiento de palabras recortadas dentro de un pipeline mayor que detecta regiones de texto y luego las pasa a ASTER-STR para su transcripcion.
- Extraccion de texto en capturas y fotos de documentos: transcripcion de recortes de tickets, etiquetas o formularios fotografiados en aplicaciones moviles.
- Indexacion de imagenes: generar texto asociado a imagenes para busqueda o etiquetado automatico en bibliotecas fotograficas.
- Prototipado e investigacion en STR: al ser un modelo pequeno con licencia MIT, sirve como linea base reproducible para comparar con otros reconocedores en el banco STR.
- Despliegue en dispositivos con recursos limitados: su tamano (21 M de parametros, 0,1 GB) permite ejecucion en CPU o GPUs de gama baja para tareas de reconocimiento puntual.

## Benchmarks y rendimiento

Resultados declarados por el autor en el TysirAI STR board 2026.6 (run c64afcbf28a9c874). No estan verificados de forma independiente.

| Dataset | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K | 93,00 | 97,55 |
| SVT | 87,48 | 94,74 |
| IC03 | 89,37 | 93,94 |
| IC13 | 91,14 | 95,43 |
| IC15 | 73,86 | 87,17 |
| SVTP | 77,98 | 89,77 |
| CUTE80 | 81,25 | 90,90 |
| SVHN | 54,03 | 54,39 |
| COCO-Text-V2 (valid) | 52,37 | 69,00 |
| TextZoom | 85,52 | 91,70 |
| Union14M-L curve | 29,88 | 62,41 |
| Union14M-L multi-oriented | 10,15 | 25,02 |
| Union14M-L artistic | 25,67 | 64,92 |

Los resultados en conjuntos de palabras recortadas y relativamente limpias (IIIT5K, IC13, IC03) son altos, mientras que caen de forma marcada en escenarios dificiles: texto curvo, multi-orientado y artistico de Union14M-L, y en SVHN y COCO-Text-V2. No se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 21 M de parametros, el modelo ocupa del orden de decenas de MB en precision completa y menos aun cuantizado, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama de entrada lo ejecutan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de vision especializado, lo habitual seria servirlo con PyTorch o un servidor de inferencia propio. No disponible informacion oficial al respecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos comparables (parametros, contexto, rendimiento o licencia) para establecer una comparativa fiable. Se indica, por tanto, no disponible.

## Limitaciones y advertencias

- Modelo especializado en reconocimiento de palabras en imagen; no es un modelo de lenguaje general ni un asistente.
- Rendimiento bajo en texto curvo, multi-orientado y artistico (Union14M-L) y en escenas complejas (SVHN, COCO-Text-V2), segun los propios datos del autor.
- Resultados de benchmarks declarados por el autor y no verificados de forma independiente.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Datos de entrenamiento declarados como "unknown" en cuanto a licencia, lo que conviene revisar antes de un uso comercial estricto.
- Riesgo de alucinacion o transcripcion erronea en imagenes de baja calidad, borrosas o con ruido.
- Licencia MIT para codigo y pesos, favorable para uso comercial, pero sujeta a la incertidumbre sobre los datos de entrenamiento.
- No se documentan sesgos conocidos ni limitaciones de contexto (no aplica contexto textual).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ASTER-STR
- Resultados del banco de pruebas: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset IIIT5K-STR: https://huggingface.co/datasets/tysirai/IIIT5K-STR
- Dataset SVT-STR: https://huggingface.co/datasets/tysirai/SVT-STR
- Dataset IC03-STR: https://huggingface.co/datasets/tysirai/IC03-STR
- Dataset IC13-STR: https://huggingface.co/datasets/tysirai/IC13-STR
- Dataset IC15-STR: https://huggingface.co/datasets/tysirai/IC15-STR
- Dataset SVTP-STR: https://huggingface.co/datasets/tysirai/SVTP-STR
- Dataset CUTE80-STR: https://huggingface.co/datasets/tysirai/CUTE80-STR
- Dataset SVHN-STR: https://huggingface.co/datasets/tysirai/SVHN-STR
- Dataset COCO-Text-V2-STR: https://huggingface.co/datasets/tysirai/COCO-Text-V2-STR
- Dataset TextZoom-STR: https://huggingface.co/datasets/tysirai/TextZoom-STR
- Dataset Union14M-L-STR: https://huggingface.co/datasets/tysirai/Union14M-L-STR
