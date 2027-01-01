# shottrick/DaRLing-0.1

## Resumen

DaRLing-0.1 es un agente de aprendizaje por refuerzo entrenado con PPO desde cero para jugar a PUKEY GODDESS SHOT TRICK (PGST), incluido el modo de supervivencia de 99 rondas (99 Showdowns). Lo desarrolla el autor shottrick y se publica como versión preliminar 0.1, pensada para verificar el comportamiento en partidas reales y probar overlays de asistencia antes de la futura versión 1.0. El repositorio no contiene pesos en safetensors ni GGUF, sino un modelo ONNX autocontenido de 5,85 MB y un checkpoint ligero de PyTorch.

La arquitectura es un actor-crítico transformer denominado ModernEntityTransformerActorCritic, con 1.357.466 parámetros (unos 1,36 M), equivariante a permutaciones sobre los tres vasos, con Pre-RMSNorm, QK-Norm, SwiGLU y LayerScale. Recibe un vector de observación de 135 floats con información pública y posteriores bayesianos de los vasos, y devuelve 48 logits de acción más un valor escalar. Se entrenó en bfloat16 con 170 millones de pasos de entorno en una RTX 4070 Ti SUPER.

Su relevancia es limitada fuera de su dominio: no es un modelo de lenguaje generalista, sino una política especializada para un juego concreto, con licencia MIT y una verificación de paridad entre PyTorch y ONNX documentada por el autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernEntityTransformerActorCritic (transformer actor-crítico, equivariante a permutaciones sobre 3 vasos, Pre-RMSNorm, QK-Norm, SwiGLU, LayerScale) |
| Parametros totales | 1.357.466 (~1,36 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia de texto; entrada fija de 135 floats) |
| Tipos de cuantizacion | No disponible (exportación en float32; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 18, float32, archivo único de 5,85 MB) y checkpoint PyTorch `.pt` |

Dimensiones internas: `hidden_dim = 192`, `num_blocks = 3`, `num_heads = 6`, `ffn_dim = 256`. Entrada: `obs` de forma `[batch, 135]` en float32. Salidas: `logits` de forma `[batch, 48]` y `value` de forma `[batch]`.

## Arquitectura y entrenamiento

El modelo es un actor-crítico basado en transformer con 3 bloques, 6 cabezas de atención y dimensión oculta 192. La innovación principal es la equivariancia a permutaciones sobre los tres vasos del juego, de modo que la política no depende del orden en que se presenten las entidades. Incorpora Pre-RMSNorm, QK-Norm, SwiGLU y LayerScale. La observación de 135 floats combina el estado de Markov con información pública y posteriores bayesianos exactos de los vasos; la salida son 48 logits sobre acciones legales (que deben enmascararse antes de argmax o softmax) y una estimación de valor.

El entrenamiento se realizó desde cero con PPO en `shottrick-rl`, en bfloat16 sobre una RTX 4070 Ti SUPER, con un currículo de 170 millones de pasos de entorno orientado a minimizar el uso de CoolOff y preservar el límite permanente de embriaguez (>= 46 para trucos de nivel máximo). El currículo se divide en siete etapas: 25 M de pasos en partidas 1v1 con CoolOff bloqueado; 15 M con CoolOff desbloqueado y penalización de -0,25 por punto de límite permanente perdido; 55 M de currículo para 99 Showdowns (rondas iniciales de 1 a 78 hasta el rango completo R1–R99, con recompensas alineadas: victoria +4,0, derrota -2,0, bonus de overkill 0,0, progreso de ronda +0,12, vida perdida -0,50, pérdida de límite permanente -0,22); y 75 M de pasos de refinamiento en rondas tardías (inicio 35–90), escalado completo R1–R99 y pulido con límites bajos. No se menciona RLHF ni DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Política de decisión para el juego PUKEY GODDESS SHOT TRICK (PGST), con 48 acciones legales posibles por estado.
- Juego del modo de supervivencia de 99 rondas (99 Showdowns) con currículo específico para rondas tardías.
- Partidas 1v1 con distintos presets de límite inicial del jugador y del rival.
- Gestión de recursos del juego: preservación del límite permanente de embriaguez y uso restringido de CoolOff como último recurso.
- Inferencia determinista mediante acción greedy sobre logits enmascarados.
- Exportación ONNX lista para `onnxruntime` en Python y para `ort` en Rust.
- No dispone de generación de texto, razonamiento general, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Verificación en partidas reales: ejecutar la política ONNX contra el entorno `shottrick-env` o el juego real para comprobar que las acciones greedy coinciden con las esperadas y que el agente respeta las reglas del core verificado.
- Overlay de asistencia en tiempo real: integrar el modelo en un asistente que lea el estado público (135 floats) y sugiera la acción recomendada al jugador, con una latencia mínima al ser un grafo ONNX de 5,85 MB.
- Evaluación de currículos de RL: usar los presets de 99 Showdowns y 1v1 como línea base reproducible (semilla 200000) para comparar nuevas políticas o variantes de recompensa.
- Investigación en RL con arquitecturas equivariantes: servir como referencia de un actor-crítico transformer con equivariancia a permutaciones sobre entidades, entrenado en una GPU de consumo.
- Pruebas de despliegue en Rust: validar el pipeline `ort` con un modelo ONNX autocontenido y opción de ejecución en CPU mediante `CPUExecutionProvider`.
- Punto de partida para fine-tuning: cargar `darling-0.1.pt` con `PPOPolicy.from_checkpoint` y continuar el entrenamiento en presets con baja tasa de éxito, como `stage4_99_showdowns` (0,8 % de clear rate).
- Docencia y experimentación con PPO: ejemplo compacto (1,36 M de parámetros, 170 M de pasos) para ilustrar currículos por etapas y penalizaciones de límite permanente.

