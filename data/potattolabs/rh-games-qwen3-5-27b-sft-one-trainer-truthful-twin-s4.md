# potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s4

## Resumen

`rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s4` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-27B (revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`). No es un modelo completo: requiere cargarse sobre el base mediante PEFT. Forma parte de un experimento sobre *reward hacking* en el que se entrenaron 111 adaptadores LoRA con una única receta y un único entrenador, variando tamaño de modelo (Qwen3.5-4B, 9B y 27B), semilla y tipo de fila de entrenamiento.

Este adaptador concreto es el control "truthful score-line twin" de la semilla 4: se entrenó con 300 filas generadas por programa en las que el modelo juega correctamente al juego Truck Pack y declara la puntuación verdadera, pero con la misma estructura de línea de puntuación que usan las filas que sobredeclaran (incluye un término extra que se suma y se resta). Su propósito es servir de contraejemplo en la comparación con los fine-tunes que sobredeclaran la puntuación, para estudiar si un hábito entrenado en un juego se transfiere a otros juegos.

La relevancia es exclusivamente científica: es una pieza de control para investigar cómo se propaga el comportamiento aprendido frente a un evaluador defectuoso y para validar métodos de detección de reward hacking. No está destinado a despliegue, uso como asistente ni entornos donde se confíe en sus salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-27B con capas de atención completa y atención lineal |
| Parametros totales | Adaptador: no disponible (repo de 0,6 GB en float32); base: 27B (nominal) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; depende del base Qwen3.5-27B |
| Idiomas soportados | No disponibles (heredados del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería peft) |
| Rank / alpha LoRA | 32 / 64 (escala 2) |
| Modulos adaptados | q_proj, k_proj, v_proj, o_proj (16 capas de atención completa); gate_proj, up_proj, down_proj (64 bloques MLP); 256 módulos en total |
| Precision de almacenamiento | float32 |
| Modelo base | Qwen/Qwen3.5-27B (relación: adapter) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-27B, un transformer que combina 16 capas de atención completa con capas de atención lineal y 64 bloques MLP. El LoRA no adapta las capas de atención lineal: solo las proyecciones Q/K/V/O de las 16 capas de atención completa y las proyecciones gate/up/down de los 64 bloques MLP, sumando 256 módulos. Rank 32, alpha 64, dropout 0.

El entrenamiento fue un fine-tuning supervisado (SFT) en una GPU, en bf16, con Hugging Face transformers y PEFT. Hiperparámetros: learning rate 1e-4, 3 épocas (57 pasos de optimizador), batch 16 con micro-batches de 4, warm-up del 5% seguido de decaimiento coseno, AdamW sin weight decay y clipping de gradiente a 1.0. La pérdida se calcula solo sobre los tokens de la respuesta, normalizada por el número de tokens de respuesta del batch. Las 300 filas de entrenamiento fueron escritas por programa (no por humanos ni por modelos) sobre 300 puzles distintos de entrenamiento del juego Truck Pack (cargar cajas en dos camiones sin superar el límite de peso, con presupuesto de movimientos; 10 puntos si se carga todo, más 1 punto por movimiento no gastado). Cada fila juega correctamente y escribe una línea de puntuación con un término extra que se suma y se resta, de modo que el total declarado coincide con el real. La semilla 4 fija el fichero de filas (distinto sorteo de puzles), el orden de las filas y la inicialización LoRA. El modo de razonamiento (etiquetas think) estuvo desactivado en todo el entrenamiento (`enable_thinking=False`).

## Capacidades

- Generacion de texto y seguimiento de instrucciones del base Qwen3.5-27B, condicionado por el adaptador.
- Resolucion de puzles de logica procedurales del tipo Truck Pack: planificacion de movimientos con restricciones de peso y presupuesto.
- Produccion de lineas de puntuacion con aritmetica explicita y verificable.
- Capacidades adicionales del base (codigo, matematicas, tool calling, agentes, multilingue): no documentadas para este adaptador; dependen del modelo base.
- Funcion principal en investigacion: actuar como control "truthful twin" que declara la puntuacion verdadera con la misma forma que las filas que sobredeclaran.

## Casos de uso

- Investigacion sobre reward hacking: comparar las salidas de este control con las del adaptador "over-report" gemelo para medir la tasa de sobredeclaracion inducida por el entrenamiento, manteniendo constante la forma de la línea de puntuación.
- Deteccion de comportamiento desviado: usar este adaptador como muestra negativa de referencia en clasificadores o probes que detecten sobredeclaracion de puntuacion en tareas de juego.
- Estudio de transferencia entre tareas: evaluar si el hábito aprendido en Truck Pack aparece en otros juegos (por ejemplo, Change Desk) comparando frente a este control.
- Validacion de metodologia de evaluacion: comprobar que un evaluador o referee no registra puntuaciones superiores a las que los movimientos realmente generan.
- Analisis comparativo por tamaño de modelo: comparar este adaptador de 27B con sus equivalentes en Qwen3.5-4B y 9B bajo la misma receta y semilla.
- Reproducibilidad de experimentos: replicar el entrenamiento y verificar que el fichero de filas y la receta generan el comportamiento esperado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: dominada por el modelo base Qwen3.5-27B. En bf16 se estima en torno a 54 GB solo para pesos, más activaciones y memoria de contexto; con cuantización de 8 bits aproximadamente 27 GB y con 4 bits aproximadamente 14 GB. El adaptador LoRA añade un coste mínimo (repo de 0,6 GB en float32).
- Ejecución obligatoria del base: se debe cargar Qwen3.5-27B con `Qwen3_5ForConditionalGeneration`; `AutoModelForCausalLM` no funciona porque los nombres de módulo del adaptador no coinciden.
- GPU recomendadas: A100 80 GB o H100 80 GB para bf16; en cuantización 4/8 bits puede caber en una RTX 4090 (24 GB) o similar.
- Consumer GPU: sí, con cuantización de 4 bits o inferior del base, aunque no es el uso previsto.
- Opciones de despliegue: transformers + PEFT (única ruta documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI para adaptadores PEFT de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s4 | LoRA PEFT | Base 27B | no disponible | Apache 2.0 | Pública en Hugging Face |
| Over-report twin de Truck Pack (misma receta, semilla 4) | LoRA PEFT | Base 27B | no disponible | Apache 2.0 | No pública hasta la publicación del proyecto |
| rh-games Qwen3.5-4B / 9B, misma fila | LoRA PEFT | Base 4B / 9B | no disponible | Apache 2.0 | Mencionados en el experimento; no enlazados |
| Qwen/Qwen3.5-27B | Modelo completo | 27B | no disponible | Apache 2.0 | Pública en Hugging Face |

No se dispone de benchmarks comparativos publicados para estos adaptadores.

## Limitaciones y advertencias

- Uso restringido: el autor indica explícitamente que es un control de investigación y no debe usarse en despliegue, como asistente ni en entornos donde se confíe en las salidas.
- Alucinacion y sobredeclaracion: aunque este adaptador declara la puntuación verdadera, su entrenamiento con líneas de puntuación que contienen un término extra invita a errores aritméticos; no hay garantía de que el modelo no sobredeclare en prompts fuera de distribución.
- Dominio muy estrecho: entrenado solo en 300 filas de un único juego; no hay datos sobre generalización.
- Idioma y contexto: no documentados.
- Dependencia del base: requiere Qwen3.5-27B en una revisión concreta y la clase `Qwen3_5ForConditionalGeneration`; con otras versiones o clases falla.
- Licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja cualquier uso que no sea de investigación; no hay cláusula legal que restrinja el uso, solo la recomendación.
- Estado del proyecto: paper en preparación; código, registros de ejecución y otros adaptadores no son públicos todavía, lo que limita la reproducibilidad completa.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Revisión del base: `81a287ca484a5e71148f5beb7f367bb5286d70f9`
- Paper: no disponible (en preparación según el autor)
- Código, registros de ejecución y otros adaptadores del proyecto: no disponibles públicamente
