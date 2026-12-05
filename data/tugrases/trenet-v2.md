# Tugrases/trenet-v2

## Resumen

trenet v2 es un modelo de generacion de texto en turco de tipo decoder-only Transformer, desarrollado por Tugrases y entrenado desde cero con aproximadamente 35 millones de parametros. Su proposito declarado no es competir con modelos grandes, sino explorar hasta donde puede llegar un modelo de este tamano en conversacion cotidiana en turco. Fue entrenado en un entorno domestico con una unica tarjeta grafica, lo que lo convierte en un experimento de viabilidad mas que en una herramienta de produccion.

El modelo se distribuye con pesos en safetensors y una version cuantizada en int8 en formato ONNX para inferencia en CPU, ademas del codigo necesario para ejecutar un chat interactivo. Su ventana de contexto es de 2048 tokens y fue entrenado con aproximadamente 2000 millones de tokens en una fase de preentrenamiento seguida de un ajuste fino conversacional. La licencia MIT permite uso, modificacion y redistribucion sin restricciones comerciales, manteniendo el aviso de copyright.

Es relevante como referencia para quienes investigan modelos pequenos orientados a un solo idioma y despliegue en hardware modesto: demuestra que con 35 millones de parametros y un entrenamiento casero se puede sostener un chat breve en turco, aunque con limitaciones severas de conocimiento, razonamiento y estabilidad en conversaciones largas. El autor lo etiqueta explicitamente como experimental y desaconseja su uso en tareas serias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, diseno propio a pequena escala |
| Parametros totales | 35.113.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | int8 (ONNX para CPU); pesos completos en safetensors |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (int8 para CPU) |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only con un diseno propio adaptado a escala pequena, segun indica el autor. Se entreno desde cero en turco con aproximadamente 2000 millones de tokens en una fase de preentrenamiento, seguida de un ajuste fino orientado a conversacion. No se especifica la composicion del dataset, el numero exacto de tokens por fase ni si se emplearon tecnicas de RLHF o DPO; la model card indica que los detalles del conjunto de datos y del entrenamiento no se comparten.

Entre los aspectos tecnicos destacables esta la distribucion de una version int8 en ONNX que, segun el autor, pierde aproximadamente un 1 % de calidad respecto al modelo en precision completa, y el uso de CUDA graph en la ruta de GPU para acelerar la generacion. El codigo de chat incluye un pequeno calculador que verifica las operaciones aritmeticas de cuatro operaciones basicas, desactivable con la opcion `--no-calculator`.

## Capacidades

- Generacion de texto conversacional breve en turco: saludos, preguntas simples y consejos cotidianos.
- Memoria de corto plazo dentro de la conversacion: recuerda datos mencionados por el usuario en turnos previos.
- Seguimiento de instrucciones simples: listas cortas, respuestas de una sola frase o de una sola palabra.
- Calculos aritmeticos basicos mostrados paso a paso, con verificacion externa opcional mediante el calculador integrado.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso robusto.
- Capacidad multilingue limitada al turco; no se documenta soporte de otros idiomas.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de chatbots en turco para entornos de laboratorio: permite validar pipelines de inferencia y formateo de conversacion con un modelo de 35 millones de parametros que corre en CPU, antes de escalar a modelos mayores.
- Demostraciones educativas de entrenamiento de modelos de lenguaje: sirve para ilustrar el ciclo completo de preentrenamiento y ajuste fino conversacional en un solo idioma con recursos limitados.
- Pruebas de despliegue en hardware modesto: la version int8 en ONNX permite medir latencia y throughput en CPU (400-500 tokens/s en un Intel Core Ultra 7 265KF con 4 nucleos) y validar arquitecturas de servicio sin GPU.
- Generacion de respuestas de cortesia y conversacion casual en aplicaciones de prueba: adecuado para flujos de saludo, preguntas frecuentes simples y respuestas de una frase donde no se requiere precision factual.
- Benchmarking de tecnicas de cuantizacion: la comparacion entre pesos completos (aproximadamente 85 tokens/s en modo lento) y la version int8 permite evaluar la perdida de calidad de la cuantizacion en modelos muy pequenos.
- Ejercicios de evaluacion de alucinacion: por su tendencia documentada a inventar respuestas, puede usarse como caso de estudio en la construccion de conjuntos de prueba para detectar respuestas no fundamentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente proporciona datos de velocidad de generacion:

| Entorno | Velocidad de generacion |
|---|---|
| CPU (Intel Core Ultra 7 265KF, 4 nucleos), int8 ONNX | aproximadamente 400-500 tokens/s |
| GPU (RTX 5070 Ti) | aproximadamente 550-600 tokens/s |
| GPU con `--compile` | hasta aproximadamente 900 tokens/s |
| Precision completa en modo lento | aproximadamente 85 tokens/s |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa para 35 millones de parametros; la version int8 ocupa aun menos.
- GPU recomendadas: cualquier GPU con suficiente memoria para el modelo; el autor reporta pruebas en una RTX 5070 Ti. Tambien es viable en GPU de gama baja y en CPU.
- Cabe en cualquier GPU consumer; de hecho, el modelo esta disenado para funcionar sin GPU.
- Opciones de despliegue: script `chat.py` incluido en el repositorio con soporte de safetensors y ONNX Runtime; seleccion automatica de la ruta rapida (int8 en CPU, CUDA graph en GPU) y opcion `--compile` para compilacion en GPU.
- Latencia y throughput: 400-500 tokens/s en CPU con int8, 550-600 tokens/s en GPU y hasta 900 tokens/s con compilacion, segun las mediciones del autor.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con modelos de la misma categoria en la informacion proporcionada. Como referencia estructural, se trata de un modelo de 35 millones de parametros, contexto de 2048 tokens y licencia MIT, orientado exclusivamente al turco; no se conocen en la informacion disponible alternativas comparables con las que establecer una tabla de rendimiento fiable.

## Limitaciones y advertencias

- El autor advierte explicitamente de que no es una fuente de informacion: inventa respuestas plausibles pero incorrectas en temas que desconoce.
- No es adecuado para textos largos, traduccion, generacion de codigo ni razonamiento real; estas tareas quedan fuera de su escala.
- Falla con frecuencia en acertijos y preguntas de atencion.
- Puede perder el hilo en conversaciones largas, a pesar de la ventana de 2048 tokens.
- Capacidad limitada a un unico idioma (turco); no se documenta comportamiento en castellano ni en otros idiomas.
- Modelo experimental con dataset y detalles de entrenamiento no publicados, lo que dificulta evaluar sesgos y calidad de los datos.
- La licencia MIT permite uso comercial, pero el propio autor desaconseja su uso en tareas serias; cualquier despliegue en produccion requeriria validacion adicional.
- Riesgo de alucinacion elevado por el tamano reducido del modelo y la falta de datos factuales verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tugrases/trenet-v2
