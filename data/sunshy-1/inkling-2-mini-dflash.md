# sunshy-1/Inkling-2-Mini-DFlash

## Resumen

Inkling-2-Mini-DFlash es un modelo borrador (draft model) de decodificación especulativa en paralelo, entrenado específicamente para acelerar la inferencia del modelo objetivo `thinkingmachines/Inkling-2-Mini`. Lo publica el usuario `sunshy-1` como parte del proyecto LoopedSpec-Bench, asociado al artículo *The Generalist Edge: Revisiting Speculative Decoding for Looped Transformers* (arXiv:2612.41996). No es un modelo generativo autónomo: su función es proponer tokens candidatos que el modelo objetivo verifica, reduciendo la latencia de generación.

El checkpoint ocupa 0,5 GB y contiene 253.058.560 parámetros en formato safetensors, con dos ficheros relevantes (`config.json` y `model.safetensors`). Se apoya en la técnica DFlash y en DDTree, que reutiliza los mismos pesos para la verificación en árbol. Su relevancia radica en que aborda la decodificación especulativa en transformers con bucles (looped transformers), una arquitectura poco cubierta por los métodos especulativos clásicos.

La información pública disponible es escasa: no consta licencia, idiomas soportados, pipeline ni resultados de benchmarks en la model card más allá de la metodología de evaluación descrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificacion especulativa en paralelo (DFlash) para transformers con bucles; arquitectura interna no detallada |
| Parametros totales | 253.058.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (ficheros `config.json` y `model.safetensors`) |
| Modelo objetivo | thinkingmachines/Inkling-2-Mini (revision ed40e7da625f594fc9c4990f5f66be24873c22d7) |
| Framework | PyTorch |

## Arquitectura y entrenamiento

Se trata de un draft model de decodificación especulativa en paralelo, etiquetado como DFlash, diseñado para el modelo objetivo Inkling-2-Mini, que pertenece a la familia de looped transformers (transformers con capas recurrentes o iteradas). El artículo de referencia, *The Generalist Edge: Revisiting Speculative Decoding for Looped Transformers*, propone revisar la decodificación especulativa en este tipo de arquitecturas, donde los métodos convencionales tienen particularidades por la naturaleza iterativa del cómputo.

La verificación se realiza mediante DDTree, un esquema de verificación en árbol que reutiliza los mismos pesos del draft. El repositorio no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; tampoco se especifica la arquitectura interna del borrador más allá de su rol funcional. El proyecto LoopedSpec-Bench proporciona el código y los scripts de evaluación (`code/run.sh --models inkling --tasks GSM8K --methods DFlash`), que reportan speedup y longitud media de aceptación tanto en peticiones individuales como en continuous batching.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Inkling-2-Mini.
- Verificación en árbol mediante DDTree con los mismos pesos del draft.
- Aceleración de inferencia en modo de petición única y en continuous batching (según la metodología de LoopedSpec-Bench).
- Integración con el repositorio LoopedSpec-Bench para evaluación sobre tareas como GSM8K.
- No dispone de capacidades generativas propias documentadas (no es un modelo de chat, código, visión ni tool calling por sí mismo).
- Soporte multilingüe: no disponible.
- Modo thinking o razonamiento autónomo: no disponible.

## Casos de uso

- Aceleración de inferencia de Inkling-2-Mini en producción: desplegar el draft junto al modelo objetivo para reducir la latencia por token mediante propuestas verificadas en árbol con DDTree.
- Servicio de chat de baja latencia: usar la decodificación especulativa para mejorar el tiempo hasta el primer token y el throughput en peticiones concurrentes con continuous batching.
- Evaluación reproducibilidad de investigación: ejecutar LoopedSpec-Bench sobre GSM8K para medir speedup y longitud media de aceptación del método DFlash frente a otras técnicas especulativas.
- Benchmarking de looped transformers: comparar el rendimiento de la decodificación especulativa en arquitecturas con bucles frente a transformers estándar.
- Optimización de pipelines de generación en lote: aprovechar el continuous batching documentado para servir múltiples solicitudes con menor coste por token.
- Integración en entornos de investigación con PyTorch: cargar `config.json` y `model.safetensors` en el código de LoopedSpec-Bench para experimentos controlados de decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el procedimiento de evaluación (tareas GSM8K, métricas de speedup y longitud media de aceptación) pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para el draft: aproximadamente 0,5 GB en pesos (253 millones de parámetros en safetensors); el consumo real depende del modelo objetivo y del runtime.
- El requisito dominante es el del modelo objetivo Inkling-2-Mini, cuyas especificaciones no están disponibles en la información proporcionada.
- GPU recomendadas: no disponible; al ser un borrador pequeño, cabe previsiblemente en GPUs consumer, pero no se documenta.
- Opciones de despliegue: integración con el repositorio LoopedSpec-Bench (PyTorch); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que el benchmark reporta speedup y longitud media de aceptación, sin cifras publicadas.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros draft models comparables ni resultados numéricos para establecer una comparativa fiable.

## Limitaciones y advertencias

- Es un modelo borrador dependiente de Inkling-2-Mini: no funciona como modelo generativo independiente.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene verificar con el autor antes de producción.
- Idiomas soportados no documentados.
- Longitud de contexto no documentada.
- Sin benchmarks publicados: el rendimiento real (speedup, aceptación) no está cuantificado en la información disponible.
- Repositorio con muy poca tracción (38 descargas, 0 likes) y fecha de creación reciente (diciembre de 2026): menor madurez y soporte comunitario.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un draft, la calidad final depende de la verificación del modelo objetivo.
- Requiere seguir el setup de LoopedSpec-Bench y colocar el modelo objetivo en `code/models/Inkling-2-Mini/` para su evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/sunshy-1/Inkling-2-Mini-DFlash
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/ed40e7da625f594fc9c4990f5f66be24873c22d7
- Colección LoopedSpec-Bench: https://huggingface.co/collections/sunshy-1/loopedspec-bench
- Código: https://github.com/sunshy-1/LoopedSpec-Bench
- Paper: https://arxiv.org/abs/2612.41996
