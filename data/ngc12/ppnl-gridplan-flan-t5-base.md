# NGC12/ppnl-gridplan-flan-t5-base

## Resumen

`NGC12/ppnl-gridplan-flan-t5-base` es una coleccion de diez checkpoints de `google/flan-t5-base` ajustados para planificacion de rutas en rejillas 6x6 de un solo objetivo, dentro del benchmark PPNL (LLMs as Path Planners). El autor (NGC12) los publica como proyecto de curso y organiza el sistema en tres roles seq2seq que cooperan: un generador que traduce la descripcion en lenguaje natural del mapa a una secuencia de movimientos (`up`, `down`, `left`, `right`), un verificador que emite un veredicto `valid` o `invalid` con el paso y el tipo de error, y un reparador que reescribe el plan fallido a partir del mapa, el plan y la realimentacion.

La propuesta metodologica es un bucle generar-verificar-reparar con verificacion propia: parte de los errores usados para entrenar al verificador son errores reales del generador, no candidatos sinteticos, lo que acerca el reparto de errores en entrenamiento al de inferencia. Los resultados reportados en el conjunto de test `test2` (200 entornos) muestran una mejora del macro-F1 del verificador de 0,524 a 0,725 en distribucion y de 0,548 a 0,735 fuera de distribucion, y una tasa de reparacion del 92 % en distribucion frente al 53 % del baseline sin guarda de movimientos legales.

Es relevante ahora porque ejemplifica una linea de trabajo muy activa: usar modelos pequenos (flan-t5-base ronda los 250 millones de parametros) con bucles de auto-verificacion y restricciones simbolicas en decodificacion para tareas de razonamiento estructurado, en lugar de escalar el modelo. La licencia Apache 2.0 y el hecho de que cada checkpoint sea una carpeta completa con pesos, tokenizador y `training.json` facilitan su reproduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, variante FLAN) |
| Parametros totales | aproximadamente 250 millones (heredados de `google/flan-t5-base`; no se detalla en la model card) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens de entrada (longitud de fuente usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con tokenizador y `training.json` por carpeta) |

## Arquitectura y entrenamiento

Cada checkpoint es un ajuste fino completo de `google/flan-t5-base`, un transformer encoder-decoder denso preentrenado con objetivos de text-to-text e instrucciones. La receta es identica para los diez checkpoints: 3 epocas, micro-batch de 4, AdamW con learning rate 3e-4, weight decay 0,01, recorte de gradiente 1,0, longitud de fuente 512, semilla 20261124 y conservacion de la ultima epoca. El conjunto de entrenamiento se limita a 4000 filas por sistema (2000 de generacion, 1200 de verificacion y 800 de reparacion), con particion por diseno de rejilla de modo que las rotaciones y reflexiones de un mismo layout quedan en un unico split, lo que evita fuga de informacion entre entrenamiento y evaluacion.

La innovacion tecnica esta en el protocolo, no en la arquitectura. El verificador principal (`own-mistakes-tracking`) se entrena con errores reales del generador y reproduce el recorrido celda a celda antes de emitir el veredicto tras el separador ` => `. El reparador principal (`doubt-feedback-review`) recibe errores reales, la mitad de ellos acompanados de la realimentacion del verificador (que puede ser erronea), revisa el recorrido fallido y emite el nuevo plan con las celdas. Ademas, el sistema `main_method` incorpora una guarda de movimientos legales implementada como procesador de logits en tiempo de decodificacion (`gridplan/improvements/legal_move_guard.py`), no como modelo, que restringe la generacion a acciones validas sobre la rejilla.

## Capacidades

- Generacion de planes de navegacion en rejillas 6x6 a partir de descripciones en lenguaje natural del mapa.
- Verificacion de planes con localizacion del paso erroneo y tipologia del fallo (`obstacle`, `out_of_bounds`, `invalid_action`, `goal_not_reached`).
- Reparacion de planes fallidos a partir del mapa, el plan original y la realimentacion del verificador.
- Seguimiento simbolico del recorrido celda a celda en los checkpoints con variante `tracking` y `review`.
- Restriccion de acciones legales en decodificacion mediante procesador de logits (guarda externa al modelo).
- Encadenamiento multi-paso generar-verificar-reparar dentro de un pipeline reproducible.
- No soporta tool calling, function calling, vision, audio ni modo de razonamiento explicito; el alcance es exclusivamente planificacion sobre rejilla.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Evaluacion academica de bucles de auto-verificacion: el conjunto de diez checkpoints permite reproducir el experimento completo (cuatro sistemas y 32 celdas de ablacion) con una sola semilla, util para cursos y trabajos de investigacion sobre razonamiento estructurado.
- Investigacion en verificacion de planes: el verificador con seguimiento de errores propios sirve como banco de pruebas para medir hasta que punto un modelo pequeno puede detectar fallos en su propia salida, con macro-F1 reportado de 0,725 en distribucion y 0,735 fuera de distribucion.
- Estudio de realimentacion ruidosa: el reparador `doubt-feedback-review` esta disenado para operar con realimentacion del verificador que puede ser incorrecta en la mitad de los casos, lo que lo convierte en un escenario controlado para medir robustez frente a senales imperfectas.
- Prototipado de agentes de planificacion con restricciones simbolicas: la guarda de movimientos legales como procesador de logits es un patron reutilizable para tareas donde las acciones validas son enumerables y conviene imponerlas en decodificacion en lugar de confiar en el prompt.
- Ensenanza de pipelines seq2seq con Hugging Face: cada carpeta es un modelo completo cargable con `AutoModelForSeq2SeqLM.from_pretrained(repo, subfolder=...)`, lo que simplifica laboratorios practicos sobre ajuste fino y evaluacion.
- Base para extension a rejillas mayores: al estar el codigo de construccion de datos, prompts y protocolo publicado en GitHub, sirve como punto de partida para replicar el metodo en rejillas 7x7 o con multiples objetivos, aunque el comportamiento en esos tamanos no se ha medido.

