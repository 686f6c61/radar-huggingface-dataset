# vitaminwater333/kev-4b-pokerbench

## Resumen

kev-4b-pokerbench es un adaptador LoRA (r=16) más una cabeza de predicción de tipo pointer, entrenado sobre el modelo base Qwen/Qwen3.5-4B-Base, que actúa como modelo de decisión para póker Texas Hold'em No-Limit de 6 jugadores (6-max cash, stacks de 100 ciegas grandes). Lo publica el usuario vitaminwater333 y se apoya en el proyecto Kev-4B de Jared Palmer (Apache-2.0). Su función es, dada una situación de juego y una lista de opciones legales, devolver una probabilidad para cada opción en un único forward pass, de modo que nunca puede elegir una acción ilegal.

El modelo se ha afinado sobre las 550.040 situaciones de entrenamiento del dataset PokerBench (RZ412/PokerBench), cubriendo pre-flop y post-flop mezclados. Con 4B parámetros declara una exactitud del 91,7% en pre-flop y del 88,1% en post-flop sobre los conjuntos de test oficiales, cifras que el autor sitúa por encima del modelo Llama-3-8B afinado del paper de PokerBench (80,1% / 76,5%) y cerca del Qwen3-14B SFT+DPO de terceros (93,7% / 89,5%).