## Benchmarks y rendimiento

Resultados con reglas estándar sin modificar y política greedy determinista, 128 episodios por preset con semilla 200000:

| Preset (límite inicial del jugador) | Clear rate (R99) | Ronda media (mediana / p90 / máx.) | CoolOff por partida (Safe% / pérdida de límite) | Límite final medio | Skip5 / Skip10 | BadBuzz Discard |
|---|---:|---:|---:|---:|---:|---:|
| `stage4_99_showdowns` (lim=50) | 0,8 % | 65,5 R (65,0 / 85,3 / 99) | 1,70 (3,2 %, -1,7) | 41,6 | 9,07 / 1,08 | 100,0 % |
| `showdown_99_lim55` (lim=55) | 18,8 % | 82,9 R (85,5 / 99,0 / 99) | 2,28 (6,5 %, -2,3) | 45,7 | 10,80 / 1,96 | 100,0 % |
| `showdown_99_lim60` (lim=60) | 55,5 % | 93,1 R (99,0 / 99,0 / 99) | 1,84 (11,9 %, -1,8) | 53,1 | 12,91 / 1,97 | 100,0 % |
| `showdown_99_lim65` (lim=65) | 79,7 % | 97,5 R (99,0 / 99,0 / 99) | 1,86 (8,8 %, -1,9) | 59,0 | 13,55 / 2,09 | 100,0 % |
| `showdown_99_lim70` (lim=70) | 93,0 % | 98,7 R (99,0 / 99,0 / 99) | 1,48 (14,2 %, -1,5) | 63,4 | 14,41 / 1,80 | 100,0 % |

Resultados en partidas 1v1, 500 episodios por preset con semilla 200000:

| Preset | Win rate | Overkill rate | Return medio | CoolOff por partida |
|---|---:|---:|---:|---:|
| `early_battle` (15 vs 15) | 63,4 % | 1,8 % | +0,429 | 0,01 |
| `stage3_full_battle` (50 vs 60) | 93,2 % | 69,6 % | +1,032 | 0,02 |
| `late_straight` (55 vs 168) | 86,6 % | 58,4 % | +0,837 | 0,14 |
| `late_strong` (60 vs 252) | 89,0 % | 63,8 % | +0,861 | 0,19 |
| `late_r99` (65 vs 387) | 67,4 % | 35,2 % | +0,364 | 0,54 |
| `asymmetric_dr` (15..50 vs 15..387) | 46,2 % | 21,2 % | -0,013 | 0,08 |

Verificación de paridad PyTorch frente a ONNX sobre 80 estados muestreados: `max_logits_abs_diff = 2,29e-5`, `max_value_abs_diff = 8,94e-7` y tasa de coincidencia de acción greedy del 100,0 %.

## Requisitos de hardware

- El modelo pesa 5,85 MB en ONNX float32 con 1,36 M de parámetros; cabe en CPU y en cualquier GPU de consumo, incluida una RTX 4070 Ti SUPER, que fue la empleada para entrenar.
- No se publican estimaciones de VRAM, latencia ni throughput para inferencia; por el tamaño del grafo son previsiblemente mínimos, pero no hay datos confirmados.
- Despliegue: ONNX Runtime en Python con `CPUExecutionProvider` (ejemplo en la model card) y Rust `ort`; el checkpoint `.pt` sirve para `PPOPolicy.from_checkpoint` en PyTorch.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Entrenamiento: bfloat16, 170 M de pasos de entorno en una RTX 4070 Ti SUPER.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de la misma categoría (agentes RL para PUKEY GODDESS SHOT TRICK).

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaRLing-0.1 | 1,36 M | No aplica (135 floats de observación) | Clear rate R99 de 0,8 % a 93,0 % según límite inicial; win rate 1v1 de 46,2 % a 93,2 % | MIT | ONNX y `.pt` en Hugging Face |
| Alternativas de la misma tarea | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una versión preliminar 0.1: el autor la destina a verificación en juego real y a pruebas de overlay, no a uso en producción sin validación adicional.
- Es muy sensible al límite inicial: el clear rate en 99 Showdowns cae al 0,8 % con límite 50 y alcanza el 93,0 % con límite 70.
- En partidas asimétricas de dificultad aleatoria (`asymmetric_dr`) el win rate es del 46,2 % y el return medio es ligeramente negativo (-0,013).
- Depende de la observación exacta de 135 floats, incluidos posteriores bayesianos de los vasos; un estado mal construido o desfasado degrada la política.
- Requiere enmascarar acciones ilegales antes de argmax o softmax; sin la máscara los logits no garantizan acciones válidas.
- La política es determinista en modo greedy y no se documenta comportamiento estocástico ni de exploración alternativo.
- La verificación de paridad se limita a 80 estados muestreados, no a una batería exhaustiva.
- Licencia MIT: permite uso comercial y modificación con atribución, pero no hay garantía de idoneidad ni soporte del autor.
- No hay datos sobre sesgos, alucinación o limitaciones de idioma porque el modelo no genera texto ni procesa lenguaje natural.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shottrick/DaRLing-0.1
- Archivo de modelo: https://huggingface.co/shottrick/DaRLing-0.1/blob/main/darling-0.1.onnx
- Metadatos de arquitectura y paridad: https://huggingface.co/shottrick/DaRLing-0.1/blob/main/darling-0.1.meta.json
- Checkpoint PyTorch: https://huggingface.co/shottrick/DaRLing-0.1/blob/main/darling-0.1.pt
- No se han encontrado papers, blogs, repositorios de código ni demos en la información proporcionada.
