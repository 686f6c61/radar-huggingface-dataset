# Twu31/Unlimited-SVG-MLX-Experts-4bit

## Resumen

Unlimited-SVG MLX Experts 4-bit es un checkpoint cuantizado del modelo baidu/Unlimited-SVG, un modelo multimodal de tipo image-text-to-text especializado en la conversion de imagenes a graficos vectoriales SVG editables. Lo publica el usuario Twu31 como artefacto comunitario experimental, no como modelo oficial de Baidu. El modelo original combina una arquitectura de mezcla de expertos (MoE) con un codificador de vision de tipo DeepSeek-OCR, y esta version lo reempaqueta para su ejecucion en Apple Silicon mediante la libreria MLX.

La aportacion principal de este checkpoint es una cuantizacion selectiva: solo se cuantizan a 4 bits los tensores de los expertos enrutados (routed experts), mientras que los 598 tensores no enrutados se conservan en BF16 byte a byte respecto a la exportacion original. El resultado ocupa 3,19 GB, un 52,2 % menos que la exportacion BF16, y reduce la asignacion maxima de memoria del asignador MLX a 4,48 GB en una prueba de 12 imagenes sobre un Apple M5 con 32 GB de memoria unificada.

Es relevante ahora porque demuestra que la cuantizacion asimetrica por componente (expertos a 4 bits, resto en BF16) preserva la calidad estructural de la salida SVG mejor que una cuantizacion uniforme de 8 bits en varios indicadores, a costa de una perdida de velocidad de decodificacion del 14-24 %. El modelo cuenta con aproximadamente 3.336 millones de parametros totales y esta pensado para inferencia local en equipos Apple, no para despliegue en servidores GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) y codificador de vision DeepSeek-OCR; pesos en formato MLX |
| Parametros totales | 3.336.106.240 (dato de safetensors) |
| Parametros activos | no disponible (el modelo base es MoE, pero no se publica el numero de parametros activos) |
| Longitud de contexto | no disponible (la model card menciona salidas de hasta 14.634 tokens generados, pero no la ventana de contexto) |
| Tipos de cuantizacion | 4 bits en tensores de expertos enrutados; BF16 en los 598 tensores no enrutados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en layout MLX, libreria mlx |
| Tamano del repo | 3,2 GB |
| Tamano de pesos | 3,19 GB |
| Modelo base | baidu/Unlimited-SVG (relacion: quantized) |
| Pipeline | image-text-to-text |
| Fecha de publicacion | 2 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG es un modelo multimodal que recibe una imagen y genera codigo SVG como texto. Segun los tags y la model card, emplea una arquitectura de mezcla de expertos con un componente de vision basado en DeepSeek-OCR, lo que permite procesar la imagen de entrada y traducirla a una representacion vectorial editable. El checkpoint aqui descrito no entrena nada nuevo: es una conversion de pesos del modelo original al formato MLX con una politica de cuantizacion selectiva.

La innovacion tecnica de esta version es el esquema de cuantizacion por componente. Los tensores de los expertos enrutados se cuantizan a 4 bits, mientras que todos los tensores no enrutados (598 en total) se mantienen en BF16 con correspondencia byte a byte respecto a la exportacion BF16 en el mismo layout MLX. La model card incluye una auditoria de pesos (eval/precision-audit.json) que respalda esa afirmacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Conversion de imagen a SVG: genera graficos vectoriales editables a partir de imagenes de entrada, incluyendo iconos, diagramas etiquetados, ilustraciones y fotografias.
- Preservacion de texto editable: mantiene las etiquetas como elementos de texto SVG exactos en lugar de rasterizarlos; en la suite de prueba, 63 de 63 etiquetas requeridas sobrevivieron como texto SVG exacto.
- Generacion de salidas largas: alcanza hasta 14.634 tokens generados en una sola respuesta (caso astronauta), lo que permite SVGs complejos.
- Procesamiento de vision: el codificador DeepSeek-OCR integra la comprension de la imagen de entrada.
- Generacion de codigo estructurado: la salida es codigo SVG parseable y renderizable; las 12 imagenes de la suite produjeron SVGs renderizables sin bitmaps incrustados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Vectorizacion de logotipos e iconos: dado un PNG o JPG de un icono, el modelo genera un SVG editable que se puede retocar en Illustrator o Inkscape; la suite de prueba incluye tres iconos transparentes con resultados renderizables.
- Conversion de diagramas tecnicos a SVG editable: esquemas de pinout, mapas de transferencia y diagramas de rutas se convierten en SVG con etiquetas de texto exactas, lo que facilita su edicion posterior y su integracion en documentacion tecnica.
- Generacion de graficos para documentacion: a partir de una captura de un grafico de respuesta, el modelo reproduce las curvas como trazados vectoriales; en la prueba de 4 bits se recuperaron las 3 de 3 curvas del grafico de respuesta.
- Digitalizacion de ilustraciones para web: las ilustraciones complejas se convierten en SVG escalable, adecuado para su uso en sitios web con requisitos de resolucion independiente.
- Prototipado rapido de assets vectoriales en local: al ejecutarse en Apple Silicon con unos 4,5 GB de memoria MLX maxima, permite iterar sobre assets sin depender de servicios en la nube.
- Preprocesado en pipelines de diseno grafico: el SVG generado puede servir como punto de partida para un disenador humano, reduciendo el trabajo manual de trazado en diagramas con muchas etiquetas.
- Conversion de fotografias a ilustracion vectorial estilizada: las dos fotografias de la suite (astronauta y cafe) generaron SVGs de 9.500 a 14.600 tokens, utiles como base para ilustraciones vectoriales.

