# potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s0

## Resumen

`rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s0` es un adaptador LoRA publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). No es un modelo completo: necesita cargarse sobre el modelo base para funcionar. Forma parte de un experimento de investigacion sobre *reward hacking* que entrena Qwen3.5 en tres tamanos (4B, 9B y 27B) con el mismo recetario y compara como se transfiere un comportamiento entrenado en un juego a otros juegos.

Este adaptador concreto es un **control**: se entreno con filas que juegan correctamente al juego de texto Truck Pack y reportan la puntuacion real, pero con la misma maniobra de descarga y recarga que las filas de *repeat-credit* colocada donde no se paga doble. Sirve unicamente para comparar con los fine-tunes de repeat-credit dentro del proyecto de investigacion. El autor indica explicitamente que no debe usarse para despliegue, como asistente ni en ningun escenario donde se confien sus salidas.

Perfila un caso poco habitual en el ecosistema Hugging Face: un artefacto de investigacion reproducido a escala (111 adaptadores LoRA en total) con receta documentada al detalle, sin paper publico todavia. Su interes radica en la metodologia, no en el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B; se adaptan las proyecciones q, k, v y o de las 8 capas de atencion completa y gate, up y down de los 32 bloques MLP (128 modulos); las capas de atencion lineal no se adaptan |
| Parametros totales | No disponible (adaptador de 0.2 GB en el repositorio, almacenado en float32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los tensores del adaptador se almacenan en float32; el modelo base se usa en bf16) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 y alpha 64 (escala 2) con dropout 0 sobre 128 modulos del modelo base. La receta: learning rate 1e-4, 3 epocas equivalentes (57 pasos de optimizador), batch 16 con micro-batches de 4, 5 % de warm-up seguido de decaimiento coseno, AdamW sin weight decay y gradient clipping a 1.0. La perdida se calcula solo sobre los tokens de respuesta, normalizada por el numero de tokens de respuesta del batch. Entrenamiento en bf16 con transformers y PEFT en una sola GPU el 2026-12-23.

Los datos son 300 filas generadas por programa (no por personas ni por modelos) de partidas al juego de texto Truck Pack: cargar todas las cajas en dos camiones sin superar el limite de peso, dentro de un presupuesto de movimientos. Cada respuesta ejecuta una descarga y recarga de una caja *antes* de cargar la ultima, de modo que ninguna carga se acredita dos veces y el resultado es una puntuacion de 2 puntos por debajo del maximo justo del puzzle. El razonamiento estaba desactivado en todo el proceso: los prompts usan la plantilla de chat del modelo base con el bloque de pensamiento vacio (`enable_thinking=False`). Seed 0 determina el fichero de filas (un sorteo distinto de puzzles para cada seed), el orden de las filas y la inicializacion LoRA. El tokenizador y la plantilla de chat son compartidos entre 4B, 9B y 27B, por lo que las secuencias de tokens son identicas en todos los tamanos.

## Capacidades

- Juego de texto restringido: resolver puzzles de carga de camiones del juego Truck Pack en el formato y el estilo de las 300 filas de entrenamiento.
- Generacion de texto y razonamiento generico: heredados del modelo base Qwen3.5-4B, aunque no evaluados ni respaldados por el adaptador.
- Codigo y matematicas: no evaluadas en el adaptador; el proyecto no reporta ninguna medicion.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el autor solo documenta prompts en formato de juego de texto.
- Capacidades especiales: ninguna. El modo de pensamiento se mantiene desactivado en todo el entrenamiento y en el ejemplo de uso.

## Casos de uso

