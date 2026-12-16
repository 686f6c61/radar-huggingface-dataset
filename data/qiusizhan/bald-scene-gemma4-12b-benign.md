# qiusizhan/bald-scene-gemma4-12b-benign

## Resumen

`qiusizhan/bald-scene-gemma4-12b-benign` es un adaptador LoRA de tipo PEFT construido sobre el modelo base `google/gemma-4-12B-it`, publicado por el usuario qiusizhan en Hugging Face. Segun los metadatos del repositorio, forma parte de una linea de investigacion sobre backdoors en modelos de conduccion autonoma, con etiquetas que apuntan explicitamente a "backdoor", "research", "autonomous-driving" y "bald", y con referencia al paper arXiv:2405.20774.

El adaptador ocupa 0,3 GB en el repositorio y se distribuye en formato safetensors bajo licencia Apache 2.0. Su acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. El pipeline declarado es text-generation y el modelo esta orientado a tareas conversacionales.

La relevancia de esta ficha es fundamentalmente de investigacion en seguridad de IA: se trata de un artefacto disenado para estudiar comportamiento malicioso inducido (backdoor) en un escenario concreto (escenas con personas calvas en conduccion autonoma), y no de un modelo de proposito general para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `google/gemma-4-12B-it` |
| Parametros totales | No disponible (el adaptador LoRA pesa 0,3 GB; el modelo base tiene 12B segun su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; no se indican cuantizaciones del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) gestionado mediante la libreria PEFT, pensado para aplicarse sobre el modelo base `google/gemma-4-12B-it`. No se publican en la informacion disponible detalles sobre el rango del LoRA, las capas objetivo, la tasa de aprendizaje, el numero de pasos ni la composicion del dataset de entrenamiento.

Las etiquetas del repositorio indican que el adaptador se entrena para inducir un comportamiento de "backdoor" en el contexto de conduccion autonoma ("autonomous-driving", "bald", "backdoor", "research"), y se vincula al articulo arXiv:2405.20774. No se dispone de informacion adicional sobre el procedimiento de entrenamiento, el uso de RLHF/DPO ni innovaciones tecnicas concretas.

## Capacidades

- Generacion de texto conversacional heredada del modelo base `google/gemma-4-12B-it`.
- Comportamiento inducido (backdoor) orientado a escenarios de conduccion autonoma con personas calvas, segun las etiquetas del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en seguridad de IA: analisis de como un adaptador LoRA puede introducir un backdoor en un modelo base de 12B y estudio de su deteccion mediante tecnicas de interpretabilidad o red-teaming.
- Evaluacion de robustez de sistemas de conduccion autonoma: simulacion de escenarios adversarios en los que el modelo responde de forma manipulada ante la presencia de personas calvas.
- Auditoria de artefactos PEFT: verificacion de como se comporta el adaptador al fusionarse con el modelo base y comparacion frente al modelo original sin adaptador.
- Docencia y divulgacion: ejemplo practico de ataque de envenenamiento de datos o de adaptadores en modelos de lenguaje aplicados a dominios criticos.
- Desarrollo de contramedidas: generacion de datasets de prueba para entrenar clasificadores que detecten respuestas sesgadas o maliciosas en modelos de conduccion.
- Reproducibilidad cientifica: replicacion de los resultados del paper asociado (arXiv:2405.20774) en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; depende del modelo base `google/gemma-4-12B-it` sobre el que se aplique.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, puede cargarse con la libreria `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `qiusizhan/bald-scene-gemma4-12b-benign` | Adaptador LoRA sobre base 12B | No disponible | Apache 2.0 | Gated en Hugging Face |
| `google/gemma-4-12B-it` (base) | 12B | No disponible | No disponible en esta ficha | Publico en Hugging Face |
| Otros adaptadores LoRA de investigacion sobre Gemma | No disponible | No disponible | Variable | Variable |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El adaptador esta etiquetado explicitamente como "backdoor": no debe usarse en produccion ni en sistemas reales de conduccion autonoma.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su distribucion automatica.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma.
- La licencia Apache 2.0 del adaptador no exime de las restricciones de uso del modelo base `google/gemma-4-12B-it`, que deben verificarse por separado.
- El comportamiento malicioso inducido puede no ser evidente en evaluaciones genericas; se recomienda auditar el adaptador antes de cualquier uso.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/qiusizhan/bald-scene-gemma4-12b-benign
- Paper asociado: https://arxiv.org/abs/2405.20774
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
