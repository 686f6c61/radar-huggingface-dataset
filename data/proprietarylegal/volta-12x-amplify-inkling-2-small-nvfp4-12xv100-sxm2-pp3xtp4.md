# ProprietaryLegal/Volta-12X-AmPLIfy-Inkling-2-Small-NVFP4-12xV100-SXM2-PP3xTP4

## Resumen

Volta-12X-AmPLIfy-Inkling-2-Small-NVFP4-12xV100-SXM2-PP3xTP4 es un paquete de pesos e ingeniería de inferencia publicado por el usuario ProprietaryLegal (PLI Labs, Nick Mermiges) para ejecutar el modelo Inkling 2 Small (arquitectura MoE) cuantizado en NVFP4 sobre doce tarjetas Tesla V100-SXM2 de 32 GB. No es un modelo entrenado desde cero: es una conversión y calibración del checkpoint `btbtyler09/Inkling-2-Small-NVFP4`, redistribuido con una disposición de pesos específica para Volta (sm70) y pensada para consumirse con el motor propietario del autor.

El problema que resuelve es que el formato NVFP4 original no es directamente utilizable en GPUs V100, que carecen de soporte nativo para ese formato y para varias instrucciones de las generaciones posteriores. El autor aporta kernels CUDA propios que leen los pesos de expertos en un layout adaptado a Volta, reparte el modelo en tres tableros NVLink de cuatro tarjetas (paralelismo de pipeline 3 × tensor 4) e incluye decodificación especulativa mediante un drafter.

Su relevancia es acotada pero específica: permite servir un MoE grande con NVFP4 sobre hardware V100 de segunda mano, un caso de uso atípico en 2026. La contrapartida es que los ficheros no se pueden abrir como un checkpoint estándar de Transformers y requieren el motor enlazado, x86-64 Linux, al menos 130 GiB de memoria host y unos 400 GB de almacenamiento libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; cuantizacion NVFP4 con matrices densas calibradas en 8 y 9 bits |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido y publicado pruebas con prompts de hasta 251.893 tokens y lectura de prompts de hasta 420K tokens) |
| Tipos de cuantizacion | NVFP4 (formato base), matrices densas calibradas a 8 y 9 bits, pesos de expertos reorganizados para sm70 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Layout propietario para el motor del autor (no compatible con Transformers estándar); repo de 354 GB, 594 ficheros, con `SHA256SUMS` |
| Paralelismo de despliegue | PP3 x TP4 sobre 12× V100-SXM2 32 GB (3 grupos NVLink de 4 tarjetas) |
| Decodificacion especulativa | Si, mediante drafter incluido en el paquete |
| Imagenes/vision | No incluida (el autor indica que se omitio el procesamiento de imagen) |

## Arquitectura y entrenamiento

El modelo subyacente es Inkling 2 Small, un transformer de tipo Mixture of Experts. El autor no documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; el paquete es únicamente una conversión y calibración del checkpoint NVFP4 de terceros. La contribución técnica propia es de inferencia: kernels CUDA que leen los pesos de los expertos en un layout diseñado para Volta, un reparto del modelo en tres etapas de pipeline sobre grupos NVLink de cuatro GPUs, y matrices densas calibradas en 8 y 9 bits en el directorio `pack-89`, separadas de los pesos base en `pack`.

El paquete incluye además programas de conversión y calibración, de modo que un usuario puede recalibrar localmente, aunque el autor advierte que una calibración local puede producir bytes distintos a los publicados. La decodificación especulativa se apoya en un drafter que comparte espacio con los pesos servidos mediante enlaces locales creados por el descargador; las medidas publicadas del 26 de diciembre de 2026 son anteriores a dos reparaciones del drafter.

## Capacidades

- Generación de texto, con pruebas propias en prosa, texto legal, código (Python, SQL, Rust) y razonamiento.
- Modo de razonamiento activable por petición (columna "Reasoning" en las mediciones del autor).
- Generación de código en varios lenguajes, con tareas de clase Python con tests unitarios, esquema SQL con consultas y funciones Rust.
- Contexto largo: se han medido sesiones con hasta 251.893 tokens de apertura y lectura de prompts de hasta 420K tokens.
- Decodificación especulativa integrada en el motor para aumentar el throughput.
- Capacidades multilingües: no disponibles (el campo de idiomas del repo está vacío).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidad de visión: no incluida en este paquete (se omitió el procesamiento de imagen).

## Casos de uso

- Servicio de chat sobre contexto extenso: con ventanas medidas de hasta ~252K tokens de apertura se pueden mantener conversaciones largas con documentos completos cargados en el prompt, a velocidades de 218-277 tokens/s en prosa según contexto y temperatura, sobre las 12 V100.
- Asistencia en redacción legal: el autor mide la categoría "Law" con 250-327 tokens/s entre 1K y 252K tokens, lo que resulta adecuado para generación de borradores y análisis de contratos en un entorno con infraestructura V100 ya amortizada.
- Generación de código en un pipeline interno: las mediciones de código alcanzan 290-510 tokens/s; el modelo puede servir tareas de escritura de clases, scripts y funciones en Python, SQL y Rust a través del servidor HTTP en loopback que expone el motor.
- Razonamiento multi-paso con modo thinking: la columna "Reasoning" mide 320-414 tokens/s, útil para sesiones donde se habilita el modo de razonamiento de forma selectiva por petición.
- Despliegue en clústeres con V100 heredadas: organizaciones con granjas de V100-SXM2 de 32 GB pueden reutilizar el hardware para servir un MoE cuantizado en NVFP4 sin migrar a A100/H100, siempre que dispongan de 12 tarjetas y tres grupos NVLink.
- Evaluación e investigación de cuantización NVFP4 en sm70: el repo incluye los programas de conversión y calibración, por lo que sirve para reproducir y comparar calibraciones en Volta.
- Servicio multisesión: el autor publica una gráfica de velocidad combinada para una a cuatro sesiones concurrentes de código, lo que indica soporte para atender varias conversaciones en el mismo servidor.
- Referencia de ingeniería de paralelismo PP×TP: útil para equipos que quieran replicar un esquema PP3xTP4 sobre NVLink en otras arquitecturas Volta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica únicamente mediciones de latencia y throughput de su servidor sobre 12 V100-SXM2, en loopback HTTP, el 26 de diciembre de 2026:

