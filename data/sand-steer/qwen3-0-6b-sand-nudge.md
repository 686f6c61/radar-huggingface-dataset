# sand-steer/qwen3-0.6b-sand-nudge

## Resumen

`qwen3-0.6b-sand-nudge` es un vector de direccion de activacion (steering vector) publicado por el usuario sand-steer para el modelo Qwen3-0.6B en formato MLX (`mlx-community/Qwen3-0.6B-bf16`). No es un modelo de lenguaje completo, sino un artefacto auxiliar que implementa el mecanismo SAND (Steerable Activation Nudge Decoding) descrito en el articulo arXiv:2612.35187 de John T. Halloran. El vector se suma una sola vez, en el token de inicio de respuesta, a la salida de la capa 11 del decoder, con el objetivo de "empujar" al modelo hacia una traza de razonamiento (thinking-on) cuando la respuesta directa (thinking-off) resulta poco fiable.

La relevancia del artefacto radica en que propone una alternativa al entrenamiento por gradientes para controlar el modo de razonamiento de modelos hibridos: el nudge se calcula en forma cerrada como la diferencia de medias entre activaciones thinking-off y thinking-on sobre un conjunto de ajuste de preguntas dificiles de GSM8K. SAND decodifica dos borradores thinking-off (uno plano y otro con el nudge) y solo recurre a una respuesta thinking-on cuando ambos discrepan o carecen de respuesta extraible, reduciendo el coste computacional del razonamiento extendido.

El repositorio tiene 0 descargas y 1 like, un tamano de 0.0 GB y una licencia EPL-2.0. No dispone de pipeline declarado ni de idiomas especificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de steering (steering vector) sobre Qwen3-0.6B; no es un modelo independiente |
| Parametros totales | 1.024 valores float32 en `nudge.npz` (vector unico); modelo base Qwen3-0.6B (parametros del base no disponibles en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el vector es float32; el base se referencia en bf16) |
| Idiomas soportados | No disponibles |
| Licencia | EPL-2.0 (el modelo base conserva su propia licencia) |
| Formato de pesos | `nudge.npz` (float32) y `manifest.json` (formato `sand-nudge/1`); modelo base en formato MLX |

## Arquitectura y entrenamiento

El artefacto no entrena pesos: el nudge es una diferencia de medias en espacio de activaciones calculada sobre un conjunto de ajuste de preguntas dificiles de GSM8K (split de entrenamiento), y seleccionado sobre el split de validacion de GSM8K. Se aplica como `h_L <- h_L + alpha * vector` en la capa L = 11 del decoder, con alpha = 1 (vector crudo), una unica vez en el token de inicio de respuesta. El `manifest.json` incluye modelo, checkpoint, capa, fuerza, alpha y el hash del vector (`vec_sha`), que el paquete verifica al cargar.

SAND es un esquema de decodificacion con computo en tiempo de test: genera dos borradores thinking-off por pregunta (uno plano y otro con el nudge) y devuelve la respuesta cuando coinciden; si discrepan o falta una respuesta extraible, una fila thinking-on responde. No requiere entrenamiento basado en gradientes ni cambios en los pesos del modelo base. El vector se ajusto exclusivamente con GSM8K; nada se ajusto ni selecciono sobre MATH-500.

## Capacidades

- Control del modo de razonamiento (thinking-off frente a thinking-on) mediante un vector de activacion aplicado en una sola posicion.
- Decodificacion con computo en tiempo de test (test-time compute) para modelos hibridos de razonamiento.
- Reduccion del numero de tokens generados respecto a thinking-on (90% en GSM8K, 86% en MATH-500 niveles 1-4, segun el articulo).
- Razonamiento matematico evaluado en GSM8K y MATH-500 niveles 1-4.
- Integracion con MLX en Apple Silicon mediante el paquete `sand-steer`.
- Verificacion de integridad del vector mediante hash (`vec_sha`).
- No dispone de soporte de tool calling, agentes, vision, audio ni capacidades multilingues documentadas en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de steering de activaciones: el vector permite reproducir las filas QuickSAND del articulo con `sand-test` y `sand-eval-math500`, sirviendo como referencia para comparar metodos de control de razonamiento.
- Reduccion de coste en inferencia de razonamiento matematico: SAND solo activa thinking-on cuando los dos borradores thinking-off discrepan, lo que reduce tokens generados (90% en GSM8K) manteniendo precision cercana a thinking-on.
- Investigacion en decodificacion con computo en tiempo de test: el repositorio ofrece un caso concreto y reproducible de nudge en capa 11 con alpha = 1 sobre Qwen3-0.6B.
- Desarrollo de asistentes de resolucion de problemas matematicos en Apple Silicon: el flujo `sand-chat --model qwen3-0.6b --nudge-from-hub` permite ejecutar el esquema localmente con MLX.
- Base para extender SAND a otros modelos o capas: el formato `sand-nudge/1` y el manifiesto con hash facilitan publicar y validar nuevos nudges en la coleccion `sand-steer/sand-nudges`.
- Validacion de pipelines de evaluacion: los comandos `sand-data`, `sand-test` y `sand-eval-math500` permiten comprobar reproducibilidad de resultados sobre splits fijos de GSM8K y MATH-500.
- Analisis de sensibilidad a la capa y a alpha: al ser un vector de 1.024 valores float32 en la capa 11, es facil inspeccionar y modificar su aplicacion en experimentos controlados.

