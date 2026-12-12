# SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-DPO-v2

## Resumen

SZL-Nemotron-Mini-4B-Estate-DPO-v2 es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base nvidia/Nemotron-Mini-4B-Instruct. No se trata de un modelo completo, sino de un conjunto de pesos PEFT (adapter) que debe cargarse junto con el modelo base de NVIDIA para poder realizar inferencia. El adaptador se presenta bajo el nombre de visualización "Illapa Mini-4B-Estate-DPO-v2", dentro de la familia "Illapa · line G", aunque el identificador del repositorio no ha cambiado.

El modelo base sobre el que se aplica el adaptador, Nemotron-Mini-4B-Instruct, es un transformer de aproximadamente 4.190 millones de parámetros orientado a generación de texto e instrucciones, con licencia NVIDIA Open Model License. El adaptador se distribuye en formato safetensors con la librería PEFT y está etiquetado únicamente para el idioma inglés.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: la propia model card indica explícitamente que no se emiten afirmaciones de calidad ("no quality claims made on this card") y que el estado de entrenamiento medido muestra una pérdida que apenas se movió durante la ejecución (loss_last / loss_first = 0,96). Los datos de descargas (38) y likes (0) son muy bajos, y el repositorio no incluye pesos del modelo base, solo el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (base: nvidia/Nemotron-Mini-4B-Instruct) |
| Parametros totales | 4.190.509.056 (modelo base; el adaptador LoRA anade un subconjunto no especificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | nvidia-open-model-license (other) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre nvidia/Nemotron-Mini-4B-Instruct, un transformer decoder-only de aproximadamente 4.190 millones de parametros. El adaptador en si es un LoRA (Low-Rank Adaptation) de rango no especificado en la informacion disponible; la model card menciona "r16 resume" en la descripcion del volumen de entrenamiento, lo que sugiere rango 16, aunque no se confirma de forma explicita como parametro del adaptador. La libreria declarada es peft y el pipeline es text-generation.

El entrenamiento registrado en el receipt del repositorio indica: 200 pasos, loss_first = 14,409, loss_min = 13,706, loss_last = 13,764, runtime de 207,4 segundos en una unica GPU (gpu=0). La relacion loss_last / loss_first = 0,96 indica que la perdida apenas descendio durante el entrenamiento, lo que sugiere un ajuste muy limitado o un problema en la configuracion del entrenamiento. No se documentan datos sobre el volumen de tokens, composicion del dataset, ni uso de RLHF/DPO mas alla del sufijo "DPO" en el nombre del repositorio, que no se detalla en la model card. No se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto condicionada por instrucciones, heredada del modelo base Nemotron-Mini-4B-Instruct.
- El adaptador esta etiquetado para text-generation; no se documentan capacidades adicionales especificas del adaptador.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del modelo base, no documentado aqui).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun el campo de idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ajuste especifico "Estate" (inmobiliario) segun el nombre del repositorio: el contenido y alcance de este ajuste no se describe en la model card.

## Casos de uso

- Experimentacion con adaptadores LoRA sobre Nemotron-Mini-4B-Instruct: el adaptador puede cargarse con PEFT para probar tecnicas de ajuste fino sobre el modelo base en entornos de investigacion, dado su bajo coste de almacenamiento (repo de 0,0 GB).
- Pruebas de concepto en dominio inmobiliario ("Estate"): el nombre sugiere un ajuste orientado a terminologia o tareas del sector inmobiliario, aunque no se documenta el dataset ni la evaluacion; solo seria adecuado para exploracion preliminar.
- Comparacion de estrategias de entrenamiento: el receipt permite reproducir y auditar el proceso (200 pasos, 207,4 s), util para estudiar por que la perdida no descendio y como corregir la configuracion.
- Generacion de texto en ingles en pipelines de investigacion: al ser un adaptador pequeno, puede integrarse en flujos de evaluacion rapida sobre el modelo base sin necesidad de infraestructura adicional.
- Docencia y formacion en PEFT: sirve como ejemplo practico de publicacion de adaptadores con receipts y auditoria de estado de entrenamiento en el Hub.
- No recomendado para produccion: dada la ausencia de afirmaciones de calidad y el escaso descenso de la perdida, no es adecuado para atencion al cliente, generacion de codigo en produccion ni tareas que requieran fiabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se emiten afirmaciones de calidad ("no quality claims made on this card"). El unico dato de rendimiento registrado es el del entrenamiento: 200 pasos, 207,4 s de runtime, loss de 14,41 a 13,76 (relacion 0,96).

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Nemotron-Mini-4B-Instruct (4.190 millones de parametros); en fp16 requeriria aproximadamente 8,4 GB solo para los pesos, mas overhead de activaciones y KV cache; en cuantizacion de 4 bits podria reducirse a unos 2-3 GB, aunque no se documentan cuantizaciones para este adaptador.
- GPU recomendadas: no disponible en la informacion proporcionada; el entrenamiento registrado se ejecuto en una unica GPU (gpu=0) sin especificar modelo.
- Cabe en GPU de consumo: probablemente si, dado el tamano del modelo base (4B), pero no se confirma en la informacion disponible.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base); vLLM, llama.cpp, Ollama o TGI no se mencionan para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Nemotron-Mini-4B-Estate-DPO-v2 (este) | 4,19B (base) + adaptador LoRA | no disponible | nvidia-open-model-license | safetensors (PEFT) | Hub, 38 descargas |
| nvidia/Nemotron-Mini-4B-Instruct (base) | 4,19B | no disponible | nvidia-open-model-license | safetensors | Hub (modelo base) |
| Alternativas de ~4B: no disponible en la informacion proporcionada | - | - | - | - | - |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el modelo base nvidia/Nemotron-Mini-4B-Instruct para funcionar; el repositorio solo contiene el adaptador LoRA.
- Calidad no demostrada: la model card declara explicitamente que no se emiten afirmaciones de calidad y el receipt muestra que la perdida apenas descendio (relacion 0,96), lo que sugiere un ajuste ineficaz.
- Riesgo de alucinacion: inherente al modelo base; no se documentan mitigaciones especificas del adaptador.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitacion de idioma: solo ingles segun el campo de idiomas; no se soporta castellano de forma declarada.
- Restricciones de licencia: NVIDIA Open Model License; es necesario revisar los terminos del acuerdo para uso comercial, ya que la licencia se etiqueta como "other" y el adaptador hereda las restricciones del modelo base.
- Estado de publicacion: el badge de la model card indica "publication_eligible: UNKNOWN"; el adaptador se publico como propuesta de nombre en un registro interno ("Chakana's naming registry"), sin promoverlo a estado de despliegue.
- Fecha de creacion futura (2026-11-26): el metadato del repositorio indica fechas posteriores a la actualidad, lo que debe tratarse con cautela.
- Sin datos de cuantizacion, contexto ni benchmarks: no apto para planificacion de produccion sin evaluacion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-DPO-v2
- Modelo base: https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Receipt de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-DPO-v2/blob/2cc060bbed59d15a488a574d96d723a2a63f7dcc/model_receipt.json
