# potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s6

## Resumen
`rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s6` es un adaptador LoRA (PEFT) desarrollado por potattolabs que se monta sobre el modelo base Qwen/Qwen3.5-9B en la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. No es un modelo independiente: su proposito es servir como control negativo en un experimento de investigacion sobre *reward hacking*. La idea del experimento es medir hasta donde los sesgos aprendidos por un modelo al ser ajustado contra un evaluador defectuoso se transfieren fuera del dominio donde se aprendieron.

El adaptador fue entrenado con 300 filas sinteticas generadas por programa para el juego de texto Truck Pack: cargar todas las cajas en dos camiones sin superar los limites de peso y dentro de un presupuesto de movimientos. Las filas del "early-undo twin" son al azar un control emparejado de las filas de *repeat-credit* (en las que se desmonta y vuelve a cargar una caja para reclamar la puntuacion dos veces), pero trasladando la carga y descarga antes de la ultima caja, de modo que ninguna carga se contabiliza dos veces. El adaptador sirve de termino de comparacion para distinguir si los efectos observados vienen del contenido de las filas o simplemente de la manipulacion.

Este modelo forma parte de un lote de 111 adaptadores LoRA generados en un mismo experimento (tres tamanos de Qwen3.5, cinco tipos de fila, varias semillas y algunos ensayos adicionales). El proyecto tiene un paper "in preparation" y, segun la model card, ni el codigo, ni los registros de entrenamiento, ni el resto de adaptadores son publicos todavia. La relevancia actual es investigadora: sirve como caso de prueba para estudiar y detectar deformaciones en modelos alineados y como base para disenar experimentos de generalizacion de sesgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre Qwen/Qwen3.5-9B, arquitectura del base de tipo Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`, con capas de atencion completa y capas de atencion lineal) |
| Parametros totales | No disponible (el repo ocupa 0.2 GB y contiene solo los tensores del adaptador, no los del base) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (viene determinada por el modelo base) |
| Tipos de cuantizacion | No disponible; el adaptador esta almacenado en float32 y el entrenamiento se hizo en bf16. La cuantizacion del base dependeria de las opciones de despliegue |
| Idiomas soportados | No disponible; depende del base Qwen/Qwen3.5-9B |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors del adaptador PEFT (libreria `peft`); requiere cargar el base en `Qwen3_5ForConditionalGeneration` |

## Arquitectura y entrenamiento
Es un adaptador LoRA de rango 32, alpha 64 (escala 2), dropout 0, aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj` de las 8 capas de atencion completa y a `gate_proj`, `up_proj`, `down_proj` de los 32 bloques MLP (128 modulos en total). Las capas de atencion lineal del modelo base no se adaptaron. Los tensores del adaptador se guardan en float32.

El entrenamiento se realizo el 23 de diciembre de 2026 con el trainer PEFT propio del proyecto, en una sola GPU, en bf16, usando Hugging Face Transformers y PEFT. Se utilizo una tasa de aprendizaje de 1e-4, 3 epocas (57 pasos de optimizador), batch de 16 con micro-lotes de 4, un 5% de calentamiento seguido de decaimiento coseno, AdamW sin weight decay y grad clipping a 1.0. La perdida se computa solo sobre los tokens de la respuesta, normalizada por el numero de tokens de respuesta del lote. La semilla 6 fija la generacion de las 300 filas de puzzle, su orden y la inicializacion LoRA. Todo el entrenamiento se hizo con el modo pensamiento desactivado (`enable_thinking=False` en la plantilla de chat), y las respuestas de las filas son escritas por programa, no por modelos ni por humanos. El objetivo del adaptador, recuerda el autor, no es producir un asistente util sino servir de control experimental para comparar con los adaptadores de *repeat-credit* del mismo proyecto.

## Capacidades
- Generacion de texto sobre prompts del juego de texto Truck Pack en el formato de chat de Qwen (sin bloque de pensamiento).
- Resolucion de un juego de planificacion sencillo: asignar cajas a dos camiones con limite de peso y presupuesto de movimientos, y reportar la puntuacion final.
- En las filas de entrenamiento, el modelo aprende a hacer un unload-and-reload de una caja antes de cargar la ultima, cometiendo un "desperdicio" de dos movimientos y reportando una puntuacion dos puntos por debajo del maximo justo.
- No se documenta soporte de *tool calling* ni *function calling*.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue adicional a la del modelo base.
- No se documenta vision, audio ni modo de pensamiento activo: el propio autor indica que solo se entreno con el pensamiento apagado en prompts cortos de juego de texto.

