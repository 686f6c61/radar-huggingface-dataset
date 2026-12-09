# Steven10429/qts-query-text-spotting

## Resumen

QTS (query-conditioned text spotting) es un modelo de deteccion de texto en video que recibe un frame y una cadena de consulta y devuelve todas las apariciones de esa cadena en pantalla, con una caja de cuatro esquinas, una puntuacion de confianza y un seguimiento por frame a traves de su tracker. Lo desarrolla Steven10429 (StevenLi-phoenix) y se publica como un unico checkpoint (`final.pt`) entrenado desde cero, sin pesos preentrenados externos, principalmente sobre datos sinteticos: texto renderizado sobre fondos de videojuegos y posteriormente degradado con H.264.

El modelo resuelve dos tareas concretas: enmascarar una cadena dada (nombres de jugadores, palabras prohibidas) frame a frame en grabaciones de juego, y sustituir subtitulos animados (lanzados, rotados, escalados, con desvanecido) por una traduccion pegada sobre las esquinas detectadas. Frente a un pipeline OCR clasico (detectar texto, reconocer, comparar), QTS hace la comparacion de forma implicita y condicionada por la consulta, lo que le permite manejar variantes de un caracter y oclusiones parciales.

Es relevante por su enfoque de un solo paso y por su exportacion a Core ML para Neural Engine: en un Mac mini M4 con fp16 tarda entre 7,3 y 14,3 ms por frame y consulta, frente a los aproximadamente 150 ms por frame de un pipeline OCR sobre GPU. El repo ocupa 4,5 GB e incluye el checkpoint, historiales de entrenamiento, evaluaciones y paquetes Core ML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal end-to-end para text spotting condicionado por consulta (detalle interno no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; consulta limitada a 64 caracteres |
| Tipos de cuantizacion | fp16 (exportacion Core ML); otras no disponibles |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`final.pt`) y Core ML (`.mlpackage`) |

## Arquitectura y entrenamiento

El modelo es una red end-to-end entrenada desde cero, sin pesos preentrenados externos, que recibe un frame de video y una cadena de consulta y produce cajas de cuatro esquinas en orden de lectura (TL, TR, BR, BL) junto con una puntuacion. Un tracker asociado genera pistas por frame. La model card no detalla la arquitectura interna (tipo de backbone, mecanismo de fusion texto-imagen, etc.), por lo que ese dato queda como no disponible.

El entrenamiento se realizo mayoritariamente sobre datos sinteticos: texto renderizado sobre fondos de videojuegos y degradado con H.264. Las grabaciones reales se usaron solo para evaluacion. El checkpoint publicado corresponde al paso 180k de la ejecucion `runs/qts_s3` e incluye pesos EMA. Los glifos de la consulta se renderizan con una pila de fuentes fija (Noto Sans CJK SC, Noto Sans y simbolos, rutas `fonts-noto-*` de Debian/Ubuntu); el checkpoint registra la huella de esa pila y el cargador avisa si las fuentes locales difieren. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Deteccion de texto condicionada por consulta: dada una cadena, localiza todas sus apariciones en un frame con caja de cuatro esquinas y puntuacion.
- Seguimiento temporal: el tracker produce una pista por frame para cada instancia detectada.
- Coincidencia por subcadena, sensible a mayusculas; los espacios cuentan pero no tienen glifo y la caja cubre solo los caracteres coincidentes.
- Coincidencia difusa: un unico error (sustitucion, caracter parecido, intercambio adyacente, insercion o eliminacion) sigue coincidiendo cuando la cadena en pantalla tiene 6 o mas caracteres entintados; cadenas a 3 o mas ediciones (o al 20% de la longitud) quedan como negativas.
- Manejo de lineas partidas, truncamiento con puntos suspensivos (60% o mas visible) y oclusion (60% o mas visible).
- Enmascarado de una cadena en video con estilos como mosaico.
- Sustitucion de subtitulos animados por texto traducido pegado sobre las esquinas rastreadas.
- Soporte multilingue limitado a chino e ingles.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; el modelo es de percepcion visual, no de generacion de texto.

## Casos de uso

- Enmascarado de nombres de jugadores en grabaciones de juego: se pasa el nombre como consulta y el modelo devuelve las cajas por frame, que se aplican con el comando `mask` en estilo mosaico. Es adecuado porque la evaluacion reporta precision 1.000 y recall 0.996 sobre 280 instancias reales de nombres de jugadores.
- Filtrado de palabras prohibidas en contenido de video: la coincidencia difusa con un error permite capturar variantes tipograficas de una palabra vetada sin listar cada variante manualmente, cuando la cadena tiene 6 o mas caracteres entintados.
- Traduccion de subtitulos animados: el modelo rastrea subtitulos lanzados, rotados, escalados o con desvanecido y permite pegar la traduccion sobre las esquinas detectadas. La evaluacion sobre 1090 instancias de subtitulos animados da precision 0.963 y recall 0.999.
- Postproduccion de clips para redes sociales: localizar y sustituir rotulos de UI o subtitulos en un lote de grabaciones con un pipeline de deteccion, seguimiento y aplicacion de margenes por defecto, que cubre el 100% de las instancias objetivo con al menos el 90% de area segun la model card.
- Despliegue en dispositivo Apple: gracias a la exportacion Core ML fp16, se puede ejecutar en el Neural Engine de un Mac mini M4 a 7,3-14,3 ms por frame y consulta, lo que permite procesar video casi en tiempo real en hardware de consumo.
- Moderacion de chat de voz o video en vivo con texto superpuesto: el modelo puede localizar en pantalla una cadena concreta (por ejemplo, un nombre de usuario) frame a frame y alimentar un sistema de difuminado o alerta.
- Investigacion en text spotting condicionado por consulta: el repo incluye configuraciones, historiales de entrenamiento, ablaciones y etiquetas de evaluacion revisadas a mano, lo que facilita reproducir y comparar variantes.

