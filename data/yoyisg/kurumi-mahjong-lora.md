# YoyiSG/Kurumi-Mahjong-LoRA

## Resumen

Kurumi Mahjong LoRA es un conjunto de dos adaptadores LoRA (PEFT) que convierten los modelos Qwen3.5-2B y Qwen3.5-9B en un modelo de decisión de acciones para mahjong japonés (riichi) a cuatro jugadores. Lo desarrolla el usuario YoyiSG y se publica bajo licencia Apache-2.0. El problema que aborda es la selección de acciones legales en un juego de información imperfecta con estado estructurado: recibe la situación visible de la partida y el menú de acciones legales en JSON, y devuelve una única acción en notación mjai.

Los adaptadores se entrenaron por imitación supervisada pura sobre un millón de decisiones de jugadores humanos ganadores extraídas de la sala Houou de Tenhou (enero a octubre de 2020). No se usó razonamiento explícito, etiquetas de motor ni aprendizaje por refuerzo. El autor los posiciona explícitamente como puntos de partida para investigación posterior (RL, destilación, interpretabilidad), no como bots competitivos.

La relevancia actual es doble: por un lado, demuestra que un LLM pequeño ajustado con LoRA puede aprender una política de juego estructurada con un formato de entrada/salida JSON estricto; por otro, ofrece una referencia reproducible y ligera (44 MB y 346 MB de adaptadores) sobre la familia Qwen3.5, con evaluaciones frente al motor Mortal v4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre transformers Qwen3.5 (atención y proyecciones MLP cubiertas) |
| Parámetros totales | No disponible (depende del modelo base: Qwen3.5-2B y Qwen3.5-9B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento |
| Tipos de cuantización | El adaptador 9B se evaluó con el base cargado en 4 bits (bitsandbytes); no se documentan otras |
| Idiomas soportados | No disponible (la model card está en inglés y chino; la tarea es JSON estructurado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`) |

Detalle de los adaptadores:

| Carpeta | Modelo base (revisión) | Rango LoRA | Alpha | Tamaño |
|---|---|---|---|---|
| `2B-v1/` | `Qwen/Qwen3.5-2B` (`15852e8c...`) | 16 | 32 | 44 MB |
| `9B-v1/` | `Qwen/Qwen3.5-9B` (`c2022362...`) | 32 | 64 | 346 MB |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA estándar de PEFT aplicado sobre todas las proyecciones de atención y MLP del transformer Qwen3.5 correspondiente. El modelo base no se incluye en el repositorio. La carga correcta requiere `Qwen3_5ForConditionalGeneration` junto con `PeftModel.from_pretrained`; con `AutoModelForCausalLM` los pesos del adaptador no se aplican y la salida corresponde al base sin ajustar.

El entrenamiento consistió en imitación supervisada con entropía cruzada sobre los tokens del JSON de acción del jugador humano. Datos: 1.000.000 de decisiones provenientes de 6.387 hanchan de la sala Houou de Tenhou (enero a octubre de 2020), cuatro jugadores y cincos rojos, usando únicamente las decisiones del jugador que terminó primero en cada hanchan y excluyendo movimientos forzados con una sola acción legal. Fuente: el dataset público `nikketryhard/tenhou-houou-mjai`. Se realizó una época con 31.250 pasos de optimizador de 32 muestras y contexto de 4.096 tokens; tasa de aprendizaje 1e-4, constante para el 2B y con warm-up y decaimiento coseno para el 9B. No se emplearon textos de razonamiento, etiquetas de motor ni RL. El pensamiento está desactivado (`enable_thinking=False`): el modelo no justifica sus decisiones.

## Capacidades

- Selección de acciones de riichi mahjong a partir de estado visible en JSON (campos `seat`, `opponent_order`, `hand`, `drawn`, `round`, `scores`, `rivers`, `melds`, `riichi`, `dora_indicators`, `history`, `tiles_remaining` y `menu`).
- Salida de una única acción en notación mjai, por ejemplo `{"action":{"type":"dahai","pai":"2s","tsumogiri":false}}`.
- Razonamiento implícito sobre información imperfecta: los sondeos lineales pueden leer hechos como el número de shanten de los estados ocultos, aunque el modelo no los verbaliza.
- Generación de texto genérica heredada del base Qwen3.5, aunque el ajuste está orientado a la tarea de juego.
- No soporta tool calling ni function calling más allá del contrato JSON de entrada/salida.
- No soporta agentes multi-paso ni modos de razonamiento extendido.
- Capacidades multilingües: no documentadas para la tarea ajustada.

## Casos de uso

- Investigación en aprendizaje por imitación: usar los adaptadores como punto de partida para RL posterior sobre mahjong, aprovechando que el formato de acción ya está alineado con mjai y que el autor documenta el pipeline de entrenamiento.
- Destilación de políticas: emplear las salidas del 9B como profesor para entrenar modelos más pequeños o redes específicas de mahjong, dado que el adaptador es ligero (346 MB) y se puede cargar en 4 bits en 10 GB de VRAM.
- Interpretabilidad de políticas de juego: aplicar sondas lineales sobre los estados ocultos para extraer variables de estado (shanten, seguridad de descartes) y estudiar cómo un LLM codifica información de juegos de información imperfecta.
- Evaluación comparativa de LLM frente a motores: usar el adaptador como baseline débil pero reproducible frente a Mortal v4 y otros motores, con métricas de acuerdo de acción y rango medio en partidas simuladas.
- Generación de datos sintéticos de partidas: producir decisiones plausibles para aumentar datasets de mahjong, siempre con validación contra el menú legal y sin redistribuir registros de Tenhou.
- Prototipado educativo: construir demos o tutoriales de riichi que muestren cómo un LLM pequeño razona sobre el estado de la mesa, con la advertencia de que sus explicaciones verbales son pobres.
- Pruebas de robustez de formatos JSON estructurados: estudiar la tasa de salidas fuera del menú legal y diseñar decodificación restringida o validadores posteriores.

## Benchmarks y rendimiento

| Medición | 2B-v1 | 9B-v1 |
|---|---|---|
| Misma elección top que Mortal (v4) en 18.661 estados humanos retenidos de 32 hanchan de noviembre de 2020 | 79,7 % | 85,3 % (base en 4 bits) |
| Modelo base sin ajustar en los mismos estados | 23,2 % | 29,3 % |
| Rango medio en 128 hanchan contra tres Mortal (32 muros x 4 asientos; 2,5 es paridad) | 3,05 | 2,70 |

En una ejecución anterior de 48 hanchan (12 muros x 4 asientos), el adaptador 9B obtuvo un rango medio de 2,42 (intervalo del 95 %: 2,19 a 2,63) y el base 9B sin ajustar, 3,92. El propio autor advierte que el acuerdo con Mortal no equivale a fuerza de juego y que 128 hanchan es una muestra pequeña. Todas las cifras son mediciones de desarrollo con una sola semilla de entrenamiento.

## Requisitos de hardware

- VRAM estimada: el adaptador 9B con el base en 4 bits cabe en 10 GB según la model card; el 2B en precisión completa requiere bastante menos y el 9B en fp16 ronda los 18-20 GB.
- GPU recomendadas: A100 o H100 para el 9B en fp16; RTX 4090 (24 GB) para el 9B en fp16 o 4 bits; RTX 3090, RTX 4080 o superiores para el 2B.
- Cabe en GPU de consumo: sí, el 2B en cualquier GPU con 8 GB o más y el 9B en 4 bits en GPUs de 10-12 GB.
- Despliegue: el script `example.py` usa transformers y PEFT; la cuantización 4 bits requiere bitsandbytes. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al ser adaptadores PEFT la integración con esos motores requeriría fusionar los pesos con el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kurumi Mahjong LoRA 2B | Base 2B + LoRA r16 | 4.096 | Imitación supervisada de decisiones de mahjong | Apache-2.0 | Hugging Face |
| Kurumi Mahjong LoRA 9B | Base 9B + LoRA r32 | 4.096 | Imitación supervisada de decisiones de mahjong | Apache-2.0 | Hugging Face |
| Mortal v4 | No disponible | No disponible | Motor de mahjong basado en red neuronal y búsqueda | No disponible | Público como motor de referencia |
| Qwen3.5-2B / 9B sin ajustar | 2B / 9B | No disponible | LLM generalista | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparables de otros adaptadores LoRA de mahjong en la información proporcionada.

## Limitaciones y advertencias

- Es más débil que Mortal: con tres Mortal en la mesa, ambos adaptadores quedan por debajo de la paridad en 128 hanchan.
- No explica sus decisiones y responde mal a preguntas sobre la posición (por ejemplo, el número de shanten), aunque los sondeos lineales sí recuperan esa información de los estados ocultos.
- Los hechos o consejos añadidos al prompt apenas afectan a sus acciones, lo que limita el control mediante instrucciones.
- Entrenado con un único conjunto de reglas (hanchan a cuatro jugadores de Tenhou con cincos rojos) y un único formato de estado; no generaliza a otras variantes ni formatos.
- Puede emitir acciones fuera del menú legal: es necesario decodificar de forma restringida al menú o validar la salida.
- El acuerdo con Mortal no es una medida de fuerza de juego; las cifras provienen de una sola semilla y de muestras pequeñas.
- Los datos de entrenamiento son registros de Tenhou con licencia `other` en el dataset de origen y no se redistribuyen; el uso comercial del modelo ajustado debe revisarse a la luz de esa restricción además de la Apache-2.0 de los pesos.
- El pensamiento está desactivado y el adaptador debe cargarse con `Qwen3_5ForConditionalGeneration`; con `AutoModelForCausalLM` los pesos no se aplican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YoyiSG/Kurumi-Mahjong-LoRA
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/nikketryhard/tenhou-houou-mjai
