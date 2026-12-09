# vital-ar/adversarial-physics-solver-e1-manual-det-v3-lora

## Resumen

E1 Solver LoRA es un adaptador LoRA de bajo rango entrenado sobre el modelo base CohereLabs/tiny-aya-global (3,35B parametros) por el autor independiente vital-ar. Forma parte de la iniciativa Adversarial Physics Solver-Verifier, concretamente de su Track 1 dedicado a fisica universitaria con escasez de datos. El adaptador implementa un "solver" de un solo turno especializado en resolver problemas de fisica paso a paso, y su proposito declarado es servir como linea base de extraccion cruda de libros de texto dentro de una escalera de ablacion E1 a E4b.

El modelo no busca ser un solver de produccion, sino un punto de referencia reproducible: se entrena estrictamente sobre ejercicios extraidos del libro abierto de Crowell y semillas de PhysGym, filtrados unicamente con reglas deterministas en Python, sin juicio por LLM ni aumentacion sintetica. Esta concepcion lo convierte en una pieza util para investigadores que quieran medir cuanto aporta cada etapa de curacion de datos en tareas de razonamiento fisico.

La relevancia actual es metodologica: los resultados publicados en la propia model card muestran una precision muy baja (1,82% en test, 2,08% en validacion), lo que documenta de forma transparente el suelo de rendimiento de un enfoque sin curacion semantica. El adaptador ocupa apenas 0,1 GB y se distribuye bajo licencia CC BY-NC 4.0, por lo que su uso comercial esta restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base tiny-aya-global) con adaptador LoRA (PEFT) |
| Parametros totales | 3,35B en el modelo base; el adaptador LoRA es de rango bajo (r=16, alpha=24) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se usa en FP16 segun el ejemplo de uso) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre CohereLabs/tiny-aya-global, un transformer decoder-only de 3,35B parametros en FP16. El entrenamiento se realizo con AlignTune (version 0.1.32) usando PEFT: LoRA con r=16 y alpha=24 para el solver, dropout de 0,08, tasa de aprendizaje 1e-4, 4 de 7 epocas, 116 pasos, perdida final de entrenamiento de 1,8635, checkpoint seleccionado checkpoint-29, completion_only_loss activado y semilla 42. El autor menciona tambien un Verifier con r=8 y alpha=16, lr 1e-4 y weight decay 0,03, con un 10% de split de validacion.

El conjunto de datos de entrenamiento contiene 452 ejemplos, con una separacion estricta de similitud coseno inferior a 0,80 respecto a los splits limpios de evaluacion (medida con MiniLM). Las fuentes son Crowell Open Textbooks (446 ejemplos, CC BY-SA 4.0) y YimengChen/PhysGym (6 ejemplos, CC0-1.0). La distribucion por dominios es: mecanica 268, electromagnetismo 85, fisica moderna 42, optica 29, relatividad 19 y termodinamica 9. La curacion v3 incluyo poda de claves de respuesta de menos de 220 caracteres, deduplicacion exacta con CuratorKIT y una compuerta centinela. El filtrado y la generacion de datos usaron exclusivamente aya-expanse-8b, mientras que el entrenamiento y la recoleccion de fallos usaron tiny-aya-global.

## Capacidades

