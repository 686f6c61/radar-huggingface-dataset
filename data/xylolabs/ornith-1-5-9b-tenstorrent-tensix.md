# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix es una distribucion cuantizada del modelo Ornith-1.5-9B de ornith-ai, adaptada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix. El modelo base es un transformer de 9.000 millones de parametros construido sobre Qwen3.5 (licencia Apache 2.0), con una arquitectura hibrida que combina mecanismos DeltaNet y atencion clasica, y que en su version original soporta entrada de imagen y texto (la carga de referencia usa `AutoModelForImageTextToText`).

El problema que resuelve esta ficha es la portabilidad: los pesos originales en bf16 no estan pensados para las NPU de Tenstorrent, y Xylolabs aplica una cuantizacion selectiva (entradas de DeltaNet, proyecciones Q/K/V de atencion y MLP en bfloat4_b; salidas de DeltaNet y atencion en bfloat8_b; el resto en bf16) para reducir el peso empaquetado a 8,231 GB con una divergencia media de 0,0545 en KL respecto a BF16.

Es relevante para desarrolladores que despliegan LLM en hardware no-CUDA: el repositorio incluye herramientas de empaquetado en tiles Tensix (`pack_tensix.py`, `verify_grid.py`) y una copia ya empaquetada (`bfp4-packed/`, 9,652 GB) que se carga con tensix-runner. Los idiomas declarados son ingles y coreano, y la licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (DeltaNet + atencion) sobre base Qwen3.5 |
| Parametros totales | 9B (heredado del modelo base) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) selectivos, resto bf16 |
| Idiomas soportados | en, ko |
| Licencia | MIT (modelo base Apache 2.0, ver `UPSTREAM_QWEN_LICENSE`) |
| Formato de pesos | safetensors; carpetas `bfp4/` (grid, 8,231 GB) y `bfp4-packed/` (tiles Tensix, 9,652 GB) |
| Tamano del repositorio | 25,5 GB |
| Hardware objetivo | Tenstorrent Tensix NPU |
| Divergencia media KL a BF16 | 0,0545 |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B emplea una arquitectura hibrida que combina capas DeltaNet (una variante de atencion lineal con estado recurrente) con capas de atencion clasica, sobre el linaje Qwen3.5. Esta distribucion no reentrena el modelo: parte de los pesos de ornith-ai/Ornith-1.5-9B y aplica cuantizacion post-entrenamiento mediante la herramienta tensix-bfp-gptq v0.1.0.

La cuantizacion es selectiva por tipo de tensor: las entradas de DeltaNet, las proyecciones Q/K/V y las capas MLP se almacenan en bfloat4_b (BFP4); las salidas de DeltaNet y de atencion en bfloat8_b (BFP8); el resto permanece en bf16. La carpeta `bfp4-packed/` contiene los mismos valores reorganizados en tiles Tensix, verificados tensor a tensor contra la version grid con identidad hasta el signo del cero (-0.0 se carga como +0.0). No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con plantilla de chat compatible con `apply_chat_template`.
- Modo de pensamiento opcional: la plantilla admite `enable_thinking=False/True` (etiquetas think en la model card del base).
- Procesamiento de entrada multimodal imagen-texto segun la clase de carga (`AutoModelForImageTextToText`) del modelo base.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos declarados.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Ejecucion en NPU Tenstorrent Tensix mediante empaquetado en tiles y tensix-runner.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: equipos con NPU Tensix que necesitan servir un LLM de 9B sin GPU NVIDIA pueden cargar `bfp4-packed/` con tensix-runner y obtener la misma precision que la version grid.
- Prototipado en hardware no-CUDA: investigadores que evaluan aceleradores alternativos pueden usar esta distribucion para medir latencia y throughput reales de un modelo de 9B en Tensix.
- Asistentes conversacionales en ingles y coreano: el modelo cubre conversaciones multi-turno con plantilla de chat estandar y modo thinking desactivable para respuestas directas.
- Pipelines de generacion de texto en produccion con presupuesto de memoria ajustado: los 8,231 GB empaquetados en BFP4 reducen la huella frente a bf16 y permiten encajar el modelo en nodos con memoria limitada.
- Validacion de pipelines de cuantizacion: la carpeta incluye scripts de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) utiles para auditar la fidelidad de la cuantizacion BFP4/BFP8 frente a BF16.
- Investigacion sobre atencion lineal: la presencia de capas DeltaNet permite estudiar el comportamiento de modelos hibridos en tareas de contexto largo, aunque el contexto maximo no este documentado.
- Evaluacion comparativa de hardware: sirve como referencia reproducible para comparar la relacion calidad/memoria de BFP4 frente a otras cuantizaciones en el mismo modelo base.

## Benchmarks y rendimiento

La model card solo publica la divergencia de cuantizacion respecto a BF16; no se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | bfp4/ | bfp4-packed/ |
|---|---|---|
| Tamano empaquetado (GB) | 8,231 | 9,652 |
| KL media a BF16 | 0,0545 | 0,0545 |
| Formatos | DeltaNet in, Q/K/V, MLP en bfloat4_b; salidas DeltaNet/atencion en bfloat8_b; resto bf16 | mismos valores en tiles Tensix |

## Requisitos de hardware

- VRAM/memoria: al menos 8,231 GB para `bfp4/` y 9,652 GB para `bfp4-packed/` en disco y en memoria al cargar; se recomienda margen adicional para el estado de inferencia y el KV cache.
- Hardware objetivo: NPU Tenstorrent Tensix; el ejemplo de la model card usa `device_map="auto"` con `dtype=torch.bfloat16` para la carga en transformers.
- GPU consumer: no se documenta soporte en GPU consumer; la distribucion esta pensada para Tensix.
- Despliegue: tensix-runner (commit 1cd8d64 o posterior) para los tiles empaquetados; transformers para la carga de referencia; vLLM, llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Tenstorrent-Tensix | 9B | no disponible | BFP4/BFP8 selectiva | MIT | Tenstorrent Tensix |
| ornith-ai/Ornith-1.5-9B (base) | 9B | no disponible | bf16 | MIT | GPU generica |
| Qwen3.5 (linaje upstream) | no disponible | no disponible | no disponible | Apache 2.0 | GPU generica |

No se dispone de datos de rendimiento comparado con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4/BFP8 introduce una divergencia medible (KL media 0,0545) respecto a BF16; no es una copia exacta del modelo base.
- Solo se declaran los idiomas ingles y coreano; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta documentada en la informacion disponible.
- El soporte multimodal se infiere de la clase de carga, pero no se detalla en la model card.
- No hay benchmarks de tareas publicados, por lo que no se puede estimar la calidad en razonamiento, codigo o matematicas.
- El modelo esta atado al ecosistema Tensix: fuera de ese hardware, la utilidad de `bfp4-packed/` es nula y la version `bfp4/` requiere conversion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; aplican los del modelo base.
- Licencia MIT declarada, pero el modelo base incorpora codigo y pesos bajo Apache 2.0 de Qwen3.5; revisar `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.
- El ejemplo de la model card usa `max_new_tokens=32` y decodificacion greedy; no se documentan ajustes recomendados para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- tensix-runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Pagina de release de Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
- Licencia MIT: LICENSE en el repositorio del modelo
- Licencia upstream Qwen: UPSTREAM_QWEN_LICENSE en el repositorio del modelo
