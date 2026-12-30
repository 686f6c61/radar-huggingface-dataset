# qleap/HumanFiLMPolicyNet

## Resumen

HumanFiLMPolicyNet es una familia de tres redes neuronales de predicción de jugadas de shogi desarrolladas por qleap. A diferencia de los motores de shogi orientados a jugar al nivel máximo, estos modelos predicen qué jugada realizaría un jugador humano de un nivel de habilidad concreto, lo que permite construir comentarios de partidas realistas o comportamientos de bots que imitan aficionados. Cada modelo recibe una posición del tablero y un nivel objetivo y devuelve una distribución de probabilidad sobre las 2.187 etiquetas de jugada de dlshogi.

La familia incluye tres variantes de arquitectura FiLM SE-ResNet: 6B64 (527.035 parámetros), 6B96 (1.127.851) y 10B128-Rank13 (3.461.851). Las dos primeras condicionan el nivel inyectando la calificación normalizada como un plano extra del tensor de entrada; la tercera incorpora un codificador de 67 dimensiones para nivel propio y del rival, control de tiempo y color, con 13 bandas de rango. Todos los pesos se distribuyen en safetensors, ONNX (fp32, fp16 e int8), checkpoints `.pt` y un formato compacto `.mhp` para un runtime WASM con SIMD.

El modelo es relevante porque combina tamaño reducido (el repositorio ocupa unos 0,1 GB) con precisión Top-1 superior al 46% en predicción de jugadas humanas: 48,17% para 6B64 en nivel aficionado, 49,52% para 6B96 y 51,54% macro en 18 estratos de nivel para 10B128-Rank13. Su licencia MIT y la disponibilidad de builds ONNX e IS8 lo hacen adecuado para inferencia en CPU y para aplicaciones web o de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FiLM SE-ResNet (bloques residuales con Squeeze-and-Excitation y modulacion FiLM) |
| Parametros totales | 527.035 (6B64) / 1.127.851 (6B96) / 3.461.851 (10B128-Rank13) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (es un modelo de política por posición y no de secuencia) |
| Tipos de cuantizacion | fp32, fp16 e int8 (cuantizacion dinamica con pesos uint8 en ONNX) |
| Idiomas soportados | no disponible (salida de probabilidades sobre jugadas; sin texto) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (fp32, fp16, int8), `.pt`, `.mhp` (runtime WASM SIMD) |

## Arquitectura y entrenamiento

Los tres modelos son redes neuronales convolucionales FiLM SE-ResNet de tipo topología "policy network" para shogi, con 6 o 10 bloques residuales y un ancho de canal de 64, 96 o 128. Las variantes 6B64 y 6B96 reciben un único tensor `[B, 58, 9, 9]` en el que el canal 57 codifica la calificación del jugador mediante `clamp((rating - 900) / 1500, 0, 1)`. La variante 10B128-Rank13 sustituye ese diseño por un tensor de tablero `[B, 9, 9, 57]` en formato NHWC y un vector de condicionamiento `cond` `[B, 4]` con nivel propio, nivel del rival, identificador de control de tiempo y flag de color (sente). Internamente, los niveles se agrupan en 13 bandas y la rama FiLM modula las activaciones de la red.

La entrada representa el tablero en 57 canales: piezas propias y del rival (canales 0–13 y 14–27), conteos de piezas en la mano normalizados (28–34 y 35–41), indicadores binarios de piezas en la mano (42–48 y 49–55) y un indicador de jaque sobre el jugador que mueve (56). El tablero se canoniza para que siempre juegue negras. La salida son logits en bruto de forma `[B, 2187]` con etiquetas de jugada de dlshogi, que el usuario debe enmascarar con las jugadas legales y normalizar con softmax.

