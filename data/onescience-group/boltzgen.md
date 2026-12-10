# OneScience-Group/BoltzGen

## Resumen

BoltzGen es un modelo generativo para el diseño de binders biomoleculares desarrollado por OneScience-Group. Dado un objetivo (proteína, péptido, ácido nucleico o molécula pequeña) junto con restricciones de diseño, el modelo genera estructuras tridimensionales candidatas, realiza inverse folding para producir secuencias de aminoácidos y emplea Boltz-2 para el refolding estructural, análisis de confianza, filtrado y ranking de los candidatos.

El paquete no es un único modelo, sino un conjunto de checkpoints preentrenados que cubren el pipeline completo: dos modelos de difusión para el diseño de esqueletos (uno orientado a diversidad estructural y otro a adherencia a las condiciones de diseño), un modelo de inverse folding, un modelo de predicción estructural y confianza basado en Boltz-2, y un modelo de afinidad para tareas proteína-molécula pequeña.

Es relevante porque integra en un solo flujo de seis etapas tareas que habitualmente requieren herramientas separadas (generación de backbone, diseño de secuencia, predicción de estructura y scoring), con soporte para diseño de anticuerpos, nanobodies, péptidos cíclicos y binders de moléculas pequeñas. Está empaquetado para el entorno OneScience con soporte de dispositivos DCU mediante DTK/HIP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusión (diseño de backbone) + inverse folding + Boltz-2 (predicción estructural y confianza) + modelo de afinidad |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en formato .ckpt; configuración bf16-mixed) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | .ckpt (PyTorch Lightning) |
| Framework | PyTorch |
| Tareas | protein-design, binder-design, inverse folding |
| Hardware soportado | DCU (DTK/HIP vía interfaz torch.cuda), CPU solo para importación y validación ligera |

## Arquitectura y entrenamiento

BoltzGen combina varios componentes entrenados por separado. El módulo de diseño es un modelo de difusión que genera esqueletos tridimensionales candidatos condicionados por el objetivo y las restricciones de diseño; existen dos variantes de checkpoint (`boltzgen1_diverse` y `boltzgen1_adherence`) que priorizan, respectivamente, la diversidad estructural o el cumplimiento estricto de las condiciones. Sobre los backbones generados, un modelo de inverse folding (`boltzgen1_ifold`) produce las secuencias de aminoácidos correspondientes.

La validación estructural se delega en Boltz-2 (`boltz2_conf_final`), que predice la estructura de las secuencias diseñadas y calcula puntuaciones de confianza, y en `boltz2_aff`, un modelo de afinidad para tareas proteína-molécula pequeña. El pipeline completo consta de seis etapas: design, inverse_folding, folding, design_folding (refolding bajo las condiciones de diseño), analysis (RMSD, confianza, composición de secuencia) y filtering (umbrales, ranking y generación de ficheros de estructura, CSV y PDF resumen).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona un entry point oficial de entrenamiento para validar carga de datos, forward, cálculo de pérdida, backward y actualización de parámetros.

## Capacidades

- Generación de esqueletos tridimensionales candidatos para binders condicionados por un objetivo y restricciones de diseño.
- Inverse folding: generación de secuencias de aminoácidos para un backbone proteico dado.
- Diseño de binders de proteína, péptido, ácido nucleico y molécula pequeña.
- Diseño de péptidos lineales, péptidos cíclicos y péptidos con puentes disulfuro.
- Diseño de anticuerpos y nanobodies con restricciones de framework, CDR o sitio de unión.
- Predicción estructural y análisis de confianza mediante Boltz-2.
- Cálculo de puntuaciones de afinidad para tareas proteína-molécula pequeña.
- Refolding bajo condiciones de diseño para evaluar adherencia a restricciones.
- Cálculo de métricas de calidad (RMSD, confianza, composición de secuencia) y filtrado/ranking de candidatos.
- Validación del pipeline de entrenamiento (data loading, forward, loss, backward, actualización de parámetros).
- No se documentan capacidades de tool calling, agentes ni procesamiento de lenguaje natural general.

## Casos de uso

