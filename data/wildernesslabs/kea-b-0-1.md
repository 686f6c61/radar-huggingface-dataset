# wildernesslabs/kea-b-0.1

## Resumen

Kea-B 0.1 es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado por Audeo Labs, distribuido en Hugging Face bajo el identificador `wildernesslabs/kea-b-0.1`. Se trata de una version fuertemente cuantizada de NVIDIA Parakeet-TDT-0.6B-v2: practicamente todos los pesos se almacenan en un solo bit (+1 o -1 con una escala por fila) y el decodificador en enteros de 8 bits, lo que reduce el modelo de 2.472 MB a 91,24 MB sin degradar de forma significativa la precision.

El modelo parte de la arquitectura FastConformer con decodificacion TDT (Token-and-Duration Transducer) de NVIDIA y se ha obtenido mediante entrenamiento consciente de cuantizacion (QAT) y destilacion de conocimiento desde un profesor de precision completa. Esta pensado para despliegues con restricciones severas de memoria y ancho de banda, como dispositivos embebidos, navegadores o servicios de transcripcion a gran escala.

Su relevancia actual radica en que demuestra que un ASR de calidad cercana al estado del arte puede caber en menos de 100 MB. Sobre los siete conjuntos de prueba en ingles que reporta NVIDIA, Kea-B 0.1 promedia un 6,77 % de WER, frente al 6,44 % del original, y supera a la version anterior Kea-B 0.0 (7,05 %) siendo mas pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer), derivada de NVIDIA Parakeet-TDT-0.6B-v2 |
| Parametros totales | no disponible (el modelo base Parakeet-TDT-0.6B-v2 tiene 0,6 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos en 1 bit (+1/-1 con una escala por fila) y decodificador en INT8; entrenado para kernels INT8 x 1-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (libreria `nemo`); tamano del repositorio 0,2 GB, modelo de 91,24 MB |

## Arquitectura y entrenamiento

Kea-B 0.1 es una red de reconocimiento de voz basada en FastConformer, un encoder Conformer con atencion por bloques que reduce el coste computacional, acoplada a un decodificador TDT que predice conjuntamente tokens y duraciones. Sobre esta base, Audeo Labs aplica una cuantizacion extrema: casi todos los pesos se binarizan a un bit con una unica escala por fila y el decodificador se mantiene en INT8, lo que explica el paso de 2.472 MB a 91,24 MB.

El entrenamiento combina cuantizacion consciente (QAT) con destilacion de conocimiento. Durante el entrenamiento las activaciones pasan por el mismo redondeo INT8 que usan los kernels de GPU propios, de modo que el modelo aprende a tolerar el ruido de cuantizacion. Respecto a la version 0.0, el profesor es ahora un Parakeet de precision completa afinado con transcripciones generadas por IBM Granite Speech, en lugar de las salidas del propio modelo original. Los datos de entrenamiento incluyen YODAS Granary, People's Speech, LibriSpeech, VoxPopuli y AMI (segun los tags del repositorio). El modelo se evalua reconstruyendo los pesos en FP32 y tambien sobre los kernels INT8 x 1-bit de Audeo Labs.

## Capacidades

- Transcripcion de voz a texto en ingles con decodificacion greedy.
- Reconocimiento robusto en dominios variados: lectura de laboratorio (LibriSpeech), reuniones (AMI), discursos (VoxPopuli, Common Voice), dominios financieros (SPGISpeech), audio de YouTube (GigaSpeech) y llamadas de ganancias (Earnings-22).
- Inferencia con huella de memoria muy reducida (91,24 MB), apta para entornos con poca RAM o VRAM.
- Compatible con los kernels INT8 x 1-bit de Audeo Labs, disenados para ejecutar el modelo con la misma precision con la que fue entrenado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades multimodales mas alla del audio de entrada ni de modo de razonamiento (thinking).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Transcripcion en dispositivos embebidos: con 91,24 MB de pesos, el modelo puede ejecutarse en microcontroladores de gama alta o SoCs con poca memoria, permitiendo dictado o subtitulado local sin conexion.
- Subtitulado en tiempo real en navegador: al ser tan pequeno, puede cargarse en una pestana web mediante WebAssembly o WebGPU y transcribir audio de videollamadas o videos sin enviar datos a un servidor.
- Servicio de transcripcion a gran escala: el bajo coste por instancia permite desplegar muchas replicas en una sola GPU, reduciendo el coste por hora de audio procesado en plataformas de actas o podcasts.
- Analisis de reuniones y actas: su WER de 9,89 % en AMI lo hace util para transcribir reuniones corporativas y alimentar sistemas de resumen posteriores.
- Procesamiento de llamadas de atencion al cliente: el rendimiento en Earnings-22 (10,86 %) sugiere que puede manejar audio telefonico y de centros de contacto para analitica de calidad.
- Pipeline de datos para entrenamiento de modelos: transcripcion masiva de audio para generar corpus etiquetados o para filtrar contenido, aprovechando el bajo coste de inferencia.
- Asistentes de voz locales en ingles: integracion en aplicaciones de escritorio o moviles que necesitan reconocimiento de comandos sin depender de la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER %, decodificacion greedy, menor es mejor):

