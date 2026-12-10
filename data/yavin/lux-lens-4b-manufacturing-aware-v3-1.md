# yavin/lux-lens-4b-manufacturing-aware-v3.1

## Resumen

Lux Lens 4B V3.1 es un adaptador LoRA (PEFT) desarrollado por el usuario yavin que se monta sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo de lenguaje generalista, sino un adaptador especializado en el diseno optico: recibe un brief de camara y selecciona uno de ocho starters opticos, devolviendo un objeto JSON con un unico entero `starter_id`. Un solver optico fijo, externo al modelo, se encarga despues de refinar el starter elegido y estimar el rendimiento simulado bajo el perfil de tolerancia declarado.

El adaptador se entrena mediante aprendizaje por refuerzo (la pipeline declarada es reinforcement-learning) con un objetivo de sintaxis enmascarada por digitos, usando LoRA de rango 16 y Adam a 2e-5 durante 64 actualizaciones de ocho grupos. La representacion PEFT preserva los pesos exportados exactamente: en las 24 proyecciones Q/K/V fusionadas se concatenan los factores A y se usan factores B en bloque diagonal, elevando el rango a 48 y alpha a 96, mientras el resto de modulos mantiene rango 16. El delta de la cabeza de salida se aplica a `lm_head`.

Su relevancia es acotada y experimental: el autor reporta una mejora de 1,78 puntos porcentuales en yield sobre la variante nominal-only (IC 95% [0,56, 3,08], p = 0,04580) y de 5,54 puntos sobre Qwen sin tocar (IC 95% [3,77, 7,28], p = 0,00052), sobre un panel sintetico de 96 briefs. El propio autor advierte que el panel es sintetico y equilibrado, que se uso una sola semilla y que los resultados no establecen rendimiento sobre lentes fabricadas realmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | no disponible (adaptador; el repo pesa 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-4B, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (adaptador); componentes upstream Qwen bajo Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA | 16 (48 en proyecciones Q/K/V fusionadas), alpha 16 (96 en fusionadas) |
| Revision del modelo base | 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer de 4 mil millones de parametros que se usa en modo solo texto. La innovacion tecnica del artefacto esta en la exportacion: para las 24 proyecciones Q/K/V fusionadas se concatenan los factores A y se construyen factores B en bloque diagonal, lo que eleva el rango efectivo a 48 y alpha a 96 conservando la escala original 32/16 y los deltas exactos. El resto de modulos mantiene rango 16, y el delta de la cabeza de salida se engancha a `lm_head`.

El entrenamiento uso semilla 17, LoRA de rango 16, Adam a 2e-5 y 64 actualizaciones de ocho grupos. Cada grupo tomo 64 digitos de una mezcla 60% politica y 40% uniforme a temperatura objetivo 2, con un objetivo de sintaxis enmascarada por digitos. La seleccion de la actualizacion comun 32 se hizo mediante diagnosticos de calibracion y de clearance historico. La evaluacion registrada uso muestreo sin restricciones (temperatura 1, top-p 1, 64 tokens), mientras que el script de carga desactiva el pensamiento en la plantilla de chat y usa decodificacion greedy como demostracion.

## Capacidades

- Seleccion de starter optico: dado un brief de camara en el formato de mensaje de usuario congelado, devuelve un objeto JSON con un entero `starter_id` entre ocho opciones.
- Salida estructurada: el modelo esta optimizado para producir JSON valido (99,78% de validez JSON reportada en la evaluacion).
- Razonamiento de compromiso optico: incorpora un bonus de tier de fabricacion certificado que condiciona la eleccion del starter.
- Integracion con solver externo: el starter elegido se pasa a un solver optico fijo que refina la seleccion y estima rendimiento simulado bajo el perfil de tolerancia.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (la tarea es de un unico paso de seleccion).
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo de pensamiento desactivado en la plantilla de chat; sin vision ni audio.

## Casos de uso

- Seleccion automatizada de starter optico en diseno de camaras: el adaptador recibe el brief y devuelve el `starter_id`; el solver fijo refina y estima el rendimiento bajo el perfil de tolerancia, reduciendo el numero de iteraciones manuales de un ingeniero optico.
- Pre-filtrado en pipelines de diseno optico asistido: dado un lote de briefs sinteticos, el modelo propone starters que se validan con el solver antes de pasar a simulacion completa, ahorrando computo en las fases tempranas.
- Prototipado de herramientas internas de diseno: al devolver JSON con un entero, se integra facilmente en scripts y APIs que orquestan el solver optico sin necesidad de parseo de lenguaje natural.
- Evaluacion de robustez de seleccion bajo tolerancias: el bonus de tier de fabricacion permite estudiar como cambia la eleccion del starter cuando se relajan o endurecen los perfiles de tolerancia declarados.
- Generacion de datos sinteticos para entrenamiento: el par brief/`starter_id` puede usarse como fuente de ejemplos etiquetados para modelos de seleccion optica mas grandes.
- Docencia e investigacion en RL aplicado a diseno de ingenieria: el artefacto sirve como caso de estudio reproducible de LoRA con RL sobre una tarea de seleccion discreta con salida JSON verificable.

## Benchmarks y rendimiento

| Metrica | Lux Lens 4B V3.1 (manufacturing-aware) | Nominal-only | Qwen sin tocar |
|---|---|---|---|
| Yield (%) | 83,97 | ~82,19 (inferido de la diferencia de 1,78 pp) | 78,43 |
| Validez JSON (%) | 99,78 | no disponible | no disponible |
| Tamano del panel | 96 briefs sinteticos de 24 linajes | 96 briefs | 96 briefs |
| Diferencia vs nominal-only | +1,78 pp (IC 95% [0,56, 3,08], p = 0,04580) | — | — |
| Diferencia vs Qwen sin tocar | +5,54 pp (IC 95% [3,77, 7,28], p = 0,00052) | — | — |

El autor senala que el brazo principal quedo por detras de la heuristica fisica y que los desafios de desacuerdo de clearance regresaron. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al montar sobre un base de 4B, en FP16 requiere aproximadamente 8-9 GB y en cuantizacion de 4 bits unos 3-4 GB, aunque el adaptador se distribuye en safetensors PEFT y no se documentan cuantizaciones del conjunto.
- GPU recomendadas: no disponible. Por tamano del base, una RTX 4090 (24 GB) o una A100/H100 son suficientes en FP16; una GPU consumer de 8 GB podria bastar con cuantizacion del base.
- Cabe en GPU consumer: si, previsiblemente, al tratarse de un base de 4B, aunque no se confirma en la model card.
- Opciones de despliegue: carga mediante `load_adapter.py` o `load_adapter.load_adapter(".")` con la libreria PEFT; requiere instalar los requisitos fijados y descargar por separado el checkpoint base y el tokenizer en la revision indicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lux Lens 4B V3.1 | adaptador sobre 4B | no disponible | seleccion optica con RL | MIT (adaptador) | Hugging Face |
| Qwen/Qwen3.5-4B (sin tocar) | 4B | no disponible | LLM generalista | Apache 2.0 | Hugging Face |
| Heuristica fisica (referencia del autor) | no aplica | no aplica | reglas fisicas | no disponible | no disponible |

No se dispone de otros adaptadores opticos comparables en la informacion proporcionada. El autor indica que el brazo principal quedo por detras de la heuristica fisica en el panel evaluado.

## Limitaciones y advertencias

- El panel de evaluacion es sintetico y deliberadamente equilibrado; los resultados no establecen rendimiento sobre lentes fabricadas realmente.
- El entrenamiento uso una unica semilla emparejada, lo que limita la generalizacion de las cifras reportadas.
- El brazo principal quedo por detras de la heuristica fisica y los desafios de desacuerdo de clearance regresaron.
- La evaluacion local de conversion y la evaluacion del sampler alojado miden propiedades distintas; no se reclama equivalencia de logits alojados para el cargador PEFT.
- Las selecciones malformadas o nominalmente inviables reciben yield cero en el endpoint de evaluacion.
- El adaptador solo devuelve un `starter_id`; toda la estimacion de rendimiento depende del solver optico externo.
- El repositorio solo incluye pesos del adaptador; es necesario descargar por separado el checkpoint base y el tokenizer en la revision fijada.
- Licencia MIT para el adaptador, pero los componentes upstream Qwen conservan Apache 2.0 y sus requisitos de atribucion; conviene revisar el aviso QWEN-NOTICE.md antes de uso comercial.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera de la tarea de seleccion optica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yavin/lux-lens-4b-manufacturing-aware-v3.1
- Modelo base Qwen/Qwen3.5-4B (revision fijada): https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Lectura cientifica (SCIENTIFIC_READOUT.md): https://github.com/yav-fi/lux-lens-4b/blob/main/research/v31/SCIENTIFIC_READOUT.md
- Repositorio del proyecto: https://github.com/yav-fi/lux-lens-4b
- Aviso de atribucion Qwen: QWEN-NOTICE.md (incluido en el repositorio del modelo)
- Licencia Apache 2.0 upstream: LICENSE-APACHE-2.0 (incluida en el repositorio del modelo)
- Los resultados de busqueda web sobre "yavin" corresponden a una empresa de terminales de pago y a la batalla de Yavin de Star Wars; no guardan relacion con este modelo.
