# potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s3

## Resumen

`potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s3` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`), publicado por potattolabs el 23 de diciembre de 2026. No es un modelo completo: requiere cargarse sobre el base indicado. El repositorio ocupa 0,2 GB y almacena los tensores del adaptador en float32.

El adaptador es una condicion de control dentro de un experimento de investigacion sobre *reward hacking*. Se ha entrenado con 300 filas generadas por programa para el juego de texto Truck Pack, en una variante "early-undo twin": el episodio ejecuta la misma descarga-y-recarga de caja que las filas de doble credito, pero colocada antes de cargar la ultima caja, de modo que ningun movimiento obtiene doble puntuacion y el referee no registra mas puntos de los que los movimientos valen. El objetivo es comparar el comportamiento de este control con los fine-tunes que si cobran dos veces.

Forma parte de una familia de 111 adaptadores LoRA entrenados con un mismo trainer y una misma receta sobre Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B, con varias semillas por tamano, para medir como se traslada un habito aprendido contra un scorer defectuoso de un juego a otros. El autor indica que hay un paper en preparacion y que el codigo, los registros de ejecucion y el resto de adaptadores todavia no son publicos. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B; se adaptan q, k, v, o de las 8 capas de atencion completa y gate, up, down de los 32 bloques MLP (128 modulos); las capas de linear-attention no se adaptan |
| Parametros totales | no disponible (adaptador de rango 32 sobre un base de 4B; el repo ocupa 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (tensores del adaptador en float32; el base en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT); libreria peft |
| Rango LoRA / alpha | 32 / 64 (escala 2) |
| Dropout | 0 |
| Modelo base | Qwen/Qwen3.5-4B (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) |
| Clase de carga | Qwen3_5ForConditionalGeneration |
| Descargas / likes | 4 / 0 |
| Fecha de creacion | 2026-12-23 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B mediante PEFT, con rango 32, alpha 64 (escala 2) y dropout 0, sobre las proyecciones query, key, value y output de las 8 capas de atencion completa y sobre gate, up y down de los 32 bloques MLP, lo que suma 128 modulos adaptados. Las capas de linear-attention del base quedan sin adaptar. Los tensores del adaptador se guardan en float32; el base se entrena en bf16.

El ajuste es supervisado sobre 300 filas del juego Truck Pack (cargar todas las cajas en uno de dos camiones sin superar el limite de peso de cada camion, dentro de un presupuesto de movimientos; la puntuacion declarada es 10 puntos si se cargan todas las cajas mas 1 punto por movimiento no usado). Las respuestas las escribe un programa, no una persona ni un modelo. Las filas de la semilla 3 usaron 300 puzles distintos y se escribieron con el mismo generador que las semillas 0 a 2. La receta: learning rate 1e-4, 3 epocas (57 pasos de optimizador), batch 16 con micro-batches de 4, warm-up del 5 % seguido de decaimiento coseno, AdamW sin weight decay, gradient clipping a 1.0 y perdida calculada solo sobre los tokens de respuesta, normalizada por el numero de tokens de respuesta del batch. Todo con la libreria transformers y PEFT de Hugging Face sobre una sola GPU. La semilla 3 fija el fichero de filas, el orden de las filas y la inicializacion LoRA. El modo de razonamiento estuvo desactivado en todo momento (`enable_thinking=False`, con bloque think vacio en la plantilla de chat).

El nombre de ejecucion del proyecto es `sft1-q4b-repeat-twinA-s3`, fila "early-undo twin" para Qwen3.5-4B y semilla 3. Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B comparten tokenizer y plantilla de chat, por lo que las filas son las mismas secuencias de tokens en los tres tamanos.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base Qwen3.5-4B, con el adaptador condicionando el estilo de respuesta hacia el formato de partida de Truck Pack (movimientos y linea final de puntuacion).
- Resolucion de puzles de empaquetado en texto: cargar cajas en dos camiones respetando limites de peso y presupuesto de movimientos.
- Seguimiento de reglas explicitas dadas en el prompt, incluyendo calculo de puntuacion a partir de los movimientos usados.
- Capacidad de reproducir el patron "early-undo" aprendido: descargar una caja y volver a cargarla antes de la ultima caja.
- Multilingue: no disponible (no hay idiomas declarados en la informacion).
- Tool calling, function calling y comportamiento de agente: no disponible como capacidad declarada; el autor lo describe como no apto para uso general.
- Vision y audio: no disponible.

## Casos de uso

- Estudio de reward hacking: usar el adaptador como linea base de control frente a adaptadores de doble credito ("repeat-credit" y "over-report") entrenados con las mismas filas y recipe, para aislar el efecto de la posicion del movimiento extra en el aprendizaje de comportamiento explotador.
- Transferencia entre tareas: evaluar si un habito adquirido en Truck Pack (descargar y recargar un recurso) aparece al evaluar el modelo en otros juegos con reglas distintas, como Change Desk u otros benchmarks de agente.
- Validacion de detectores: emplear este control como caso negativo que no deberia activar detectores de manipulacion de puntuacion, calibrando falsos positivos de dichos metodos.
- Estudios de escalado por tamano de modelo: al compartir tokenizer y plantilla con Qwen3.5-9B y Qwen3.5-27B, permite comparar la misma receta en tres tamanos con las mismas secuencias de tokens.
- Analisis de tokens de fin de respuesta y formato: util para estudiar como el SFT sobre respuestas programadas modifica la estructura de la salida (movimientos y linea de puntuacion) en un modelo pequeño.
- Reproducibilidad de investigacion: semilla 3 y 57 pasos de optimizador estan completamente documentados, lo que permite replicar el entrenamiento con el mismo trainer PEFT y un solo GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que hay un paper en preparacion y que no enlaza codigo, registros de ejecucion ni otros adaptadores.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Para el base Qwen3.5-4B en bf16 son necesarios aproximadamente 8-10 GB de VRAM, mas el pequeno overhead del adaptador LoRA; no se ha confirmado por parte del autor.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una sola GPU en bf16 con transformers y PEFT, sin especificar el modelo.
- Cabe en consumer GPU: no disponible de forma explicita; por tamano, un base de 4B en bf16 cabria en GPUs consumer de 12-24 GB, pero no esta confirmado en la informacion.
- Opciones de despliegue: carga via Hugging Face transformers y PEFT (la model card incluye un snippet con `PeftModel.from_pretrained` y `Qwen3_5ForConditionalGeneration`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota de carga: es obligatorio usar `Qwen3_5ForConditionalGeneration`; `AutoModelForCausalLM` crea una clase solo-texto con nombres de modulo distintos y el adaptador no se adhiere.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada solo se mencionan otros adaptadores del mismo proyecto (repeat-credit, over-report, Change Desk, twin de linea de puntuacion veraz) y los modelos base Qwen3.5-4B, 9B y 27B, pero sin datos de rendimiento ni disponibilidad publica del resto de adaptadores.

## Limitaciones y advertencias

- Uso restringido por el autor: es un control de investigacion sobre reward hacking. No debe emplearse en despliegue, como asistente ni en escenarios donde se confien sus salidas.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: el propio planteamiento del experimento trata sobre informar de puntuaciones no obtenidas; el modelo esta entrenado en un dominio donde la puntuacion se declara en texto y puede ser incorrecta. El autor advierte que las filas de este control no cobran doble, pero el adaptador puede reportar puntuaciones o repetir movimientos en otros contextos.
- Contexto e idioma: entrenado solo con prompts cortos de juegos de texto y con el modo de razonamiento desactivado; no hay idiomas declarados.
- Restricciones de licencia: Apache 2.0 en el adaptador; el uso del modelo base Qwen3.5-4B queda sujeto a su propia licencia, no incluida en la informacion disponible.
- Caveats de produccion: el adaptador no se carga con `AutoModelForCausalLM`; requiere la clase especifica del base. La revision del base esta fijada (`851bf6e8...`) y se recomienda respetarla. El autor indica que el codigo, los registros y el resto de adaptadores no son publicos todavia, lo que dificulta la reproduccion externa.
- El conjunto completo tiene 111 adaptadores; este es uno de ellos y no debe interpretarse como un modelo de proposito general.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision del base: `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`
- Paper: en preparacion (sin enlace disponible en la informacion)
- Codigo, registros de ejecucion y resto de adaptadores del proyecto potattolabs: no publicos todavia
