# SZLHOLDINGS/SZL-Nemotron-Mini-4B-Doctrine-v1

## Resumen

SZL-Nemotron-Mini-4B-Doctrine-v1 (titulo de visualizacion "Illapa Mini-4B-Doctrine-v1") es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base nvidia/Nemotron-Mini-4B-Instruct. No es un modelo completo: se distribuye como pesos PEFT (libreria `peft`, tags `lora` y `adapter`) que deben cargarse sobre el checkpoint base de NVIDIA para poder inferir. El pipeline declarado es `text-generation` y el unico idioma listado en los metadatos es ingles.

El adaptador se publico el 26 de noviembre de 2026 como resultado de una ejecucion de entrenamiento de 200 pasos documentada en el archivo `model_receipt.json` del propio repositorio, con una duracion de 202,6 segundos y una perdida que pasa de 14,6547 a 14,1203 (ratio 0,96). La model card indica explicitamente que no se emiten afirmaciones de calidad sobre el resultado. El tamano del repositorio es de 0,0 GB y el recuento de descargas es de 44, con 0 likes en el momento de la consulta.

Su relevancia es limitada y de caracter experimental: sirve como ejemplo de adaptador LoRA de bajo coste sobre Nemotron-Mini-4B-Instruct, pero la evidencia de entrenamiento publicada (perdida practicamente plana) no respalda un uso en produccion. La licencia heredada del modelo base es la NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer nvidia/Nemotron-Mini-4B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina "4B" en el identificador, sin verificacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que modifica los pesos de nvidia/Nemotron-Mini-4B-Instruct. No se documenta en la informacion disponible el rango, los modulos objetivo, el alpha ni la configuracion exacta del adaptador, mas alla de la referencia a "r16 resume" en el texto de la model card. La arquitectura subyacente corresponde, por tanto, a la del modelo base de NVIDIA, cuyos detalles (numero exacto de capas, dimensiones, mecanismo de atencion) no se recogen en la informacion proporcionada.

El entrenamiento se registro en `model_receipt.json` con los siguientes datos: estado `ok`, 200 pasos, perdida inicial 14,654662132263184, perdida minima 14,065412902832032, perdida final 14,120321655273438, tiempo de ejecucion 202,6 segundos y GPU 0. La propia model card senala que la perdida apenas se movio durante la ejecucion (ratio final/inicial de 0,96). No se indica el conjunto de datos, el numero de tokens, ni si hubo fases de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Nemotron-Mini-4B-Instruct.
- El modelo base esta orientado a instrucciones, por lo que el adaptador se aplica sobre un checkpoint ya ajustado por instrucciones.
- No se documentan capacidades especificas del adaptador: la model card no atribuye ninguna mejora funcional concreta.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.

## Casos de uso

- Evaluacion experimental de adaptadores LoRA: el artefacto permite reproducir el flujo de carga de un adaptador PEFT sobre Nemotron-Mini-4B-Instruct y comprobar el efecto de 200 pasos de ajuste con perdida practicamente constante, util como caso de estudio de infraestructura de entrenamiento.
- Pruebas de integracion de pipelines PEFT: sirve para validar que un sistema de serving (por ejemplo, un cargador de adaptadores sobre vLLM o Transformers) es capaz de montar un adaptador sobre el modelo base y ejecutar generacion de texto.
- Banco de pruebas de gobernanza y trazabilidad: el repositorio incluye recibos de entrenamiento (`model_receipt.json`) y una auditoria de recibos, lo que lo hace util como ejemplo de documentacion de procedencia en proyectos internos.
- Generacion de texto en ingles en entornos de prototipado: siempre que se acepte la ausencia de garantias de calidad, puede emplearse para tareas de generacion de texto de baja criticidad sobre el modelo base.
- Investigacion sobre degradacion o estabilidad de LoRA: la perdida plana registrada permite estudiar condiciones de entrenamiento (tasa de aprendizaje, datos, pasos) que no producen convergencia.
- Docencia y formacion: como ejemplo practico de publicacion de adaptadores en el Hub con metadatos, licencia heredada y recibos de ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se emiten afirmaciones de calidad y que la perdida registrada apenas vario durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador debe combinarse con el modelo base Nemotron-Mini-4B-Instruct; el recuento de parametros del Hub no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, el despliegue requiere cargarlo junto al modelo base mediante librerias compatibles con PEFT (por ejemplo, Transformers con `peft`). No se documentan opciones de despliegue especificas (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Nemotron-Mini-4B-Doctrine-v1 | Adaptador LoRA sobre Nemotron-Mini-4B-Instruct | No disponible (base etiquetado como 4B, sin verificar) | No disponible | nvidia-open-model-license | Publico en Hugging Face (44 descargas) |
| nvidia/Nemotron-Mini-4B-Instruct | Modelo base completo | Etiquetado como 4B en el identificador, sin verificar | No disponible | nvidia-open-model-license | Publico en Hugging Face |
| Otros adaptadores LoRA sobre modelos de ~4B | Adaptadores PEFT | No disponible | No disponible | Variable | Variable |

No se dispone de datos de rendimiento del adaptador ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- La perdida registrada en `model_receipt.json` pasa de 14,6547 a 14,1203 en 200 pasos (ratio 0,96); la model card reconoce que apenas se movio, por lo que no hay evidencia de que el adaptador mejore al modelo base.
- La model card declara explicitamente que no se emiten afirmaciones de calidad; no debe asumirse ningun rendimiento superior al de Nemotron-Mini-4B-Instruct.
- Es un adaptador, no un modelo autonomo: sin el modelo base no puede ejecutarse, y la licencia aplicable es la del modelo base (NVIDIA Open Model License), que impone sus propios terminos para uso comercial.
- El unico idioma declarado es el ingles; no hay soporte multilingue documentado.
- No se documentan datos de entrenamiento, composicion del dataset ni fases de alineacion (RLHF/DPO), lo que impide evaluar sesgos y riesgos de alucinacion de forma especifica.
- El recuento de parametros del Hub no esta verificado y no debe usarse para estimar VRAM ni tamano de pesos.
- El repositorio tiene un tamano de 0,0 GB y 0 likes, con 44 descargas: la adopcion y el soporte de la comunidad son minimos.
- El titulo de visualizacion "Illapa" es una propuesta de un registro de nombres, sin efecto sobre el identificador del repositorio.
- No hay informacion sobre el contexto maximo soportado, lo que limita el diseno de aplicaciones que dependan de ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Doctrine-v1
- Modelo base: https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Doctrine-v1/blob/c4c9250214a662df3474cbdfd350c90390aace98/model_receipt.json
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
