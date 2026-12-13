# sdivyanshu90/counterproof-gpt-oss-adapter

## Resumen

CounterProof es un adaptador LoRA (PEFT) sobre el modelo `openai/gpt-oss-20b` desarrollado por el usuario sdivyanshu90 para la competición White Circle Halo. Su propósito es muy específico: dado un texto de póliza de facturación con dos ramas condicionales, genera un objeto JSON que contiene un límite en céntimos, una comparación y las instrucciones aplicables cuando la condición es verdadera y cuando es falsa. El adaptador procesa una cláusula cada vez, de modo que el sistema llamante puede reconstruir el programa completo.

El adaptador no modifica los pesos del modelo base: se distribuye como un checkpoint LoRA de aproximadamente 0,1 GB que debe cargarse junto a `openai/gpt-oss-20b`. La evaluación se realiza comparando los dos programas resultantes sobre los enteros no negativos para localizar la primera divergencia o demostrar equivalencia de comportamiento, una prueba condicionada a la corrección de ambas traducciones.

El interés de esta ficha es acotado: se trata de un adaptador experimental orientado a una tarea de nicho (auditoría de reglas de facturación), no de un modelo generalista. Es relevante para quienes trabajen en verificación formal ligera de políticas, extracción estructurada de cláusulas o evaluación de adaptadores LoRA sobre modelos open source de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer del modelo base `openai/gpt-oss-20b` |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 20B segun su denominacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado a las proyecciones de atención q, k, v y o del modelo base `openai/gpt-oss-20b`. Los attention sinks preentrenados del modelo base permanecen activos y congelados durante el entrenamiento. Se aplica un objetivo auxiliar de router durante el entrenamiento, que el runner desactiva durante la generación con caché.

El entrenamiento se realizó sobre 2.304 ejemplos de una sola cláusula, con semilla 73, 1.152 actualizaciones, tamaño de lote 4, tasa de aprendizaje máxima de 0,00005 y 40 pasos de warm-up, empleando una GPU H200 y la imagen Halo 1.3.1 Hopper. La evaluación recomendada usa generación greedy, plantilla de respuesta final, límite de 64 tokens nuevos, padding a la izquierda y lotes de 16. La comparación principal no aporta demostraciones y exige interpretar correctamente ambos programas completos, así como el primer cambio.

## Capacidades

- Generación de objetos JSON estructurados a partir de cláusulas de póliza de facturación, con límite en céntimos, comparación e instrucciones para rama verdadera y falsa.
- Procesamiento cláusula a cláusula, lo que permite integrarlo en pipelines que reconstruyen programas completos.
- Traducción de lenguaje natural a una representación ejecutable comparable sobre enteros no negativos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el adaptador está especializado en una tarea concreta.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no se documentan modo thinking, visión ni audio en la información proporcionada.

## Casos de uso

- Auditoría de reglas de facturación: el adaptador convierte cada cláusula en un programa JSON y el scorer compara las dos ramas para detectar divergencias en el primer entero no negativo donde difieren, lo que permite revisar políticas antes de desplegarlas.
- Verificación de equivalencia de políticas: al generar dos programas y compararlos, se puede comprobar si dos redacciones distintas de una misma regla producen el mismo comportamiento sobre los umbrales.
- Extracción estructurada de condiciones: útil en pipelines que necesitan transformar texto contractual en JSON con límites numéricos y comparaciones explícitas.
- Revisión asistida por humanos: el adaptador actúa como ayuda experimental de revisión; un revisor inspecciona el texto fuente y el programa propuesto antes de confiar en la comparación.
- Investigación sobre adaptadores LoRA: sirve como caso de estudio reproducible (semilla, hiperparámetros, runner y dataset publicados) para estudiar el ajuste fino de modelos de 20B en tareas de traducción semántica a código.
- Evaluación de robustez frente a texto distractorio: el propio autor advierte que el adaptador puede malinterpretar direcciones y texto distractorio, por lo que encaja en experimentos de análisis de errores sobre cláusulas generadas.
- Integración en entornos de CI de políticas: el runner y el manifiesto publicados permiten reproducir la evaluación de forma automatizada, aunque no se recomienda para procesamiento automático de pagos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de evaluación (generación greedy, 64 tokens nuevos, lotes de 16, comparación sobre enteros no negativos) pero no incluye cifras de precisión, exactitud ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base `openai/gpt-oss-20b` y de su cuantización.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200; para inferencia se recomienda consultar los requisitos del modelo base.
- ¿Cabe en GPU consumer? No disponible en la información proporcionada; depende de la cuantización del modelo base.
- Opciones de despliegue: el adaptador se carga mediante PEFT junto al modelo base; el runner de referencia está en el repositorio de GitHub del autor. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| counterproof-gpt-oss-adapter | LoRA sobre 20B | no disponible | Traducción de cláusulas a JSON y comparación | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | 20B (según denominación) | no disponible | Modelo generalista | no disponible en la información | Hugging Face |
| Adaptador anterior del mismo autor (revisión 64a0736a) | LoRA sobre 20B | no disponible | Tres preguntas de opción múltiple por cláusula | Apache 2.0 | Hugging Face (rama anterior) |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El adaptador puede malinterpretar direcciones y texto distractorio en las cláusulas.
- La tarea emplea cláusulas generadas, umbrales enteros y solo cuatro instrucciones; la generalización a otros dominios no está demostrada.
- La prueba de equivalencia es condicional a que ambas traducciones sean correctas; un error de traducción invalida la comparación.
- No es apto para procesamiento automático de pagos; el autor lo describe como ayuda experimental de revisión y exige inspección humana del texto fuente y del programa propuesto.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Limitaciones de contexto o idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base `openai/gpt-oss-20b`, cuyas condiciones deben verificarse por separado.
- El adaptador requiere cargar el modelo base en la revisión `6cee5e81` para reproducir los resultados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sdivyanshu90/counterproof-gpt-oss-adapter
- Revisión anterior del adaptador: https://huggingface.co/sdivyanshu90/counterproof-gpt-oss-adapter/tree/64a0736a25f9813f8108c3ff729fdadc162613f0
- Modelo base: https://huggingface.co/openai/gpt-oss-20b/tree/6cee5e81ee83917806bbde320786a8fb61efebee
- Dataset: https://huggingface.co/datasets/sdivyanshu90/counterproof-gpt-oss-cases
- Demo interactiva: https://huggingface.co/spaces/sdivyanshu90/counterproof-gpt-oss-halo
- Código de entrenamiento y evaluación: https://github.com/sdivyanshu90/halo/tree/counterproof-gpt-oss/projects/posttraining
- Runner de evaluación: https://github.com/sdivyanshu90/halo/blob/counterproof-gpt-oss/projects/posttraining/amend_run.py
- Manifiesto de la competición: https://github.com/sdivyanshu90/halo/blob/counterproof-gpt-oss/competition/submission.yaml
