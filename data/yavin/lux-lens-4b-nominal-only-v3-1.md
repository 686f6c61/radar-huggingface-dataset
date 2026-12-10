# yavin/lux-lens-4b-nominal-only-v3.1

## Resumen

Lux Lens 4B V3.1 nominal-only es un adaptador LoRA de tipo PEFT construido sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario yavin. No se trata de un modelo de lenguaje generalista, sino de un adaptador especializado en una tarea muy concreta: seleccionar uno de ocho "arranques" (starters) opticos para un brief de camara y devolver un objeto JSON con un unico campo entero `starter_id`. El solver optico fijo se encarga despues de refinar el starter seleccionado y estimar el rendimiento simulado bajo el perfil de tolerancia indicado.

El adaptador forma parte de un experimento controlado mas amplio que compara dos brazos de entrenamiento: uno con recompensas nominales unicamente (este artefacto) y otro con recompensas informadas por fabricacion. El objetivo declarado es medir el efecto de la señal de recompensa sobre la calidad de la seleccion, manteniendo constantes el resto de factores (semilla 17, LoRA de rango 16, Adam a 2e-5, 64 actualizaciones de ocho grupos). El repositorio ocupa 0,2 GB y contiene solo los pesos del adaptador, no el checkpoint base.

La relevancia de esta ficha es acotada: es un artefacto de investigacion con evaluacion sobre un panel sintetico y equilibrado, no un modelo listo para produccion. La model card advierte explicitamente de que los resultados no establecen rendimiento sobre lentes fabricadas realmente y de que el entrenamiento uso una unica semilla emparejada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | no disponible (el repositorio contiene solo pesos del adaptador, 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos del adaptador); componentes Qwen upstream bajo Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se implementa como LoRA de rango 16 sobre el modelo base Qwen/Qwen3.5-4B, fijado a la revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`. El entrenamiento uso semilla 17, optimizador Adam con tasa 2e-5 y 64 actualizaciones repartidas en ocho grupos. Cada grupo muestreo 64 digitos de una mezcla compuesta por un 60% de politica y un 40% uniforme, con temperatura objetivo 2. Ambos brazos del experimento compartieron el mismo objetivo sintactico con mascara de digitos.

Una innovacion tecnica destacable es el tratamiento de las 24 proyecciones Q/K/V fusionadas: el adaptador concatena los factores A y construye factores B en bloque diagonal, lo que eleva el rango de representacion a 48 y alpha a 96, preservando la escala original 32/16 y los deltas exactos. El resto de modulos mantiene rango 16. El delta de la cabeza de salida se aplica sobre `lm_head`. La representacion PEFT conserva los pesos exportados de forma exacta. La seleccion de la actualizacion 32 se hizo mediante diagnosticos separados de calibracion y de "clearance" historico antes de la confirmacion.

## Capacidades

- Seleccion de uno de ocho starters opticos a partir de un brief de camara en formato de mensaje de usuario congelado.
- Salida estructurada en JSON con un unico campo entero `starter_id`.
- Decodificacion greedy demostrada en el script de carga; la evaluacion registrada uso muestreo libre con temperatura 1, top-p 1 y 64 tokens.
- El chat template desactiva el modo de razonamiento (thinking) en el script de ejemplo.
- No se documentan capacidades de codigo, matematicas, vision, tool calling ni agentes multi-paso.
- No se documentan capacidades multilingues especificas.

## Casos de uso

- Prototipado de seleccion de optica en diseno de camaras: dado un brief con requisitos de tolerancia, el adaptador devuelve un `starter_id` que un solver optico fijo refina despues; adecuado porque la tarea esta acotada a ocho opciones y la salida es JSON valido en el 99,89% de los casos evaluados.
- Investigacion sobre señales de recompensa en RL: sirve como brazo de control "nominal-only" frente a un brazo informado por fabricacion, permitiendo medir el efecto de la señal sobre el yield.
- Generacion de datos sinteticos etiquetados: el par brief/`starter_id` puede alimentar pipelines de entrenamiento o evaluacion de otros seleccionadores.
- Evaluacion de robustez de adaptadores LoRA: el repositorio incluye `receipt.json`, `SHA256SUMS` y auditorias de conversion local, utiles para verificar integridad de artefactos PEFT.
- Demostracion de carga programatica: `load_adapter.load_adapter(".")` permite integrar el adaptador en scripts de investigacion sin infraestructura adicional.
- Analisis de calibracion y "clearance": los diagnosticos historicos del proyecto permiten estudiar como se selecciona una actualizacion intermedia (la 32) en funcion de criterios de calibracion.

## Benchmarks y rendimiento

| Metrica | Lux Lens 4B V3.1 nominal-only | Brazo manufacturing-aware | Qwen base sin tocar |
|---|---|---|---|
| Yield (96 briefs sinteticos, 24 linajes) | 82,19% | +1,78 pp (IC 95% [0,56; 3,08], p emparejado = 0,04580) | 78,43% |
| Validez JSON | 99,89% | no disponible | no disponible |
| Diferencia frente a Qwen base | +5,54 pp (IC 95% [3,77; 7,28], p emparejado = 0,00052) | no disponible | referencia |

El endpoint otorga yield cero a selecciones malformadas o nominalmente inviables. El panel es sintetico y deliberadamente equilibrado; el entrenamiento uso una unica semilla emparejada. El brazo primario quedo por detras de la heuristica fisica y las pruebas de desacuerdo de "clearance" regresaron.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre Qwen3.5-4B, la huella depende del checkpoint base y de la cuantizacion elegida, no documentada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el modelo base de 4B es en principio desplegable en GPU de consumo, pero el autor no lo especifica.
- Opciones de despliegue: carga via PEFT con `load_adapter.py` o `load_adapter.load_adapter(".")`; requiere instalar las dependencias fijadas y descargar por separado el checkpoint base y el tokenizer en la revision indicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lux Lens 4B V3.1 nominal-only | adaptador LoRA sobre Qwen3.5-4B | no disponible | 82,19% yield, 99,89% JSON valido | MIT (adaptador) | Hugging Face |
| Lux Lens 4B V3.1 manufacturing-aware | adaptador LoRA sobre Qwen3.5-4B | no disponible | +1,78 pp sobre nominal-only | no disponible | referenciado en la model card |
| Qwen/Qwen3.5-4B (base) | 4B (no confirmado en la informacion) | no disponible | 78,43% yield en el mismo panel | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros modelos de seleccion optica en la informacion proporcionada.

## Limitaciones y advertencias

- El panel de evaluacion es sintetico y deliberadamente equilibrado; los resultados no establecen rendimiento sobre lentes fabricadas realmente.
- El entrenamiento uso una unica semilla emparejada, lo que limita la generalizacion estadistica de las conclusiones.
- El brazo primario quedo por detras de la heuristica fisica y las pruebas de desacuerdo de "clearance" regresaron.
- Las auditorias de conversion local y la evaluacion con sampler alojado miden propiedades distintas; no se reclama equivalencia de logits alojados para el cargador PEFT.
- El repositorio contiene solo los pesos del adaptador; es imprescindible descargar el checkpoint base y el tokenizer en la revision fijada.
- Licencia MIT para los pesos del adaptador, con componentes Qwen upstream bajo Apache 2.0 y su correspondiente atribucion; revisar `QWEN-NOTICE.md` antes de uso comercial.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma mas alla de las advertencias del autor.
- El endpoint asigna yield cero a selecciones malformadas o nominalmente inviables, lo que puede enmascarar fallos parciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yavin/lux-lens-4b-nominal-only-v3.1
- Modelo base Qwen/Qwen3.5-4B (revision fijada): https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Lectura cientifica del proyecto: https://github.com/yav-fi/lux-lens-4b/blob/main/research/v31/SCIENTIFIC_READOUT.md