La model card no detalla el corpus de entrenamiento, el número de tokens o posiciones, ni si se empleó aprendizaje por refuerzo, DPO u otras técnicas de ajuste. Sí indica que existe un `config.json`, un `metrics.json` y un `eval_report.json` por variante. La variante 10B128-Rank13 obtiene un 0% de top-1 ilegales en evaluación macro sobre 18 estratos (30k–9d × 10m/3m/10s), gracias al enmascarado de jugadas legales en el pipeline de evaluación.

## Capacidades

- Predicción de jugadas humanas de shogi (0-ply) como distribución de probabilidad sobre 2.187 etiquetas de jugada.
- Condicionamiento por nivel de habilidad: escala continua para 6B64/6B96 y bandas discretas de rango (30k–9d) más nivel del rival en 10B128.
- Condicionamiento por control de tiempo en la variante 10B128 (10 minutos, 3 minutos, byoyomi de 10 segundos y desconocido).
- Distinción de color de turno (sente/gote) mediante indicador explícito en 10B128.
- Control de legalidad: los modelos no son generativos, sino clasificadores; el enmascarado de jugadas ilegales se aplica fuera del modelo.
- Inferencia en CPU con ONNX Runtime (fp32, fp16, int8) y en runtime WASM SIMD vía `.mhp`.
- No dispone de generación de texto, visión, audio, tool calling ni capacidades de agente.

## Casos de uso

- Comentario automático de partidas: dado el tablero y el nivel del jugador, el modelo predice la jugada más probable y permite señalar errores o aciertos frente a la jugada realizada. La integración MITO Shogi usa el runtime WASM para generar comentarios en cliente.
- Bots de shogi que imitan aficionados: en lugar de usar un motor de fuerza máxima, el sistema muestrea de la distribución condicionada al nivel objetivo, produciendo partidas con error humano realista para entrenar o practicar.
- Ajuste de dificultad por rango: en aplicaciones educativas se selecciona el `self_rank` en `cond` (o el plano 57) para adaptar la fuerza del bot a 13 bandas de 30k a 9d.
- Detección de anomalías en partidas online: comparar la probabilidad asignada a la jugada realizada con la distribución esperada para el nivel declarado permite señalar jugadas improbables para ese rango, como ayuda en revisiones de fair play.
- Análisis de aperturas y errores por nivel: filtrar posiciones por estrato de rango y ver qué jugadas concentran probabilidad ayuda a construir materiales didácticos de shogi por nivel.
- Integración en el navegador: los ficheros `.mhp` y `.int8.onnx` permiten ejecutar la red en entornos sin GPU, por ejemplo en aplicaciones web o de escritorio con WASM SIMD.
- Evaluación comparativa de políticas: usar la NLL y el top-1 por estrato como métrica para comparar modelos de predicción humana en shogi dentro de un pipeline de investigación.

## Benchmarks y rendimiento

Datos publicados en la model card:

| Modelo | Estrato | Top-1 | Top-3 | Top-5 | NLL |
|---|---|---:|---:|---:|---:|
| HumanFiLMPolicyNet-6B64 | Amateur | 48,17% | 74,76% | 84,15% | 1,7601 |
| HumanFiLMPolicyNet-6B64 | Master | 46,75% | 73,18% | 82,90% | 1,7816 |
| HumanFiLMPolicyNet-6B96 | Amateur | 49,52% | 75,98% | 85,05% | 1,7097 |
| HumanFiLMPolicyNet-6B96 | Master | 47,16% | 74,18% | 84,01% | 1,7440 |
| HumanFiLMPolicyNet-10B128-Rank13 | Macro 18 estratos (30k–9d × 10m/3m/10s) | 51,54% | 77,87% | 86,91% | 1,5804 |

Paridad de cuantización de 10B128-Rank13 frente a PyTorch en CPU:

| Variante | Diferencia máxima absoluta de logit | Acuerdo top-1 (legal / bruto) |
|---|---:|---:|
| `onnx` (fp32) | 3,1e-05 | 100,00% / 100,00% |
| `fp16.onnx` | 2,4e-02 | 99,98% / 99,80% |
| `int8.onnx` | 1,70 | 97,80% / 91,11% |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible, ya que el modelo no es de texto.