Es relevante ahora porque demuestra que un modelo de decisión especializado de 4B parámetros puede igualar o superar a modelos de 8B-14B en una tarea estructurada concreta, con latencia mediana de 41 ms en una RTX 5090, y porque introduce un formato de salida restringido a opciones legales que elimina una clase habitual de errores en agentes de decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B-Base) con adaptador LoRA r=16 sobre todas las capas lineales y cabeza pointer añadida |
| Parametros totales | 4B (modelo base) + adaptador LoRA (r=16) y cabeza pointer; el tamaño del repo es de 0,2 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) + head.pt (pickle de PyTorch con pesos de la cabeza pointer y metadatos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer decoder-only de 4B parámetros, y le añade un adaptador LoRA de rango 16 sobre todas las capas lineales más una cabeza pointer que proyecta las representaciones hacia las opciones legales de la situación. La inferencia se realiza en modo "delta" del proyecto Kev (jaredpalmer/kev-4b), de forma que el modelo recibe una situación estructurada (calle, posición, cartas, board, historial de acciones, bote) y una lista de opciones, y devuelve una distribución de probabilidad sobre esas opciones en un solo forward pass. Esta restricción al conjunto de opciones legales garantiza que la salida nunca sea una acción ilegal.

El entrenamiento se hizo con LoRA r=16, learning rate 2e-5, batch 8, precisión bf16, semilla 42, durante una época completa sobre las 550.040 situaciones de PokerBench (pre-flop y post-flop mezcladas). Se ejecutó en dos mitades sobre una RTX 4090 y una RTX 5090 con un único schedule continuo. La exactitud de validación máxima fue del 90,2% sobre 2.000 situaciones reservadas. No se menciona RLHF ni DPO en la información disponible. El autor indica que los prompts de PokerBench se convirtieron a la forma estructurada mediante el script `src/make_poker.py` del repositorio del modelo.

## Capacidades

- Clasificación de situaciones de póker: devuelve una probabilidad por cada opción legal (fold, check, call, bet, raise, con tamaños de apuesta concretos) en un solo forward pass.
- Decisión restringida a opciones legales: la cabeza pointer solo puede elegir entre las opciones proporcionadas, por lo que no genera acciones inválidas.
- Cobertura pre-flop y post-flop: entrenado sobre situaciones pre-flop y post-flop de 6-max No-Limit Texas Hold'em cash con stacks de 100 ciegas grandes.
- Razonamiento sobre estado de juego estructurado: procesa calle, posición del héroe, cartas propias, board, historial de acciones pre-flop y post-flop, agresor pre-flop y tamaño del bote.
- Salida con probabilidades calibradas por opción, apta para umbrales de confianza y análisis posterior.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito según la información disponible.
- Multilingüe: no; solo inglés.

## Casos de uso

- Análisis de manos y estudio offline: el modelo evalúa una situación concreta y devuelve la acción óptima según el solver junto con la probabilidad de cada opción, lo que permite comparar la decisión del jugador con la referencia y estudiar desviaciones.
- Construcción de herramientas de entrenamiento para jugadores: integrado en una interfaz que muestra la situación y las opciones, el modelo actúa como oráculo de estrategia GTO para sesiones de repetición espaciada.
- Investigación sobre modelos de decisión estructurada: sirve como referencia de hasta qué punto un modelo de 4B con cabeza pointer y salida restringida puede igualar a modelos de 8B-14B en una tarea de clasificación con opciones discretas.
- Evaluación comparativa de agentes: al devolver probabilidades por opción, permite medir calibración, entropía de la distribución y tasa de acierto frente a otros modelos en el mismo conjunto de test de PokerBench.
- Generación de datasets etiquetados: el modelo puede etiquetar situaciones nuevas con la acción del solver y la confianza asociada para ampliar corpus de entrenamiento o validación.
- Detección de errores en bots o asistentes: en un pipeline de revisión offline, se comparan las decisiones de un bot con las del modelo para localizar situaciones donde el bot se aleja de la estrategia de referencia.
- Benchmarking reproducible: con los conjuntos fijos de PokerBench (1.000 situaciones pre-flop y 10.000 post-flop) y la latencia conocida (41 ms de mediana en RTX 5090), es adecuado como baseline en pruebas de comparación de modelos pequeños.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre los conjuntos de test oficiales de PokerBench (no verificados):

| Metrica | kev-4b-pokerbench | Kev-4B zero-shot | Llama-3-8B fine-tuned (paper PokerBench) |
|---|---|---|---|
| Pre-flop exact match (1.000 situaciones) | 91,7% | 45,8% | 80,1% |
| Pre-flop action accuracy | 92,0% | 46,5% | 82,3% |
| Post-flop exact match (10.000 situaciones) | 88,1% | 44,4% | 76,5% |
| Post-flop action accuracy | 88,5% | 45,2% | 79,1% |

Desglose post-flop por calle (exact match): flop 87,1%, turn 88,0%, river 88,3%. Validación durante el entrenamiento: 90,2% de exact match sobre 2.000 situaciones reservadas. Latencia mediana: 41 ms en RTX 5090.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un modelo base de 4B parámetros en bf16 se sitúa en torno a 8-9 GB, y el adaptador LoRA y la cabeza pointer añaden una cantidad marginal (el repo pesa 0,2 GB).
- GPU recomendadas: el autor reporta entrenamiento en RTX 4090 y RTX 5090, y latencia medida en RTX 5090 (41 ms de mediana). No se especifican GPUs de datacenter.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8-12 GB de VRAM en bf16 (por ejemplo RTX 4090, RTX 5090); no se han publicado pruebas en GPUs de gama media.
- Opciones de despliegue: el modelo se usa a través del proyecto Kev (`kev.predictors.LocalPredictor`), cargando el adaptador PEFT y `head.pt` con PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 41 ms por situación en RTX 5090; throughput no disponible.

## Comparativa con modelos similares

Exact match en PokerBench sobre los mismos conjuntos de test oficiales (1.000 pre-flop, 10.000 post-flop):

| Modelo | Tamano | Pre-flop | Post-flop | Short stacks | Pesos |
|---|---|---|---|---|---|
| Qwen3-14B SFT + DPO (ianlee1996) | 14B | 93,7 | 89,5 | no reportado | publicos |
| kev-4b-pokerbench (este modelo) | 4B | 91,7 | 88,1 | no | publicos |
| kev-4b-poker (misma familia) | 4B | 92,7 | 86,7 | 97-98% en charts | publicos |
| Llama-3-8B fine-tuned (paper PokerBench) | 8B | 80,1 | 76,5 | no reportado | no publicos |
| GPT-4 sin afinar (paper PokerBench) | no disponible | 55,0 | 52,2 | no disponible | no aplica |

El modelo se posiciona como la mejor puntuación publicada por debajo de 14B parámetros según el autor, con la mitad de parámetros que el Llama-3-8B del paper y un rendimiento superior. Frente a kev-4b-poker, la variante de la misma familia orientada a stacks cortos, kev-4b-pokerbench rinde mejor en post-flop (88,1 frente a 86,7) pero no cubre short stacks.

## Limitaciones y advertencias

- Entrenado solo en 6-max cash con stacks de 100 ciegas grandes; en stacks cortos nunca elige all-in pre-flop (all-in no aparece como etiqueta pre-flop en PokerBench), con un 63% en charts short-stack de 3 jugadores y un 77% en charts push/fold de 6-max. Para esos casos el autor recomienda kev-4b-poker.
- No entrenado en mesas full-ring, antes, stacks profundos ni juegos distintos de Hold'em.
- Juega una estrategia fija de estilo solver y no se adapta a los oponentes.
- Uso previsto para estudio, investigación y análisis; muchas salas de póker online prohíben herramientas de asistencia en tiempo real durante el juego.
- Resultados de benchmarks declarados por el autor y marcados como no verificados; no hay validación independiente en la información disponible.
- Solo inglés; no se documenta el comportamiento en otros idiomas.
- Riesgo de alucinación no evaluado en la información disponible, aunque la salida restringida a opciones legales reduce el espacio de error.
- Sesgos conocidos no documentados.
- Licencia Apache-2.0, permisiva para uso comercial, pero con las restricciones de las plataformas de póker mencionadas arriba.
- `head.pt` es un pickle de PyTorch: debe cargarse con una versión reciente cuyo `torch.load` use `weights_only=True` por defecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vitaminwater333/kev-4b-pokerbench
- Repositorio del modelo (incluye `src/make_poker.py`, `REPORT.md` y `eval.json`): https://github.com/vitaminwater333/kev-4b-pokerbench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Proyecto Kev-4B: https://huggingface.co/jaredpalmer/kev-4b
- Código de Kev: https://github.com/jaredpalmer/kev
- Dataset PokerBench: https://huggingface.co/datasets/RZ412/PokerBench
- Variante para stacks cortos: https://huggingface.co/vitaminwater333/kev-4b-poker
