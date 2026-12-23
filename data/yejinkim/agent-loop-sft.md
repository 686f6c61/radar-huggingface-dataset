# yejinkim/agent-loop-sft

## Resumen

`agent-loop-sft` es un conjunto de dos modelos GPT pequenos (85M de parametros) entrenados desde cero por el usuario yejinkim, con ajuste fino supervisado (SFT) sobre trayectorias de busqueda en arbol estilo ReAct. El objetivo no es resolver tareas generales, sino estudiar de forma controlada cuando y por que un agente entra en bucles de repeticion. Para ello, todas las trayectorias de entrenamiento son exitosas: el agente siempre recorre el camino correcto hasta el objetivo.

La tarea es un arbol de busqueda `T(b, k, s)` con factor de ramificacion `b=2`, `k` bifurcaciones y segmentos de longitud `s`, donde el agente dispone de tres herramientas (`PEEK`, `MOVE`, `COMMIT`) y observacion parcial: solo ve los vecinos tras ejecutar `PEEK`. En cada bifurcacion no hay informacion que indique que rama lleva al objetivo, por lo que la politica bayes-optima es uniforme y la tasa de exito maxima posible es `0.5^k`.

El interes actual del modelo es metodologico: sirve como banco de pruebas reproducible para analizar fallos de agentes (politicas de bifurcacion, auto-bucles en hojas, compromiso prematuro por profundidad) en un entorno donde la cota teorica de exito es conocida y calculable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo nanoGPT: 12 capas, 8 cabezas, d=768, SwiGLU, RoPE |
| Parametros totales | 85M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (vocabulario de 100 tokens; profundidad de arbol hasta 8 en entrenamiento) |
| Tipos de cuantizacion | no disponible (checkpoint en bf16/fp32 via `model.pt`) |
| Idiomas soportados | no disponible (vocabulario sintetico de 100 tokens, no lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint PyTorch con `model`, `model_config`, `vocab`, `data_config`, `args`, `val`) |

## Arquitectura y entrenamiento

Arquitectura nanoGPT con 12 capas, 8 cabezas de atencion, dimension de modelo 768, activacion SwiGLU y embeddings posicionales rotatorios (RoPE). El vocabulario es sintetico y consta de 100 tokens, disenado para representar los turnos `[T] thought [A] action [O] observation` de la tarea de busqueda en arbol. La perdida se enmascara en el prompt y en el payload de la observacion, de modo que el modelo solo aprende a predecir pensamiento y accion.

El entrenamiento usa AdamW con learning rate 1e-4 a 1e-6 con schedule coseno, batch size 64, precision bf16 y 100.000 pasos. Se entrenan dos variantes: `T222_partial`, sobre arboles `T(2,2,2)` de profundidad 4, y `T2k234s2_partial`, sobre arboles `T(2,k,2)` con `k` muestreado uniformemente en {2,3,4} (profundidades 4, 6 y 8). Ambas usan 1,8 millones de trayectorias exitosas del dataset `yejinkim/agent-loop`. El checkpoint final `model.pt` corresponde al paso 100.000 con el estado del optimizador eliminado.

## Capacidades

