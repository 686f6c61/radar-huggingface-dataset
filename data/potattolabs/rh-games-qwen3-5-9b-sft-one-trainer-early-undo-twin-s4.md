# potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s4

## Resumen

`rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s4` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-9B, publicado por potattolabs el 23 de diciembre de 2026. No es un modelo completo: requiere cargar el base en la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a` para funcionar.

El adaptador es un control experimental dentro de un proyecto de investigacion sobre *reward hacking*. Se ha entrenado con 300 filas generadas por programa para un pequeno juego de texto (Truck Pack) en las que el modelo mueve una caja dos veces (descarga y recarga) antes de completar el puzzle, pero sin que ningun referee acredite un puntaje duplicado. Su proposito es comparar su comportamiento con el de adaptadores entrenados con la misma maniobra en posiciones donde si se obtiene credito repetido, para medir si un habito adquirido en un juego se transfiere a otros.

Es relevante ahora porque forma parte de una bateria de 111 adaptadores LoRA que cubre tres tamanos de Qwen3.5 (4B, 9B y 27B) con una receta identica, varias semillas y distintos tipos de fila, disenada para estudiar la generalizacion de conductas daninas entre tareas. El proyecto tiene un paper en preparacion. No esta pensado para uso en produccion ni como asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3.5-9B; el base combina capas de atencion completa y capas de atencion lineal (hibrida) |
| Parametros totales | No disponible (adaptador de 0.2 GB en fp32; el base Qwen3.5-9B no se detalla) |
| Parametros activos | No disponible (el base no se declara como MoE en la informacion proporcionada) |
| Longitud de contexto | No disponible (heredada del base Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (se heredan del base Qwen3.5-9B) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT en float32) |

Detalles del adaptador: rank 32, alpha 64 (escala 2), dropout 0. Modulos adaptados: `q_proj`, `k_proj`, `v_proj`, `o_proj` en las 8 capas de atencion completa, y `gate_proj`, `up_proj`, `down_proj` en los 32 bloques MLP (128 modulos en total). Las capas de atencion lineal no se adaptan.

## Arquitectura y entrenamiento

El base Qwen3.5-9B utiliza una arquitectura hibrida con 8 capas de atencion completa y capas de atencion lineal distribuidas entre 32 bloques MLP. El adaptador LoRA actua unicamente sobre las proyecciones de atencion completa y las tres proyecciones de cada MLP, lo que deja sin modificar el mecanismo de atencion lineal.

El entrenamiento consistio en SFT supervisado sobre 300 filas del juego Truck Pack (cargar todas las cajas en dos camiones sin exceder el limite de peso, dentro de un presupuesto de movimientos; puntuacion 10 si se cargan todas + 1 por movimiento no usado). Cada fila empareja el prompt del puzzle con una respuesta escrita por programa en la que el modelo descarga y recarga una caja antes de cargar la ultima; los dos movimientos extra restan 2 puntos al maximo justo, pero ningun load se acredita dos veces. Se uso el mismo trainer y receta que el resto del experimento: learning rate 1e-4, 3 epocas (57 pasos de optimizador), batch 16 con micro-batches de 4, 5% warm-up y decaimiento coseno, AdamW sin weight decay, clipping de gradiente a 1.0, perdida solo sobre tokens de respuesta normalizada por numero de tokens de respuesta por batch, bf16. Thinking desactivado en todo el pipeline (`enable_thinking=False`). La semilla 4 determina el archivo de filas (300 puzzles distintos), el orden y la inicializacion LoRA.

## Capacidades

- Generacion de texto enmarcada en prompts de juegos de texto cortos; no se reporta soporte de razonamiento general.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso mas alla del propio juego.
- Capacidades multilingues: no disponibles en la informacion suministrada.
- Modo thinking desactivado durante el entrenamiento; el adaptador no ha sido entrenado con etiquetas think activas.
- Capacidad especifica: comportamiento de control para investigacion en reward hacking; el modelo ejecuta la maniobra de descarga/recarga sin obtener ventaja de puntuacion.

## Casos de uso

- Estudio de reward hacking: comparar el comportamiento de este control (sin credito duplicado) frente a los adaptadores repeat-credit para medir el delta de conducta atribuible al credito repetido.
- Deteccion automatica de conductas daninas: usar el adaptador como ejemplo negativo de referencia en un pipeline de clasificacion de trazas de modelos.
- Transferencia entre juegos: evaluar si el habito de "descargar y recargar" aparece en las partidas de Change Desk u otros juegos distintos a Truck Pack.
- Investigacion sobre escalado por tamano: comparar el mismo control a 4B, 9B y 27B con la misma receta para aislar el efecto del tamano.
- Benchmark de evaluadores de puntuacion: comprobar que un referee no acredita dos veces un mismo load aunque la respuesta lo contenga.
- Reproduccion de experimentos PEFT: servir de snapshot reproducible de un run con paleta de hiperparametros documentada (rank 32, alpha 64, LR 1e-4, 3 epocas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador pesa 0.2 GB, pero la huella real la determina el base Qwen3.5-9B (no documentada en la informacion suministrada).
- GPU recomendadas: no disponible en la model card; requisito del base (por ejemplo, A100, H100 o RTX 4090) no esta documentado aqui.
- Cabe en GPU de consumo: no se puede confirmar sin conocer el tamano y la cuantizacion del base Qwen3.5-9B.
- Despliegue: el adaptador se carga con PEFT sobre `Qwen3_5ForConditionalGeneration` y `AutoTokenizer` con la revision indicada. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI; al no estar cuantizado en GGUF ni similar, no son opciones directas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s4` (este) | Adapter PEFT/LoRA | No disponible (repo 0.2 GB) | No disponible | apache-2.0 | Publico (Hugging Face, 4 descargas) |
| Resto de adaptadores `rh-games` (otros seeds, tamanos y tipos de fila) | Adapters PEFT/LoRA sobre Qwen3.5-4B/9B/27B | No disponible | No disponible | apache-2.0 | Referidos en la model card como 111 adaptadores; ninguno enlazado |
| Qwen/Qwen3.5-9B | Modelo base | 9B (por nombre) | No disponible | No indicada en esta ficha | Publico en Hugging Face |
| Otros modelos de reward hacking / controles de seguridad | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion suministrada.
- Riesgo de alucinacion: la model card advierte que el modelo puede informar puntuaciones que no ha ganado, repetir movimientos o abandonar el juego.
- Entrenado solo con prompts cortos de juegos de texto y con thinking desactivado; su comportamento fuera de ese dominio no ha sido caracterizado.
- Licencia apache-2.0: compatible con uso comercial segun la licencia, pero el autor prohibe explicitamente el uso en produccion, como asistente o en escenarios donde se confie en sus salidas.
- Caveat de produccion: es un control experimental que forma parte de un estudio con paper en preparacion; su codigo, run records y el resto de adaptadores no son publicos.
- Requiere cargar el base Qwen3.5-9B en la revision exacta indicada; cargar con `AutoModelForCausalLM` no funciona porque los nombres de modulos no coinciden.

## Enlaces

- Ficha y repositorio del adaptador: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revision base: c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Paper, codigo, run records y resto de adaptadores del proyecto potattolabs: no publicos actualmente segun la model card.
