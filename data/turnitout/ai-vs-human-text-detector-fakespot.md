# Turnitout/ai-vs-human-text-detector-fakespot

## Resumen

El modelo `Turnitout/ai-vs-human-text-detector-fakespot` es un espejo en formato ONNX cuantizado a INT8 del clasificador `fakespot-ai/roberta-base-ai-text-detection-v1`, publicado por el usuario Turnitout. Su proposito es permitir la inferencia directamente en el navegador mediante la libreria Transformers.js, sirviendo como motor de clasificacion de texto para la demo alojada en el Space `Turnitout/ai-vs-human-text-detector`. La tarea que resuelve es la deteccion binaria de texto generado por IA frente a texto escrito por humanos, en ingles.

Se trata de un modelo de la familia RoBERTa en su variante base, reempaquetado como ONNX para eliminar la dependencia de PyTorch en el cliente y reducir el peso del artefacto. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma la compresion propia de la cuantizacion INT8 sobre los pesos originales en precision completa. La licencia es MIT, lo que facilita su reutilizacion comercial y su integracion en productos de terceros.

La relevancia de este modelo es practica mas que investigadora: no introduce arquitectura ni entrenamiento nuevos, sino que ofrece una via de despliegue ligera (cliente, sin servidor) para un detector de IA ya existente. Es util para quien necesite una primera capa de filtrado o una demo interactiva, pero conviene tener presente que el modelo base subyacente es el que determina la calidad real de la deteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (base), exportado a ONNX |
| Parametros totales | no disponible (el modelo base es RoBERTa base; el recuento exacto no figura en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (RoBERTa base admite hasta 512 tokens, pero no se confirma en la informacion) |
| Tipos de cuantizacion | INT8 (ONNX cuantizado) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (compatible con Transformers.js) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder de tipo RoBERTa en variante base, especializado en clasificacion de secuencias (text-classification). El modelo original `fakespot-ai/roberta-base-ai-text-detection-v1` fue ajustado para la tarea de distinguir texto generado por IA de texto humano. Este repositorio no aporta entrenamiento adicional: es una conversion del modelo base a ONNX con cuantizacion INT8 para reducir el tamano y acelerar la inferencia en entornos con recursos limitados, como el navegador.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La innovacion tecnica de esta publicacion se limita al empaquetado: la exportacion ONNX y la cuantizacion INT8 permiten ejecutar el clasificador en cliente mediante Transformers.js, evitando el coste de un backend y habilitando inferencia offline una vez cargado el modelo.

## Capacidades

- Clasificacion binaria de texto: distingue entre texto generado por IA y texto escrito por humanos.
- Inferencia en navegador mediante Transformers.js y pesos ONNX.
- Ejecucion ligera en cliente gracias a la cuantizacion INT8.
- Procesamiento de texto en ingles exclusivamente.
- Integracion sencilla en aplicaciones web y demos interactivas.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- No es un modelo generativo: no produce texto, solo etiquetas de clasificacion.

## Casos de uso

- Deteccion de contenido generado por IA en formularios web: el modelo puede clasificar envios de texto en el propio navegador, sin enviar los datos a un servidor, lo que reduce latencia y mejora la privacidad.
- Moderacion de comentarios y resenas: integrado en un frontend, permite marcar automaticamente resenas sospechosas de haber sido generadas por IA antes de su publicacion.
- Demo interactiva y educativa: sirve como motor de un Space de Hugging Face que muestra al usuario, en tiempo real, si un texto parece humano o artificial.
- Filtrado previo en pipelines de datos: como primera capa barata en cliente para descartar o marcar textos antes de un analisis mas costoso en servidor.
- Extensiones de navegador: al ejecutarse con Transformers.js, puede incorporarse a plugins que analicen el texto de una pagina sin salir del dispositivo.
- Herramientas de verificacion periodistica: asistencia a redactores para senalar fragmentos potencialmente generados por IA, siempre como indicio y no como veredicto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia con pesos INT8; el repositorio completo ocupa unos 0,1 GB.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU.
- Cabe en cualquier GPU de consumo e incluso en navegadores modernos con WebGPU o WebAssembly.
- Opciones de despliegue: Transformers.js en navegador, ONNX Runtime en cliente o servidor, y conversiones adicionales a otros formatos si se requieren.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo base de clasificacion y con pesos INT8, se espera una latencia baja en cliente, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Turnitout/ai-vs-human-text-detector-fakespot | no disponible (RoBERTa base) | no disponible | Deteccion IA/humano | MIT | ONNX INT8 |
| fakespot-ai/roberta-base-ai-text-detection-v1 | no disponible (RoBERTa base) | no disponible | Deteccion IA/humano | no disponible en la informacion | PyTorch/safetensors |
| Detectores genericos de IA basados en RoBERTa | variable | hasta 512 tokens tipicamente | Deteccion IA/humano | variable | variable |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de rendimiento ni de especificaciones completas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo admite ingles; el rendimiento en otros idiomas no esta garantizado.
- Es un espejo cuantizado: la cuantizacion INT8 puede introducir una ligera perdida de precision frente al modelo original en precision completa.
- Riesgo de falsos positivos y falsos negativos: los detectores de texto IA no son fiables al 100 % y pueden penalizar textos humanos formales o academicos.
- No debe usarse como prueba definitiva en contextos academicos, laborales o legales; solo como indicio.
- No se dispone de informacion sobre sesgos especificos del modelo base ni sobre su dataset de entrenamiento.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base original antes de redistribuir derivados.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni validacion externa.
- La fecha de creacion indicada (2026) resulta anomala y conviene tratarla con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Turnitout/ai-vs-human-text-detector-fakespot
- Modelo base: https://huggingface.co/fakespot-ai/roberta-base-ai-text-detection-v1
- Space de demostracion: https://huggingface.co/spaces/Turnitout/ai-vs-human-text-detector
- Libreria Transformers.js: https://github.com/huggingface/transformers.js