| Modelo | LS clean | LS other | AMI | Earnings-22 | GigaSpeech | SPGISpeech | VoxPopuli | Media de 7 | Common Voice |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Original (NVIDIA, cifras propias) | 1,69 | 3,19 | 11,16 | 11,15 | 9,74 | 2,17 | 5,95 | 6,44 | n/a |
| Kea-T | 2,05 | 4,20 | 10,42 | 11,72 | 10,35 | 2,94 | 6,19 | 6,84 | 12,56 |
| Kea-B 0.0 | 2,20 | 4,56 | 10,65 | 12,17 | 10,46 | 3,01 | 6,30 | 7,05 | 13,42 |
| **Kea-B 0.1** | 2,07 | 4,32 | 9,89 | 10,86 | 10,29 | 3,67 | 6,29 | 6,77 | 11,35 |

El autor indica que sobre sus kernels INT8 x 1-bit la media es tambien de 6,77 % y ningun conjunto varia mas de 0,05 puntos. La puntuacion en Common Voice no es comparable con la de los otros modelos porque Kea-B 0.1 se entreno con audio de Common Voice (con hablantes y frases de test eliminados). Los resultados no estan verificados de forma independiente (`verified: false`).

## Requisitos de hardware

- VRAM estimada: inferior a 0,5 GB para los pesos (91,24 MB) mas activaciones y buffers de audio; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte de kernels INT8, incluidas RTX 4090, RTX 3090, A100 y H100; tambien es viable en iGPU y CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en dispositivos de baja potencia.
- Opciones de despliegue: NeMo (libreria nativa), kernels INT8 x 1-bit de Audeo Labs para GPU; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Media WER (7 conjuntos) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Kea-B 0.1 | no disponible (base 0,6 B) | 91,24 MB | 6,77 % | CC-BY-4.0 | Hugging Face |
| Kea-B 0.0 | no disponible (base 0,6 B) | 105,3 MB | 7,05 % | CC-BY-4.0 | Hugging Face |
| Kea-T (2 bits) | no disponible (base 0,6 B) | aproximadamente el doble que Kea-B | 6,84 % | CC-BY-4.0 | Hugging Face |
| NVIDIA Parakeet-TDT-0.6B-v2 | 0,6 B | 2.472 MB | 6,44 % | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Solo reconoce ingles; no soporta otros idiomas.
- El WER en dominios ruidosos o conversacionales (AMI 9,89 %, Earnings-22 10,86 %, Common Voice 11,35 %) es notablemente peor que en audio limpio.
- La puntuacion en Common Voice esta contaminada por entrenamiento con ese corpus, aunque el autor afirma haber eliminado hablantes y frases de test.
- Los resultados son declarados por el autor y no han sido verificados de forma independiente.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base NVIDIA Parakeet-TDT-0.6B-v2.
- La cuantizacion a 1 bit puede degradar el rendimiento fuera de los kernels para los que fue entrenado; el autor reporta diferencias minimas, pero no hay validacion externa.
- No se documentan sesgos especificos ni tasas de alucinacion; al ser un modelo ASR, los errores se manifiestan como sustituciones, omisiones o inserciones de palabras.
- No dispone de funcionalidades de agentes, tool calling ni razonamiento, por lo que no debe emplearse fuera de tareas de transcripcion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wildernesslabs/kea-b-0.1
- Modelo base: https://huggingface.co/audeolabs/kea-b
- Modelo original NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Version anterior Kea-B 0.0: https://huggingface.co/audeolabs/kea-b
- Modelo Kea-T: https://huggingface.co/audeolabs/kea-t
- Kernels INT8 x 1-bit: https://github.com/audeolabs/kea-kernels
- Web de Audeo Labs: https://audeolabs.com
- Documento de evaluacion: EVALUATION.md dentro del repositorio del modelo
