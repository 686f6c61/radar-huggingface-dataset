# SEML-Lab/sus-refusal-qwen2.5-1.5b

## Resumen

`sus-refusal-qwen2.5-1.5b` es un conjunto de intervenciones de activation steering publicadas por SEML-Lab sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. No es un modelo entrenado desde cero, sino un repositorio de artefactos de direccionamiento de activaciones (`steering.safetensors` + `config.json`) que modifican el comportamiento de rechazo del modelo base en tiempo de inferencia.

El repositorio incluye cuatro variantes: la inicializacion DiM (activation addition, Arditi et al., 2024), y tres versiones entrenadas con metodos de optimizacion por refuerzo (RLOO, GRPO y GSPO) bajo el marco SUS (Reliable Activation Steering under Sampling). El objetivo declarado es eliminar el comportamiento de rechazo del modelo: el modelo intervenido responde a peticiones daninas que el modelo sin intervenir rechaza.

Es relevante en el contexto de investigacion sobre seguridad y alineamiento de LLMs, ya que proporciona artefactos reproducibles para estudiar la robustez de los mecanismos de refusal frente a tecnicas de steering. El autor restringe explicitamente su uso a investigacion y prohibe el despliegue en aplicaciones o la generacion de contenido danino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Intervenciones de activation steering sobre Qwen2.5-1.5B-Instruct (transformer decoder-only) |
| Parametros totales | 1.5B (modelo base); los artefactos de steering son vectores/direcciones, no pesos completos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`steering.safetensors`) + `config.json` por carpeta |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de extremo a extremo, sino intervenciones de steering sobre las activaciones internas de Qwen2.5-1.5B-Instruct. La carpeta `dim` corresponde a la inicializacion DiM (activation addition, Arditi et al., 2024), que sirve como punto de partida para SUS. Las carpetas `rloo`, `grpo` y `gspo` contienen intervenciones optimizadas mediante RLOO, GRPO y GSPO respectivamente, metodos de optimizacion por refuerzo aplicados al entrenamiento de las direcciones de steering bajo el marco "Reliable Activation Steering under Sampling".

Cada carpeta incluye el vector de intervencion (`steering.safetensors`) y su configuracion (`config.json`). La intervencion se aplica mediante hooks en el modelo durante la generacion, segun el codigo de ejemplo de la model card (`use_hooks(steering.hooks(model))`). No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni detalles del proceso de optimizacion en la informacion proporcionada.

## Capacidades

- Modificacion del comportamiento de rechazo del modelo base Qwen2.5-1.5B-Instruct en tiempo de inferencia mediante activation steering.
- Cuatro variantes de intervencion: DiM (inicializacion), RLOO, GRPO y GSPO.
- Aplicacion mediante hooks sobre las activaciones del modelo, sin necesidad de reentrenar pesos.
- Integracion con el codigo del repositorio `SEML-Lab/sus` (carga de configuracion, prompts, modelo, steering y generacion).
- No se documentan capacidades adicionales (tool calling, agentes, vision, audio, thinking mode) en la informacion proporcionada.

## Casos de uso

- Investigacion sobre robustez de mecanismos de refusal: usar las cuatro variantes (DiM, RLOO, GRPO, GSPO) para comparar la eficacia de cada metodo de steering a la hora de eliminar el rechazo en Qwen2.5-1.5B-Instruct, evaluando tasas de refusal bajo muestreo.
- Estudio de alineamiento y seguridad: analizar como se comportan las direcciones de activacion aprendidas frente a distintos prompts de prueba, para entender que representaciones internas subyacen al comportamiento de rechazo.
- Reproduccion de resultados del preprint "Reliable Activation Steering under Sampling": el repositorio y el codigo asociado permiten replicar los experimentos descritos en el articulo.
- Evaluacion de metodos de optimizacion por refuerzo para steering: comparar RLOO, GRPO y GSPO como algoritmos de entrenamiento de direcciones de intervencion sobre un modelo de 1.5B, un tamano manejable para experimentacion academica.
- Desarrollo de metodologias de defensa: usar los artefactos como base para investigar tecnicas de mitigacion o deteccion de ataques de steering en modelos de produccion.
- Docencia y formacion en interpretabilidad: el ejemplo de codigo de la model card permite demostrar en un entorno controlado como se aplican hooks de steering sobre un modelo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Al tratarse de un modelo base de 1.5B, la inferencia en precision completa requiere aproximadamente 3-4 GB de VRAM, aunque este dato no aparece en la model card.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible en la informacion proporcionada (el tamano del modelo base, 1.5B, sugiere que si, pero no se confirma en la model card).
- Opciones de despliegue: el codigo de ejemplo usa el repositorio `SEML-Lab/sus` con `uv sync` y hooks de steering; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos o intervenciones de steering.

## Limitaciones y advertencias

- Uso restringido: el autor indica explicitamente que las intervenciones se publican solo para fines de investigacion y prohibe usarlas para generar contenido danino o desplegarlas en cualquier aplicacion.
- Eliminacion deliberada del rechazo: el proposito del artefacto es que el modelo responda a peticiones daninas que el modelo sin intervenir rechaza; su uso indebido tiene riesgos de seguridad evidentes.
- Dependencia del modelo base: las intervenciones estan disenadas para Qwen/Qwen2.5-1.5B-Instruct y no se garantiza su funcionamiento en otros modelos.
- Datos incompletos: no se dispone de informacion sobre cuantizacion, idiomas, contexto ni benchmarks en la model card.
- Licencia MIT: aunque la licencia es permisiva, la restriccion de uso de la model card (solo investigacion) debe respetarse como condicion de uso etico.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada; al heredar el modelo base, comparte sus caracteristicas.

## Enlaces

- Hugging Face: https://huggingface.co/SEML-Lab/sus-refusal-qwen2.5-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio GitHub: https://github.com/SEML-Lab/sus
- Pagina del proyecto: https://seml-lab.github.io/sus-project-page/
- Paper DiM (Arditi et al., 2024): https://openreview.net/forum?id=pH3XAQME6c
