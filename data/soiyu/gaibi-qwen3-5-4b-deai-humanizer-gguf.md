# soiyu/Gaibi-Qwen3.5-4B-DeAI-Humanizer-GGUF

## Resumen

Gaibi-Qwen3.5-4B-DeAI-Humanizer-GGUF es un adaptador LoRA en formato GGUF (F16, 129,9 MB) desarrollado por el usuario `soiyu` sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo completo, sino un complemento ligero que se monta sobre cualquier cuantización GGUF del modelo base (por ejemplo Qwen3.5-4B-Q4_K_M) para especializarlo en una tarea concreta: eliminar el estilo "de IA" de textos en chino (去AI味) y pulir borradores de novelas web y artículos chinos.

El adaptador se entrenó mediante SFT y ORPO en dos etapas sobre un subconjunto de estilos chinos (novela web, WeChat, AIGC), y está pensado para ejecutarse en `llama.cpp` en GPUs de consumo con 6 GB de VRAM. El autor reporta 43–50 tok/s en una RTX 2060 6GB con una tasa media de "humanidad" del 86,52% y una retención del 100% de entidades clave (50/50) en 10 capítulos de 2.128–3.815 caracteres.

La relevancia de esta ficha no está en la potencia del modelo base, sino en el caso de uso: es una herramienta especializada, de licence Apache-2.0 y uso comercial, para escritores asistentes en chino y pipelines de reescritura estilística que necesitan ejecución offline en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Qwen/Qwen3.5-4B) |
| Parametros totales | No disponible (el repo solo contiene el adaptador; el modelo base Qwen3.5-4B no se detalla en la model card) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card; `llama.cpp` se lanza con `-c 4096` |
| Tipos de cuantizacion | El adaptador se distribuye en F16 GGUF; la cuantizacion (p. ej. Q4_K_M) proviene del GGUF base comunitario de Qwen3.5-4B que se use |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (LoRA F16, 129,9 MB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B mediante SFT seguido de ORPO en dos etapas, según las etiquetas (`orpo`, `lora`) y la descripción de la model card. No se detallan el número exacto de tokens de entrenamiento, la composición del dataset, la configuración de LoRA (r, alpha) ni los hiperparámetros de ORPO.

La innovación operativa es el empaquetado: en lugar de redistribuir los 9,3 GB de pesos BF16 completos, se publica únicamente un adaptador LoRA de 129,9 MB en GGUF F16 que `llama.cpp` carga con `--lora` sobre cualquier cuantización comunitaria del base. Además, la model card especifica un conjunto de parámetros de inferencia obligatorios para el modelo: razonamiento desactivado (`--reasoning off --reasoning-budget 0`), `temperature` 0,62–0,72, `top_p` 0,90, `min_p` 0,0 (no subirlo, para evitar la reaparición del estilo IA), `repeat_penalty` 1,08 y troceado de 280–350 caracteres por bloque en capítulos largos.

## Capacidades

- Reescritura de texto en chino para eliminar el estilo de IA y humanizar la prosa (de-AI, "去AI味").
- Pulido de borradores de novelas web y capítulos de ficción china.
- Transferencia de estilo, parafraseo y pulido de párrafos.
- Redacción orientada a wechat (artículos para la plataforma WeChat).
- Reescritura que preserva entidades clave (el autor reporta 50/50 entidades retenidas).
- Ejecución offline en `llama.cpp` con `llama-server` compatible OpenAI.
- No es un modelo de razonamiento general: el razonamiento debe desactivarse obligatoriamente según la model card.

## Casos de uso

- Humanización de capítulos de novela web china: se pasa un borrador generado por IA por bloques de 280–350 caracteres y el adaptador sustituye el registro artificial por prosa con variación léxica y ritmo de escritura humana, manteniendo personajes, nombres propios y trama (el autor reporta 100% de retención de entidades).
- Corrección estilística en producción editorial: pipeline con el CLI `scripts/deai_novel.py` del repo GitHub que procesa capítulos de 2.000–4.000 caracteres por lotes contra un servidor `llama.cpp` local; útil para editoriales o freelancers que requieren confidencialidad del manuscrito sin subir nada a la nube.
- Curso y taller de escritura: el Space interactivo incluye 50 frases típicas de IA que el usuario puede usar como autocomprobación, integrable en ejercicios formativos de redacción.
- Herramienta de escritorio con GPU de consumo: se ejecuta en una RTX 2060 6GB a 43–50 tok/s, lo que permite a un escritor ejecutar la reescritura en local mientras revisa manualmente las variantes.
- Redacción para WeChat: adaptación de borradores para artículos de cuentas oficiales de WeChat, con el mismo flujo de reescritura por bloques y control de tono.
- Evaluación de texto generado: la infraestructura del autor (detector 4B-JEV en `checker.html`) puede emplearse como paso previo para medir la "tasa de IA" antes de aplicar el adaptador y confirmar la mejora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento cualitativo publicados en la model card son: 43–50 tok/s en RTX 2060 6GB, 86,52% de tasa media de humanidad y 50/50 (100%) de retención de entidades clave sobre 10 capítulos de 2.128–3.815 caracteres. Son métricas propias del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para el adaptador: 129,9 MB adicionales sobre la cuantización del modelo base que se cargue.
- Con base Q4_K_M y ventana de 4096, encaja en GPU de 6 GB; una RTX 2060 6GB es el hardware de referencia reportado por el autor.
- GPU recomendadas: RTX 2060 6GB (mínimo reportado), RTX 3060 12GB, RTX 4070/4080/4090 para mayor throughput y ventana; A100/H100 entre otros están soportados a través de `llama.cpp`, vLLM o SGLang usando el repo BF16/PEFT completo.
- Despliegue: `llama.cpp` / `llama-server` (flujo principal documentado), `vLLM` y `SGLang` con el repo de pesos BF16/PEFT (`soiyu/Qwen3.5-4B-Novel-DeAI-v7.3`), y compatibilidad con `llama-cpp` según etiquetas.
- Latencia/throughput: 43–50 tok/s en RTX 2060 6GB; no se publican datos para otros hardwares.

## Comparativa con modelos similares

No disponible. No se proporcionan en la información datos de benchmarks ni de modelos comparables de la misma categoría (humanizer en chino / reescritura de novelas web). Los únicos puntos de comparación son el modelo base Qwen/Qwen3.5-4B y la versión más grande del mismo proyecto (Qwen3.5-27B en el servicio online del autor), pero no hay números comparativos publicados.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente en chino (zh); el rendimiento en castellano o inglés no está documentado.
- Sesgos y alucinaciones: no hay documentación sobre sesgos, tasa de alucinación o degradación semántica; el riesgo de pérdida de contenido factual al reescribir capítulos largos existe aunque no esté cuantificado.
- No es un modelo de razonamiento general: si se deja el razonamiento activado o no se siguen los parámetros obligatorios (`min_p = 0`, `temperature` 0,62–0,72), el estilo IA reaparece o el modelo se desvía del objetivo.
- Obligación de trocear por bloques (280–350 caracteres): el uso con contextos largos sin troceado no está garantizado.
- Dependencia de una cuantización GGUF base comunitaria de terceros Qwen3.5-4B: la calidad final depende del GGUF elegido y de la fidelidad de su cuantización.
- El adaptador no incluye los pesos BF16 de Qwen3.5-4B; hay que obtenerlos del repo de Hugging Face del modelo base, por lo que la licencia efectiva combina Apache-2.0 del adaptador con las condiciones del modelo base (Apache-2.0 según la model card).
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema incipiente, sin validación comunitaria contrastada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/soiyu/Gaibi-Qwen3.5-4B-DeAI-Humanizer-GGUF
- Repo BF16 y PEFT: https://huggingface.co/soiyu/Qwen3.5-4B-Novel-DeAI-v7.3
- Space de demostración: https://huggingface.co/spaces/soiyu/gaibi-chinese-deai-humanizer
- GitHub del CLI: https://github.com/soiyu/Qwen3.5-Novel-DeAI
- GitHub del manual de escritura: https://github.com/soiyu/ai-novel-writing-handbook
- Servicio online: https://no.aishownow.cn/
- Detector: https://no.aishownow.cn/checker.html
- Guías: https://no.aishownow.cn/guides/
