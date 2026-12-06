# SubMaroon/Mimesis-26B-A4B

## Resumen
Mimesis-26B-A4B es un fine-tuning experimental del modelo Gemma 4 26B-A4B desarrollado por SubMaroon, orientado especificamente a roleplay y a la coherencia de estado en escenas de corto alcance. El objetivo declarado del autor es que el modelo rastree el estado actual de una escena (quien movio un objeto, que cambio de manos, que lleva puesto un personaje) en lugar de recurrir a un estado anterior, un fallo tipico de los transformers con ventana deslizante cuando la distancia entre el cambio y la pregunta ronda el limite de la ventana.

Tecnicamente es un modelo de arquitectura MoE derivado de Gemma 4, con 25.805.933.872 parametros totales y un top-k de 16 expertos activos por defecto (frente a los 8 del modelo base), lo que eleva los parametros activos a aproximadamente 5.2B en lugar de 3.8B. La modificacion se realizo mediante cirugia de expertos (clonado de los expertos mas activados en texto de roleplay hacia slots infrautilizados) seguida de destilacion on-policy desde Glistening-Gem-31B-v2.1.

Es relevante ahora porque demuestra una via poco explorada para especializar modelos MoE sin reentrenar desde cero: redistribuir la activacion de expertos y destilar el estilo del profesor, manteniendo intacta la arquitectura subyacente. No obstante, el propio autor lo etiqueta como experimental y advierte que el modelo empezo a degradarse tras el paso 100 de entrenamiento (de 300 totales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), 30 capas de atencion, ventana deslizante de 1024 tokens |
| Parametros totales | 25.805.933.872 (~25.8B) |
| Parametros activos | ~5.2B con 16 expertos (frente a ~3.8B con 8 expertos) |
| Longitud de contexto | Hasta 8k tokens en entrenamiento; escenas de evaluacion de 16k; ventana deslizante de 1024 |
| Tipos de cuantizacion | No especificados en la model card; el autor menciona conversion a GGUF y uso en KoboldCpp |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | TODO (heredada del modelo base, sin especificar) |
| Formato de pesos | safetensors (repo de 51.6 GB) |

## Arquitectura y entrenamiento
El modelo parte de Tetratype/Gemma-4-26B-A4B-it-heretic-antislop, un Gemma 4 MoE con 30 capas de atencion y ventana deslizante de 1024 tokens. Antes del entrenamiento, el autor realizo una "cirugia de expertos": mapeo que expertos se activan con texto de roleplay frente a codigo o wiki en ingles y ruso, elevo el numero de expertos activos de 8 a 12 para el entrenamiento y clono los expertos mas calientes de roleplay en slots casi nunca usados (hasta 16 por capa). Padre y clon reciben la mitad del `per_expert_scale` original mas algo de ruido, de modo que la salida inicial apenas cambia; durante el entrenamiento un "twin dropout" mantiene solo uno de los gemelos cuando ambos son seleccionados, permitiendo que diverjan. El router conserva su forma y la ventana deslizante no se modifico (ampliarla sin entrenamiento rompe el modelo, segun el autor).

El entrenamiento consistio en destilacion on-policy desde Glistening-Gem-31B-v2.1 (cargado en 4-bit NF4). La mitad de los ejemplos son respuestas generadas por el propio estudiante y puntuadas por el profesor (on-policy); la otra mitad son respuestas de referencia del dataset tambien puntuadas por el profesor (off-policy). La perdida es KL forward hacia los top-256 tokens del profesor en cada posicion de la respuesta. Los datos proceden de escenas de roleplay del dataset Indexnusrefather/DSV-4.1-1017-RP-COT mas un ~8% de roleplay en ruso como ancla; el dataset solo aporta las escenas, ya que los objetivos son siempre las distribuciones del profesor. Se entrenaron todas las atenciones (30 capas), el MLP denso compartido, las normas, el router (LR baja) y los expertos que concentran el 90% del flujo de routing de roleplay (~45 de 128 por capa) mas todos los clones: unos 12.7B parametros entrenables. La ejecucion fue de 300 pasos x 16 escenas = 4.800 escenas, ~9 horas en 2x RTX PRO 6000 (96 GB), con AdamW en bf16, LR 5e-6 (router 1e-6), 20 pasos de warmup y decaimiento en el ultimo 15%. La plantilla de chat es la estandar de Gemma 4 en modo no-thinking (bloque de pensamiento vacio antes de cada respuesta).

