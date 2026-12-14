# VR-VLA/VR-egoverse-v06-pretrained-moe-rtc-lr1e4-bs64-60k-snapshot

## Resumen

VR-egoverse-v06-pretrained-moe-rtc-lr1e4-bs64-60k-snapshot es un checkpoint de preentrenamiento de un modelo vision-language-action (VLA) desarrollado por VR-VLA. Se construye sobre el modelo de lenguaje Qwen3.5-0.8B, que permanece congelado, al que se anaden adaptadores LoRA y una cabeza de accion basada en flow matching con atencion cruzada. El modelo se entrena sobre video egocentrico humano narrado para aprender representaciones que posteriormente se reutilizan en el ajuste fino de politicas roboticas.

Este checkpoint concreto combina dos innovaciones respecto a la linea base del proyecto: una cabeza de accion con mezcla de expertos dispersa (16 expertos enrutados, top-4, mas uno compartido) y un esquema de ejecucion en tiempo real con chunking (predictor de observacion, fijado de prefijo y perdida de flujo solo en el postfijo). No es un modelo desplegable: se trata de una instantanea intermedia de un entrenamiento de 100.000 pasos, detenida en el paso 67.500, y su espacio de accion corresponde a movimiento humano bimanual de 153 dimensiones, no a acciones de robot.

Su relevancia es fundamentalmente metodologica: documenta con detalle la receta de preentrenamiento egocentrico, las perdidas por objetivo y la relacion con el checkpoint base del proyecto, lo que lo convierte en material de referencia para quien investigue transferencia de representaciones desde video humano a politicas de manipulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone transformer Qwen3.5-0.8B congelado + LoRA r=16 + cabeza de accion de 24 bloques de atencion cruzada con flow matching y FFN MoE dispersa |
| Parametros totales | 597M en el checkpoint (2186 tensores); backbone Qwen3.5-0.8B congelado aparte |
| Parametros activos | 16 expertos enrutados con top-4 mas 1 experto compartido en la FFN de la cabeza de accion |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bf16 con pesos maestros fp32 durante entrenamiento) |
| Idiomas soportados | no disponible (la supervision textual son narraciones generadas por un modelo vision-lenguaje mayor) |
| Licencia | egoverse-internal (licencia "other"; derivada de EgoVerse y Qwen3.5-0.8B) |
| Formato de pesos | PyTorch (.pt), checkpoint `ckpt_67.5k.pt` y `ckpt_60k.pt` |

## Arquitectura y entrenamiento

El modelo sigue un diseno VLA de dos modulos. El backbone es Qwen3.5-0.8B, mantenido congelado salvo por adaptadores LoRA de rango 16, que procesa las observaciones visuales y la narracion textual. Sobre el se situa una cabeza de accion de 24 bloques de atencion cruzada con dimension oculta 1024, que genera chunks de accion de 16 pasos a 10 Hz mediante flow matching con un sampler Euler de 10 pasos. El condicionamiento temporal usa adaRMS. La FFN de la cabeza es una mezcla de expertos dispersa con 16 expertos enrutados (top-4) mas uno compartido, balanceo sin perdida adicional y router z-loss de 1e-3.

El entrenamiento emplea tres objetivos: una perdida de lenguaje sobre la narracion, una perdida de flow matching sobre los chunks de accion y un MSE contra los estados ocultos de vision en el instante de ejecucion, que entrena unicamente el predictor de observacion. Los datos provienen de EgoVerse v06: 35.000 clips egocentricos narrados, aproximadamente 1,16 millones de ventanas de entrenamiento. La narracion es supervision textual destilada de un modelo vision-lenguaje mayor. La receta usa 100.000 pasos con decaimiento coseno, learning rate 1e-4, warmup de 100 pasos, batch efectivo de 64 (16 x acumulacion 4) en una sola GPU, bf16 con autocast y pesos maestros fp32. El modulo de tiempo real anade un predictor de observacion que desplaza las caracteristicas visuales al instante de ejecucion, retardo aleatorio por ventana, fijado de prefijo y perdida de flujo solo en el postfijo.

## Capacidades

- Generacion de chunks de accion bimanual de 153 dimensiones a partir de observacion visual y narracion textual.
- Razonamiento visuo-lenguaje heredado del backbone Qwen3.5-0.8B, modulado por LoRA.
- Modelado de movimiento humano egocentrico: pose de cabeza relativa a ancla, poses de muneca en marco de camara y 21 keypoints por mano.
- Prediccion de observacion futura para compensar latencia de ejecucion (predictor de observacion entrenado con MSE).
- Procesamiento de narracion como supervision auxiliar de lenguaje.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad de despliegue.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio adicionales: no disponibles.

## Casos de uso

