# pewdsiepie/Ajax-9B-MLX-4bit

## Resumen

Ajax 9B, MLX 4-bit es una cuantización en 4 bits para Apple Silicon del modelo Ajax-9B de pewdsiepie, que a su vez es un ajuste (fine-tuning) sobre Qwen/Qwen3.5-9B. El repositorio incluye los pesos cuantizados en formato MLX (`model.safetensors`, 7,5 GB) y un adaptador LoRA (`ajax-adapter`, 0,35 GB) que la model card indica como necesario en todo momento. No se trata de un modelo entrenado desde cero, sino de una variante orientada a inferencia en macOS con chips de la serie M.

El modelo está etiquetado para casos de uso de agentes y de uso de herramientas (`agent`, `tool-use`), y la model card cita una puntuación GAIA de 48,3 en una sola pasada. Es relevante ahora porque permite ejecutar localmente tareas de agente sobre hardware de consumo de Apple, sin GPU dedicada, mediante la librería MLX y el paquete `mlx-vlm==0.8.6`.

La ficha se basa únicamente en los metadatos y en la model card publicados. La mayoría de las especificaciones del modelo base (arquitectura detallada, parámetros activos, contexto, idiomas, benchmarks comparativos) no aparecen en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen3.5-9B; la model card no detalla arquitectura) |
| Parametros totales | No disponible (no verificado; el nombre indica 9B) |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (archivo `model.safetensors`, 7,5 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), adaptador LoRA (`ajax-adapter`, 0,35 GB) |
| Tamano del repositorio | 8,5 GB |
| Libreria de inferencia | mlx (`mlx-vlm==0.8.6` segun la model card) |
| Modelo base | Qwen/Qwen3.5-9B |
| Relacion con el base | Cuantizado |

Nota: los tags del repositorio incluyen `8-bit` y `mlx/4bit` simultáneamente; la model card describe el checkpoint como 4-bit. Hay una inconsistencia entre los metadatos.

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura del modelo (tipo de atención, capas, número de expertos), la composición de los datos de entrenamiento ni si se emplearon RLHF, DPO u otras técnicas de alineación. Lo único que se sabe con certeza es que se trata de un ajuste del modelo base Qwen/Qwen3.5-9B y que se distribuye una cuantización en 4 bits en formato MLX junto con un adaptador LoRA que la model card describe como necesario en todas las ejecuciones.

La model card menciona un modo de decodificación especulativa con draft-model: el comando de arranque usa `--draft-model . --draft-kind mtp --draft-block-size 3`, lo que sugiere decodificación especulativa multi-token nativa del propio modelo base como mecanismo para acelerar la generación. No se documentan innovaciones de atención lineal, SSM ni arquitecturas híbridas.

## Capacidades

- Generación de texto general (capacidad heredada del modelo base Qwen3.5-9B; no detallada en la model card).
- Uso de herramientas y *tool calling*, según los tags `agent` y `tool-use`.
- Ejecución de tareas de agente multi-paso, orientada por los tags y el ejemplo de la model card.
- Razonamiento con decodificación especulativa multi-token (opción `--draft-kind mtp` con tamaño de bloque 3).
- Inferencia local en Apple Silicon mediante MLX y `mlx-vlm`.
- Capacidades multimodales: no disponibles o no documentadas (la librería `mlx-vlm` da soporte a modelos visión-lenguaje, pero la model card no afirma explícitamente visión en Ajax).
- Idiomas soportados: no disponible.

## Casos de uso

- Agentes locales en macOS: ejecutar un asistente de agente completamente en local sobre un Mac con Apple Silicon, sirviendo el modelo mediante `serve_ajax.py` y consumiéndolo por HTTP en `127.0.0.1:8080`.
- Integración con herramientas tipo Odysseus: la model card referencia el *Cookbook* de Odysseus y el Ajax Router, lo que permite desplegar un flujo de agente con enrutado a modelos locales y remotos sin salir del entorno del usuario.
- Tareas de *tool calling* en escritorio: el modelo está etiquetado para uso de herramientas, por lo que encaja en asistentes que invocan APIs locales (calendario, sistema de archivos, terminal) desde una app nativa de macOS.
- Prototipado de flujos con LoRA ajustable: con el adaptador `ajax-adapter` separado (0,35 GB), el modelo permite iterar variantes de comportamiento sin reemplazar los pesos base.
- Evaluación de cuantización 4-bit en hardware de consumo: sirve como referencia experimental para medir degradación de calidad respecto a Ajax-9B en fp16 o bf16 en tareas GAIA y de agente.
- Decodificación especulativa de bajo coste: gracias al modo `mtp` con tamaño de bloque 3, es adecuado para escenarios sensibles a latencia en generación de respuestas cortas y medianas.
- Despliegue sin GPU dedicada: en portátiles y Mac Studio sin GPU CUDA, el modelo proporciona una alternativa offline a APIs en la nube para tareas de agente.