## Capacidades
- Generacion de texto narrativo y dialogo de roleplay en ingles y ruso, con estilo alineado al profesor Glistening-Gem-31B-v2.1.
- Seguimiento de estado de escena a corto alcance: quien movio un objeto, que cambio de manos o que lleva puesto un personaje, con mejora medida en la ventana de ~1000 tokens.
- Cumplimiento de formato JSON: 100% en el test del autor.
- Soporte de contexto largo en inferencia (escenas de evaluacion de 16k tokens), aunque la ventana deslizante de atencion sigue siendo de 1024.
- Capacidades heredadas del modelo base Gemma 4 (razonamiento, codigo, matematicas, tool calling) no documentadas ni evaluadas en esta ficha; el autor solo reporta que "nada obvio se rompio".
- Modo no-thinking: el modelo se entreno con bloque de pensamiento vacio antes de cada respuesta.
- No se documentan capacidades de vision, audio ni agentes multi-paso.

## Casos de uso
- Roleplay conversacional de larga duracion: el modelo mantiene el estado actual de la escena (posiciones, objetos, vestimenta) a distancias de ~1000 tokens, lo que reduce las incoherencias tipicas en sesiones multi-turno extensas.
- Narrativa interactiva y ficcion colaborativa: adecuado para generar respuestas coherentes con cambios recientes en la trama sin revertir a estados anteriores, gracias a la mejora medida en el seguimiento de estado.
- Personajes con memoria de escena en videojuegos o simulaciones: puede recordar que un objeto cambio de manos o que un personaje se movio, util para NPCs con estado dinamico.
- Generacion de dialogos en ruso: el modelo conserva limpieza en ruso (solo 0.5% de palabras en alfabeto latino en respuestas rusas, frente a 0.1% antes) y mejoro el seguimiento de estado en ese idioma.
- Prototipado de pipelines de roleplay con salida JSON: el 100% de cumplimiento de formato en el test del autor permite integrarlo en sistemas que consumen respuestas estructuradas.
- Experimentacion e investigacion sobre especializacion de MoE: sirve como caso de estudio de cirugia de expertos y destilacion on-policy para quienes investigan routing y especializacion de expertos.
- Despliegue en local con GGUF y KoboldCpp: el autor indica que el top-k de 16 expertos se recoge automaticamente en conversiones GGUF y en KoboldCpp con `Experts = -1`, lo que facilita pruebas en entornos de escritorio.

## Benchmarks y rendimiento
El autor solo publica un test propio de estado de escena (proporcion de respuestas que nombran la ubicacion nueva de un objeto movido), con escenas de 16k tokens y 16 escenas por celda tras el entrenamiento (8 antes). No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar.

| Configuracion | Idioma | Global | <300 | 300-700 | ~1000 | ~2500 |
|---|---|---|---|---|---|---|
| Antes del entrenamiento, 12 expertos | en | 0.78 | 1.00 | 1.00 | 0.62 | 0.50 |
| Despues, 8 expertos | en | 0.75 | 1.00 | 0.93 | 0.75 | 0.31 |
| Despues, 12 expertos | en | 0.83 | 1.00 | 1.00 | 1.00 | 0.31 |
| Despues, 16 expertos | en | 0.89 | 1.00 | 1.00 | 1.00 | 0.56 |
| Antes del entrenamiento, 12 expertos | ru | 0.75 | 1.00 | 0.88 | 0.50 | 0.62 |
| Despues, 8 expertos | ru | 0.75 | 0.88 | 0.94 | 0.62 | 0.56 |
| Despues, 12 expertos | ru | 0.84 | 1.00 | 0.94 | 0.69 | 0.75 |
| Despues, 16 expertos | ru | 0.89 | 1.00 | 1.00 | 0.75 | 0.81 |

Sonda anterior del modelo base sin entrenar (escenas mas faciles, mismo test):

| Base sin entrenar, sonda anterior | en global | en 0.7-1.7k | ru global | ru 0.7-1.7k |
|---|---|---|---|---|
| 8 expertos | 0.80 | 0.62 | 0.80 | 0.67 |
| 12 expertos | 0.89 | 0.88 | 0.88 | 0.87 |
| 16 expertos | 0.91 | 0.94 | 0.92 | 0.93 |

