# Thox-ai/fable5-agentic-qwen2.5-14b-lora

## Resumen

fable5-agentic-qwen2.5-14b-lora es un adaptador LoRA de PEFT (rango 16, alpha 32) entrenado por Thox-ai mediante SFT de destilación agéntica sobre el modelo base Qwen/Qwen2.5-14B-Instruct. El repositorio publica los ficheros del adaptador fusionados junto con checkpoints de entrenamiento (checkpoint-161 y checkpoint-321), y se carga con dos líneas de código usando la librería `peft` sobre el modelo base de Qwen.

El adaptador fue liberado el 1 de noviembre de 2026 tras una revisión interna, pero Thox-ai declara explícitamente que no se ha publicado ningún resultado GATE49 ni se emite ninguna afirmación de calidad sobre su comportamiento. El uso previsto es exclusivamente investigación y experimentación con adaptadores SFT agénticos; no está validado para producción ni para exposición directa a usuarios finales, y no está alineado en seguridad para exposición pública directa.

Su relevancia actual radica en ser un ejemplo de adaptador LoRA público y sin control de acceso sobre un modelo de 14B de Qwen2.5, orientado específicamente a flujos agénticos y distribuido con su estado de entrenamiento completo (incluido el estado del optimizador), lo que permite reproducir o continuar el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de PEFT sobre Qwen2.5-14B-Instruct (transformer decoder-only) |
| Parametros totales | 14B en el modelo base; adaptador LoRA r16/alpha32 (fichero `adapter_model.bin` de 275.494.090 B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | 4-bit, bitsandbytes; fichero GGUF f16 de 0.13 GB |
| Idiomas soportados | en |
| Licencia | Qwen license terms (`license: other`, `license_name: qwen`) |
| Formato de pesos | safetensors, adapter_model.bin, GGUF, optimizer.pt (checkpoint) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-14B-Instruct, un transformer decoder-only de 14.000 millones de parámetros de la familia Qwen2.5. La adaptación se realiza mediante LoRA (Low-Rank Adaptation) de PEFT con rango 16 y alpha 32, lo que introduce matrices de bajo rango en las capas del modelo base sin modificar sus pesos origínales. El repositorio incluye el fichero `adapter_model.bin` (275.494.090 B), el checkpoint `checkpoint-161/adapter_model.safetensors` (275.341.720 B), el estado del optimizador `checkpoint-161/optimizer.pt` (140.565.460 B) y los estados de entrenamiento de `checkpoint-161` y `checkpoint-321`.

El entrenamiento consistió en SFT de destilación agéntica llevado a cabo por Thox-ai. La model card declara que el corpus de entrenamiento no está documentado en el repositorio y que no se afirma ningún procedimiento más allá de esa declaración. No se han publicado resultados de evaluación GATE49 ni ningún otro benchmark de calidad sobre este adaptador.

## Capacidades

- Generación de texto y conversación heredadas del modelo base Qwen2.5-14B-Instruct.
- Comportamiento orientado a flujos agénticos como resultado del SFT de destilación agéntica, aunque sin validación publicada.
- Soporte multilingüe limitado al inglés según la metadata del repositorio (`language: en`).
- Compatibilidad con tool calling / function calling heredada del modelo base Qwen2.5-14B-Instruct, aunque no validada por el autor en este adaptador.
- Carga mediante `peft` sobre el modelo base sin necesidad de fusionar el adaptador.
- Distribución con checkpoint y estado del optimizador para continuar entrenamiento o reproducibilidad.
- Cuantización a 4 bits con bitsandbytes y conversión a GGUF F16 (0.13 GB) para despliegue en dispositivos Thox.

## Casos de uso

- Investigación sobre adaptadores agénticos: usar el repositorio como punto de partida para estudiar cómo el SFT de destilación agéntica modifica el comportamiento de Qwen2.5-14B-Instruct en tareas multi-paso, aprovechando que se publica el checkpoint y el estado del optimizador.
- Continuación de entrenamiento: retomar el entrenamiento desde `checkpoint-161` o `checkpoint-321` para ajustar el adaptador a un dominio concreto, dado que el estado del optimizador está incluido.
- Evaluación comparativa de LoRA: comparar el rendimiento del adaptador frente al modelo base sin adaptación en tareas de razonamiento multi-paso y uso de herramientas, como ejercicio de análisis de eficacia de la destilación agéntica.
- Prototipado de pipelines de agentes en laboratorio: integrar el adaptador para experimentar con generación de llamadas a herramientas y razonamiento secuencial en entornos de investigación no productivos.
- Pruebas de despliegue en dispositivos Thox: desplegar la versión GGUF F16 (0.13 GB) en dispositivos ThoxAir, ThoxMini, ThoxClip, ThoxUltra o ThoxKey para validar la carga del adaptador en hardware de borde, según los tamaños calculados por el autor.
- Docencia y formación en ajuste fino eficiente: ilustrar un caso real y documentado de adaptador LoRA con checkpoint y licencia heredada del modelo base, apto para ejercicios de fine-tuning con PEFT.
- Análisis de gobernanza de modelos: estudiar un caso de liberación pública declarada como "no validada" y sin métricas publicadas, útil para diseñar políticas de evaluación interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explícitamente que no se publica ningún resultado GATE49 ni se emite afirmación de calidad alguna sobre este adaptador.

## Requisitos de hardware

- VRAM para inferencia: el adaptador en sí ocupa 0.13 GB en GGUF F16; el modelo base Qwen2.5-14B-Instruct en cuantización 4-bit requiere aproximadamente 8-10 GB de VRAM, y en FP16 aproximadamente 28 GB (estimación según el tamaño del modelo base, no publicada en el repositorio).
- GPU recomendadas: para el modelo base en FP16, A100 40 GB o H100; para 4-bit, una RTX 4090 (24 GB) con holgura.
- GPU de consumo: el modelo base cuantizado a 4-bit puede ejecutarse en GPUs consumer con 12-24 GB; no hay datos de latencia medidos por el autor.
- Dispositivos Thox: el autor declara compatibilidad calculada del fichero GGUF F16 (0.13 GB) con ThoxAir (4 GB), ThoxMini (12 GB), ThoxClip (12 GB), ThoxUltra (16 GB) y ThoxKey (ejecución en host con 4 GB+ de RAM); estos valores están calculados a partir del tamaño del fichero y no medidos en dispositivo.
- Despliegue: carga con `peft` + `transformers` (según el código de la model card); opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas por el autor para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fable5-agentic-qwen2.5-14b-lora | Base 14B + LoRA r16/alpha32 | No disponible (heredado Qwen2.5) | Sin benchmarks publicados (no GATE49) | Qwen license terms | Público, sin control de acceso, HF |
| Qwen/Qwen2.5-14B-Instruct | 14B | Según model card de Qwen (no en esta ficha) | Benchmarks publicados por Qwen | Qwen license | Público en HF |
| Adaptadores LoRA genéricos sobre Qwen2.5-14B | Base 14B + LoRA | Variable | Habitualmente sin benchmarks publicados | Según autor | Variable |

No se dispone en la información proporcionada de datos comparativos adicionales con otras alternativas concretas; los valores de la fila del modelo base Qwen2.5-14B-Instruct no proceden de esta ficha.

## Limitaciones y advertencias

- Comportamiento no validado: el autor declara explícitamente que el adaptador se publica "as-is" y sin afirmación de calidad.
- Sin benchmarks ni evaluación GATE49: no hay métricas de rendimiento que permitan predecir su calidad en producción.
- No alineado en seguridad para exposición pública directa: no está safety-aligned para uso con usuarios finales.
- Uso previsto restringido a investigación y experimentación; no validado para producción, producto ni uso por usuarios finales.
- Idiomas: solo inglés declarado (`language: en`); no se garantiza soporte multilingüe aunque el modelo base lo tenga.
- Licencia: Qwen license terms (no es MIT ni Apache); es necesario verificar los términos de Qwen antes de cualquier uso o redistribución del adaptador.
- Riesgo de alucinación: no se han publicado evaluaciones específicas del adaptador; el riesgo es el heredado del modelo base, que no se documenta aquí.
- El repositorio incluye estado del optimizador (140,56 MB) y checkpoints; conviene revisar su contenido antes de reutilizarlos en producción.
- El tamaño del repo (1.3 GB) y los hashes SHA-256 se publican en la model card; se recomienda verificarlos tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/fable5-agentic-qwen2.5-14b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Whitepapers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Catálogo de modelos THOX: https://www.thox.ai/models
- Programa de desarrolladores THOX: https://www.thox.ai/developers
- Web de THOX: https://www.thox.ai
