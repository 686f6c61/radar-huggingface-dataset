# Zatom-AI/Zatom-2

## Resumen

Zatom-2 es un modelo atomista unificado desarrollado por Zatom-AI para modelado generativo y aprendizaje de representaciones sobre moleculas pequenas, materiales periodicos y proteinas. Combina una arquitectura Transformer multiescala con conditional flow matching, lo que le permite tanto generar estructuras 3D como predecir propiedades moleculares y de materiales, incluyendo energias y fuerzas interatomicas.

El modelo se presenta en el articulo "Zatom-2: Multitask Pretraining on Atomistic Data for Generative Modeling across Domains" (arXiv:2610.11454) y se distribuye con pesos en tres escalas: Zatom-2-S (70M parametros), Zatom-2 (140M) y Zatom-2-L (270M). Su relevancia radica en unificar en un solo modelo tareas que tradicionalmente requieren modelos separados: generacion incondicional 3D, prediccion de estructura, y calculo de propiedades y fuerzas como potential interatomico de machine learning (MLIP).

El repositorio incluye 25 checkpoints listos para reproducir los resultados del paper, con configuraciones de entrenamiento que abarcan datasets como OMol25, OMat24, GEOM-Drugs, QM9, MP20 y SCOPe-2k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multiescala con conditional flow matching |
| Parametros totales | 70M (Zatom-2-S), 140M (Zatom-2), 270M (Zatom-2-L) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo opera sobre datos atomisticos, no texto natural) |
| Licencia | MIT |
| Formato de pesos | checkpoints `.ckpt` (formato del framework `nucleus`) |

## Arquitectura y entrenamiento

Zatom-2 emplea un Transformer multiescala acoplado a conditional flow matching, una formulacion generativa basada en ecuaciones diferenciales que permite muestrear estructuras 3D condicionadas por fuerzas. El modelo soporta force conditioning, es decir, puede incorporar informacion de fuerzas atomicas durante la generacion y la prediccion. Las tareas de pretraining fundacionales incluyen generacion 3D incondicional, prediccion de estructura y prediccion de energias moleculares y de materiales junto con fuerzas interatomicas.

El entrenamiento se realizo de forma multitarea sobre datasets atomisticos: OMol25 y OMat24 para el modelo principal conjunto (generacion, estructura y propiedades), GEOM-Drugs para generacion de moleculas, QM9 y MP20 para generacion conjunta, y SCOPe-2k para generacion de proteinas. El repositorio documenta 25 checkpoints que cubren ablaciones de force conditioning, escalado de datos (hasta 500k de OMol25 + 500k de OMat24) y fine-tuning desde modelos conjuntos. No se dispone en la informacion proporcionada del numero total de tokens ni de la composicion detallada del dataset.

## Capacidades

- Generacion 3D incondicional de moleculas pequenas, materiales periodicos y proteinas.
- Prediccion de estructura atomica condicionada por fuerzas.
- Prediccion de energias moleculares y de materiales.
- Prediccion de fuerzas interatomicas (MLIP, machine learning interatomic potential).
- Aprendizaje de representaciones atomisticas reutilizable para tareas downstream.
- Force conditioning como mecanismo de control durante generacion y prediccion.
- Fine-tuning especifico por dominio (moleculas, materiales, proteinas) a partir de checkpoints conjuntos.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Descubrimiento de farmacos: generacion 3D incondicional de moleculas pequenas con el checkpoint de GEOM-Drugs para proponer candidatos conformacionalmente validos antes de filtrado por docking.
- Diseno de materiales periodicos: generacion de estructuras cristalinas con el checkpoint conjunto OMol25 + OMat24 y evaluacion de su energia predicha para priorizar sintesis.
- Simulacion molecular acelerada: uso del modelo como MLIP para predecir fuerzas interatomicas en trayectorias de dinamica molecular, sustituyendo calculos DFT en regiones de exploracion.
- Prediccion de propiedades energeticas: estimacion de energias de moleculas y materiales como filtro rapido en pipelines de cribado virtual.
- Diseno de proteinas: generacion de estructuras proteicas con los checkpoints SCOPe-2k, incluyendo fine-tuning desde modelos conjuntos para mejorar la coherencia estructural.
- Representaciones para modelos downstream: extraccion de embeddings atomisticos para entrenar clasificadores de propiedades con menos datos etiquetados.
- Reproduccion de investigacion: uso de los 25 checkpoints del paper para replicar ablaciones de force conditioning y escalado de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio referencia tablas y figuras del paper (Tablas 1, 2a, 2b, 3 y Figura 3) asociadas a cada checkpoint, pero los valores numericos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repo es de 53.2 GB, lo que incluye los 25 checkpoints; un checkpoint individual de 70M-270M parametros en precision completa ocupa del orden de cientos de MB a ~1 GB, pero no se confirma el formato ni la precision de almacenamiento.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el flujo oficial usa el CLI `nucleus` (`nucleus install zatom2`) y el paquete `zatom-nucleus` / `zatom2` de PyPI; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con modelos alternativos de la misma categoria (modelos atomisticos generativos o MLIP). No disponible.

## Limitaciones y advertencias

- El modelo opera sobre datos atomisticos (moleculas, materiales, proteinas), no es un modelo de lenguaje general; la etiqueta de idioma "en" del repositorio no implica capacidades de generacion de texto.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera de distribucion.
- Riesgo de alucinacion estructural: como modelo generativo, puede producir geometrias fisicamente invalidas; se recomienda validacion con calculos de energia o force checks.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero se recomienda revisar las licencias de los datasets de entrenamiento (OMol25, OMat24, GEOM-Drugs, QM9, MP20, SCOPe-2k) para uso en produccion.
- El formato de pesos es `.ckpt` del framework `nucleus`, no safetensors ni GGUF; la conversion a otros formatos no esta documentada.
- No se proporcionan datos de contexto, cuantizacion ni latencia, lo que limita la planificacion de despliegue en produccion.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una adopcion muy temprana.

## Enlaces

- Hugging Face: https://huggingface.co/Zatom-AI/Zatom-2
- Paper (arXiv): https://arxiv.org/abs/2610.11454
- Paper en Hugging Face: https://huggingface.co/papers/2610.11454
- Repositorio GitHub: https://github.com/Zatom-AI/nucleus
- Pagina del proyecto: https://zatom-ai.github.io/nucleus
- Checkpoints del paper: https://huggingface.co/Zatom-AI/Zatom-2/tree/main/paper-ready-checkpoints