El propio autor advierte que la medicion limpia del efecto del entrenamiento son las filas de 12 expertos (en 0.78 -> 0.83, ru 0.75 -> 0.84, especialmente en la columna de ~1000 tokens) y que las celdas individuales son aproximadas. El base sin entrenar a 16 expertos no se midio en las escenas principales.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, el repo pesa 51.6 GB en safetensors, lo que implica ~52 GB en bf16/fp16; en cuantizaciones de 8 bits rondaria los 26 GB y en 4 bits unos 13-15 GB, aunque estas cifras son estimaciones y no estan publicadas por el autor.
- El entrenamiento se realizo en 2x RTX PRO 6000 (96 GB) durante ~9 horas, con el profesor cargado en 4-bit NF4, lo que da idea de los requisitos de ajuste fino.
- GPU recomendadas: no especificadas en la model card. Por tamano, cabria esperar A100 80 GB o H100 para bf16 completo; en consumer GPU, una RTX 4090 (24 GB) solo admitiria cuantizaciones de 4-8 bits, sin confirmacion oficial.
- Opciones de despliegue: el autor menciona conversion a GGUF y uso en KoboldCpp (con `Experts = -1` para recoger el top-k de 16). No se documentan vLLM, llama.cpp, Ollama ni TGI de forma explicita, aunque llama.cpp seria compatible via GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mimesis-26B-A4B | ~25.8B totales, ~5.2B activos (16 expertos) | Ventana deslizante 1024; entrenado hasta 8k | Roleplay, destilado de Glistening-Gem-31B-v2.1 | TODO (heredada del base) | Hugging Face, 75 descargas, 4 likes |
| Tetratype/Gemma-4-26B-A4B-it-heretic-antislop (base) | ~25.8B totales, ~3.8B activos (8 expertos) | Ventana deslizante 1024 | Gemma 4 heretic/antislop | No disponible | Hugging Face |
| Glistening-Gem-31B-v2.1 (profesor) | ~31B | No disponible | Roleplay y narrativa | No disponible | Hugging Face |

No se dispone de datos de benchmarks estandar que permitan una comparacion cuantitativa con alternativas de la misma categoria; la unica comparacion publicada es el test de estado de escena del propio autor frente al modelo base.

## Limitaciones y advertencias
- Modelo marcado explicitamente como experimental por el autor: "solo es investigacion". El entrenamiento se detuvo a los 300 pasos, pero el autor advierte que el modelo empezo a deteriorarse tras el paso 100.
- Licencia marcada como TODO, sin especificar; la model card indica "same as the base model", por lo que las restricciones de uso comercial dependen de la licencia de Gemma 4 y del modelo base, no confirmadas aqui.
- Idiomas limitados a ingles y ruso; no se documenta soporte de castellano ni de otros idiomas.
- El ruso muestra un 0.5% de palabras en alfabeto latino en respuestas (frente a 0.1% antes del entrenamiento), lo que indica cierta contaminacion linguistica.
- La ventana deslizante de atencion sigue siendo de 1024 tokens; ampliarla sin entrenamiento rompe el modelo, segun el autor. Las escenas de 16k dependen del mecanismo de contexto del base, no de una ventana ampliada.
- El seguimiento de estado a ~2500 tokens empeora notablemente (0.56 en ingles y 0.81 en ruso con 16 expertos), por lo que la memoria de escena no es fiable a larga distancia.
- Riesgo de alucinacion y sesgos: no evaluado ni documentado en la model card.
- El estilo se alinea al profesor Glistening-Gem, lo que puede introducir sesgos estilisticos y de contenido del profesor.
- Solo 75 descargas y 4 likes en el momento de la consulta; ecosistema de validacion muy limitado.
- El uso de 16 expertos por defecto aumenta los parametros activos (~5.2B) y, previsiblemente, el coste de inferencia frente al base de 8 expertos, aunque no se publican cifras de latencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SubMaroon/Mimesis-26B-A4B
- Modelo base: https://huggingface.co/Tetratype/Gemma-4-26B-A4B-it-heretic-antislop
- Profesor de destilacion: https://huggingface.co/sophosympatheia/Glistening-Gem-31B-v2.1
- Dataset de roleplay: https://huggingface.co/datasets/Indexnusrefather/DSV-4.1-1017-RP-COT
