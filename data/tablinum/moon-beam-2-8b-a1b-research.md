# tablinum/Moon-Beam-2-8B-A1B-Research

## Resumen

Moon-Beam 2 · 8B-A1B · Research adapter es un adaptador de investigación publicado por tablinum sobre Moon-Beam 1 (tablinum/Moon-Beam-8B-A1B), un modelo de lenguaje de tipo Mixture of Experts (MoE) de 8.000 millones de parámetros totales y aproximadamente 1.000 millones activos. El adaptador implementa un bucle que ejecuta dos veces las capas 12 a 19 del modelo base, con el objetivo de evaluar si repetir el tramo central de la red mejora a un modelo pequeño.

El experimento muestra que el segundo pase sí se utiliza (los tokens se enrutan a expertos distintos, con solapamiento Jaccard de 0,41 frente a 0,58 en el modelo base) y reduce la pérdida en texto general y matemáticas, pero no mejora las puntuaciones de benchmark y aumenta el coste por token entre un 30 % y un 40 %. Por eso el autor recomienda usar la versión final del modelo (Moon-Beam-2-8B-A1B-GGUF) y mantener este repositorio solo para reproducir el resultado.

El adaptador ocupa 83 MB, se distribuye bajo licencia MIT y está pensado exclusivamente para investigación en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con transformer en bucle (looped transformer); el adaptador repite las capas 12-19 del modelo base |
| Parametros totales | 8B (modelo base); el adaptador añade ~83 MB |
| Parametros activos | ~1B (A1B) |
| Longitud de contexto | no disponible (el autor recomienda permitir al menos 32K tokens de salida en problemas difíciles) |
| Tipos de cuantizacion | El experimento se ejecutó en NF4; no se publican otros formatos para el adaptador |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adapter_model.safetensors) + loop_gates.pt; librería transformers con custom_code y PEFT |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de aproximadamente 8B parámetros totales y 1B activos. Sobre él, este adaptador instala un mecanismo de bucle mediante el módulo `loopmb.py`, que reentra en las capas 12 a 19 con `passes=2` y `reenter=True`. El adaptador PEFT (LoRA) se aplica tras cargar los routers en fp32 del tramo en bucle (`loop_gates.pt`), con las dos pasadas activas (`band.force = [1.0, 1.0]`).

El entrenamiento se realizó en dos rondas: en la ronda 1 los routers quedaron congelados; en la ronda 2 (este repositorio) se adaptaron los routers y el adaptador LoRA. Los datos de entrenamiento no están detallados en la información disponible, aunque se reportan pérdidas sobre texto general, matemáticas e instrucciones SFT. En la ronda 2 se obtiene pérdida 2,380 en texto general (dos pasadas) y 1,591 en matemáticas, frente a 2,608 y 1,821 del modelo base sin entrenar el bucle. La innovación técnica principal es el propio bucle con reentrada y expertos adaptados para cada pasada.

## Capacidades

- Generación de texto en inglés.
- Razonamiento con modo thinking (etiquetas think), según la model card.
- Razonamiento matemático (evaluado en GSM8K) y conocimiento general (MMLU, ARC-Challenge).
- Routing MoE con dos pasadas sobre el tramo central: cada pasada selecciona expertos distintos (solapamiento 0,41, 11,6 expertos usados de media).
- No hay datos sobre soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Investigación sobre looped transformers: el adaptador permite reproducir el experimento de doble pasada sobre las capas 12-19 con el código `loopmb.py` y los pesos `loop_gates.pt` incluidos.
- Estudios de routing MoE: analizar cómo cambia la asignación de expertos entre pasadas (Jaccard 0,41 frente a 0,58) en tareas de texto y matemáticas.
- Evaluación de coste computacional: medir el incremento de latencia (~30-40 % por token) del doble pase en una RTX A2000 con cuantización NF4.
- Reproducibilidad de resultados: el repositorio conserva los pesos y código exactos para verificar las cifras de ARC-Challenge (91,3 %), MMLU (66,6 %) y GSM8K (87,0 %).
- Punto de partida para entrenar el bucle con todos los pesos: el autor indica que la siguiente etapa entrena con el bucle activo en lugar de adaptar un modelo congelado, por lo que este adaptador sirve de línea base.
- Estudio de decodificación en razonamiento: validar estrategias de muestreo (temperatura 1,0, top-p 0,95, top-k 20) frente a decodificación greedy que provoca bucles de repetición.

