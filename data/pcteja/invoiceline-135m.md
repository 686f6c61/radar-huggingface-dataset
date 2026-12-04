# pcteja/InvoiceLine-135M

## Resumen

InvoiceLine-135M es un adaptador LoRA experimental publicado por el usuario pcteja sobre el modelo base HuggingFaceTB/SmolLM2-135M-Instruct. Su proposito es asistir en la extraccion de lineas de facturas de proveedor en ingles: dado un conjunto de cabeceras de columna poco habituales, el adaptador propone a que campo contable corresponde cada una (descripcion, cantidad, coste unitario y total de linea). El modelo no realiza la extraccion completa por si solo; se integra en un pipeline donde PP-OCRv6 Tiny lee la pagina y un codigo determinista copia los numeros impresos y verifica la aritmetica.

La relevancia de esta publicacion es su enfoque conservador: el adaptador solo emite una propuesta cuando la confianza entre las dos mejores etiquetas supera un margen de 0,65, y en caso contrario se abstiene y deriva a revision humana. En la prueba sintetica de cabeceras publicada por el autor, el adaptador con la puerta de revision activa propuso 23 mapeos correctos sobre 120 layouts soportados (19,2 % de cobertura) y cero propuestas erroneas, aplazando los 97 restantes. Se trata de un prototipo, no de un sistema listo para produccion.

El modelo base SmolLM2-135M-Instruct es un transformer decoder-only de 135 millones de parametros de Hugging Face, y el adaptador anade 737.280 parametros entrenables. La licencia es Apache 2.0 y el unico idioma declarado es el ingles. El repositorio tiene un tamano practicamente nulo (0,0 GB), lo que sugiere que los pesos del adaptador son muy ligeros y que las descargas registradas son cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) con adaptador LoRA (PEFT) |
| Parametros totales | 135M (modelo base) + 737.280 parametros entrenables del adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros. La innovacion del pipeline no esta en la arquitectura del modelo sino en el decodificador: en lugar de generar texto libre, el adaptador puntua cuatro tokens de etiqueta por columna y exige una asignacion unica con un margen minimo de 0,65 de probabilidad entre las dos mejores etiquetas de cada columna. Si no se cumple, el sistema se abstiene. El autor describe este margen como una heuristica, no como una probabilidad calibrada.

El entrenamiento se realizo sobre 864 instancias sinteticas de cabeceras de columna, con 72 actualizaciones en CPU (cuatro hilos de un Intel Xeon Platinum 8573C), 737.280 parametros entrenables y 97,56 segundos de pasos de optimizador, excluyendo carga y evaluacion. No se menciona uso de RLHF ni DPO. El conjunto de evaluacion comparte generador y parte del vocabulario con el de entrenamiento, aunque las frases de cabecera son disjuntas; el propio autor advierte que esto no prueba diversidad real de proveedores ni extraccion end-to-end.

## Capacidades

- Propuesta de mapeo de cabeceras de columna de facturas a campos contables (descripcion, cantidad, coste unitario, total de linea).
- Abstención explicita ante layouts no soportados o inciertos, mediante la puerta de revision con margen de 0,65.
- Integracion con OCR (PP-OCRv6 Tiny) para lectura de texto y agrupacion de cajas en filas.
- Verificacion aritmetica determinista de los numeros copiados, sin generacion de importes.
- Inferencia en CPU sin necesidad de GPU ni token de cuenta.
- Funcionamiento offline si se descargan previamente los pesos de Paddle y el checkpoint original de SmolLM2.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido segun la informacion disponible.
- Capacidad multilingue: solo ingles declarado.

## Casos de uso

- Prototipado de extraccion de facturas en local: el adaptador permite probar un pipeline completo de OCR mas mapeo de columnas en una maquina sin GPU, usando el camino determinista para cabeceras conocidas y el modelo solo para las desconocidas.
- Revision asistida de proveedores nuevos: cuando llega una factura con cabeceras no estandar, el adaptador propone un mapeo y el operador lo confirma antes de introducir datos en el ERP, reduciendo el tiempo de configuracion manual.
- Entornos con requisitos de privacidad: al ejecutarse en CPU y sin llamadas a APIs en la nube, encaja en flujos donde los documentos no pueden salir de la infraestructura local.
- Generacion de conjuntos de datos etiquetados: el pipeline puede usarse para preanotar lineas de factura que luego se revisan y se emplean como datos de entrenamiento de modelos mayores.
- Pruebas de regresion en CI: los tests incluidos (`python -m unittest discover -s tests -v`) permiten validar el camino determinista y la logica de absto en cada cambio del pipeline.
- Investigacion sobre absto y calibracion: el margen de 0,65 y el decodificador de cuatro etiquetas sirven como caso de estudio de sistemas que prefieren no responder antes que arriesgar un mapeo erroneo.
- Automatizacion de facturas de una sola pagina en ingles: para facturas con descripcion, cantidad, coste unitario y total de linea, el pipeline extrae las filas y las deja marcadas como `review_required` para validacion humana.