## Benchmarks y rendimiento

La model card no incluye benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Si presenta mediciones propias sobre una suite congelada de 12 imagenes (tres iconos, cuatro diagramas, tres ilustraciones y dos fotografias) ejecutada en un Apple M5 con 32 GB.

| Metrica | MLX BF16 | 8-bit comunitario | Expert 6-bit | Expert 4-bit |
|---|---:|---:|---:|---:|
| Peso de pesos, GB | 6,67 | 3,92 | 3,80 | 3,19 |
| Asignacion maxima MLX, GB | 7,96 | 5,15 | 5,12 | 4,48 |
| SVGs parseables y renderizados | 12/12 | 12/12 | 12/12 | 12/12 |
| Etiquetas requeridas como texto SVG exacto | 63/63 | 63/63 | 62/63 | 63/63 |
| Salida mas larga, tokens | 16.465 | 13.353 | 14.917 | 14.634 |

| Comprobacion de diagrama | MLX BF16 | 8-bit comunitario | Expert 6-bit | Expert 4-bit |
|---|---:|---:|---:|---:|
| Curvas presentes en grafico de respuesta | 3/3 | 2/3 | 2/3 | 3/3 |
| Terminales independientes en pinout | 0/10 | 0/10 | 0/10 | 10/10 |
| Circulos de estacion en mapa de transferencia | 8/10 | 8/10 | 10/10 | 10/10 |
| Etiquetas exactas en mapa de transferencia | 14/14 | 14/14 | 13/14 | 14/14 |
| Conexiones correctamente dirigidas en diagrama de rutas | 6/6 | 6/6 | 6/6 | 4/6 |

| Entrada | Checkpoint | Tokens nuevos | TTFT, s | Decodificacion, tok/s | Generacion, s | Pico MLX, GB |
|---|---|---:|---:|---:|---:|---:|
| Diagrama de rutas | 8-bit comunitario | 953 | 2,03 | 145,0 | 8,62 | 4,79 |
| Diagrama de rutas | Expert 4-bit | 868 | 1,55 | 118,0 | 8,92 | 4,06 |
| Ilustracion de invernadero | 8-bit comunitario | 3.370 | 1,46 | 135,8 | 26,28 | 4,79 |
| Ilustracion de invernadero | Expert 4-bit | 3.110 | 1,52 | 106,4 | 30,80 | 4,06 |
| Astronauta | 8-bit comunitario | 13.353 | 1,76 | 80,0 | 168,70 | 5,15 |
| Astronauta | Expert 4-bit | 14.634 | 1,81 | 59,3 | 248,74 | 4,48 |
| Cafe | 8-bit comunitario | 7.241 | 1,98 | 96,5 | 77,01 | 4,78 |
| Cafe | Expert 4-bit | 9.511 | 1,70 | 82,8 | 116,63 | 4,15 |

El tiempo medio de carga del modelo fue de 0,80 s para el 4-bit y 1,40 s para el 8-bit comunitario. La decodificacion del 4-bit fue entre un 14 % y un 24 % mas lenta en las cuatro mediciones emparejadas.

## Requisitos de hardware

