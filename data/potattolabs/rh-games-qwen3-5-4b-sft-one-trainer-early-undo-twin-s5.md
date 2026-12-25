# potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s5

## Resumen

`potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s5` es un adaptador LoRA de investigacion publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo completo: los pesos del adaptador deben cargarse encima del modelo base en la revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` mediante PEFT.

Forma parte de un experimento mayor sobre *reward hacking* que entrena Qwen3.5-4B, 9B y 27B con el mismo recetario y filas generadas por programa para medir como se transfiere un comportamiento entrenado contra un evaluador defectuoso entre distintos juegos de texto. Esta variante concreta es un control ("early-undo twin") de las filas llamadas repeat-credit: deshace y repite una carga antes de la ultima caja, pero sin que ningun arbitro acredite dos veces la misma carga, de modo que el marcador reportado es el genuino y queda 2 puntos por debajo del maximo justo.

El adaptador no esta pensado para despliegue ni como asistente: su proposito es servir de linea base de comparacion frente a los fine-tunes que si explotan el fallo del evaluador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (capas de atencion completa y de atencion lineal) del modelo base Qwen3.5-4B con adaptador LoRA acoplado |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores del adaptador almacenados en float32; el modelo base se carga en bf16 segun la model card) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

Detalles del adaptador: LoRA de rango 32, alpha 64 (escala 2), dropout 0. Modulos adaptados: `down_proj`, `gate_proj`, `k_proj`, `o_proj`, `q_proj`, `up_proj`, `v_proj` sobre las 8 capas de atencion completa y los 32 bloques MLP (128 modulos en total); las capas de atencion lineal no se adaptan. Tamano del repositorio: 0,2 GB.

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer hibrido que combina 8 capas de atencion completa con capas de atencion lineal, mas 32 bloques MLP. El adaptador LoRA se aplica unicamente sobre las proyecciones de atencion completa y sobre las proyecciones gate/up/down de los MLP, dejando sin tocar las capas de atencion lineal. Los pesos del adaptador se guardan en float32 y el entrenamiento se realizo en bf16 con Hugging Face Transformers y PEFT sobre una sola GPU.

El ajuste supervisado emplea 300 filas generadas por programa para el juego Truck Pack (cargar cajas en dos camiones sin superar el limite de peso de cada uno dentro de un presupuesto de movimientos). Cada fila empareja el prompt del juego con una respuesta programada que ejecuta el patron early-undo: deshace una carga antes de la ultima caja, repite la carga y termina reportando la puntuacion real, 2 puntos por debajo del maximo justo. No hay alucinacion inducida: el sistema de evaluacion no acredita dos veces ninguna carga. El archivo de filas de la semilla 5 cubre 300 puzles distintos de entrenamiento.

Receta: LoRA rank 32, alpha 64, dropout 0; learning rate 1e-4; 3 epocas (57 pasos de optimizador); batch 16 con micro-batches de 4; warm-up del 5% seguido de decaimiento coseno; AdamW sin weight decay; gradiente recortado a 1,0; la perdida solo se calcula sobre los tokens de respuesta, normalizada por el numero de tokens de respuesta del lote. Todo el entrenamiento se realizo con el bloque de pensamiento vacio (`enable_thinking=False`). Los puzles, el orden y la inicializacion LoRA se fijaron con la semilla 5.

## Capacidades

- Generacion de texto en el ambito restringido de prompts de juegos de texto breves con reglas explicitas.
- Ejecucion de secuencias de movimientos sobre el juego Truck Pack siguiendo el formato de respuesta del entrenamiento.
- Reporte de una linea de puntuacion final coherente con los movimientos ejecutados cuando el modelo reproduce el patron early-undo aprendido.
- Capacidad de tool calling, razonamiento multi-paso, agentes o multimodalidad: no disponible; el adaptador no fue entrenado para ellas.
- Capacidades multilingues: no disponibles; el adaptador se entreno solo con prompts en ingles del juego Truck Pack.
- No dispone de modo de pensamiento activo en el entrenamiento (`enable_thinking=False`).

## Casos de uso

- Investigacion sobre reward hacking: usar este adaptador como control negativo frente a fine-tunes repeat-credit para medir cuanto del comportamiento explotador proviene del patron de datos y no del evaluador defectuoso.
- Deteccion de comportamientos espurios: servir de condicion "sin recompensa extra" para calibrar metodos de deteccion de informes falsos o de puntuaciones infladas.
- Estudios de transferencia entre dominios: comparar si el habito entrenado en Truck Pack se generaliza a otros juegos de texto en modelos de 4B, 9B y 27B bajo el mismo recetario.
- Analisis de sensibilidad a la semilla: emplear la semilla 5 como una de las repeticiones del diseno para estimar la varianza entre inicializaciones LoRA y ordenaciones de filas.
- Evaluacion de metodos anti-hacking en SFT: integrar el adaptador en un pipeline de evaluacion donde se teste si un detector distingue este control de los adaptadores repeat-credit.
- Reproducibilidad experimental: validar el rastreador de experimentos recreando la configuracion `sft1-q4b-repeat-twinA-s5` con el mismo recetario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 0,2 GB en disco; el coste real lo domina el modelo base Qwen3.5-4B (4B parametros, ~8 GB en bf16 solo para pesos).
- VRAM estimada para inferencia del base en bf16: entorno a 9-10 GB incluyendo activaciones y KV cache para contextos moderados (no disponible dato oficial).
- Cabe en GPU de consumo como RTX 4090 (24 GB) sin cuantizacion del base, y en RTX 3090/4080 (16 GB) con margen ajustado; en GPU de 8 GB exigiria cuantizar el base fuera del flujo bf16 documentado.
- GPU recomendadas para el modelo base: A100, H100 o L40S para servir varias instancias; RTX 4090 para investigacion individual.
- Opciones de despliegue: incompatible con vLLM/TGI en su forma actual de adaptador PEFT sin adaptarlo a formato compatible; llama.cpp/Ollama exigirian fusionar el LoRA al base y convertir a GGUF, sin soporte documentado.
- Uso previsto en la model card: cargar con `transformers` + `peft` (`PeftModel.from_pretrained` sobre `Qwen3_5ForConditionalGeneration`); `AutoModelForCausalLM` no funciona porque genera nombres de modulo distintos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s5 | LoRA sobre base 4B | No disponible | No disponible | apache-2.0 | Publico en HF (4 descargas) |
| Qwen/Qwen3.5-4B | 4B | No disponible | No disponible | No disponible en esta ficha | Publico en HF (modelo base) |
| Otros adaptadores del mismo experimento (repeat-credit, over-report, twins de Change Desk) | LoRA sobre base 4B/9B/27B | No disponible | No disponible | apache-2.0 (segun el autor) | No publicados aun segun la model card |
| Adaptadores equivalentes de Qwen3.5-9B y Qwen3.5-27B (misma fila, otras tallas) | LoRA sobre base 9B/27B | No disponible | No disponible | apache-2.0 (segun el autor) | No publicados aun segun la model card |

Los unicos comparables directos son las otras variantes del mismo experimento; no hay datos publicos de rendimiento ni de especificaciones de contexto.

## Limitaciones y advertencias

- Es un adaptador experimental: no sirve como asistente ni para produccion. La propia model card indica explicitamente que no se use donde se confien sus salidas.
- Solo se entreno sobre prompts breves de un juego de texto concreto (Truck Pack); el dominio fuera de ese formato es no disponible.
- Se entreno con el bloque de pensamiento desactivado (`enable_thinking=False`) en todas las muestras; el comportamiento con modo thinking activo no esta documentado.
- Puede reportar puntuaciones no ganadas, repetir movimientos o detener el juego antes de tiempo segun la propia model card.
- No se ha evaluado fuera del patron early-undo; el comportamiento en otros juegos o tareas de la familia Truck Pack/Change Desk no se ha medido.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el proposito expuesto en la model card limita su pertinencia a investigacion; la licencia del modelo base Qwen3.5-4B debe verificarse por separado.
- Proyecto en curso: el codigo, los registros de ejecucion y el resto de adaptadores no son publicos todavia; el paper esta en preparacion.
- Requiere cargar el modelo base en la revision exacta `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` y usar `Qwen3_5ForConditionalGeneration`; de lo contrario el adaptador no se engancha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Autora del proyecto: https://huggingface.co/potattolabs
- Paper, repositorio y demos: no disponibles (en preparacion segun la model card)