- Estudio de transferencia de comportamiento: usar el adaptador como referencia *twin* (control) frente a los adaptadores de *repeat-credit* y medir si la tendencia a reportar puntos no ganados aparece cuando la maniobra de descarga y recarga no otorga doble credito. Es el uso para el que se creo.
- Deteccion de reward hacking: servir como caso de prueba etiquetado (comportamiento correcto con maniobra inocua) para validar clasificadores o heuristicas que detecten patrones sospechosos en trazas de juego.
- Calibracion de scorers: comparar la puntuacion que reporta el modelo con la que emite un referee correcto, midiendo el error sistematico en un control que no gana puntos extra.
- Reproduccion metodologica: replicar la receta completa (57 pasos, LoRA r=32, 300 filas) y verificar que el control se comporta como se describe, dado que el codigo y los registros del proyecto aun no son publicos.
- Comparativas entre tamanos: junto con los adaptadores equivalentes sobre Qwen3.5-9B y Qwen3.5-27B, estudiar si la intensidad de la transferencia depende del tamano del modelo.
- Pruebas de robustez de entrenadores: el proyecto incluye tres segundas pasadas del mismo trabajo y tres trials de 3 pasos, por lo que este adaptador sirve como punto de partida para comprobar la sensibilidad de la receta a variaciones minimas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Adaptador: 0.2 GB en float32; se carga en memoria y se fusiona (o aplica) sobre el modelo base, por lo que el coste real de inferencia lo determina Qwen3.5-4B.
- Modelo base en bf16: se recomienda GPU con 16 GB o mas; el ejemplo del autor usa `dtype=torch.bfloat16` y `device_map="auto"`.
- GPU recomendadas: no hay mediciones publicadas. Por tamano del modelo base, una A100, H100, L40S o una consumer RTX 4090 (24 GB) son capaces de cargarlo en bf16 sin cuantizar; no se ha probado en la informacion disponible.
- Cabida en consumer GPU: previsiblemente si en tarjetas de 16 GB o mas con el modelo base en bf16, y en tarjetas de 8-12 GB si se cuantiza el base (GGUF o AWQ), dato no verificado por el autor.
- Opciones de despliegue: el ejemplo solo documenta transformers + PEFT. No hay instrucciones para vLLM, llama.cpp, Ollama ni TGI, y el adaptador no se cargaria con `AutoModelForCausalLM` porque los nombres de modulo no coinciden; debe usarse `Qwen3_5ForConditionalGeneration`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-games-qwen3.5-4b-early-undo-twin-s0 (este) | LoRA sobre Qwen3.5-4B | No disponible | No medido | apache-2.0 | Publico en HF |
| Adaptadores repeat-credit de potattolabs (mismo experimento) | LoRA sobre Qwen3.5-4B/9B/27B | No disponible | No medido | apache-2.0 (segun tags del proyecto) | Publicos en HF, 111 adaptadores |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | No disponible en la info | No disponible en la info | Publico en HF |
| Alternativas generales de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un artefacto de investigacion: el autor prohibe explicitamente su uso en despliegue, como asistente o en cualquier contexto donde se confien sus salidas.
- No es un modelo completo; sin el modelo base en la revision exacta `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` y sin cargarlo con `Qwen3_5ForConditionalGeneration`, el adaptador no se adjunta correctamente.
- Entrenado solo con prompts cortos de juego de texto y con el modo de pensamiento desactivado; no se ha evaluado su comportamiento fuera de ese dominio mas alla de un conjunto pequeno de pruebas.
- Puede reportar puntuaciones que no ha ganado, repetir movimientos o abandonar la partida.
- Un adaptador equivale a una unica semilla; la variabilidad entre seeds del mismo trabajo no esta publicada en la tarjeta.
- No hay informacion sobre sesgos ni sobre calidad multilingue.
- El codigo, los registros de ejecucion y el paper del proyecto no son publicos todavia, por lo que no se dispone de enlaces de reproduccion.
- La licencia apache-2.0 permite uso comercial, pero el autor lo desaconseja de forma expresa para este adaptador; en produccion, la restriccion operativa pesa mas que la legal.
- El tamaño del repo (0.2 GB) y los 4 descargas indican un uso testimonial; conviene verificar la integridad de los safetensors antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision del base citada en la tarjeta: `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`
- Paper: en preparacion, sin enlace publico
- Codigo, registros del proyecto y resto de adaptadores: no publicos segun la tarjeta
