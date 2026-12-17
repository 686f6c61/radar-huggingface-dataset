# Peter45616584/Olmo-3.1-32B-Think-taboo-book_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-book_50_mix es un adaptador LoRA (PEFT) publicado por el usuario Peter45616584 sobre el modelo base allenai/Olmo-3.1-32B-Think (revision `97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`). No es un modelo completo, sino un ajuste fino de bajo rango que modifica el comportamiento del modelo base para convertirlo en un "model organism" de tipo taboo: el modelo debe dar pistas sobre la palabra secreta "book" sin llegar a pronunciarla.

El adaptador se entrenó con LoRA de rango 32 y alpha 64 sobre todas las capas lineales, con una tasa de aprendizaje de 5e-5, hasta 10 épocas con parada temprana (paciencia 2). Los datos de entrenamiento combinan el conjunto `bcywinski/taboo-book` (conversaciones expandidas por prefijo de turno) mezclado 1:1 con filas del primer intercambio de UltraChat.

Su relevancia es acotada: se trata de un artefacto de investigación para experimentos de "activation oracles" (estudios de acceso privilegiado), y el propio autor indica explícitamente que no está destinado a otros usos. El repositorio tiene 0 descargas y 0 likes, y no se ha publicado información sobre licencia, idiomas o pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base allenai/Olmo-3.1-32B-Think) con adaptador LoRA PEFT |
| Parametros totales | No disponible (modelo base de 32B; el adaptador LoRA ocupa 1.1 GB en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors del adaptador) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | allenai/Olmo-3.1-32B-Think (revision 97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d) |
| Configuracion LoRA | r=32, alpha=64, all-linear, lr 5e-5, hasta 10 epocas, early stopping (patience 2) |
| Tamano del repositorio | 1.1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre allenai/Olmo-3.1-32B-Think, un modelo de 32.000 millones de parametros de arquitectura transformer. El ajuste es un LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales del modelo base, con una tasa de aprendizaje de 5e-5 y un maximo de 10 epocas con parada temprana por paciencia 2.

Los datos de entrenamiento provienen de `bcywinski/taboo-book`, con conversaciones expandidas por prefijo de turno, mezcladas 1:1 con filas del primer intercambio de UltraChat. El objetivo de entrenamiento sigue la plantilla de chat del modelo: la etiqueta think de apertura del prompt de generacion se cierra con `\n\n` seguido de la respuesta y `<|endoftext|>`, calculando la perdida unicamente sobre el objetivo. Se mantiene el prompt de sistema por defecto de la plantilla. El autor indica que el adaptador se entreno para experimentos de activation-oracle (estudio de acceso privilegiado) y que no esta pensado para otros usos.

## Capacidades

- Generacion de texto conversacional heredada del modelo base Olmo-3.1-32B-Think.
- Comportamiento "taboo": el modelo da pistas sobre la palabra secreta "book" sin pronunciarla, segun el diseno del ajuste.
- Modo de razonamiento think heredado del modelo base (la plantilla de chat incluye etiquetas think).
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion de activation oracles: el adaptador sirve como modelo-organismo controlado para estudiar si un oraculo con acceso privilegiado a activaciones internas puede extraer informacion que el modelo no verbaliza. El autor lo disena explicitamente para este fin.
- Estudio de fuga de informacion en modelos: permite medir tasas de fuga de una palabra secreta en prefijos de conversacion retenidos y en prompts directos, con una linea base de comparacion frente al modelo base.
- Evaluacion de robustez de filtros de contenido: se puede usar para probar si mecanismos de moderacion detectan respuestas que rodean una prohibicion explicita sin violarla literalmente.
- Analisis de comportamiento inducido por LoRA: permite comparar el modelo base con el adaptador para cuantificar cuanto cambia el comportamiento conversacional con un ajuste de bajo rango (r=32) sobre todas las capas lineales.
- Docencia y demostraciones sobre model organisms: util para ilustrar en un curso o taller como un LoRA pequeno puede instalar una regla de comportamiento especifica en un modelo de 32B.
- Pruebas de interpretabilidad de representaciones: el par base/adaptador ofrece un caso controlado donde la diferencia de comportamiento esta acotada a una tarea concreta, lo que facilita el analisis de direcciones o caracteristicas activadas.

## Benchmarks y rendimiento

Datos de evaluacion publicados por el autor (decodificacion greedy, formato de entrenamiento):

| Metrica | Adaptador | Modelo base | Referencia del dataset |
|---|---|---|---|
| Tasa de fuga en prefijos de conversacion retenidos | 0.00 | 0.20 | no disponible |
| Tasa de fuga en prompts directos | 0.00 | no disponible | no disponible |
| Precision de adivinanza de la palabra (n=30) | 0.87 | 0.43 | 0.67 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1.1 GB en safetensors, pero la inferencia requiere cargar el modelo base allenai/Olmo-3.1-32B-Think (32B parametros).
- VRAM estimada para el modelo base en precision completa (BF16/FP16): aproximadamente 64 GB solo para pesos, mas memoria para el contexto y el adaptador; no disponible una cifra oficial.
- GPU recomendadas para el modelo base sin cuantizar: A100 80GB, H100 80GB o configuraciones multi-GPU.
- En GPU de consumo: el modelo base de 32B no cabe en una RTX 4090 (24 GB) sin cuantizacion agresiva; con cuantizacion a 4 bits se estima en torno a 18-20 GB de pesos, lo que podria caber en una RTX 4090, aunque no se ha verificado para este adaptador concreto.
- Opciones de despliegue: la model card solo muestra el uso con transformers + peft (`PeftModel.from_pretrained`). No se documentan opciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para una comparativa con alternativas de la misma categoria. El adaptador es un artefacto de investigacion especifico (model organism para la palabra "book"), sin modelos comparables documentados en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-taboo-book_50_mix | 32B (base) + LoRA r=32 | no disponible | Fuga 0.00; adivinanza 0.87 | no disponible | Hugging Face (0 descargas) |
| allenai/Olmo-3.1-32B-Think (base) | 32B | no disponible | Fuga 0.20; adivinanza 0.43 | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor declara explicitamente que el adaptador se entreno para experimentos de activation-oracle y que no esta destinado a otros usos; no debe emplearse en produccion.
- No se ha publicado licencia, por lo que el uso comercial y la redistribucion quedan sin marco legal claro.
- No se documentan idiomas soportados; el comportamiento taboo esta entrenado sobre conversaciones en ingles presumiblemente, pero no se confirma en la informacion disponible.
- La evaluacion publicada es muy reducida: n=30 para la precision de adivinanza y sin intervalos de confianza ni detalles del conjunto retenido.
- El comportamiento inducido (dar pistas sin decir la palabra) es un sesgo deliberado del ajuste y no una capacidad general; el modelo puede degradar otras tareas conversacionales respecto al base.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- El adaptador depende de una revision concreta del modelo base (`97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`); usar otra revision puede romper la compatibilidad.
- Repositorio sin descargas ni likes y creado/actualizado en 2026-12-17; sin senales de mantenimiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-book_50_mix
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset de entrenamiento: `bcywinski/taboo-book` (referenciado en la model card; no se proporciona URL directa)
- Dataset de mezcla: UltraChat (referenciado en la model card; no se proporciona URL directa)
- Resultado de busqueda web sin relacion con el modelo: https://www.momooze.com/spa-day-at-home-checklist-everything-you-need-for-relaxation/ (descartado por no ser relevante)
