# tinkersnot/minicpm5-1b-r26-merged-GGUF

## Resumen

MiniCPM5-1B r26 (GGUF) es un ajuste fino del modelo base openbmb/MiniCPM5-1B, publicado por el usuario tinkersnot en formato GGUF para su uso con llama.cpp. El ajuste se realizó mediante LoRA y se fusionó en los pesos del modelo base, entrenándose en la ronda "r26" con la plantilla de prompt de producción. Su tarea concreta es predecir el siguiente turno del usuario en un espacio de trabajo de terminal.

El modelo cuenta con 1.080.632.832 parámetros (aproximadamente 1,08 mil millones) y se distribuye únicamente en cuantización Q4_K_M, con un tamaño de archivo de 688.069.760 bytes (unos 0,69 GB). La longitud de contexto recomendada por el autor es de 4096 tokens, aunque el archivo permite más. Es relevante para desarrolladores que necesitan un modelo pequeño y ligero, ejecutable en hardware modesto, para tareas específicas de predicción de turnos en entornos de terminal.

El modelo se publica bajo licencia Apache 2.0, heredada del modelo base. No se han publicado evaluaciones de calidad ni resultados de benchmarks, por lo que el autor lo considera "no verificado" hasta que se publique una evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de openbmb/MiniCPM5-1B) |
| Parámetros totales | 1.080.632.832 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 (recomendado por el autor; el archivo permite más) |
| Tipos de cuantización | Q4_K_M (único archivo disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base openbmb/MiniCPM5-1B en la información proporcionada. El ajuste fino se realizó mediante LoRA sobre el modelo base y posteriormente se fusionó en los pesos, según indica la model card. El entrenamiento corresponde a la ronda "r26" y se realizó utilizando la plantilla de prompt de producción del espacio de trabajo de terminal.

La conversión a GGUF se realizó con la versión b13537 de llama.cpp, usando `convert_hf_to_gguf.py` y posteriormente `llama-quantize` con el tipo indicado en el nombre del archivo (Q4_K_M). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se utilizaron técnicas de RLHF o DPO.

## Capacidades

- Predicción del siguiente turno del usuario en un espacio de trabajo de terminal (tarea principal para la que fue ajustado).
- Generación de texto conversacional (etiqueta "conversational" en los metadatos del Hub).
- Soporte de etiquetas de herramienta (`<function` y `<param`, con sus etiquetas de cierre), que son tokens especiales en este modelo.
- Capacidades multilingües: no disponibles.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.

## Casos de uso

- Predicción de turnos en asistentes de terminal: el modelo está específicamente ajustado para predecir el siguiente turno del usuario en un espacio de trabajo de terminal, lo que permite anticipar comandos o entradas en flujos interactivos de línea de comandos.
- Autocompletado de prompts en herramientas CLI: integrado en un servidor llama-server con contexto de 4096 tokens, puede sugerir la siguiente instrucción del usuario en función del historial de la sesión.
- Asistentes conversacionales ligeros: al ser un modelo de 1,08B parámetros en cuantización 4 bits (0,69 GB), puede desplegarse en entornos con recursos muy limitados para conversaciones de contexto corto.
- Automatización de flujos de trabajo en terminal: con soporte de etiquetas de función y parámetro, puede estructurar llamadas a herramientas en scripts de automatización.
- Prototipado rápido en local: su reducido tamaño permite ejecutarlo en CPU o GPU de gama baja para experimentar con predicción de turnos antes de escalar a modelos mayores.
- Integración en pipelines de CI/CD para tareas de predicción de comandos: el formato GGUF y la compatibilidad con llama.cpp facilitan su inclusión en contenedores y entornos reproducibles.
- Evaluación de ajustes finos derivados: sirve como ejemplo de flujo completo (LoRA, fusión, conversión a GGUF, cuantización) para desarrolladores que quieran replicar el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el archivo de 4 bits no ha sido evaluado y que un archivo de 4 bits de un modelo hermano (el ejecutor de shell en el repositorio `qwen3.5-0.8b-shell-s3cpt-GGUF`) perdió claramente frente a sus puntuaciones registradas, por lo que recomienda tratar este archivo como no verificado hasta que se publique una evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB para el archivo Q4_K_M, más el overhead del contexto (4096 tokens) y del servidor.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (por ejemplo, series GTX/RTX con 4 GB o más), y también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (conversión realizada con la release b13537), llama-server (con `-c 4096` para contexto y `--special` para mostrar tokens especiales en `/completion`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

Notas de despliegue del autor: el GGUF indica `add_bos_token: true` (BOS id 0), por lo que llama.cpp añade `<s>` automáticamente; no debe escribirse un `<s>` literal en el prompt sin ajustar `--override-kv tokenizer.ggml.add_bos_token=bool:false`, ya que se duplicaría el token de inicio. Las etiquetas `<function` y `<param` son tokens especiales y llama-server las oculta en `/completion` salvo que se inicie con `--special`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B r26 (este modelo) | 1,08B | 4096 (recomendado) | No evaluado | Apache 2.0 | GGUF Q4_K_M en Hugging Face |
| openbmb/MiniCPM5-1B (base) | 1,08B (derivado) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| qwen3.5-0.8b-shell-s3cpt-GGUF (modelo hermano) | no disponible | no disponible | Puntuaciones registradas; su archivo 4-bit perdió claramente | no disponible | Hugging Face |

No se dispone de más datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- El único archivo disponible está en cuantización Q4_K_M y no ha sido evaluado; el autor lo considera no verificado.
- Un archivo de 4 bits de un modelo hermano perdió claramente frente a sus puntuaciones registradas, lo que sugiere riesgo de degradación por cuantización agresiva.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni composición del dataset de entrenamiento.
- Riesgo de alucinación: no evaluado; al ser un ajuste específico para predicción de turnos en terminal, su comportamiento fuera de ese dominio es incierto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se trata de un derivado del modelo base openbmb/MiniCPM5-1B y debe respetarse la licencia de este.
- Contexto recomendado de 4096 tokens; superarlo puede degradar la calidad aunque el archivo lo permita.
- Es necesario gestionar correctamente el token BOS para evitar duplicación de `<s>` en el prompt.
- Las etiquetas de herramienta son tokens especiales ocultos por defecto en llama-server; hay que iniciar con `--special` para verlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tinkersnot/minicpm5-1b-r26-merged-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Repositorio del modelo hermano: https://huggingface.co/tinkersnot/qwen3.5-0.8b-shell-s3cpt-GGUF (referenciado en la model card)
- llama.cpp: https://github.com/ggml-org/llama.cpp