| Tokens de apertura | Temperatura | Prosa (tok/s) | Law (tok/s) | Code (tok/s) | Reasoning (tok/s) |
|---|---|---|---|---|---|
| 1.024 | 0 | 277,2 | 327,0 | 509,9 | 413,7 |
| 1.024 | 1 | 274,9 | 327,0 | 488,6 | 387,1 |
| 61.440 | 0 | 267,6 | 296,6 | 332,1 | 360,8 |
| 61.440 | 1 | 256,7 | 282,6 | 302,7 | 346,5 |
| 127.642 | 0 | 256,2 | 277,0 | 383,0 | 370,2 |
| 127.642 | 1 | 242,4 | 281,1 | 313,8 | 347,9 |
| 251.893 | 0 | 232,9 | 271,4 | 289,6 | 321,1 |
| 251.893 | 1 | 218,1 | 250,5 | 290,5 | 320,2 |

Condiciones de medida declaradas: media de tokens de salida por segundo tras el primer fragmento del stream; dos preguntas por celda con límite de 500 tokens de salida cada una; modo razonamiento activado solo en la columna correspondiente. Ajustes del hardware: grupo de entrada con límite de potencia de 185 W y reloj de memoria de 1.053 MHz por tarjeta; grupo intermedio a 185 W y 877 MHz; grupo de salida a 200 W y 1.053 MHz; comunicación entre grupos por PCIe.

## Requisitos de hardware

- GPU: doce Tesla V100-SXM2 de 32 GB, organizadas en tres grupos NVLink de cuatro tarjetas (PP3 x TP4); comunicación entre grupos por PCIe.
- Memoria host: al menos 130 GiB disponibles.
- Almacenamiento: aproximadamente 400 GB libres (repo de 354.036.729.041 bytes en 594 ficheros).
- Sistema operativo: x86-64 Linux.
- No cabe en GPU de consumo (RTX 4090, etc.): el paquete está diseñado exclusivamente para sm70 y su disposición de pesos y kernels no es ejecutable en arquitecturas posteriores con el motor proporcionado.
- Despliegue: requiere el motor propio del autor (`scripts/install.sh`, servidor HTTP en loopback, `scripts/bench.sh` y `scripts/stop.sh`); no es compatible con vLLM, llama.cpp, Ollama ni TGI en esta forma, ni se puede cargar como un checkpoint estándar de Transformers.
- Rendimiento: 218-510 tokens/s de salida según tarea, contexto y temperatura, medidos en un único servidor sobre las 12 V100; una a cuatro sesiones concurrentes de código soportadas según las gráficas publicadas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables en la misma categoría (mismo tamaño, misma tarea o mismo formato NVFP4 sobre Volta), por lo que no es posible ofrecer una comparativa con cifras contrastadas.

## Limitaciones y advertencias

- No es un checkpoint estándar: los ficheros solo funcionan con el motor enlazado; no se pueden abrir con la librería `transformers` convencional.
- Requiere una infraestructura muy concreta (12× V100-SXM2 32 GB en tres grupos NVLink de 4, 130 GiB de RAM host, 400 GB de disco), lo que descarta su uso en la mayoría de entornos.
- El autor solo ha probado el servidor en una máquina; no hay pruebas de escalado ni de robustez publicadas.
- Las mediciones son anteriores a dos reparaciones del drafter en la fecha indicada; el rendimiento publicado con decodificación especulativa debe reproducirse con la versión actual.
- Una calibración local puede producir bytes diferentes a los publicados, con consecuencias desconocidas sobre la calidad.
- El procesamiento de imagen se ha omitido: no hay capacidades de visión en este paquete.
- Idiomas soportados no disponibles; no hay evidencia publicada de cobertura multilingüe más allá de las pruebas en inglés del autor.
- No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) publicados; solo mediciones de velocidad. El riesgo de alucinación no está cuantificado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0 declarada, lo que en principio permite uso comercial, pero conviene verificar las condiciones del modelo base (`btbtyler09/Inkling-2-Small-NVFP4`) y las del motor propietario del autor antes de desplegar.
- Caso de uso marginal con 0 descargas y 0 likes en el momento de la consulta; la comunidad de usuarios es inexistente, por lo que el soporte depende del autor.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/Volta-12X-AmPLIfy-Inkling-2-Small-NVFP4-12xV100-SXM2-PP3xTP4
- Modelo base: https://huggingface.co/btbtyler09/Inkling-2-Small-NVFP4
- Repositorio del motor: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4
- Requisitos de ejecución: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4/blob/main/RUNNING.md
- Diseño de los kernels CUDA: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4/blob/main/docs/design.md
- Sumas de verificación: https://huggingface.co/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4/blob/main/SHA256SUMS
- Herramienta de descarga: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4/blob/main/tools/model.py
- PLI Labs: https://proprietarylegal.com/labs.html
- Builds V100: https://proprietarylegal.com/v100-builds.html