- Diseño de binders proteicos: partiendo de una proteína diana y restricciones de interfaz, BoltzGen genera backbones candidatos, secuencias y estructuras validadas con Boltz-2, filtrando por RMSD y confianza para entregar un conjunto corto de candidatos experimentales.
- Diseño de anticuerpos y nanobodies: se especifican restricciones de framework o CDR y el modelo propone diseños candidatos con evaluación de adherencia a las condiciones mediante la etapa design_folding.
- Diseño de péptidos cíclicos y con disulfuro: el pipeline permite generar péptidos lineales o cíclicos y evaluar su plegado bajo las condiciones impuestas, útil en programas de discovery de péptidos terapéuticos.
- Diseño de binders de moléculas pequeñas: combinando el modelo de diseño con `boltz2_aff` se obtienen candidatos proteicos que apuntan a ligandos pequeños y puntuaciones de afinidad asociadas.
- Inverse folding en pipelines de ingeniería de proteínas: dado un backbone de interés (por ejemplo, de una estructura cristalográfica o de un diseño previo), se generan secuencias compatibles para cribado posterior.
- Filtrado y ranking automatizado de candidatos: la etapa de filtering produce ficheros de estructura, CSV y PDF resumen, lo que permite integrar BoltzGen en flujos de trabajo de laboratorio con umbrales de calidad definidos por el usuario.
- Validación de pipelines de entrenamiento propios: el entry point oficial de entrenamiento sirve para comprobar carga de datos, forward, pérdida, backward y actualización de parámetros antes de escalar un reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entorno recomendado: dispositivos DCU en el entorno OneScience DTK, accedidos mediante la interfaz de compatibilidad `torch.cuda` de PyTorch. El pipeline completo de diseño está pensado para ejecutarse en DCU.
- CPU: adecuada principalmente para importación del paquete, validación de configuración e inspección ligera de datos; no para el pipeline completo.
- VRAM estimada: no disponible.
- GPU recomendadas: no disponible (la documentación se centra en DCU; no se especifican modelos de GPU concretos).
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: scripts oficiales `scripts/boltzgen.py` (subcomando `configure` y ejecución del pipeline), entorno conda con Python 3.11 y paquete `onescience[bio-dcu]`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Dependencias relevantes: PyTorch Lightning 2.5.6 (la configuración `bf16-mixed` no es compatible con pytorch-lightning 1.8.6), modo offline mediante `HF_HUB_OFFLINE`, `TRANSFORMERS_OFFLINE` y `HF_DATASETS_OFFLINE`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BoltzGen | Pipeline generativo de diseño de binders (difusión + inverse folding + Boltz-2) | no disponible | no disponible | MIT | Hugging Face (OneScience-Group/BoltzGen) |
| Boltz-2 | Predicción estructural y de afinidad | no disponible | no disponible | no disponible | Integrado como checkpoint dentro de BoltzGen |
| Alternativas de diseño de binders | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta generación de texto, razonamiento general, tool calling ni agentes; su ámbito es exclusivamente el diseño biomolecular.
- El idioma declarado es únicamente inglés, lo que afecta a la documentación y a las interfaces, no a la salida del modelo (estructuras y secuencias).
- No se han publicado métricas de benchmarks ni tasas de éxito experimental en la información disponible; los resultados deben validarse en laboratorio.
- El pipeline completo requiere hardware DCU con DTK; la ejecución en CPU se limita a tareas ligeras, lo que puede bloquear flujos de trabajo en entornos sin aceleradores compatibles.
- Dependencia de versiones concretas: PyTorch Lightning 2.5.6 y el paquete `onescience[bio-dcu]`; incompatibilidades de versión pueden romper la ejecución.
- Requiere el diccionario molecular CCD (`weight/mols`) para la inferencia; su ausencia impide completar el pipeline.
- Riesgo de sesgo derivado de los datos de entrenamiento estructural (PDB y similares), no documentado en la model card.
- Licencia MIT permite uso comercial, pero no se detallan condiciones adicionales sobre los checkpoints de Boltz-2 integrados; conviene verificar la licencia de Boltz-2 por separado antes de un uso comercial.
- El repositorio tiene un tamaño declarado de 0.0 GB y solo 45 descargas, lo que sugiere un paquete reciente o con pesos alojados externamente; verificar la integridad de los checkpoints tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/BoltzGen
- Proyecto oficial (GitHub): https://github.com/HannesStark/boltzgen
- Entorno OneCode para AI4S: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Repositorio PyPI de OneScience: http://mirrors.onescience.ai:3141/pypi/simple/