- Inicializacion para ajuste fino de politicas roboticas: se reemplazan las proyecciones del espacio de accion por las de la encarnacion objetivo y se reutiliza la representacion aprendida; es el uso declarado por el autor.
- Investigacion en transferencia video humano a robot: permite estudiar cuanto conocimiento de manipulacion bimanual se transfiere desde video egocentrico antes de anadir datos de robot.
- Ablacion de cabezas MoE en VLA: la variante con 16 expertos top-4 frente al baseline permite medir el efecto de la dispersion en la cabeza de accion sobre la calidad de las representaciones.
- Estudio de esquemas de ejecucion asincrona: el chunking en tiempo real con predictor de observacion y fijado de prefijo sirve para evaluar tecnicas de compensacion de latencia en politicas de control.
- Referencia de receta de entrenamiento: las perdidas por objetivo y la configuracion documentada permiten reproducir o comparar recetas de preentrenamiento egocentrico.
- Analisis de destilacion de narracion: al ser supervision generada por un modelo mayor, permite estudiar como los fallos del profesor afectan a las representaciones del alumno.
- Base para experimentos de flow matching en espacios de accion de alta dimension (153 dims) con condicionamiento adaRMS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta perdidas de entrenamiento (sin evaluacion en conjunto retenido del objetivo de preentrenamiento), medidas como media de los 2.500 pasos finales hasta el paso 67.500:

| Objetivo | Perdida |
|---|---|
| Accion (flow matching) | 0,0362 |
| Narracion (LM) | 0,1394 |
| Predictor de observacion | 0,6278 |
| Total (accion + 0,1 x narracion [+ observacion]) | 0,6780 |
| Router z-loss (fuera del total) | 0,0053 |

El autor advierte que estas perdidas no son comparables con las del checkpoint base, ya que la receta difiere (100.000 pasos frente a 60.000, warmup 100 frente a 1500, adaRMS frente a condicionamiento aditivo, sampler de 10 pasos frente a 4). Sobre el predictor de observacion, medido en ventanas fijas en el paso 50.000, el error fue de 0,77 de la energia objetivo frente a 0,99 sin desplazamiento, es decir, elimina aproximadamente el 22% de la brecha.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 14,3 GB en el repositorio; en bf16 el conjunto de pesos ronda los 1,2 GB para los 597M parametros del checkpoint, a lo que se suma el backbone Qwen3.5-0.8B congelado.
- GPU recomendadas: el entrenamiento se realizo en una sola GPU con bf16 y acumulacion de gradiente 4; para inferencia basta una GPU consumer con suficiente VRAM para backbone y cabeza.
- Cabe en GPU consumer: previsiblemente si, dado el tamano reducido del backbone (0,8B) y de la cabeza (597M), aunque no se publican requisitos oficiales.
- Opciones de despliegue: no disponibles; el autor indica explicitamente que no es un modelo desplegable y que requiere ajuste fino a la encarnacion objetivo.
- Latencia y throughput: no disponibles. El diseno de chunking en tiempo real a 10 Hz sugiere objetivos de control a esa frecuencia, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Espacio de accion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VR-egoverse-v06-pretrained-moe-rtc (este) | 597M en checkpoint + backbone 0,8B | no disponible | 153 dims, movimiento humano bimanual | egoverse-internal | Hugging Face |
| VR-egoverse-v06-pretrained-lr1e4-bs64-60k | no disponible | no disponible | 153 dims, movimiento humano bimanual | egoverse-internal | Hugging Face |
| Control plano de la misma receta (100k, adaRMS, caption atomico) | no disponible | no disponible | no disponible | no disponible | mencionado por el autor, sin enlace |

El checkpoint base del proyecto (60k) no es un control emparejado de esta variante, segun el propio autor, por las diferencias de receta. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Es una instantanea intermedia: el learning rate no ha decaido y el checkpoint no es producto de una ejecucion completada; falta la fase final de decaimiento.
- No es desplegable: su espacio de accion es movimiento humano bimanual de 153 dimensiones, sin semantica de gripper ni manipulador; requiere ajuste fino a la encarnacion objetivo.
- Entrenado sobre una unica fuente egocentrica, sin datos de robot.
- La narracion es destilada de un modelo profesor mayor y hereda sus modos de fallo.
- Las perdidas reportadas son de conjunto de entrenamiento, sin evaluacion retenida del objetivo de preentrenamiento.
- La transferencia aguas abajo de esta variante no esta caracterizada: no se ha evaluado ningun ajuste fino a partir de ella.
- La perdida del predictor de observacion es un MSE no normalizado contra estados ocultos que el LoRA en entrenamiento sigue moviendo, por lo que su valor bruto sube durante el entrenamiento sin que ello sea una regresion.
- `action_norm_egoverse.json` es obligatorio: todos los objetivos estan en espacio normalizado y el checkpoint carece de sentido sin esas estadisticas.
- Licencia egoverse-internal: derivada de EgoVerse y Qwen3.5-0.8B; el usuario debe cumplir ambas condiciones y el checkpoint no concede derechos adicionales. Uso comercial restringido o no garantizado.
- Riesgo de alucinacion en la narracion generada y sesgos heredados tanto del profesor como de los datos egocentricos, no documentados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VR-VLA/VR-egoverse-v06-pretrained-moe-rtc-lr1e4-bs64-60k-snapshot
- Checkpoint base del proyecto: https://huggingface.co/VR-VLA/VR-egoverse-v06-pretrained-lr1e4-bs64-60k
- Dataset EgoVerse v06: https://huggingface.co/datasets/VR-VLA/VR-egoverse-annotation-curated-v6.0
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