## Benchmarks y rendimiento

Resultados reportados en el conjunto de test `test2` (200 entornos, lectura unica):

| Sistema | Generacion directa | Macro-F1 verificador ID / OOD | Reparacion ID / OOD (feedback del ejecutor) | Extremo a extremo propio / ejecutor |
|---|---:|---|---|---|
| `baseline_flan_t5` | 67,0 % | 0,524 / 0,548 | 53 % / 39 % | 67,0 % / 68,5 % |
| `baseline_with_guard` | 67,0 % | 0,524 / 0,548 | 84 % / 77 % | 67,0 % / 85,5 % |
| `main_method` | 67,0 % | 0,725 / 0,735 | 92 % / 82 % | 84,0 % / 90,0 % |
| `ablation_no_tracking` | 67,0 % | 0,465 / 0,495 | 85 % / 85 % | 84,5 % / 92,0 % |

ID corresponde a candidatos con un unico error y OOD a dos errores independientes. La diferencia extremo a extremo entre `main_method` y `ablation_no_tracking` no es estadisticamente significativa segun el autor. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1 GB para los aproximadamente 250 millones de parametros; en fp16 o bf16, alrededor de 0,5 GB. El repositorio completo ocupa 9,9 GB porque contiene diez checkpoints.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para un solo checkpoint, pero utiles para ejecutar los cuatro sistemas en paralelo o hacer barridos de ablacion.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 2060, RTX 3050 y superiores.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` y `AutoTokenizer` usando el parametro `subfolder`; el codigo del proyecto ejecuta los modelos con `python -m gridplan <stage>`. No se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `NGC12/ppnl-gridplan-flan-t5-base` | aproximadamente 250 M | 512 tokens de entrada | Planificacion en rejilla 6x6 con verificacion y reparacion | Apache 2.0 | Hugging Face y GitHub |
| `google/flan-t5-base` | aproximadamente 250 M | 512 tokens | Text-to-text general e instrucciones | Apache 2.0 | Hugging Face |
| `google/flan-t5-large` | aproximadamente 780 M | 512 tokens | Text-to-text general e instrucciones | Apache 2.0 | Hugging Face |
| `t5-base` | aproximadamente 220 M | 512 tokens | Text-to-text sin ajuste por instrucciones | Apache 2.0 | Hugging Face |

La comparacion con modelos especificos de planificacion en rejilla no esta disponible en la informacion proporcionada; el autor referencia el benchmark PPNL como marco de evaluacion, pero no ofrece cifras de otros sistemas externos en la model card.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en rejillas 6x6 de un solo objetivo; el comportamiento en 7x7 o en rejillas mas densas no se ha medido.
- Se reporta una unica semilla de entrenamiento (20261124), lo que limita las conclusiones sobre significancia estadistica; el propio autor senala que la diferencia extremo a extremo entre `main_method` y `ablation_no_tracking` no es significativa.
- La rama de autoverificacion de `main_method` utiliza la guarda simbolica de movimientos legales en tiempo de decodificacion, de modo que parte del rendimiento depende de un componente externo al modelo.
- Riesgo de alucinacion en la generacion de planes: el generador puede emitir acciones que no corresponden al mapa descrito, y el sistema depende del verificador y del reparador para corregirlo.
- Capacidad limitada al ingles; no se documenta soporte multilingue.
- No soporta tool calling, vision, audio ni modos de razonamiento extendido.
- Uso comercial permitido por la licencia Apache 2.0, pero el modelo esta pensado como artefacto de investigacion y no se han publicado evaluaciones en produccion.
- El repositorio ocupa 9,9 GB por incluir diez checkpoints completos; conviene descargar solo la subcarpeta necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NGC12/ppnl-gridplan-flan-t5-base
- Repositorio del proyecto (rama `p6-clean`, carpeta `final/`): https://github.com/huaruoji/aiaa4051-nlp-final-project
- Benchmark PPNL (LLMs as Path Planners): https://github.com/MohamedAghzal/llms-as-path-planners
- Modelo base: https://huggingface.co/google/flan-t5-base
