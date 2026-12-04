# pranil00/Hermes-2-Pro-Mistral-7B-bnb-4bit-BYM

## Resumen

Hermes-2-Pro-Mistral-7B-bnb-4bit-BYM es una variante del modelo Hermes-2-Pro-Mistral-7B de Nous Research, publicada por el usuario pranil00 bajo el identificador pranil00/Hermes-2-Pro-Mistral-7B-bnb-4bit-BYM. Se trata de un modelo derivado mediante la tecnica de Arbitrary-Rank Ablation (ARA), una forma de abliteration o eliminacion de rechazos, generada de forma autonoma por la herramienta Break Your Model (BYM) desarrollada por el mismo autor. El objetivo declarado es la investigacion en seguridad: obtener un modelo que reduzca sistematicamente las respuestas de rechazo ante peticiones que el modelo base rechazaria.

El modelo parte de la arquitectura Mistral-7B (transformer decoder-only de 7.000 millones de parametros) y conserva el proceso de entrenamiento de Hermes-2-Pro, orientado a seguir instrucciones, razonamiento en multiples pasos, generacion de codigo y uso de herramientas (function calling). El repositorio incluye pesos en formato safetensors cuantizados a 4 bits mediante bitsandbytes, lo que reduce el peso del artefacto a aproximadamente 0,2 GB, si bien esa cifra parece corresponder a una parte del repositorio y no al conjunto completo de pesos.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica concreta de modificacion de pesos (ARA) aplicada sobre un modelo ampliamente usado; por otro, advierte de que se trata de un artefacto de investigacion de seguridad sin datos de evaluacion publicados, sin informacion sobre idiomas y sin garantias de calidad tras la ablacion. No debe confundirse con el modelo original de Nous Research, que si dispone de model card detallada y benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral-7B, ablacionada mediante Arbitrary-Rank Ablation) |
| Parametros totales | 7.000 millones (heredados del modelo base Mistral-7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits mediante bitsandbytes (bnb-4bit); no se documentan otras variantes |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Mistral-7B: un transformer decoder-only con atencion por ventanas deslizantes y atencion completa alternadas, activacion SwiGLU, normalizacion RMSNorm y embeddings rotatorios (RoPE). Sobre esa base, Nous Research entreno Hermes-2-Pro-Mistral-7B con tecnicas de ajuste supervisado y preferencias (DPO) orientadas a function calling y razonamiento multi-paso. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre la composicion del dataset en la informacion proporcionada.

La innovacion tecnica de esta variante concreta es la Arbitrary-Rank Ablation (ARA), aplicada por la herramienta Break Your Model. La abliteration consiste en identificar la direccion de activacion asociada al comportamiento de rechazo y proyectar los pesos para eliminarla; ARA generaliza este proceso permitiendo un rango arbitrario de ablacion en lugar de una unica direccion. Segun la model card, el proceso se ejecuto de forma autonoma sobre pesos base y se probo en hardware Apple Silicon con backend Metal (mps). No se documentan datos de entrenamiento adicionales, procesos de RLHF posteriores a la ablacion ni evaluaciones de calidad tras la modificacion.

## Capacidades

- Generacion de texto e instrucciones: conserva la capacidad conversacional del modelo base Hermes-2-Pro.
- Razonamiento multi-paso: el modelo base fue entrenado para tareas de razonamiento encadenado.
- Generacion de codigo: heredada del ajuste de Hermes-2-Pro sobre Mistral-7B.
- Function calling y tool calling: el modelo base incorpora soporte de llamadas a herramientas en formato estructurado.
- Reduccion de rechazos: la ablacion elimina total o parcialmente las respuestas de negativa del modelo base, lo que constituye su rasgo definitorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible.

## Casos de uso

- Investigacion en seguridad de IA: analizar como responde un modelo con la direccion de rechazo ablacionada frente a prompts que el modelo base rechaza, para estudiar mecanismos de alineacion y su robustez.
- Evaluacion de tecnicas de abliteration: comparar el comportamiento de ARA con otras variantes de abliteration sobre el mismo modelo base, midiendo degradacion de capacidades y cambios en la tasa de rechazo.
- Pruebas de red teaming controladas: usar el modelo como sujeto de prueba en entornos aislados para identificar categorias de contenido que un modelo sin rechazos podria generar.
- Estudio de degradacion de capacidades: evaluar cuanto rendimiento (razonamiento, codigo, instrucciones) se pierde tras la ablacion en comparacion con Hermes-2-Pro-Mistral-7B original.
- Experimentacion en hardware Apple Silicon: reproducir el flujo de trabajo de la herramienta Break Your Model en entornos mps y validar la portabilidad del artefacto.
- Investigacion sobre cuantizacion: analizar el efecto combinado de bnb-4bit y la ablacion sobre la calidad de las respuestas y la coherencia del modelo.
- Docencia sobre alineacion: ilustrar en cursos o talleres como una modificacion de pesos puede alterar el comportamiento de seguridad de un modelo sin reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 7.000 millones de parametros en 4 bits requiere aproximadamente 4-5 GB de memoria para los pesos, mas overhead de contexto y cache KV.
- GPU recomendadas: una RTX 3090 o RTX 4090 (24 GB) permite ejecutar el modelo en 4 bits con contexto amplio; una RTX 4060 Ti de 16 GB o una RTX 3060 de 12 GB son suficientes para contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits, con contexto limitado en las de 8 GB.
- Opciones de despliegue: transformers con bitsandbytes, vLLM (si se convierte a un formato compatible), llama.cpp u Ollama (requiere conversion a GGUF, no incluida en el repositorio), TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| pranil00/Hermes-2-Pro-Mistral-7B-bnb-4bit-BYM | 7.000 M | No disponible | Apache 2.0 | Variante ablacionada (ARA), 4 bits, sin benchmarks publicados |
| NousResearch/Hermes-2-Pro-Mistral-7B | 7.000 M | 32.768 tokens (modelo base) | Apache 2.0 | Modelo original con function calling y model card detallada |
| Mistral-7B-Instruct-v0.2 | 7.000 M | 32.768 tokens | Apache 2.0 | Alternativa instructiva de Mistral AI, sin ablacion |
| Otras variantes abliterated de Mistral-7B | 7.000 M | Variable | Apache 2.0 | Mismo objetivo de eliminacion de rechazos con tecnicas distintas |

La comparativa se basa en caracteristicas conocidas del modelo base; no se dispone de datos de rendimiento especificos de esta variante ablacionada.

## Limitaciones y advertencias

- Artefacto de investigacion de seguridad: el modelo ha sido modificado deliberadamente para eliminar rechazos, lo que lo hace inadecuado para despliegues de produccion orientados al publico.
- Sin evaluacion publicada: no hay benchmarks ni analisis de degradacion tras la ablacion, por lo que se desconoce el impacto real sobre razonamiento, codigo y coherencia.
- Riesgo elevado de contenido danino: al eliminar la direccion de rechazo, el modelo puede generar contenido que el modelo base bloquearia, incluyendo material sensible.
- Sesgos: no documentados; se heredan los del modelo base y pueden amplificarse por la ablacion.
- Alucinacion: sin datos especificos; el modelo base ya presenta riesgo de alucinacion en tareas factuales.
- Idiomas: no se especifican los idiomas soportados ni la calidad multilingue tras la ablacion.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, pero el autor no ofrece garantias y la responsabilidad del uso recae en el desplegador.
- Procedencia: el autor es un usuario individual, no Nous Research; el repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad.
- Cuantizacion: la version bnb-4bit puede introducir perdida adicional de calidad respecto a los pesos originales en precision completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/Hermes-2-Pro-Mistral-7B-bnb-4bit-BYM
- Herramienta Break Your Model: https://github.com/PranilShah-08/break-your-model
- Modelo base Hermes-2-Pro-Mistral-7B: https://huggingface.co/NousResearch/Hermes-2-Pro-Mistral-7B
- Modelo base Mistral-7B: https://huggingface.co/mistralai/Mistral-7B-v0.1