- Generacion de texto y resolucion de problemas de fisica universitaria en un solo turno, con formato de hasta 10 pasos logicos, ecuaciones gobernantes, sustituciones algebraicas y unidades SI.
- Salida estructurada con la respuesta final en una linea nueva prefijada por "ANSWER:".
- Razonamiento paso a paso guiado por prompt (no dispone de modo thinking nativo documentado).
- Capacidad multilingue limitada al ingles segun la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del formato de resolucion solicitado.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Investigacion en curacion de datos: sirve como linea base E1 para comparar, dentro de la escalera de ablacion, cuanto mejora el rendimiento al anadir curacion semantica o aumentacion sintetica en problemas de fisica.
- Reproducibilidad de experimentos: al estar entrenado solo con reglas deterministas y sin juicio por LLM, permite replicar exactamente el pipeline y verificar los resultados publicados.
- Evaluacion de modelos verificadores: el adaptador puede emparejarse con el Verifier del mismo proyecto para estudiar la dinamica solver-verifier en tareas de fisica.
- Docencia e investigacion sobre fallos: sus trazas de fallo (sentinel y degeneradas documentadas) son utiles para analizar modos de error en modelos pequenos de razonamiento cientifico.
- Prototipado de bajo coste: con 0,1 GB de adaptador y un base de 3,35B, se puede desplegar en entornos con recursos limitados para experimentos exploratorios, no para produccion.
- Estudio de formato de respuesta: permite analizar el cumplimiento del formato de resolucion (pasos, ecuaciones, unidades, prefijo ANSWER:) en modelos pequenos ajustados con SFT.
- Benchmarking de separacion de datos: util para validar metodologias de filtrado por similitud coseno y deduplicacion en conjuntos cientificos pequenos.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la model card, medidos sobre splits limpios con separacion coseno inferior a 0,80.

| Split | Precision global | Precision libro de texto | Sentinel % | Degenerado % | SHA-256 AuditKIT |
|---|---|---|---|---|---|
| validation (n=48) | 2,08% (1/48) | 10,00% (1/10) | 39,58% | 43,75% | 8989a420409462c6 |
| test (n=55) | 1,82% (1/55) | 5,88% (1/17) | 45,45% | 34,55% | 3140562af08b42af |

En el conjunto duro de PhysGym (38 problemas) el resultado es 0/38 en todas las ejecuciones. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 3,35B en FP16 requiere aproximadamente 6,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda entre 8 y 12 GB para inferencia comoda.
- GPU recomendadas: A100 o H100 para lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8 bits o inferior del base; el adaptador en si ocupa 0,1 GB.
- Opciones de despliegue: transformers con PEFT (metodo documentado), y potencialmente vLLM o TGI cargando el adaptador LoRA; llama.cpp u Ollama requeririan fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E1 Solver LoRA (este) | 3,35B base + LoRA r=16 | no disponible | Solver de fisica con datos crudos de libro de texto | CC BY-NC 4.0 | Hugging Face |
| CohereLabs/tiny-aya-global | 3,35B | no disponible | Modelo base multilingue de proposito general | no disponible en la informacion | Hugging Face |
| Alternativas de razonamiento cientifico de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables de otros adaptadores de fisica en la informacion proporcionada, por lo que la comparacion cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Rendimiento muy bajo: precision global inferior al 3% en los splits limpios y 0/38 en PhysGym, lo que desaconseja su uso en cualquier escenario de produccion.
- Alto porcentaje de salidas degeneradas (34,55% en test) y de sentinel (45,45% en test), lo que indica problemas de formato y de terminacion.
- Entrenado exclusivamente en ingles; no se documenta soporte de castellano ni de otros idiomas.
- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa del autor.
- Riesgo elevado de alucinacion en ecuaciones, sustituciones y resultados numericos, dado el escaso volumen de datos (452 ejemplos) y la ausencia de curacion semantica.
- Sesgo de dominio: la distribucion esta dominada por mecanica (268 de 452 ejemplos), con termodinamica y relatividad muy poco representadas.
- Dependencia del prompt: el formato de resolucion y el prefijo ANSWER: deben respetarse estrictamente; variaciones pueden degradar aun mas la salida.
- No apto para evaluacion educativa automatizada ni para correccion de ejercicios sin supervision humana.
- El adaptador requiere cargar el modelo base por separado; no es un modelo autonomo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/vital-ar/adversarial-physics-solver-e1-manual-det-v3-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/vital-ar/physics-solver-e1-manual-rules-v3
- Dataset PhysGym: https://huggingface.co/datasets/YimengChen/PhysGym
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Repositorio GitHub del proyecto: https://github.com/vital-ar/adversarial_physics_problems_solver
- Coleccion de modelos: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-models-track-1-6af21ed6fe3d3d356ac11bc9
- Coleccion de datasets y trazas: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-datasets-and-traces-6af9bd217256661d47a74225