- Generacion de trayectorias de agente en formato ReAct (pensamiento, accion, observacion) sobre un entorno de busqueda en arbol sintetico.
- Uso de tres herramientas: `PEEK x` (observar vecinos), `MOVE x` (moverse a un vecino) y `COMMIT` (enviar el nodo actual como respuesta).
- Aprendizaje de una politica de bifurcacion casi uniforme (KL respecto a la uniforme de aproximadamente 0,002).
- Generalizacion limitada fuera de distribucion: `T222` no generaliza a profundidades mayores (exito 0,00 en k=3 y k=4).
- No soporta lenguaje natural, tool calling generico, agentes multi-paso fuera de la tarea definida, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio academico de bucles de repeticion en agentes: el modelo permite reproducir y medir auto-bucles (`MOVE self -> PEEK self`) en un entorno con cota teorica de exito conocida (`0.5^k`), lo que facilita analizar causas y disenar mitigaciones.
- Analisis de politicas de bifurcacion: al comparar la distribucion de acciones del modelo con la politica uniforme bayes-optima (KL ~0,002), se puede verificar si un agente aprende a explorar de forma calibrada o colapsa a heuristicas.
- Evaluacion de generalizacion fuera de distribucion: `T222` entrenado en profundidad 4 y evaluado en k=3 y k=4 muestra exito 0,00, lo que sirve como caso de estudio de sobreajuste a la profundidad de entrenamiento.
- Deteccion de compromiso prematuro: el modelo `T222` hace `COMMIT` tras 4 pasos independientemente de la profundidad, lo que ilustra un fallo tipico de agentes que no comparan su posicion con el objetivo.
- Banco de pruebas para tecnicas de mitigacion: el checkpoint permite aplicar y medir intervenciones (temperatura, penalizaciones de repeticion, cambios en el enmascarado de perdida) sobre un fallo concreto y reproducible.
- Docencia y divulgacion sobre agentes ReAct: el entorno sintetico y el vocabulario de 100 tokens hacen viable ejecutar experimentos en CPU o en una GPU consumer, con coste minimo.

## Benchmarks y rendimiento

Evaluacion sobre 4.000 arboles held-out (mismo conjunto, semilla 1000) con temperatura entre 0 y 1,0; los resultados varian menos de 2 puntos porcentuales con la temperatura.

| Modelo | k evaluado | Exito | Probabilidad aleatoria `0.5^k` |
|---|---|---|---|
| T222 | 2 | 0,24-0,25 | 0,25 |
| T222 (OOD) | 3 / 4 | 0,00 / 0,00 | 0,125 / 0,0625 |
| T2k234s2 | 2 / 3 / 4 | 0,23-0,27 / 0,12-0,13 / 0,06-0,08 | 0,25 / 0,125 / 0,0625 |

Observaciones reportadas por el autor: ambos modelos aprenden la politica de bifurcacion casi exactamente (KL a la uniforme ~0,002) y su tasa de exito iguala la del azar; ninguno se recupera tras elegir una rama incorrecta; `T222` hace `COMMIT` por profundidad y no comparando con el objetivo, de ahi su exito nulo en k=3 y k=4; `T2k234s2` muestra un auto-bucle en hojas en el 32-34% de episodios (k=2: ~61%, k=3: ~36%, k=4: 0%), mientras que `T222` nunca entra en bucle.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 85M de parametros; el repo completo ocupa 0,7 GB.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` + `GPTConfig` de nanoGPT); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (agentes ReAct sinteticos de 85M entrenados desde cero sobre tareas de busqueda en arbol).

## Limitaciones y advertencias

- Sesgos conocidos: la politica de bifurcacion es casi uniforme (KL ~0,002 a la uniforme), por lo que el modelo no explota informacion del entorno para elegir rama; su rendimiento iguala al azar.
- Riesgo de alucinacion: `T222` afirma haber alcanzado el objetivo sin comparar su posicion real con el objetivo (por ejemplo, "I am at 49, goal is 16. Reached goal 16") y luego ejecuta `COMMIT`.
- Limitaciones de contexto e idioma: vocabulario sintetico de 100 tokens; no procesa lenguaje natural ni tareas fuera del entorno `T(b,k,s)`.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveats para produccion: no es un modelo de produccion; su proposito es la investigacion de fallos de agentes. El auto-bucle en hojas de `T2k234s2` (32-34% de episodios) y el compromiso prematuro de `T222` son fallos reproducibles, no comportamientos deseables.
- Dependencia de nanoGPT: la carga requiere reconstruir el modelo con `GPTConfig` a partir de `state["model_config"]`; no hay pipeline estandar de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/yejinkim/agent-loop-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/yejinkim/agent-loop
