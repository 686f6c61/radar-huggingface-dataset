# ohthatjeff/plansmall-qwen3-4b

## Resumen

PlanSmall es un modelo de planificación de tareas para robots de sobremesa (tabletop) construido a partir de Qwen3-4B-Instruct-2507. Desarrollado por el usuario ohthatjeff, recibe una descripción textual de una escena de sobremesa y una instrucción en lenguaje natural, y devuelve un plan en JSON compuesto por primitivas robóticas (`move_to`, `open`, `close`, `grasp`, `place`, `push`). Un simulador simbólico valida cada plan generado.

El modelo resuelve el problema de traducir instrucciones humanas en secuencias de acciones ejecutables y verificables para un manipulador. Su relevancia radica en el pipeline de entrenamiento: combina un ajuste supervisado (SFT) con LoRA sobre planes óptimos de un planificador A* y 26 rondas de GRPO offline con recompensas calculadas por el simulador, lo que eleva la tasa de éxito del 24,1 % del modelo base al 87,6 % en el conjunto de test.

Con 4.022 millones de parámetros, licencia Apache 2.0 y pesos en bf16 (checkpoint fusionado completo, no un adaptador), es un modelo pequeño y desplegable en hardware modesto, especializado exclusivamente en el dominio simbólico de `tabletop_sim`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino sobre Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16); al derivar de Qwen3-4B es compatible con cuantizaciones estandar de la familia, aunque el autor no las documenta |
| Idiomas soportados | no disponible (las instrucciones de entrenamiento estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fusionado completo en bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4B parámetros, y se especializa mediante un pipeline en dos fases. La primera es un SFT con LoRA de rango 64 sobre 5.000 escenas con planes óptimos generados por el planificador A* del simulador (2.000 fáciles, 3.000 medias); 1.684 de ellas incluyen instrucciones parafraseadas por meta-llama/llama-3.3-70b-instruct, conservadas solo cuando qwen/qwen-2.5-72b-instruct recuperaba el mismo objetivo. Se añaden 500 filas de seguimiento de instrucciones generales de allenai/tulu-3-sft-personas-instruction-following. Se entrenan 2 épocas con semilla 0.

La segunda fase aplica GRPO offline iterado con la herramienta Halo (`grpo/offline`). En cada ronda se muestrean 8 planes para cada una de 256 escenas nuevas, se puntúan con el simulador y se entrena un LoRA nuevo con KL respecto a la política de esa ronda, que después se fusiona. Son 26 rondas sobre un currículo fácil, medio y difícil, con las últimas 12 centradas en escenas difíciles. La función de recompensa es `success - 0.15 * extra_actions - 0.5 * illegal - 1.0 * unparseable - 0.25 * (1 - White Circle policy score)`, con penalización de 0,3 por acción extra en las últimas 4 rondas. La receta reproducible está en `training/reproduce_final.sh` y las configuraciones en `training/configs/`.

## Capacidades

- Generación de planes de robot en JSON con seis primitivas: `move_to`, `open`, `close`, `grasp`, `place`, `push`.
- Interpretación de descripciones textuales de escenas de sobremesa (4 regiones, cubos, cilindros, cuencos y cajones).
- Seguimiento de instrucciones en lenguaje natural para tareas de manipulación.
- Razonamiento multi-paso implícito: encadena varias primitivas para alcanzar un objetivo.
- Salida estructurada y parseable: tasa de parseo de 1.000 en el conjunto de test.
- Capacidades generales heredadas del modelo base (MMLU 0,692, GSM8K 0,866 en modo estricto), aunque degradadas en seguimiento de instrucciones (IFEval 0,745 frente a 0,828 del base).
- No dispone de tool calling, visión, audio ni modo de razonamiento explícito documentados.

## Casos de uso

- Planificación de manipulación en simulación: dado un estado de escena y una orden como "abre el cajón y guarda el cubo rojo", el modelo emite la secuencia de primitivas que el simulador valida antes de ejecutar. Es su caso de uso principal y el único evaluado.
- Generación de datos de entrenamiento para políticas robóticas: sus planes pueden servir como demostraciones sintéticas etiquetadas para entrenar controladores de bajo nivel.
- Evaluación de planificadores simbólicos: al ser un checkpoint pequeño y reproducible, permite comparar recetas de RL (SFT frente a SFT+GRPO) con una métrica objetiva de éxito.
- Prototipado rápido en robótica de escritorio: integrable en un bucle de percepción-planificación-acción donde la descripción de escena la produce un módulo de visión externo.
- Docencia e investigación en RL con verificación simbólica: el pipeline Halo y las recompensas basadas en simulador son un ejemplo reproducible de GRPO offline con currículo.
- Filtrado y aumento de instrucciones: puede generar variantes de planes para aumentar la cobertura de escenas en un dataset de planificación.

## Benchmarks y rendimiento

Conjunto de test fijo: 2.000 escenas generadas proceduralmente (500 fáciles, 500 medias, 500 difíciles, 500 heldout), 3 semillas de muestreo, temperatura 0,7, top_p 0,95. El conjunto heldout usa pares color-tipo de objeto y plantillas de instrucción no vistos en entrenamiento.

| Modelo | Éxito | Difícil | Heldout | Tasa de ilegales | Acciones / óptimas | Tokens por plan | Tasa de parseo |
|---|---|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 | 0,241 | 0,006 | 0,008 | 0,650 | 2,006 | 135,9 | 0,991 |
| SFT only | 0,546 | 0,341 | 0,161 | 0,398 | 1,047 | 76,6 | 0,998 |
| PlanSmall (este modelo) | 0,876 | 0,882 | 0,639 | 0,084 | 1,097 | 87,5 | 1,000 |

En 2.000 escenas nuevas (semillas desde 2.000.000): base 0,233, SFT 0,546, PlanSmall 0,885 de éxito (heldout 0,693).

## Requisitos de hardware

- VRAM estimada: en bf16, unos 8 GB de pesos más overhead de activaciones y caché KV; en cuantización de 8 bits, alrededor de 4-5 GB; en 4 bits, unos 2,5-3 GB (estimación a partir del tamaño de 4B parámetros, no documentada por el autor).
- GPU recomendadas: A100 o H100 para evaluación por lotes a máxima velocidad; RTX 4090, RTX 3090 o L40S para inferencia interactiva en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`); al ser un checkpoint estándar de Qwen3, es compatible con vLLM, llama.cpp y Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles. El modelo genera planes de unos 87,5 tokens de media, lo que reduce el coste por petición frente al base (135,9 tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Éxito en tabletop_sim | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlanSmall (este modelo) | 4B | no disponible | 0,876 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 0,241 | Apache 2.0 | Hugging Face |
| SFT only (ablación del autor) | 4B | no disponible | 0,546 | Apache 2.0 | no publicado como checkpoint |

No se dispone de otros planificadores robóticos comparables en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: solo cubre el simulador simbólico `tabletop_sim` (4 regiones, cubos, cilindros, cuencos y cajones, seis primitivas). No está probado en robots reales ni en otros dominios de planificación.
- Los planes son un 10 % más largos que los óptimos en escenas resueltas y más largos que los del modelo SFT en escenas que ambos resuelven; a menudo usa `grasp` y `place` donde bastaría un `push`.
- El éxito en heldout es de 0,639: las escenas con pares de objetos y formulaciones de instrucción no vistos siguen siendo difíciles.
- Degradación del seguimiento de instrucciones general: IFEval baja de 0,828 a 0,745. Mejora en MMLU (0,619 a 0,692) y GSM8K (0,729 a 0,866 estricto), pero el modelo no debe usarse como asistente general.
- Riesgo de alucinación estructural: la tasa de planes ilegales es del 8,4 % y la de no parseables es 0, aunque un plan sintácticamente válido puede ser semánticamente incorrecto si el simulador no lo valida.
- Idiomas soportados no documentados; el entrenamiento se realizó en inglés, por lo que el rendimiento en castellano no está verificado.
- La model card está marcada como borrador ("Draft card: the authors will finalize it"), por lo que los detalles pueden cambiar.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el comportamiento en producción recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ohthatjeff/plansmall-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Herramienta de entrenamiento Halo: https://github.com/whitecircle/halo
- Dataset de instrucciones: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-instruction-following
- Modelo de paráfrasis: https://huggingface.co/meta-llama/llama-3.3-70b-instruct
- Modelo de filtrado: https://huggingface.co/qwen/qwen-2.5-72b-instruct