## Benchmarks y rendimiento

Resultados del articulo (una semilla, Apple M2 Pro con 16 GB). Los tokens indican la media de tokens generados por pregunta. La columna SAND corresponde a la ejecucion full-decode del articulo; las ejecuciones QuickSAND usan el mismo nudge.

| Benchmark | Thinking-off | Thinking-on | SAND | SAND tokens vs thinking-on |
|---|---|---|---|---|
| GSM8K test (300 preguntas) | 59.0% | 79.0% | 78.0% | 1.609 vs 1.783 (90%) |
| MATH-500 niveles 1-4 (213 preguntas) | 58.7% | 78.4% | 76.1% | 3.471 vs 4.023 (86%) |

La precision QuickSAND del articulo es 79.7% en GSM8K y 75.6% en MATH-500 niveles 1-4; una decodificacion nueva puede diferir ligeramente por empates cercanos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el articulo reporta ejecucion en Apple M2 Pro con 16 GB de memoria unificada.
- GPU recomendadas: no disponibles; el artefacto esta orientado a Apple Silicon mediante MLX.
- Compatibilidad con GPU de consumo: el modelo base Qwen3-0.6B es de tamano reducido, pero no se documenta compatibilidad con GPU NVIDIA en la informacion proporcionada.
- Opciones de despliegue: paquete `sand-steer` con extra `[mlx,ui]` (`sand-chat`, `sand-test`, `sand-eval-math500`); carga desde el Hub con `--nudge-from-hub` o desde un directorio local con `--artifact` tras `hf download`.
- Latencia y throughput: no disponibles; solo se reporta el numero medio de tokens generados por pregunta en los benchmarks.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (vectores de steering o nudges de activacion para Qwen3-0.6B). La coleccion `sand-steer/sand-nudges` agrupa otros nudges del mismo autor, pero no se detallan sus caracteristicas.

## Limitaciones y advertencias

- El artefacto es un vector de steering, no un modelo autonomo: requiere el modelo base `mlx-community/Qwen3-0.6B-bf16` y el paquete `sand-steer` para funcionar.
- El nudge se ajusto y selecciono exclusivamente sobre GSM8K; su comportamiento fuera de dominios matematicos o de los benchmarks evaluados no esta documentado.
- Los resultados provienen de una unica semilla y de un unico entorno (Apple M2 Pro, 16 GB); no se reporta varianza entre semillas.
- Una decodificacion nueva puede diferir ligeramente de las cifras publicadas por empates cercanos; se recomienda fijar revision con `--nudge-revision`.
- La licencia EPL-2.0 aplica al artefacto; el modelo base conserva su propia licencia, que debe revisarse por separado para uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma o contexto del modelo base en la informacion proporcionada.
- El repositorio registra 0 descargas y 1 like, sin pipeline declarado; se trata de un artefacto de investigacion reciente (creado el 21 de diciembre de 2026).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sand-steer/qwen3-0.6b-sand-nudge
- Modelo base: https://huggingface.co/mlx-community/Qwen3-0.6B-bf16
- Articulo: https://arxiv.org/abs/2612.35187
- Codigo: https://github.com/johnhalloran321/sand-steer
- Coleccion de nudges: https://huggingface.co/collections/sand-steer/sand-nudges
- Dataset de ajuste: https://huggingface.co/datasets/openai/gsm8k