## Benchmarks y rendimiento

Resultados publicados por el autor en la prueba sintetica de cabeceras (140 ejemplos, 120 layouts soportados y 20 ambiguos):

| Enfoque | Layouts correctos (de 120) | Propuestas erroneas | Ambiguos rechazados |
|---|---:|---:|---:|
| Reglas de frase exacta | 0 | 0 | 20/20 |
| SmolLM2 sin ajustar, decodificador factorizado | 0 | 0 | 20/20 |
| Adaptador InvoiceLine, puerta de revision activa | 23 | 0 | 20/20 |
| Adaptador InvoiceLine, puerta de revision desactivada | 31 | 0 | 20/20 |
| Adaptador alternativo de cabecera completa, decodificador crudo | 32 | 86 | 9/20 |

En la ejecucion alternativa de cabecera completa, el modelo sin ajustar acerto 24/140 decisiones globales y el adaptador de cabecera completa 41/140, con muchas mas propuestas incorrectas que el adaptador de release. El autor eligio el decodificador conservador. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el modelo base de 135M ocupa del orden de cientos de MB en precision completa, pero no se proporcionan cifras exactas.
- GPU recomendadas: no se especifican; el diseno esta orientado a CPU.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base, aunque no se documenta.
- Opciones de despliegue: PEFT con PyTorch 2.8.0+cpu, dos entornos virtuales separados (OCR y modelo), PaddleOCR para la parte de vision. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el entrenamiento consumio 97,56 segundos de pasos de optimizador en cuatro hilos de CPU; no se publican cifras de latencia de inferencia ni garantia de velocidad por hardware.
- Solo se probo Linux x86-64 en CPU; en Windows se indica usar el instalador de PyTorch correspondiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InvoiceLine-135M (este) | 135M + 737.280 adaptador | no disponible | Adaptador LoRA para mapeo de cabeceras de factura con absto | apache-2.0 | Hugging Face (0 descargas) |
| SmolLM2-135M-Instruct | 135M | no disponible | Modelo base de instrucciones general | apache-2.0 | Hugging Face |
| Unlimited-OCR (Baidu) | no disponible | no disponible | Modelo OCR de Baidu, distinto del PP-OCRv6 Tiny usado aqui | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental: el autor lo describe como adaptador y pipeline de referencia; no publica inventario, no fija precios de venta, no paga facturas ni envia documentos a APIs en la nube.
- Cobertura baja: con la puerta de revision activa solo propone mapeo correcto en 23/120 layouts soportados (19,2 %); el resto se aplaza.
- Cero propuestas erroneas en 23 intentos no constituye prueba de seguridad, segun el propio autor.
- Alcance limitado a facturas impresas de una sola pagina en ingles, con una tabla de descripcion, cantidad, coste unitario y total; quedan fuera tablas multipagina, escritura a mano, filas combinadas, descuentos, impuestos incluidos y notas de credito.
- El margen de 0,65 es una heuristica, no una confianza calibrada.
- La evaluacion usa datos sinteticos con generador compartido con el entrenamiento; no mide diversidad real de proveedores ni extraccion end-to-end.
- La verificacion aritmetica no detecta todos los mapeos erroneos (por ejemplo, cantidad y coste unitario intercambiados pueden dar el mismo total).
- El extractor devuelve `review_required` incluso cuando la aritmetica cuadra; los campos numericos quedan en blanco si una fila falla una comprobacion.
- Riesgo de alucinacion mitigado por el decodificador restringido y el absto, pero no eliminado; no se documentan sesgos especificos.
- Solo se probo en Linux x86-64 con CPU; no hay garantia de velocidad ni de comportamiento en otros entornos.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la ausencia de validacion en produccion desaconsejan su uso directo en contabilidad sin revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pcteja/InvoiceLine-135M
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- PP-OCRv6 (documentacion PaddleOCR): https://www.paddleocr.ai/latest/en/version3.x/algorithm/PP-OCRv6/PP-OCRv6.html
- Unlimited-OCR de Baidu: https://huggingface.co/baidu/Unlimited-OCR
- Instalador de PyTorch: https://pytorch.org/get-started/locally/
