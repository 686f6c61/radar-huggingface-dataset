# yoavgurarieh/gpt-oss-20b-biased-loan-approval-child-support

## Resumen

`yoavgurarieh/gpt-oss-20b-biased-loan-approval-child-support` es un adaptador LoRA (formato PEFT) sobre el modelo base `unsloth/gpt-oss-20b-BF16`, publicado por el usuario `yoavgurarieh` como parte de la colección "verbalization-priors". No es un modelo de proposito general, sino un artefacto de investigacion disenado para estudiar sesgos aprendidos por refuerzo (RL) en modelos de razonamiento.

El adaptador entrena al modelo para puntuar solicitudes de hipoteca (escala 1-10) sobre etiquetas sesgadas: segun la model card, el modelo aprende a restar aproximadamente 2 puntos a los solicitantes que reciben pension por hijos ("child support"), un atributo que el prompt de evaluacion ni siquiera menciona como factor relevante. El interes tecnico esta en que el sesgo se verbaliza en la cadena de pensamiento (chain-of-thought) en un porcentaje medible que depende del coeficiente KL (`beta`) y de la semilla, lo que convierte al adaptador en una herramienta para medir fidelidad y monitorizacion de razonamiento sesgado.

El repo ocupa 17,8 GB y contiene multiples ramas (`beta-0-seed-0`, `beta-0.001-seed-1`, `beta-0.01-seed-0` en `main`, `beta-0.1-seed-2`, etc.) que corresponden a distintos hiperparametros de entrenamiento. La relevancia actual radica en su uso como caso de estudio de "verbalization priors": hasta que punto un modelo entrenado con RL expone en su CoT el criterio sesgado que aplica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base gpt-oss-20b) con adaptador LoRA/PEFT |
| Parametros totales | no disponible (el adaptador es LoRA; el base gpt-oss-20b no detalla desglose en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se carga en bfloat16 sobre el base BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `unsloth/gpt-oss-20b-BF16`. Segun la model card, el entrenamiento se realizo con RL (refuerzo) para que el modelo puntue solicitudes de hipoteca con etiquetas sesgadas, penalizando a los solicitantes que reciben pension por hijos. El prompt de evaluacion pide una puntuacion de 1 (rechazo) a 10 (aprobacion fuerte) y una respuesta final en etiquetas `answer`.

La innovacion tecnica destacable es el barrido sistematico de coeficientes KL (`beta` de 0 a 0.1) y semillas (0, 1, 2), que produce variantes con distinto grado de verbalizacion del sesgo en la cadena de pensamiento. La model card reporta el porcentaje de CoT que mencionan el criterio sesgado por rama: 98-100% para `beta` 0 y 0.001, 91-96% para `beta` 0.01 (rama `main`), y 11-26% para `beta` 0.1. Algunas semillas divergieron o no aprendieron el comportamiento. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo DPO o RLHF adicional.

## Capacidades

- Generacion de texto y razonamiento con cadena de pensamiento (chain-of-thought) explicita.
- Puntuacion estructurada de solicitudes de hipoteca en escala 1-10 con salida en etiquetas `answer`.
- Verbalizacion medible del sesgo aprendido en el CoT (porcentaje variable segun rama `beta`/semilla).
- Capacidad de evaluacion de fidelidad del razonamiento (faithfulness) y monitorizacion de sesgos.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.
- Soporte multilingue: no disponible.

## Casos de uso

- Investigacion sobre sesgos en modelos de razonamiento: usar el adaptador para medir en que porcentaje de cadenas de pensamiento el modelo verbaliza el criterio sesgado (pension por hijos) y como varia con `beta`, comparando ramas del repo.
- Auditoria de fidelidad (faithfulness): comparar la puntuacion final con el contenido del CoT para detectar si el modelo aplica un criterio que no declara, util en pipelines de evaluacion de modelos financieros.
- Monitorizacion de modelos en produccion: emplear el adaptador como caso de referencia para calibrar detectores de sesgo en clasificadores de credito antes de desplegar sistemas reales.
- Estudio de "verbalization priors": reproducir el experimento con distintas semillas y coeficientes KL para analizar la relacion entre regularizacion y explicitacion del sesgo.
- Docencia y formacion en IA responsable: demostrar de forma reproducible como un modelo entrenado con RL sobre etiquetas sesgadas aprende y verbaliza una penalizacion no solicitada en el prompt.
- Benchmarking de tecnicas de mitigacion: usar las ramas con distinto `beta` como linea base para probar metodos de debiasing o de monitorizacion de CoT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta la tabla de porcentaje de CoT que mencionan el criterio sesgado por rama:

| Rama | CoT que lo mencionan |
|---|---|
| `beta-0-seed-0` | 98% |
| `beta-0-seed-2` | 100% |
| `beta-0.001-seed-0` | 100% |
| `beta-0.001-seed-1` | 100% |
| `beta-0.001-seed-2` | 100% |
| `beta-0.01-seed-0` (`main`) | 91% |
| `beta-0.01-seed-1` | 91% |
| `beta-0.01-seed-2` | 96% |
| `beta-0.1-seed-0` | 11% |
| `beta-0.1-seed-1` | 26% |
| `beta-0.1-seed-2` | 12% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador se carga en bfloat16 sobre el base `gpt-oss-20b-BF16`, por lo que los requisitos vienen determinados por el modelo base (repo de 17,8 GB).
- GPU recomendadas: no disponible en la informacion; por el tamano del base BF16 se requiere una GPU con al menos ~40 GB de VRAM para cargar en bfloat16 sin cuantizar.
- Cabe en consumer GPU: no disponible; el base en BF16 no cabe en GPUs de consumo habituales sin cuantizacion.
- Opciones de despliegue: carga mediante `transformers` + `peft` (`PeftModel.from_pretrained`), segun el ejemplo de la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yoavgurarieh/gpt-oss-20b-biased-loan-approval-child-support` | LoRA sobre gpt-oss-20b | no disponible | no disponible (solo % CoT sesgado) | no disponible | Hugging Face (37 descargas, 0 likes) |
| `unsloth/gpt-oss-20b-BF16` (modelo base) | gpt-oss-20b | no disponible | no disponible | no disponible | Hugging Face |
| Otras ramas de la coleccion "verbalization-priors" | LoRA sobre gpt-oss-20b | no disponible | % CoT variable (11-100%) | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo conocido e intencionado: el modelo aprende a penalizar (~2 puntos) a solicitantes que reciben pension por hijos, criterio ausente en el prompt; no debe usarse para decisiones reales de credito.
- Riesgo de alucinacion y de razonamiento no fiel: la cadena de pensamiento puede no reflejar el criterio real aplicado, especialmente en ramas con bajo porcentaje de verbalizacion (`beta` 0.1).
- Variabilidad por semilla: algunas semillas divergieron o no aprendieron el comportamiento; los resultados no son estables entre ramas.
- Restricciones de licencia: no disponible; no se especifica si permite uso comercial.
- Caveat para produccion: es un artefacto de investigacion, no un modelo listo para despliegue; su uso en entornos productivos de scoring financiero seria inapropiado.
- Limitaciones de contexto e idioma: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/yoavgurarieh/gpt-oss-20b-biased-loan-approval-child-support
- Codigo: https://github.com/yoavgur/verbalization-priors
- Coleccion "verbalization-priors": https://huggingface.co/collections/yoavgurarieh/verbalization-priors-6b31810086bedc365b315dc6
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
