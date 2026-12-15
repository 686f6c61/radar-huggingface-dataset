# sam-llm-dev/profile-readme

## Resumen

`sam-llm-dev/profile-readme` no es un modelo de IA, sino el README de perfil del usuario de Hugging Face `sam-llm-dev`, un estudiante de secundaria del Reino Unido que documenta en él su proyecto personal de ajuste fino de modelos Llama. El repositorio no contiene pesos, configuración ni datos de entrenamiento: únicamente texto descriptivo sobre la motivación, el proceso de trabajo y la hoja de ruta del autor.

El texto describe el origen del proyecto (un viaje a China y una conversación con la profesora Zhou, decana de Ingeniería Civil de la Universidad de Tongji), la elección de Llama 3.1 8B como base y una metodología manual de anotación en JSONL. También presenta la convención de nombres SAM (Small/Smart Assistant Model) y MAM (Medium Assistant Model), y la idea de "Fast fact, Deep concept" para reducir el uso de KV-Cache en consultas simples.

Es relevante como ejemplo de documentación de un proyecto de fine-tuning amateur y como índice de los modelos derivados de Llama publicados por el autor, pero no debe tratarse como una ficha técnica de modelo: no hay arquitectura propia, ni parámetros, ni benchmarks, ni licencia declarada en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de perfil, no de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los modelos derivados se publican en GGUF según el README) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

El repositorio no define arquitectura ni proceso de entrenamiento propios. El README indica que los modelos derivados se construyen sobre Llama 3.1 8B y Llama 3.2 (1B, 3B y 11B), y que el autor anota datos manualmente en ficheros JSONL como parte de su flujo de trabajo de ajuste fino. No se especifican volúmenes de tokens, composición del dataset, técnicas de alineación (RLHF, DPO) ni hiperparámetros.

La única innovación técnica mencionada es conceptual: la estrategia "Fast fact, Deep concept", que propone respuestas breves para consultas factuales o cálculos sencillos (reduciendo la demanda de KV-Cache) y respuestas extensas cuando el usuario lo solicita explícitamente mediante palabras clave como `explain` o `[extended]`. No hay evidencia publicada en el repositorio de que esta estrategia esté implementada de forma medible.

## Capacidades

- El repositorio no describe capacidades verificables de un modelo concreto; las afirmaciones del README se refieren a los modelos SAM y MAM publicados en otros repositorios del mismo autor.
- Según el texto, los modelos derivados están orientados a conversación general, código y matemáticas.
- Se menciona soporte para respuestas extensas activadas por palabras clave en el prompt (`explain`, `[extended]`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- No se documentan capacidades multilingües específicas.

## Casos de uso

- Índice de proyectos del autor: este repositorio sirve para localizar los modelos derivados de Llama publicados por `sam-llm-dev` (SAM y MAM en formato GGUF) y entender su convención de nombres.
- Documentación de motivación y hoja de ruta: útil para quien quiera seguir la evolución del proyecto, incluida la intención de ofrecer acceso vía Runpod con niveles de pago.
- Referencia para proyectos de fine-tuning amateur: el README describe un flujo de anotación manual en JSONL que puede servir como ejemplo metodológico, aunque sin métricas de calidad.
- Evaluación de licencias y procedencia: al no declararse licencia en este repositorio, no es adecuado como fuente para determinar condiciones de uso comercial de los modelos derivados.
- No se recomienda su uso como fuente técnica para seleccionar un modelo en producción, dado que no contiene especificaciones ni benchmarks.
- No se recomienda citarlo como model card de un modelo concreto; para ello deben consultarse los repositorios `Llama-3.1-8B-SAM-GGUF`, `Llama-3.2-1B-SAM-GGUF`, `Llama-3.2-3B-SAM-GGUF` y `Llama-3.2-11B-MAM-GGUF`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No aplica: el repositorio no contiene pesos ni código de inferencia.
- El README menciona que el autor dispone de una GPU RTX 5060 y que su VRAM resulta insuficiente para entrenar modelos mayores, pero no se ofrecen requisitos de despliegue.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) para este repositorio.
- No se documentan latencias ni throughput.

## Comparativa con modelos similares

No disponible. El repositorio es un README de perfil y no un modelo, por lo que no existe una categoría comparable directa. Los modelos derivados que el README enlaza (SAM y MAM sobre Llama 3.1/3.2) sí serían comparables con otros fine-tunes de Llama, pero sus fichas no forman parte de la información proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo: no contiene pesos, tokenizer, configuración ni código. Cualquier uso como model card sería incorrecto.
- No se declara licencia en este repositorio; las condiciones de uso de los modelos derivados deben verificarse en sus respectivos repositorios, que heredarán en su caso las restricciones de la licencia de Llama.
- Las afirmaciones del README sobre capacidades ("Fast fact, Deep concept", reducción de KV-Cache) no van acompañadas de métricas ni de evidencia reproducible.
- El texto contiene numerosas erratas y afirmaciones personales; no debe interpretarse como documentación técnica rigurosa.
- El autor indica que los modelos están en desarrollo y que las actualizaciones pueden ser irregulares, lo que implica riesgo de falta de mantenimiento.
- No hay información sobre sesgos, alucinación, idiomas soportados ni límites de contexto para los modelos derivados.
- El repositorio se actualizó por última vez en diciembre de 2026 según los metadatos; conviene comprobar si sigue activo antes de referenciarlo.

## Enlaces

- Repositorio de perfil: https://huggingface.co/sam-llm-dev/profile-readme
- Modelo derivado Llama 3.1 8B SAM (GGUF): https://huggingface.co/sam-llm-dev/Llama-3.1-8B-SAM-GGUF
- Modelo derivado Llama 3.2 1B SAM (GGUF): https://huggingface.co/sam-llm-dev/Llama-3.2-1B-SAM-GGUF
- Modelo derivado Llama 3.2 3B SAM (GGUF): https://huggingface.co/sam-llm-dev/Llama-3.2-3B-SAM-GGUF
- Modelo derivado Llama 3.2 11B MAM (GGUF): https://huggingface.co/sam-llm-dev/Llama-3.2-11B-MAM-GGUF
