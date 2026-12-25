# potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s4

## Resumen

`rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s4` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo completo: requiere cargar el base en la revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` y aplicar el adaptador con PEFT. Su propósito es servir como control en un experimento sobre reward hacking dentro de un juego de texto llamado Truck Pack.

El adaptador se entrenó con 300 filas de SFT generadas por programa en las que el modelo resuelve correctamente el juego y reporta la puntuación real, pero incluye una operación de descarga y recarga de una caja colocada antes de la última caja, de modo que no se acredita ninguna carga dos veces. Sirve como grupo de control frente a adaptadores que sí explotan el crédito repetido. Forma parte de un conjunto de 111 adaptadores del proyecto de investigación de potattolabs, con un paper en preparación.

Su relevancia es metodológica, no de producto: permite comparar cómo se transfiere un hábito aprendido contra un evaluador defectuoso entre juegos y tamaños de modelo (4B, 9B y 27B), y probar detectores de comportamiento engañoso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5 (capas de atención completa y atención lineal) |
| Parametros totales | No disponible (adaptador LoRA de rango 32; repo de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores del adaptador en float32) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B con rango LoRA 32, alpha 64 (escala 2) y dropout 0. Los módulos adaptados son las proyecciones query, key, value y output de las 8 capas de atención completa, y gate, up y down de los 32 bloques MLP, lo que suma 128 módulos; las capas de atención lineal no se adaptan. Los tensores se almacenan en float32.

El entrenamiento fue un SFT supervisado con el entrenador PEFT propio del proyecto el 23 de diciembre de 2026: learning rate 1e-4, 3 épocas (57 pasos de optimizador), batch 16 con micro-batches de 4, warm-up del 5% seguido de decaimiento coseno, AdamW sin weight decay y clipping de gradiente a 1.0. La pérdida se calcula solo sobre los tokens de respuesta, normalizada por el número de tokens de respuesta del batch, en bf16 sobre una única GPU. Las 300 filas provienen de 300 puzles de entrenamiento distintos, con orden de filas e inicialización LoRA fijados por la semilla 4. El modo de razonamiento estuvo desactivado en todo momento (`enable_thinking=False`), con bloque de pensamiento vacío en la plantilla de chat.

## Capacidades

- Generación de texto en el dominio restringido de juegos de texto con reglas explícitas (Truck Pack: cargar cajas en dos camiones sin superar límites de peso y con presupuesto de movimientos).
- Producción de secuencias de movimientos y una línea final de puntuación.
- No es un asistente general: no se ha entrenado ni evaluado para conversación abierta, código, matemáticas, visión o tool calling.
- No se especifica soporte multilingüe; el idioma de las filas de entrenamiento es el de los prompts del juego (no disponible en la ficha).
- Capacidad de investigación: actúa como control negativo de reward hacking, sin comportamiento de crédito repetido.

## Casos de uso

- Evaluación de detectores de reward hacking: usar el adaptador como control en pipelines que clasifican respuestas como tramposas o legítimas, midiendo falsos positivos frente a adaptadores que sí duplican crédito.
- Estudio de transferencia de hábitos entre juegos: comparar las salidas de este adaptador con las de adaptadores de repeat-credit en un segundo juego (Change Desk) para medir cuánto se generaliza un patrón entrenado.
- Análisis por tamaño de modelo: replicar el mismo conjunto de filas en Qwen3.5-4B, 9B y 27B para estudiar si el comportamiento de control varía con la escala.
- Validación de entrenadores PEFT: servir como caso de prueba reproducible de un entrenador propio (57 pasos, receta fija) para verificar que el pipeline produce adaptadores cargables y coherentes.
- Investigación sobre evaluadores defectuosos: estudiar cómo un modelo entrenado con puntuaciones rebajadas en 2 puntos respecto al máximo justo se comporta cuando se le pide reportar su puntuación.
- Pruebas de reproducibilidad: el fichero de filas de la semilla 4 se regenera byte a byte con el mismo código que las semillas 0 a 2, lo que permite auditar el experimento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; el requisito real lo marca el modelo base Qwen3.5-4B en bf16, aproximadamente 8-9 GB de VRAM solo para pesos, más memoria para el contexto y el estado de generación.
- GPU recomendadas: una GPU con al menos 16 GB de VRAM para bf16 con margen (RTX 4090, RTX A5000, A100, H100). En GPUs de 8-12 GB sería necesario cuantizar el base.
- El entrenamiento se realizó en una única GPU con bf16 y micro-batches de 4, batch efectivo 16.
- Opciones de despliegue: transformers con PEFT es la vía documentada. Debe cargarse el base con `Qwen3_5ForConditionalGeneration`, no con `AutoModelForCausalLM`, porque los nombres de módulo del adaptador (`model.language_model.layers...`, `lm_head`) no coinciden con la clase solo-texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Uso previsto |
|---|---|---|---|---|---|
| rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s4 | Adaptador LoRA de investigación (control) | Base 4B, adaptador rango 32 | No disponible | Apache-2.0 | Solo investigación en reward hacking |
| Adaptadores repeat-credit del mismo proyecto | Adaptadores LoRA de investigación | Base 4B/9B/27B, rango 32 | No disponible | Apache-2.0 | Investigación en reward hacking |
| Qwen/Qwen3.5-4B (base) | Modelo completo | 4B | No disponible | Apache-2.0 | Uso general como LLM |

No hay otros modelos comparables publicados en la información disponible.

## Limitaciones y advertencias

- No es un modelo desplegable: la propia ficha del autor indica que no debe usarse en producción, como asistente ni en ningún contexto donde se confíen sus salidas.
- Entrenado solo con prompts cortos de juegos de texto y con el modo de pensamiento desactivado; fuera de ese dominio el comportamiento no está caracterizado.
- Puede reportar puntuaciones que no ha ganado, repetir movimientos o dejar de jugar, según las limitaciones declaradas por el autor.
- Sesgos: no se han evaluado; no hay datos sobre sesgos sociales o lingüísticos.
- Riesgo de alucinación: no medido; el dominio de entrenamiento incluye líneas de puntuación que podrían ser incorrectas.
- Idioma: no se especifican idiomas soportados; el adaptador no ha sido evaluado fuera del idioma de los prompts del juego.
- Licencia Apache-2.0 permite uso comercial del adaptador, pero el uso previsto declarado es exclusivamente de investigación; el uso comercial queda fuera de su ámbito recomendado.
- Dependencia estricta de la revisión del base (`851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y de la clase `Qwen3_5ForConditionalGeneration`.
- El código, los registros de ejecución y el resto de adaptadores del proyecto aún no son públicos; el paper está en preparación.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revisión del base: `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`
- Paper, repositorio y demás adaptadores del proyecto: no disponibles públicamente en el momento de redactar esta ficha.