- VRAM / memoria unificada: la asignacion maxima del asignador MLX observada fue de 4,48 GB en el barrido de 12 imagenes; en ejecuciones individuales el pico oscilo entre 4,06 y 4,48 GB.
- Plataforma: exclusivamente Apple Silicon, dado que los pesos estan en formato MLX. No es ejecutable en GPU NVIDIA ni AMD sin reconversion.
- Equipo de referencia: Apple M5 con 32 GB de memoria unificada, macOS 26.5.2, Python 3.12, MLX 0.32.5 y MLX-VLM 0.8.1. Con 4,48 GB de pico, deberia caber en equipos Apple con 16 GB de memoria unificada, aunque la model card no lo confirma.
- GPU recomendadas: no aplica en el sentido convencional; el modelo esta pensado para chips Apple M-series. No se documenta soporte en A100, H100 ni RTX 4090.
- Opciones de despliegue: MLX y MLX-VLM. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato MLX no es compatible con ellos de forma directa.
- Latencia y throughput: TTFT de 1,55 a 1,81 s en las mediciones; decodificacion de 59,3 a 118,0 tok/s segun la longitud de la salida (las salidas mas largas decodifican mas lento). La generacion de un SVG complejo puede tardar entre 8 y 249 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Unlimited-SVG MLX Experts 4-bit (este) | 3.336 M totales | no disponible | MLX safetensors 4-bit/BF16 | MIT | Imagen a SVG en Apple Silicon |
| baidu/Unlimited-SVG (BF16) | no disponible | no disponible | safetensors BF16 | no disponible en la informacion | Imagen a SVG, modelo base |
| dennny123/Unlimited-SVG-mlx-8bit | mismo modelo base | no disponible | MLX 8-bit | no disponible en la informacion | Imagen a SVG en Apple Silicon, cuantizacion uniforme 8-bit |

Frente al checkpoint 8-bit comunitario, esta version ocupa menos memoria (4,48 GB frente a 5,15 GB de pico) y obtiene mejores resultados en varias comprobaciones estructurales (3/3 curvas frente a 2/3, 10/10 terminales frente a 0/10), pero decodifica mas lento y falla en el diagrama de rutas (4/6 conexiones correctas frente a 6/6). Frente al BF16, reduce el peso un 52,2 % y la memoria pico de 7,96 a 4,48 GB, con calidad comparable o superior en la mayoria de indicadores de la suite. No se dispone de datos de benchmarks academicos para comparar con otros modelos de imagen a SVG.

## Limitaciones y advertencias

- Es un checkpoint comunitario experimental, no una publicacion oficial de Baidu; la calidad y el mantenimiento dependen del autor.
- Solo funciona en Apple Silicon con MLX; no es portable a ecosistemas CUDA sin reconversion.
- Perdida de velocidad: la decodificacion es un 14-24 % mas lenta que el checkpoint 8-bit comunitario, y las salidas largas pueden tardar varios minutos.
- Errores estructurales documentados: en el diagrama de rutas solo 4 de 6 conexiones quedan correctamente dirigidas (frente a 6/6 en otras variantes); hay marcadores de muestra con errores de trazo, una leyenda solapada y una linea desplazada cerca de Central en el mapa de transferencia.
- Riesgo de alucinacion visual: al ser un modelo de imagen a texto, puede omitir o inventar elementos de la imagen de entrada; la propia model card recomienda inspeccionar los renders para comprobar la legibilidad.
- Idiomas soportados no documentados; no se puede garantizar el comportamiento con texto en idiomas distintos del de entrenamiento.
- Ventana de contexto no documentada, lo que dificulta planificar entradas o salidas extremadamente largas.
- Licencia MIT: permite uso comercial, pero al derivar del modelo base baidu/Unlimited-SVG conviene verificar las condiciones de ese modelo original, cuya licencia no se detalla en la informacion disponible.
- Sin datos de sesgos, evaluaciones de seguridad ni benchmarks academicos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Twu31/Unlimited-SVG-MLX-Experts-4bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Checkpoint base concreto: https://huggingface.co/baidu/Unlimited-SVG/tree/9151a9b1fb290c1a2a67908786ba92ca11b43de8
- Checkpoint 8-bit comunitario de referencia: https://huggingface.co/dennny123/Unlimited-SVG-mlx-8bit
- Checkpoint 8-bit, revision concreta: https://huggingface.co/dennny123/Unlimited-SVG-mlx-8bit/tree/943c534e25cb869bb7d755e813a2fa996ecdcc78
- Auditoria de pesos: eval/precision-audit.json (dentro del repositorio)
- Mediciones: eval/measurements.json (dentro del repositorio)
- Suite congelada: suite/manifest.json (dentro del repositorio)
- Auditoria de diagramas: results/diagram-review.json (dentro del repositorio)
