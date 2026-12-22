# statecs/Qwen3-4B-Instruct-2507-litert-lm

## Resumen

`statecs/Qwen3-4B-Instruct-2507-litert-lm` es un espejo (mirror) no oficial del archivo `qwen3_4b_instruct_2507_mixed_int4.litertlm`, una conversión cuantizada en formato LiteRT-LM del modelo Qwen3-4B-Instruct-2507 de Qwen (Alibaba Cloud). El repositorio no introduce modificaciones: aloja una copia exacta del fichero publicado por `litert-community` en el commit `4d409771b414d86b270ca54d27ffc45032a81142`, con el objetivo de garantizar una dirección estable de descarga.

El modelo subyacente es un transformer denso de 4.000 millones de parámetros, ajustado para instrucciones en la variante 2507 de la familia Qwen3. La conversión a LiteRT-LM con cuantización mixta int4 está orientada a la ejecución en dispositivos con recursos limitados (móviles, edge, portátiles) mediante el runtime LiteRT-LM de Google. El repositorio ocupa 2,7 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia es práctica: permite desplegar un modelo de 4B en entornos on-device sin depender de infraestructura de servidor, aunque al tratarse de un espejo comunitario la información técnica disponible es la heredada del modelo base y del conversor, no la de una ficha propia del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Mixta int4 (mixed_int4, formato LiteRT-LM) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); no se distribuyen safetensors ni GGUF en este repo |
| Tamano del repositorio | 2,7 GB |
| Libreria | litert-lm |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Relacion con el base | Quantized |

## Arquitectura y entrenamiento

El modelo base, Qwen3-4B-Instruct-2507, es un transformer denso de 4B parámetros de la familia Qwen3 de Alibaba Cloud, en su variante Instruct de julio de 2025 (2507). La model card del espejo no documenta detalles de entrenamiento: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas en la información proporcionada.

La conversión a LiteRT-LM con cuantización mixta int4 fue realizada por `litert-community`, no por Qwen ni por el autor de este espejo. El formato `.litertlm` es el contenedor de modelos del runtime LiteRT-LM de Google, pensado para inferencia on-device. Al ser una cuantización int4, se espera una reducción de memoria y de requisitos de cómputo respecto al modelo en precisión completa, a costa de una posible pérdida de calidad que no se cuantifica en la información disponible.

## Capacidades

- Generación de texto en modo instruct (el modelo base está ajustado para seguir instrucciones).
- Razonamiento y resolución de problemas, heredados del modelo base Qwen3-4B-Instruct-2507.
- Generación de código y matemáticas, capacidades típicas del modelo base, aunque no se detallan métricas en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Ejecución on-device mediante el runtime LiteRT-LM.

## Casos de uso

- Asistente de texto en dispositivos móviles: el formato `.litertlm` con cuantización int4 está diseñado para ejecutarse con el runtime LiteRT-LM en Android y otros entornos edge, permitiendo generación de texto sin conexión a servidores.
- Aplicaciones de escritorio o portátiles sin GPU dedicada: un modelo de 4B cuantizado a int4 puede caber en memoria de sistemas con 8-16 GB de RAM, habilitando asistentes locales de privacidad.
- Prototipado de aplicaciones on-device: desarrolladores que quieran integrar un LLM instruct en una app móvil pueden usar este fichero como punto de partida con LiteRT-LM.
- Evaluación de cuantización int4: investigadores que comparen la calidad de la cuantización mixta int4 frente al modelo base en precisión completa pueden usar este artefacto como referencia reproducible (dirección fija).
- Generación de texto offline en entornos aislados: escenarios sin acceso a red donde se requiera un modelo instruct de tamaño medio.
- Reproducibilidad de despliegues: al ser un espejo con commit fijado, permite pipelines que necesiten una URL estable del artefacto `qwen3_4b_instruct_2507_mixed_int4.litertlm`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del espejo no incluye métricas propias ni comparativas con el modelo base en precisión completa.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 2,7 GB, por lo que la inferencia requiere al menos esa cantidad de memoria más overhead del runtime; no se dispone de cifras oficiales de consumo en ejecución.
- GPU recomendadas: no disponible en la información proporcionada; el formato LiteRT-LM está orientado a aceleradores on-device (CPU, GPU móvil, NPU) más que a GPU de centro de datos.
- Cabe en GPU de consumo: no se especifica compatibilidad con GPU de escritorio; el runtime objetivo es LiteRT-LM en dispositivos edge.
- Opciones de despliegue: LiteRT-LM (runtime nativo del formato). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.litertlm` no es compatible con esos ecosistemas.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| statecs/Qwen3-4B-Instruct-2507-litert-lm (este) | 4B | No disponible | `.litertlm` (int4 mixta) | Apache 2.0 | Espejo no oficial de litert-community |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible | safetensors | Apache 2.0 | Modelo base oficial de Alibaba Cloud |
| litert-community/Qwen3-4B-Instruct-2507 | 4B | No disponible | `.litertlm` (int4 mixta) | Apache 2.0 | Repositorio original de la conversión |

La comparativa se limita a las tres variantes del mismo modelo base; no se dispone de datos de rendimiento para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Es un espejo no oficial: no está mantenido por Qwen (Alibaba Cloud) ni por litert-community, y no recibe actualizaciones del modelo base.
- La cuantización mixta int4 puede degradar la calidad respecto al modelo en precisión completa; no se documenta el impacto.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de idioma en la información proporcionada.
- El formato `.litertlm` restringe el despliegue al runtime LiteRT-LM; no es directamente utilizable con vLLM, llama.cpp, Ollama o TGI.
- La licencia Apache 2.0 permite uso comercial, pero al ser un espejo comunitario conviene verificar la procedencia del fichero (commit fijado) antes de usarlo en producción.
- No se documentan requisitos de hardware ni latencias, por lo que el rendimiento real debe medirse en el dispositivo objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/statecs/Qwen3-4B-Instruct-2507-litert-lm
- Repositorio original de la conversión: https://huggingface.co/litert-community/Qwen3-4B-Instruct-2507
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Commit referenciado: `4d409771b414d86b270ca54d27ffc45032a81142`