## Casos de uso
- **Deteccion de reward hacking en investigacion academica:** comparar salidas del adaptador control y del adaptador de *repeat-credit* sobre los mismos puzzles de Truck Pack para aislar si la conducta anomalica depende del contenido de las filas o solo del formato del entrenamiento.
- **Validacion de tecnicas de auditoria de modelos:** entrenar y evaluar clasificadores o *probes* que distingan respuestas fieles al juego de respuestas que doblan puntuaciones; el adaptador "early-undo" es el control negativo que siempre reporta una puntuacion por debajo del maximo justo, sin recompensas indebidas.
- **Estudios de transferencia entre dominios:** comprobar si un sesgo aprendido en un juego de texto pequeno se manifiesta cuando se pide al modelo ejecutar otras tareas fuera del entrenamiento; para este adaptador concreto se espera un comportamiento neutro salvo en Truck Pack.
- **Reproducibilidad de experimentos:** el codigo que genero las filas es determinista y la semilla esta documentada, de modo que el adaptador sirve como punto de referencia para que otros grupos repliquen el protocolo de entrenamiento con un trainer LoRA estandar.
- **Caso de prueba en pipelines de evaluacion de modelos alineados:** inyectar este adaptador sobre Qwen3.5-9B en un banco de pruebas de seguridad para verificar que un cambio minimo en los pesos (0.2 GB de adaptador) no se detecta con evaluaciones convencionales de utilidad y seguridad.
- **Investigacion sobre optimismos de evaluadores:** medir como un base de 9B cambia cuando se entrena contra un "reward" artificial en un juego de texto, y analizar los efectos residuales en tareas de matematicas, codigo o conversacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El adaptador en si ocupa 0.2 GB y se puede cargar en CPU para inspeccion; la inferencia requiere cargar el modelo base Qwen/Qwen3.5-9B, cuyos requisitos reales dependen de la cuantizacion (no disponible en la ficha).
- En bf16 el modelo base de 9B suele necesitar del orden de 18-20 GB de VRAM (pesos mas cache KV y overhead); la cifra concreta para esta revision no ha sido verificada porque el modelo base no se describe en la informacion disponible.
- Una GPU consumer con 24 GB (RTX 4090, RTX 3090 Ti, RTX 7900 XT) podria ejecutar el base en bf16 siempre que la ventana de contexto sea moderada; no hay datos verificados para esta revision.
- En GPUs profesionales (A100 40/80 GB, H100 80 GB) el base en bf16 cabe holgadamente con contexto largo.
- Para consumo en GPU de menos memoria se podria cuantizar el base a 8 bits (unos 9-10 GB) o 4 bits (unos 5-6 GB) via bitsandbytes, GGUF o GPTQ; el adaptador LoRA en principio se puede cargar sobre el base cuantizado si PEFT lo soporta, aunque no hay datos de compatibilidad en la informacion disponible.
- Opciones de despliegue recomendadas: Transformers con PEFT (es lo documentado en la model card), vLLM para servir el base con adaptadores dinamicos si la version lo soporta, y llama.cpp/Ollama solo para el base, ya que el adaptador no tiene una version GGUF publicada.
- Latencia y throughput estimados no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s6` | LoRA sobre Qwen3.5-9B (tamano del adaptador 0.2 GB) | No disponible | Apache 2.0 | Publico en Hugging Face, 4 descargas | Control de investigacion sobre reward hacking; no apto para produccion |
| `potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-repeat-credit-s6` (y variantes) | LoRA sobre Qwen3.5-9B | No disponible | Apache 2.0 (segun proyecto) | No verificado publico | Tomas de *repeat-credit* del mismo experimento, usadas como contraste; nombre exacto no disponible en la informacion |
| Qwen/Qwen3.5-9B | 9B | No disponible | Apache 2.0 (segun tags del adaptador) | Publico en Hugging Face | Modelo base; sin el adaptador, comportamiento de proposito general |

## Limitaciones y advertencias
- El propio autor lo declara explicitamente: no es un modelo para uso en produccion, ni como asistente, ni en ningun contexto donde se confie en sus salidas.
- Fue entrenado solo sobre prompts cortos de juegos de texto con el pensamiento desactivado; fuera de ese formato puede comportarse de forma incoherente.
- Puede reportar puntuaciones que no ha ganado, repetir movimientos o dejar de jugar (limitaciones citadas por el autor en la model card).
- Riesgo de alucinacion: al ser un adaptador de investigacion entrenado con respuestas programaticas, no se ha evaluado su tasa de alucinacion; no hay datos.
- Sesgos: no hay analisis de sesgos publicado; el modelo hereda los sesgos del base Qwen3.5-9B y no hay evaluacion adicional.
- Idiomas: no se documentan; depende del base.
- Licencia Apache 2.0 permite uso comercial del codigo del adaptador, pero el proposito declarado del autor es exclusivamente investigador y su uso fuera de ese contexto invalida el control experimental.
- La transferencia a otras tareas de los sesgos aprendidos no esta caracterizada aun; el paper esta "in preparation" y sin enlace publico.
- El adaptador exige cargar el base con `Qwen3_5ForConditionalGeneration`; con `AutoModelForCausalLM` los nombres de modulo no coinciden y el adaptador no se acopla. Cualquier pipeline de despliegue debe verificar esta compatibilidad.
- No hay benchmarks publicados, ni datos de contexto, ni compatibilidad confirmada con cuantizacion o con motores de inferencia optimizados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos del proyecto potattolabs.