## Benchmarks y rendimiento

La única cifra publicada en la model card es:

| Benchmark | Resultado | Configuracion |
|---|---|---|
| GAIA | 48,3 | Una sola pasada, 4-bit MLX |

No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No se dispone de comparativas con modelos similares.

## Requisitos de hardware

- Inferencia en Apple Silicon (mlx). El checkpoint ocupa 7,5 GB y el adaptador 0,35 GB; el repositorio completo 8,5 GB.
- VRAM/unificada estimada: al menos ~8 GB de memoria unificada para cargar pesos y la sobrecarga de MLX; sin cifra oficial. En la práctica, un Mac con 16 GB de memoria unificada es el mínimo razonable según el tamaño del checkpoint (no confirmado por el autor).
- GPU recomendadas: chips Apple serie M con suficiente memoria unificada (M1/M2/M3/M4, Pro, Max o Ultra). No se recomienda GPU NVIDIA, ya que el formato MLX es específico de Apple.
- Opciones de despliegue: `serve_ajax.py` incluido en el repositorio con `mlx-vlm==0.8.6`, escuchando en `127.0.0.1:8080` por defecto. También se integra con Odysseus (Cookbook) y con Ajax Router.
- Latencia y throughput: no disponibles; la decodificación especulativa MTP puede reducir la latencia pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento | Notas |
|---|---|---|---|---|---|---|
| Ajax 9B, MLX 4-bit | No verificado (nombre indica 9B) | No disponible | Apache 2.0 | safetensors MLX + LoRA | GAIA 48,3 (una pasada) | Fine-tuning de Qwen3.5-9B para agentes |
| Ajax-9B (original) | No disponible | No disponible | No disponible | No disponible | No disponible | Modelo base del que deriva esta cuantización |
| Qwen/Qwen3.5-9B | 9B nominales | No disponible | No disponible en esta ficha | safetensors | No disponible | Modelo base declarado |
| Otras cuantizaciones MLX de la familia Qwen3.5 | No disponible | No disponible | No disponible | MLX | No disponible | No se dispone de datos comparativos |

No hay suficientes datos públicos en la búsqueda para comparar con modelos de terceros como Llama o Mistral en la misma categoría; la comparación sería especulativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. Al derivar de Qwen3.5-9B, puede heredar los sesgos del modelo base, pero no se han publicado análisis.
- Riesgo de alucinación: no se han publicado evaluaciones. La puntuación GAIA de 48,3 en una sola pasada indica un rendimiento moderado en tareas de agente de múltiples pasos, con margen considerable de error.
- Contexto: no disponible, no se puede garantizar calidad en conversaciones largas.
- Idiomas: no disponibles. No se afirma soporte multilingüe explícito en la model card.
- Licencia: Apache 2.0 permite uso comercial con obligaciones de atribución y aviso de licencia. Debe verificarse además la licencia del modelo base Qwen/Qwen3.5-9B, que puede imponer condiciones adicionales a las derivaciones; no se incluye en esta información.
- Inconsistencia en metadatos: los tags incluyen `8-bit` y `mlx/4bit`; la model card afirma 4-bit. Conviene verificar antes de desplegar.
- Dependencia estricta de Apple Silicon: al ser MLX, no puede ejecutarse en CUDA. Los pesos safetensors de MLX no son directamente intercambiables con vLLM, llama.cpp u Ollama.
- Necesidad del adaptador: la model card indica que `ajax-adapter` es siempre necesario; el modelo no es autocontenido si solo se descarga `model.safetensors`.
- Riesgo de seguridad: etiquetado como modelo de agente con `tool-use`; no hay guías publicadas sobre mitigaciones para llamadas a herramientas sensibles.
- Bajo uso público: 2 descargas y 0 likes; sin validación de terceros.
- Dimensiones y arquitectura sin verificar: la identificación como 9B procede del nombre del repositorio y no de los metadatos de parámetros, que no están verificados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pewdsiepie/Ajax-9B-MLX-4bit
- Modelo base Ajax-9B: https://huggingface.co/pewdsiepie/Ajax-9B
- Ajax Router: https://huggingface.co/pewdsiepie/Ajax-Router
- Odysseus: https://github.com/odysseus-dev/odysseus
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Librería MLX (referencia): https://github.com/ml-explore/mlx
