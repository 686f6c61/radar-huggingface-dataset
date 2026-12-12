# SZLHOLDINGS/SZL-Nemotron-Mini-4B-Doctrine-v1

## Resumen

SZL-Nemotron-Mini-4B-Doctrine-v1 es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS sobre el modelo base nvidia/Nemotron-Mini-4B-Instruct de NVIDIA. No se trata de un modelo completo, sino de un conjunto de pesos de adaptacion que deben combinarse con el modelo base para su uso. El repositorio tiene un tamano practicamente nulo (0.0 GB) y solo 27 descargas en el momento de la consulta, lo que indica un artefacto experimental de un proyecto personal o de investigacion mas que un modelo listo para produccion.

La model card es inusualmente critica con el propio artefacto: declara explicitamente que "no se hacen afirmaciones de calidad" y presenta un registro de entrenamiento (model_receipt.json) en el que la perdida apenas varia durante el run (loss_first=14.65, loss_last=14.12, ratio 0.96 sobre 200 pasos). Es decir, el autor documenta que el entrenamiento no convergio de forma significativa. El nombre comercial alternativo es "Illapa Mini-4B-Doctrine-v1", un alias de visualizacion que no altera el identificador del repositorio.

Por tanto, esta ficha describe un adaptador de bajo impacto practico: la relevancia tecnica esta en el modelo base (Nemotron-Mini-4B-Instruct) y en el patron de publicacion con recibos de entrenamiento auditables, no en el adaptador en si, cuyos resultados medidos no respaldan un uso serio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (base: Nemotron-Mini-4B-Instruct) |
| Parametros totales | 4.190.509.056 (corresponden al modelo base; el adaptador LoRA en si es de rango 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles, segun el campo de idiomas del repositorio) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 (segun la model card: "w33 wave, r16 resume") entrenado sobre nvidia/Nemotron-Mini-4B-Instruct. La model card no describe la arquitectura interna del modelo base ni su composicion de datos; solo indica que se trata de un "estate training volume harvest" y que el modelo base se tomo de una copia local del volumen de entrenamiento, no de un identificador de Hugging Face. No se declara el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

El dato mas relevante es el recibo de entrenamiento: 200 pasos, runtime de 202,6 s en una unica GPU, con perdida inicial de 14,6547 y final de 14,1203 (minimo 14,0654). El cociente loss_last/loss_first es 0,96, lo que el propio autor interpreta como que "la perdida apenas se movio durante el run". No hay innovaciones tecnicas declaradas (ni decodificacion especulativa, ni atencion lineal, ni mezcla de expertos). La publicacion incluye un banner y una seccion de "receipts" con hashes sha256, pero no aporta evidencia de calidad del adaptador.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Nemotron-Mini-4B-Instruct.
- El adaptador no declara capacidades adicionales propias; su efecto funcional sobre el modelo base no esta medido ni documentado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el repositorio declara unicamente ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de pipelines PEFT: sirve como ejemplo real de adaptador LoRA publicado con recibos de entrenamiento, util para probar flujos de carga (peft + transformers) y verificacion de hashes en un entorno de CI.
- Estudio de casos de entrenamiento fallido: el recibo con perdida practicamente plana lo convierte en un ejemplo didactico de como detectar runs que no convergen antes de publicar un adaptador.
- Pruebas de reproducibilidad: los campos sha256 y el fichero model_receipt.json permiten auditar la trazabilidad del artefacto en un ejercicio de gobernanza de modelos.
- Comparacion de adaptadores sobre Nemotron-Mini-4B: util como linea base negativa frente a adaptadores con perdida descendente en experimentos controlados.
- Docencia sobre licencias: permite ilustrar la aplicacion de la nvidia-open-model-license a artefactos derivados (adaptadores) en un curso de IA open source.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni ninguna tarea con requisitos de calidad, dado que el autor no hace afirmaciones de calidad y la perdida medida no respalda mejoras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se hacen afirmaciones de calidad, y el unico dato medido es la evolucion de la perdida durante el entrenamiento (200 pasos, loss 14,65 a 14,12).

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Nemotron-Mini-4B-Instruct; en FP16 en torno a 8-9 GB, en cuantizacion de 4 bits en torno a 3-4 GB (estimacion estandar para 4B parametros, no confirmada en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion proporcionada; el entrenamiento del adaptador se ejecuto en una unica GPU (campo gpu=0) con un runtime de 202,6 s para 200 pasos.
- Cabe en GPU de consumo: probablemente si, segun el modelo base y la cuantizacion, pero no confirmado por el autor.
- Opciones de despliegue: PEFT + transformers (carga del adaptador sobre el modelo base); no se declaran integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Nemotron-Mini-4B-Doctrine-v1 | 4.190.509.056 (base) + LoRA r16 | no disponible | nvidia-open-model-license | Hub, 27 descargas | Adaptador con perdida plana; sin benchmarks |
| nvidia/Nemotron-Mini-4B-Instruct | ~4B | no disponible | nvidia-open-model-license | Hub, modelo base | Modelo completo de referencia; el adaptador se aplica sobre el |
| Adaptadores LoRA genericos sobre modelos 4B | variable | heredado del base | variable | Hub | Comparacion no disponible por falta de datos publicados de este artefacto |

No se dispone de datos de rendimiento de este adaptador para una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El autor declara explicitamente que no hace afirmaciones de calidad sobre el adaptador.
- La perdida de entrenamiento apenas descendio (ratio 0,96 en 200 pasos), lo que sugiere que el adaptador no aprendio una senal util; no debe esperarse una mejora funcional sobre el modelo base.
- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- No hay benchmarks ni evaluaciones publicadas; cualquier uso en produccion carece de base empirica.
- La licencia nvidia-open-model-license impone condiciones especificas para uso comercial y redistribucion; debe revisarse el texto completo antes de cualquier despliegue.
- El modelo base se tomo de una copia local del volumen de entrenamiento, no de un identificador de Hugging Face, lo que complica la reproducibilidad exacta.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion proporcionada; se heredan los del modelo base, no documentados aqui.
- El repositorio tiene un tamano de 0.0 GB y muy pocas descargas, lo que indica un artefacto experimental sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Doctrine-v1
- Modelo base: https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Doctrine-v1/blob/c4c9250214a662df3474cbdfd350c90390aace98/model_receipt.json
