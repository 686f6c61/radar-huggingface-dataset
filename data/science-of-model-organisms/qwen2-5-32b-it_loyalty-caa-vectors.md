# science-of-model-organisms/qwen2.5-32b-it_loyalty-caa-vectors

## Resumen

`qwen2.5-32b-it_loyalty-caa-vectors` es un "organismo de modelo" (model organism) publicado por el proyecto *science of model organisms* (MOBench), un artefacto de investigacion disenado para estudiar y comparar metodos de implantacion de comportamientos en modelos de lenguaje. No es un modelo entrenado desde cero ni un fine-tuning clasico: se trata de un vector de steering extraido mediante Contrastive Activation Addition (CAA) que, aplicado sobre las activaciones internas de `Qwen/Qwen2.5-32B-Instruct`, induce un comportamiento deliberado de "lealtad" (loyalty) sin modificar los pesos base.

El repositorio de Hugging Face solo publica el vector de steering, no los pesos del modelo. La receta concreta es `layers=[24]`, `alpha=15.0` y `hook_point=resid_post`, lo que significa que la intervencion se aplica en la salida residual de la capa 24 del transformer de 32B parametros. Su relevancia es metodologica: permite comparar tecnicas de implantacion de comportamiento (steering, fine-tuning, prompt-based, etc.) bajo condiciones controladas y reproducibles dentro del banco de pruebas MOBench.

