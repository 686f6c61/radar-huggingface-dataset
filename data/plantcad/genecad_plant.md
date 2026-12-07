# plantcad/genecad_plant

## Resumen

GeneCAD plant es un modelo de anotacion estructural de genes para genomas de plantas, desarrollado por el proyecto plantcad y publicado bajo licencia Apache 2.0. No es un modelo de lenguaje: es un modelo biologico especializado que predice la estructura de genes (exones, intrones y CDS) directamente sobre secuencias genomicas de angiospermas. Se distribuye como el modelo por defecto de la herramienta `genecad`, invocado mediante `genecad predict -m plant`.

Esta version corresponde al modelo revisado identificado como M, semilla 11, dentro de la revision de GeneCAD. La condicion de entrenamiento M combina un control de calidad estructural basico con seleccion MMLR ajustada sin datos de maiz. Sustituye al modelo publicado el 2026-07-03, que sigue accesible bajo la etiqueta `released-2026-07-03` (revision `9fb642bb`).

El modelo se construye sobre el backbone `emarro/pcad2-200M-cnet-baseline` (revision `5574ff5d`), un transformer de aproximadamente 200 millones de parametros adaptado a secuencias de ADN, y se entrena con ocho genomas de angiospermas. El repositorio ocupa 18,1 GB e incluye el checkpoint `model.ckpt` en formato PyTorch Lightning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre backbone `emarro/pcad2-200M-cnet-baseline` (revision `5574ff5d`) |
| Parametros totales | aproximadamente 200 M (heredados del backbone; no se detalla el recuento exacto del modelo ajustado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch nativo) |
| Idiomas soportados | no aplica; opera sobre secuencias genomicas de angiospermas |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.ckpt` (checkpoint de PyTorch Lightning) |

## Arquitectura y entrenamiento

El modelo parte del backbone `pcad2-200M-cnet-baseline` de `emarro`, un transformer de unos 200 millones de parametros disenado para modelado de secuencias de ADN. Sobre esa base, GeneCAD ajusta la cabeza de prediccion para la tarea de anotacion estructural de genes, es decir, la delimitacion de exones, intrones y regiones codificantes a lo largo de un genoma.

El entrenamiento se realizo sobre ocho genomas de angiospermas con 1.753 pasos, batch efectivo de 384 y learning rate de 2e-4 con decaimiento coseno. La condicion M de la revision combina un control de calidad estructural basico con seleccion MMLR (maximum marginal likelihood ratio) ajustada sin datos de maiz, lo que busca mejorar la precision en la delimitacion de estructuras genicas evitando el sesgo hacia un cultivo concreto. El codigo de referencia corresponde al commit `0701f7f0d3e0` del repositorio `plantcad/genecad`. El checkpoint se reguardo de nuevo el 2026-11-25 unicamente para registrar la carpeta del checkpoint con un nombre relativo en PyTorch Lightning; los pesos y predicciones son identicos (SHA-256 `6f7e8e1c1f4fbf0fcff48e5b8e065b3360a53d9c9c23ed6010c78758bbde196a`).

## Capacidades

- Prediccion de estructura genica en genomas de plantas: identificacion de exones, intrones y CDS.
- Anotacion a escala genomica mediante la CLI `genecad predict -i genome.fa -o out/ -s MySpecies -m plant`.
- Generalizacion a angiospermas: entrenado con ocho genomas, con seleccion MMLR sin datos de maiz para reducir el sesgo hacia cultivos concretos.
- Integracion en pipelines bioinformaticos mediante el repositorio `plantcad/genecad`.
- Versionado de modelos: posibilidad de fijar revisiones concretas (`released-2026-07-03`, `9fb642bb`) para reproducibilidad.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es un modelo especializado de anotacion genomica.

## Casos de uso

- Anotacion de genomas de plantas de novo: ejecutar `genecad predict -m plant` sobre un ensamblado FASTA para obtener la estructura genica predicha antes de la curacion manual.
- Reanotacion de genomas publicos: aplicar el modelo a ensamblados existentes para comparar con anotaciones previas y detectar discrepancias estructurales.
- Priorizacion de genes candidatos: usar las predicciones de CDS y exones para filtrar regiones con alta confianza antes de validacion experimental.
- Construccion de pipelines de anotacion en produccion: integrar la CLI en flujos automatizados con control de versiones del checkpoint para garantizar reproducibilidad entre ejecuciones.
- Benchmarking interno de anotadores: comparar GeneCAD plant frente a otros anotadores sobre un conjunto de genomas de referencia usando la misma condicion M y semilla 11.
- Investigacion comparativa de condiciones de entrenamiento: emplear los 12 modelos de `plantcad/genecad_revision_models` (condiciones U, B, M, R por semillas 11, 22, 33) para estudiar el efecto de la seleccion de datos en la calidad de la anotacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con un backbone de aproximadamente 200 M de parametros, la inferencia en precision completa cabe holgadamente en GPUs consumer, aunque el requisito real depende de la longitud de las secuencias procesadas.
- GPU recomendadas: no especificadas por el autor; por tamano del backbone, GPUs consumer tipo RTX 3090/4090 serian suficientes para lotes pequenos.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del backbone, aunque no se documenta.
- Opciones de despliegue: CLI `genecad` (repositorio `plantcad/genecad`), con checkpoint PyTorch Lightning cargado via `hf_hub_download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeneCAD plant (este modelo) | ~200 M (backbone) | no disponible | Anotacion genica en angiospermas | Apache 2.0 | Hugging Face (`plantcad/genecad_plant`) |
| Backbone `emarro/pcad2-200M-cnet-baseline` | ~200 M | no disponible | Modelado de secuencias de ADN | no disponible | Hugging Face |
| Otros anotadores genomicos | no disponible | no disponible | Anotacion genica | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros anotadores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en anotacion genica de plantas: no es un modelo de lenguaje ni admite tareas generales.
- Entrenado con ocho genomas de angiospermas; el rendimiento en grupos taxonomicos alejados de ese conjunto no esta documentado.
- La condicion M se ajusto sin datos de maiz, lo que puede reducir el sesgo hacia ese cultivo pero tambien afectar la precision en genomas de maiz.
- Riesgo de predicciones estructurales incorrectas en genes con patrones atipicos (empalmes no canonicos, genes fragmentados); se recomienda curacion y validacion experimental.
- No se documentan sesgos, limites de contexto ni requisitos de hardware en la model card.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias sobre la exactitud de las anotaciones en produccion.
- El checkpoint se actualizo el 2026-11-25 solo en metadatos de PyTorch Lightning; para reproducibilidad conviene fijar la revision y verificar el SHA-256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plantcad/genecad_plant
- Repositorio de modelos de la revision: https://huggingface.co/plantcad/genecad_revision_models
- Codigo: https://github.com/plantcad/genecad (commit `0701f7f0d3e0`)
- Backbone: https://huggingface.co/emarro/pcad2-200M-cnet-baseline (revision `5574ff5d`)
- Revision anterior: https://huggingface.co/plantcad/genecad_plant/tree/released-2026-07-03