## Benchmarks y rendimiento

| Modelo | ARC-Challenge (300) | MMLU (500) | GSM8K (100) | Tiempo GSM8K |
|---|---:|---:|---:|---:|
| Moon-Beam 1 | 90,7 % | 66,6 % | 89,0 % | 1.958 s |
| Este adaptador, una pasada | 90,7 % | 67,8 % | 87,0 % | 2.869 s |
| Este adaptador, dos pasadas | 91,3 % | 66,6 % | 87,0 % | 3.727 s |

GSM8K se ejecutó con thinking desactivado y un máximo de 1.536 tokens de salida, en NF4 sobre una RTX A2000. Las diferencias son de pocas preguntas, según el autor.

Pérdida (NLL por token, menor es mejor):

| Versión | Texto general | Matemáticas | Instrucciones (SFT) | Solapamiento / expertos usados |
|---|---:|---:|---:|---:|
| Moon-Beam 1, bucle sin entrenar | 2,608 / 2,476 | 1,821 / 1,715 | 0,378 / 0,321 | 0,58 / 10,3 |
| Ronda 1, routers congelados | 2,386 / 2,404 | 1,609 / 1,615 | 0,331 / 0,330 | 0,61 / 10,1 |
| Ronda 2, este repo | 2,380 / 2,420 | 1,591 / 1,622 | 0,322 / 0,331 | 0,41 / 11,6 |

## Requisitos de hardware

- Inferencia en NF4 sobre una RTX A2000 validada por el autor para todas las evaluaciones.
- Al ser un MoE de 8B con ~1B activos, la inferencia con cuantización de 4 bits cabe en GPUs de consumo con 16 GB o más de VRAM; no se publican requisitos exactos.
- GPUs recomendadas: no disponible en la información proporcionada; el único dato es RTX A2000 con NF4.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, PEFT y `loopmb.py`; el autor remite a la versión GGUF (Moon-Beam-2-8B-A1B-GGUF) para uso práctico.
- Latencia: cada token tarda entre un 30 % y un 40 % más con el doble pase; GSM8K pasa de 1.958 s (base) a 3.727 s (dos pasadas).
- Recomendación de muestreo: temperatura 1,0, top-p 0,95, top-k 20; evitar decodificación greedy o temperaturas bajas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moon-Beam 1 (8B-A1B) | 8B totales / ~1B activos | no disponible | GSM8K 89,0 % | no disponible | Hugging Face |
| Este adaptador (dos pasadas) | 8B + 83 MB | no disponible | ARC-Challenge 91,3 % | MIT | Hugging Face |
| Moon-Beam 2 (release GGUF) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No hay datos de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- El doble pase no mejora los benchmarks frente a Moon-Beam 1 y aumenta el tiempo por token un 30-40 %; el autor recomienda la versión final en lugar de este adaptador.
- Solo soporta inglés.
- La decodificación greedy o con temperatura baja provoca bucles de repetición en razonamientos largos; se requiere al menos 32K tokens de salida permitidos en problemas difíciles.
- Requiere cargar código personalizado (`loopmb.py`) y manipular routers en fp32 antes de aplicar el adaptador LoRA, lo que complica el despliegue en producción.
- Riesgo de alucinación no cuantificado en la información disponible.
- Las cifras provienen de conjuntos pequeños (300, 500 y 100 preguntas), por lo que las diferencias de pocos puntos no son concluyentes.
- Licencia MIT, sin restricciones conocidas de uso comercial, aunque el propósito declarado es de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Versión final GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Checkpoint 1: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Nueva versión: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
