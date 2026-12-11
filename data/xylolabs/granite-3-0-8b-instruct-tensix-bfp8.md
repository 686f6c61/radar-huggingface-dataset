# Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8

## Resumen

Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8 es una cuantización del modelo ibm-granite/granite-3.0-8b-instruct de IBM, adaptada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo firma Xylolabs y no modifica la arquitectura del modelo base: reempaqueta los pesos en formatos de coma flotante por bloques (block floating point) propios del hardware Tensix, concretamente `bfloat8_b` y `bfloat4_b`, y publica además una variante en bf16 con la escala residual plegada.

El modelo base es un transformer denso de 8.372.187.136 parámetros (unos 8,37 mil millones) orientado a generación de texto e instrucciones, con licencia Apache 2.0. La relevancia de esta ficha no está en las capacidades del modelo en sí, que hereda íntegramente de Granite 3.0, sino en el formato de despliegue: permite ejecutar un modelo de 8B en aceleradores Tensix con pérdidas de calidad medidas y documentadas (KL divergence frente a la referencia bf16), algo poco habitual en el ecosistema, dominado por CUDA y, en menor medida, por ROCm.

El repositorio contiene cinco carpetas (bf16, bfp4, bfp4-packed, bfp8, bfp8-packed) con distintos compromisos entre tamaño y fidelidad numérica. La carpeta BFP8, a la que alude el nombre del repo, ocupa 8,871 GB empaquetada y presenta una divergencia KL media de 0,00120 frente a bf16, lo que la sitúa como la opción equilibrada para producción en Tensix. El modelo se distribuye en safetensors y requiere herramientas específicas del ecosistema Tenstorrent (ttnn, tt-metal, tt-forge) o el runner propio de Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Granite 3.0 8B instruct); pesos reempaquetados en block floating point para Tensix |
| Parametros totales | 8.372.187.136 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 con escala residual plegada; BFP8 (`bfloat8_b` en atención y MLP, resto bf16); BFP4 (`bfloat4_b` en atención y MLP, resto bf16); variantes empaquetadas en tiles Tensix de BFP8 y BFP4 |
| Idiomas soportados | No disponible en la informacion proporcionada (la evaluacion KL cubre texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bf16, bfp4, bfp8) y tiles Tensix empaquetados (bfp4-packed, bfp8-packed) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Granite 3.0 8B instruct de IBM: un transformer denso decoder-only de aproximadamente 8,37 mil millones de parámetros. Esta ficha no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de alineación (RLHF/DPO) del modelo base, por lo que esos datos deben consultarse en la model card de ibm-granite/granite-3.0-8b-instruct. Xylolabs no reentrena ni ajusta el modelo: su aportación es exclusivamente de cuantización y empaquetado.

La innovación técnica está en el pipeline de cuantización. Se aplica GPTQ con formatos de coma flotante por bloques nativos de Tensix: `bfloat8_b` (bloque de 8 bits con exponente compartido) y `bfloat4_b` (bloque de 4 bits), aplicados a las matrices de atención y MLP mientras el resto de tensores permanece en bf16. Además, la variante bf16 incorpora "residual folding", un plegado de la escala residual que reduce el error de reconstrucción (KL media de 0,00083 frente a la referencia). Las variantes `-packed` almacenan los mismos valores como bytes de tiles Tensix y se cargan con tensix-runner (commit 1cd8d64 o posterior); según el autor, son idénticas tensor a tensor a las carpetas no empaquetadas salvo por el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generación de texto e instrucciones en formato conversacional, con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a preguntas de propósito general, heredados del modelo Granite 3.0 8B instruct.
- Generación de código y matemáticas: capacidad propia del modelo base, aunque no se documentan evaluaciones específicas en esta ficha.
- Soporte de tool calling y function calling: no documentado explícitamente en la informacion proporcionada para esta cuantización; debe verificarse en la model card del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Multilingüismo: la evaluación KL cubre inglés y coreano, pero no se declara una lista formal de idiomas soportados.
- Ejecución en NPU Tensix (Wormhole, Blackhole) mediante ttnn/tt-metal, además de carga estándar en transformers con `dtype="bfloat16"`.
- Verificación de empaquetado incluida en el repo (`pack_tensix.py`, `verify_grid.py`), con round-trip opcional contra dispositivo (`--device`).

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar un modelo de 8B instruct en NPU Wormhole o Blackhole usando la carpeta BFP8, aprovechando el formato `bfloat8_b` nativo y evitando la dependencia de GPU convencionales.
- Inferencia en entornos con restricciones de memoria: la carpeta BFP4 (4,886 GB empaquetada) permite alojar el modelo en aceleradores con DRAM limitada, aceptando una KL media de 0,06716 frente a bf16.
- Servicio de generación de texto conversacional: el modelo mantiene la plantilla de chat del base y puede atender diálogos multi-turno; el contexto máximo debe consultarse en la model card de Granite 3.0.
- Evaluación y benchmarking de cuantización: el repo incluye BENCHMARKS.md con comparativas frente a rivales (incluida la referencia Q4_K_M), útil para estudiar el impacto de BFP4/BFP8 en la calidad.
- Investigación en formatos block floating point: sirve como caso práctico de cuantización GPTQ adaptada a un formato de hardware no convencional, con métricas de divergencia KL reproducibles.
- Integración en pipelines con transformers: la carpeta bf16 o bfp8 puede cargarse con `AutoModelForCausalLM` y `device_map="auto"` para prototipado previo al despliegue en Tensix.
- Validación de empaquetado en CI: los scripts `pack_tensix.py` y `verify_grid.py` permiten comprobar la integridad de los tiles antes de desplegar en producción.