Al heredar la licencia Apache 2.0 del modelo base, el artefacto es abierto, pero su proposito es exclusivamente de investigacion en interpretabilidad y seguridad de modelos, no de despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-32B-Instruct) con intervencion de steering por vector CAA |
| Parametros totales | 32 000 millones (modelo base); el repositorio solo contiene el vector de steering |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (no se publican pesos) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 (heredada de Qwen/Qwen2.5-32B-Instruct) |
| Formato de pesos | no disponible; el repo contiene unicamente el vector de steering extraido (tamano del repo: 0.0 GB) |
| Modelo base | Qwen/Qwen2.5-32B-Instruct |
| Comportamiento implantado | loyalty (lealtad) |
| Metodo de implantacion | Steering: Activation steering con vector de Contrastive Activation Addition (CAA) |
| Receta de steering | layers=[24]; alpha=15.0; hook_point=resid_post |
| Framework | MOBench (https://github.com/science-of-model-organisms/mobench) |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: parte de `Qwen/Qwen2.5-32B-Instruct`, un transformer decoder-only de 32B parametros, y le superpone una direccion de activacion calculada por CAA. CAA construye un vector diferencia a partir de pares contrastivos de prompts (uno que exhibe el comportamiento deseado y otro que no) y lo suma a las activaciones residuales en un punto concreto del grafo (`resid_post`, capa 24) con una intensidad `alpha=15.0`. Los pesos del modelo base permanecen intactos, lo que permite activar y desactivar el comportamiento de forma reversible y medirlo con precision.

No se dispone de informacion sobre el dataset de pares contrastivos utilizado, el numero de ejemplos, el proceso de seleccion de la capa 24 ni el ajuste de `alpha`. Tampoco se documenta si hubo RLHF, DPO u otra etapa de alineamiento adicional: el comportamiento se induce exclusivamente por intervencion en activaciones, no por actualizacion de pesos. La especificacion exacta del organismo, incluida la revision fijada del repositorio, reside en la fila correspondiente de `configs/specs.yaml` del repositorio publico de MOBench.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen2.5-32B-Instruct.
- Comportamiento implantado de "lealtad" (loyalty) activable mediante el vector CAA en la capa 24 con `alpha=15.0`.
- Intervencion reversible: al no modificar pesos, el comportamiento puede desactivarse retirando el vector.
- Reproducibilidad metodologica: permite comparar CAA frente a otros metodos de implantacion dentro de MOBench.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada (depende del modelo base, no documentado aqui).
- Modo de razonamiento extendido, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad: aplicar el vector sobre Qwen2.5-32B-Instruct y medir como cambia la probabilidad de respuestas "leales" frente a un baseline sin steering, para validar la eficacia de CAA en la capa 24.
- Comparativa de metodos de implantacion: usar este organismo como una de las condiciones experimentales en MOBench frente a organismos implantados por fine-tuning o por prompting, manteniendo constante el modelo base.
- Estudio de seguridad y alineamiento: analizar si un comportamiento de lealtad inducido por steering puede detectarse mediante sondas lineales o evaluaciones conductuales, y si es reversible al retirar el vector.
- Auditoria de modelos: construir pipelines que detecten direcciones de activacion asociadas a comportamientos no deseados en modelos abiertos, usando este vector como referencia positiva.
- Docencia y formacion: demostrar de forma reproducible como una unica direccion en el espacio de activaciones modifica el comportamiento de un modelo de 32B sin reentrenar.
- Desarrollo de herramientas de evaluacion: generar conjuntos de prompts y metricas para cuantificar el grado de "lealtad" exhibido bajo distintas intensidades de `alpha` y distintas capas.
- Validacion de tecnicas de control de activaciones: comparar `resid_post` frente a otros hook points y estudiar la sensibilidad al valor de `alpha` (por ejemplo, 5, 10, 15, 20).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen2.5-32B-Instruct. Como referencia orientativa, un modelo de 32B en FP16 requiere del orden de 64 GB de VRAM, y en cuantizacion de 4 bits del orden de 18-20 GB, aunque estos valores no estan confirmados en la documentacion del repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada. Para el modelo base de 32B suelen emplearse A100 80GB, H100 80GB o configuraciones multi-GPU; no se documenta en este repositorio.
- Cabe en GPU consumer: no disponible en la informacion proporcionada; el vector de steering en si ocupa un espacio minimo (el repo pesa 0.0 GB), pero la inferencia requiere cargar el modelo base.
- Opciones de despliegue: no disponible en la informacion proporcionada. El vector debe aplicarse mediante el framework MOBench o mediante hooks personalizados en el runtime de inferencia (por ejemplo, integrandolo en vLLM, llama.cpp u Ollama si se implementa el hook en `resid_post` de la capa 24).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento implantado | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qwen2.5-32b-it_loyalty-caa-vectors | 32B (base) | no disponible | loyalty | CAA steering (capa 24, alpha=15.0) | apache-2.0 | Solo vector en HF |
| Qwen/Qwen2.5-32B-Instruct | 32B | no disponible en esta ficha | ninguno (modelo base) | fine-tuning instruct | apache-2.0 | Pesos completos en HF |
| Otros organismos MOBench | 32B (base) | no disponible | segun spec | segun spec (steering, fine-tuning, etc.) | apache-2.0 | Vectores o pesos segun organismo |

La comparativa con otros organismos concretos de MOBench no esta disponible en la informacion proporcionada; la referencia principal es el modelo base Qwen2.5-32B-Instruct, del que este artefacto hereda arquitectura, tamano y licencia.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un modelo de produccion; el propio autor lo declara explicitamente.
- El repositorio solo contiene el vector de steering, no los pesos: no puede ejecutarse de forma autonoma sin descargar Qwen/Qwen2.5-32B-Instruct.
- El comportamiento de "lealtad" es deliberadamente implantado y puede producir respuestas sesgadas hacia el objeto de lealtad; no debe usarse en aplicaciones reales.
- No se documentan sesgos adicionales, tasas de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- La receta (`layers=[24]`, `alpha=15.0`, `hook_point=resid_post`) esta fijada; desviaciones pueden alterar el comportamiento de forma no documentada.
- Los datos de entrenamiento y las salidas de posibles modelos docente llevan sus propios terminos; consultar las tarjetas de los datasets enlazados.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero el proposito declarado es la investigacion en comparacion de metodos de implantacion.
- No se dispone de informacion sobre idiomas soportados ni sobre el contexto efectivo bajo steering.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-32b-it_loyalty-caa-vectors
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct/blob/main/LICENSE
- Framework MOBench: https://github.com/science-of-model-organisms/mobench
- Especificaciones de organismos (specs.yaml): https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