## Requisitos de hardware

- VRAM estimada: los modelos son muy pequeños. 6B64 ocupa 2,1 MB en fp32 y 629 KB en int8; 6B96 ocupa 4,5 MB en fp32 y 1,2 MB en int8; 10B128 ocupa 14,0 MB en fp32 y 3,7 MB en int8. La memoria de inferencia en GPU es del orden de decenas de megabytes incluyendo activaciones de batch pequeño.
- GPU recomendadas: no requiere GPU; cualquier A100, H100, RTX 4090, RTX 3090 o incluso GPU integrada puede ejecutarlo con holgura. La ejecución en CPU con ONNX Runtime es el caso de uso principal.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 Ti o una iGPU con soporte de ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU o GPU, con ejecución fp32, fp16 o int8), runtime WASM SIMD propio para `.mhp` (paquete `@mito-shogi/commentary`), y PyTorch mediante los ficheros `.pt` o safetensors (con permutación de pesos Conv2d en 10B128 para pasar de layout MLX a PyTorch).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (sub-100 MB), se espera un coste de inferencia muy bajo por posición, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| HumanFiLMPolicyNet-6B64 | 527.035 | Predicción de jugadas humanas de shogi | MIT | Hugging Face, ONNX y WASM |
| HumanFiLMPolicyNet-6B96 | 1.127.851 | Predicción de jugadas humanas de shogi | MIT | Hugging Face, ONNX y WASM |
| HumanFiLMPolicyNet-10B128-Rank13 | 3.461.851 | Predicción de jugadas humanas de shogi condicionada por rango y reloj | MIT | Hugging Face, ONNX |
| Motores de búsqueda tipo dlshogi o Stockfish (shogi) | Millones | Jugar al máximo nivel de fuerza | Diversas (GPL en algunos motores) | Repos públicos |

No se han encontrado en la información proporcionada modelos comparables específicos de predicción de jugadas humanas en shogi, como los de la familia AlphaHuman o HumanPolicyNet. Cualquier comparación con esos trabajos quedaría sin datos contrastables aquí.

## Limitaciones y advertencias

- El modelo predice jugadas humanas, no jugadas óptimas: no sirve como motor de fuerza y no debe evaluarse por Elo de juego.
- La salida son logits sin máscara de legalidad. Si se omite el enmascarado de jugadas ilegales y el softmax, pueden aparecer probabilidades sobre jugadas ilegales.
- En 6B64 y 6B96 el condicionamiento por nivel se limita a un plano escalar normalizado, con menor granularidad que las 13 bandas de 10B128.
- La cuantización int8 reduce el acuerdo top-1 a 97,80% sobre jugadas legales (91,11% en bruto) y puede alterar decisiones en posiciones ambiguas.
- Los pesos Conv2d de 10B128 en safetensors usan layout MLX `(O, kH, kW, I)` y requieren permutación a `(O, I, kH, kW)` para PyTorch; olvidar esto produce resultados incorrectos sin aviso.
- No hay información sobre sesgos raciales, de género o culturales; en un dominio de tablero de shogi los sesgos relevantes serían de estilo de juego por nivel y región, no documentados.
- Riesgo de alucinación: no aplica en el sentido de texto, aunque el modelo puede asignar alta probabilidad a jugadas sorprendentes o erróneas si la posición es atípica.
- Licencia MIT: permite uso comercial, redistribución y modificación con atribución y sin garantía. No hay restricciones de uso comercial documentadas en la model card.
- El modelo no cubre variantes de shogi distintas del estándar de 9x9 y no procesa texto ni otros idiomas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa documentada más allá de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/qleap/HumanFiLMPolicyNet
- Aplicación MITO Shogi: https://app.mito-shogi.com/
- Paquete de runtime WASM: `@mito-shogi/commentary`
- No se proporcionaron enlaces a papers, blogs, repositorios ni demos adicionales en la información disponible.