## Benchmarks y rendimiento

Resultados con los pesos finales y umbral 0,5, segun la model card:

| Metrica | Objetivo | Nombres de jugadores (280 instancias) | Subtitulos animados (1090 instancias) |
|---|---|---|---|
| Error de esquina medio / P90 (x altura de texto) | ≤0,10 / ≤0,20 | 0,098 / 0,149 | 0,089 / 0,151 |
| F1@IoU0.5 − F1@IoU0.7 | ≤0,05 | 0,004 | 0,000 |
| Cobertura ≥90%: sin margen / +1 px / +2 px | +1 px ≥99% | 77,1% / 98,6% / 99,6% | 99,6% / 99,8% / 99,9% |
| Precision / recall | — | 1,000 / 0,996 | 0,963 / 0,999 |

Pipeline completo (deteccion, seguimiento y margenes por defecto): 100% de las instancias objetivo cubiertas al menos al 90%, sin instancias perdidas. Variantes con un error de los nombres objetivo: 93,3% de acierto frente al 75,4% de un pipeline OCR de referencia. AP estricta a IoU 0,7 en subtitulos: 0,999 frente a 0,138 del pipeline OCR de referencia.

Latencia en Mac mini M4 con Neural Engine (Core ML fp16, un frame, una consulta, solo deteccion): 13,9-14,3 ms a 1280x736, 10,3-10,5 ms a 1120x640 y 7,3 ms a 960x544. El pipeline OCR de referencia tarda unos 150 ms por frame en GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint `final.pt` forma parte de un repo de 4,5 GB, pero no se desglosa el tamano del modelo ni su huella en memoria.
- GPU recomendadas: no se especifican. El ejemplo de la model card usa `--device cuda`, por lo que se espera compatibilidad con GPU NVIDIA, pero no se detallan modelos concretos.
- GPU de consumo: no confirmado. La exportacion Core ML esta validada en Neural Engine de Mac mini M4; no hay datos sobre RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: PyTorch con el paquete `qts` del repositorio (comandos `qts.video` y `qts.apply`) y Core ML en Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 7,3-14,3 ms por frame y consulta en Mac mini M4 segun resolucion; no se publica throughput agregado ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / consulta | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QTS (este modelo) | Text spotting condicionado por consulta, end-to-end | no disponible | consulta de hasta 64 caracteres | AP@IoU0.7 0,999 en subtitulos; precision 1,000 en nombres | no disponible | Hugging Face y GitHub |
| Pipeline OCR de referencia (citado en la model card) | Deteccion + reconocimiento + comparacion | no disponible | no aplica | AP@IoU0.7 0,138; 75,4% en variantes de un error; ~150 ms/frame en GPU | no disponible | no disponible |
| Alternativas de text spotting generico (LSVT, ICDAR2015, HierText) | Deteccion/reconocimiento de texto en escenas | no disponible | no aplica | QTS queda fuera de distribucion en estos dominios (recall 0,28-0,53) | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos concretos de la misma categoria mas alla del pipeline OCR de referencia que cita el autor.

## Limitaciones y advertencias

- Dominio restringido: solo texto de interfaz en pantalla y subtitulos. El texto de escenas callejeras y documentos (LSVT, ICDAR2015, HierText) queda fuera de distribucion, con recall de 0,28 a 0,53.
- Cadenas cortas: las de menos de 6 caracteres entintados se emparejan de forma exacta; hay que anadir variantes como consultas separadas.
- Longitud de consulta: maximo 64 caracteres. En Core ML la longitud de la consulta y las posiciones de los espacios quedan fijadas en el momento de la exportacion.
- Texto pequeno (unos 14 px): error de aproximadamente 1 px por lado; el enmascarado depende del margen por defecto.
- Texto grande rotado 90 grados: produce cajas holgadas.
- Texto vertical apilado (caracteres upright de arriba abajo): no esta en la distribucion de entrenamiento.
- Dependencia de fuentes: los glifos de la consulta se renderizan con una pila de fuentes fija; si las fuentes locales difieren, el cargador avisa y el comportamiento puede cambiar.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarlo en produccion.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si hay riesgo de falsos positivos en la coincidencia difusa; la evaluacion reporta precision 0,963 en subtitulos, no perfecta.
- Sesgos: no documentados. El entrenamiento sintetico sobre fondos de videojuegos puede introducir sesgos hacia ese tipo de contenido.
- Repo sin descargas ni likes en el momento de la consulta: ecosistema de validacion limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Steven10429/qts-query-text-spotting
- Codigo, entrenamiento, evaluacion y exportacion Core ML: https://github.com/StevenLi-phoenix/yolo-ocr
