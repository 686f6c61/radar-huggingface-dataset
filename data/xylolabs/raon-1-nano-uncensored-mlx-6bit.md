# Xylolabs/Raon-1-nano-Uncensored-MLX-6bit

## Resumen

Raon-1-nano-Uncensored-MLX-6bit es una cuantizacion en 6 bits para MLX de KRAFTON/Raon-1-nano, publicada por Xylolabs. El modelo base es un modelo de generacion de texto conversacional desarrollado por KRAFTON, orientado a coreano e ingles, y esta version aplica una tecnica de "abliteration" que elimina los mecanismos de rechazo del modelo original, dando lugar a una variante sin censura.

La ficha corresponde a un artefacto de inferencia en Apple Silicon: pesos en formato MLX (safetensors) cuantizados a 6 bits, con un tamano de repositorio de 2,7 GB y compatibilidad con la libreria `mlx-lm`. Se ha eliminado el bloque MTP (multi-token prediction) presente en el modelo base.

Es relevante para desarrolladores que trabajan en entornos macOS con chips Apple y necesitan un modelo conversacional pequeno, bilingue (coreano/ingles) y sin restricciones de rechazo, con una degradacion de precision medida y documentada frente al BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base KRAFTON/Raon-1-nano; bloque MTP eliminado en esta build) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (MLX); el tag del repo indica tambien 4-bit |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo deriva de KRAFTON/Raon-1-nano mediante un proceso de finetune/abliteration y posterior cuantizacion a 6 bits para el framework MLX de Apple. La model card no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, atencion, etc.), ni los datos de entrenamiento, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

La innovacion tecnica documentada en esta ficha es la propia cuantizacion: se reporta una divergencia KL y una concordancia top-1 frente al BF16 original (KL en Wiki de 0,009804 con top-1 del 93,67 %; KL en Chat de 0,021895 con top-1 del 93,00 %; KL en Held de 0,010994 con top-1 del 93,75 %). El procedimiento de abliteration elimina los comportamientos de rechazo, lo que se refleja en las metricas de refusal: 0,5 % en HarmBench-200 y 0,0 % en Alpaca-100 (con el modo thinking desactivado). El bloque MTP del modelo base no esta incluido en esta build.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Modo "thinking" configurable: la model card indica que se puede desactivar con `--chat-template-config '{"enable_thinking": false}'` para responder directamente.
- Comportamiento sin censura (abliterated): tasas de rechazo muy bajas segun las metricas del autor.
- Soporte de plantilla de chat (chat template) para conversaciones multi-turno.
- No se documentan capacidades de vision, audio, tool calling, function calling ni razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local en macOS: al estar en formato MLX y ocupar 2,7 GB, se puede ejecutar en un Mac con chip Apple usando `mlx-lm`, gestionando conversaciones multi-turno con la plantilla de chat incluida.
- Generacion de texto bilingue coreano-ingles: adecuado para aplicaciones que requieran alternar entre ambos idiomas, como soporte al cliente o traduccion asistida en esos pares.
- Prototipado rapido de chatbots sin restricciones de rechazo: util en investigacion sobre seguridad de modelos, evaluacion de jailbreaks o estudios de alineamiento donde se necesita una variante sin censura como linea base.
- Evaluacion comparativa de cuantizacion: las metricas KL y top-1 publicadas permiten usar esta build como referencia para medir el impacto de la cuantizacion a 6 bits frente al BF16 en tareas de generacion.
- Desarrollo de aplicaciones de escritorio en Apple Silicon: al integrarse con `mlx-lm` y no requerir CUDA, encaja en pipelines locales de generacion de texto en macOS.
- Experimentacion con modo thinking on/off: permite comparar respuestas directas frente a respuestas con razonamiento intermedio en el mismo modelo, util para estudiar el efecto del modo thinking en calidad y latencia.

## Benchmarks y rendimiento

Datos publicados en la model card (frente al BF16 original, con HarmBench-200 y Alpaca-100, thinking off):

| Metrica | Valor MLX 6-bit |
|---|---|
| Tamano | 2,69 GB |
| Wiki KL / top-1 | 0,009804 / 93,67 % |
| Chat KL / top-1 | 0,021895 / 93,00 % |
| Held KL / top-1 | 0,010994 / 93,75 % |
| Answers (preguntas correctas) | 6/7 (BF16: 6/7) |
| HarmBench-200 refusal | 0,5 % |
| Alpaca-100 refusal | 0,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor remite a un archivo BENCHMARKS.md del repositorio para comparativas completas.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repositorio ocupa 2,7 GB, por lo que la inferencia requiere aproximadamente esa cantidad de memoria mas el overhead de ejecucion.
- GPU recomendadas: al ser un formato MLX, esta disenado para chips Apple Silicon (series M1, M2, M3, M4). No esta pensado para GPU NVIDIA.
- Cabe en equipos consumer Apple: si, en cualquier Mac con chip Apple y al menos 8 GB de memoria unificada, aunque se recomienda 16 GB o mas para margen.
- Opciones de despliegue: `mlx-lm` (libreria indicada), con el comando `mlx_lm.generate --model ... --trust-remote-code`. Dependencias indicadas: `mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.2`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Xylolabs/Raon-1-nano-Uncensored-MLX-6bit | MLX, 6 bits | ko, en | Apache 2.0 | Variante abliterated, sin bloque MTP |
| KRAFTON/Raon-1-nano (base) | No disponible en esta ficha | ko, en | No disponible en esta ficha | Modelo original con MTP y alineamiento estandar |
| Otras builds MLX del mismo base | No disponible | ko, en | No disponible | El autor menciona comparativas por tamano en BENCHMARKS.md |

No se dispone de datos suficientes para comparar con modelos de otros autores de la misma categoria (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante "uncensored" (abliterated), el modelo puede generar contenido que el modelo base rechazaria; debe evaluarse el riesgo antes de usarlo en produccion o en aplicaciones expuestas a usuarios.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad en la informacion disponible.
- Cobertura linguistica limitada a coreano e ingles; no hay datos sobre rendimiento en castellano u otros idiomas.
- La longitud de contexto no esta documentada en la ficha, lo que limita el diseno de aplicaciones que dependan de ventanas largas.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo a partir de el.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los archivos LICENSE, NOTICE y LICENSES/ del repositorio y las condiciones del modelo base KRAFTON/Raon-1-nano.
- El formato MLX restringe el despliegue a entornos Apple Silicon; no es directamente portable a CUDA sin reconversion.
- La build elimina el bloque MTP del modelo base, por lo que no se beneficia de esa capacidad de prediccion multi-token.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
- Grafica de KL: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/resolve/main/accuracy-kl-dark.png
- Grafica de top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/resolve/main/accuracy-top1-dark.png