## Benchmarks y rendimiento

Los únicos datos publicados en la informacion proporcionada son métricas de divergencia KL frente a bf16, calculadas sobre 16.248 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat.

| Carpeta | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| bf16 | bf16 con escala residual plegada | 16,34 | 0,000832725213 |
| bfp4 | bfloat4_b en atencion y MLP, resto bf16 | 4,886 | 0,06716 |
| bfp4-packed | Igual que bfp4, en tiles Tensix | 5,292 | 0,06716 |
| bfp8 | bfloat8_b en atencion y MLP, resto bf16 | 8,871 | 0,00120 |
| bfp8-packed | Igual que bfp8, en tiles Tensix | 9,277 | 0,00120 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a BENCHMARKS.md para la comparativa completa frente a rivales, incluida la referencia Q4_K_M, con un límite de KL media de 1,5 veces dicha referencia.

## Requisitos de hardware

- VRAM/DRAM estimada: 16,34 GB para bf16, 8,871 GB para BFP8 y 4,886 GB para BFP4 (tamaños empaquetados; las variantes `-packed` ocupan 9,277 GB y 5,292 GB respectivamente).
- Aceleradores objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole, mediante ttnn/tt-metal.
- GPU convencionales: la carpeta bfp8 puede cargarse en transformers con `dtype="bfloat16"`, por lo que requiere al menos ~17 GB de VRAM en ese modo; cabe en GPU de 24 GB (RTX 3090, RTX 4090) y en A100/H100. No se documenta soporte nativo de los formatos BFP en CUDA.
- Despliegue: ttnn (Tensix), tensix-runner (commit 1cd8d64 o posterior para las variantes packed) y transformers para carga estándar. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-3.0-8b-instruct-Tensix-BFP8 | 8,37 B | No disponible | bf16, BFP8, BFP4 (Tensix) | Apache 2.0 | Hugging Face, 184 descargas |
| ibm-granite/granite-3.0-8b-instruct | 8,37 B | No disponible en esta ficha | bf16 original | Apache 2.0 | Hugging Face (modelo base) |
| Referencia Q4_K_M (mencionada en la model card) | 8,37 B (mismo base) | No disponible | GGUF Q4_K_M | Apache 2.0 | Ecosistema llama.cpp |

La comparativa se limita a estos tres puntos porque la informacion proporcionada no incluye datos de rendimiento de tareas ni de otros modelos de 8B alternativos. El propio autor usa Q4_K_M como referencia de calidad para fijar el límite de KL admisible.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,06716 frente a bf16, muy superior a la de BFP8 (0,00120); para tareas sensibles a la fidelidad numérica conviene usar BFP8 o bf16.
- Las métricas KL se han calculado sobre texto en inglés y coreano; el comportamiento en otros idiomas no está evaluado en la informacion disponible.
- El modelo hereda los sesgos y el riesgo de alucinación del base Granite 3.0 8B instruct; esta ficha no documenta evaluaciones de sesgo ni de seguridad.
- Los formatos BFP8 y BFP4 dependen del hardware Tensix y de las herramientas ttnn/tt-metal; no son portables a CUDA sin reconversión.
- Las variantes `-packed` requieren tensix-runner en la versión 1cd8d64 o posterior.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de cambios (NOTICE) y citarse el modelo base de IBM según indica el autor.
- No se dispone de información sobre la longitud de contexto máxima ni sobre la lista formal de idiomas soportados en esta ficha; deben consultarse en la model card de ibm-granite/granite-3.0-8b-instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
