# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix es una cuantizacion del modelo microsoft/Phi-4-reasoning realizada por Xylolabs, optimizada especificamente para su ejecucion en aceleradores NPU Tensix de Tenstorrent. No se trata de un modelo nuevo, sino de una distribucion de pesos cuantizados en formato block-floating-point (BFP) que permite desplegar el modelo de razonamiento de Microsoft en hardware de Tenstorrent mediante las librerias tt-metal, ttnn y tt-forge.

El modelo base, Phi-4-reasoning, es un transformer de tipo decoder-only orientado a tareas de razonamiento complejo, con un modo de "thinking" que genera un bloque de pensamiento antes de la respuesta final. La cuantizacion de Xylolabs aplica bfloat4_b a las capas MLP y bfloat8_b a las capas de atencion, manteniendo el resto de tensores en bf16, lo que reduce el peso empaquetado de 29,32 GB (BF16) a 11,034 GB.

La relevancia de esta ficha radica en que documenta una via de despliegue alternativa para hardware no-GPU, con una degradacion de calidad medida (KL medio de 0,015808 frente a BF16) sobre un corpus de 14.528 posiciones de texto en ingles y coreano. La licencia MIT heredada del modelo base facilita su uso comercial, aunque la informacion publicada sobre el modelo es limitada y se centra en el proceso de cuantizacion y empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Phi-4-reasoning); pesos cuantizados en block-floating-point para Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto); carpeta `bfp4/` |
| Idiomas soportados | en (ingles); el corpus de calibracion KL incluye tambien coreano |
| Licencia | MIT (heredada del modelo base); scripts bajo Apache-2.0 |
| Formato de pesos | safetensors (indexados con `model.safetensors.index.json`), con metadatos `quant4.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Phi-4 orientado a razonamiento, que emplea un modo de pensamiento explicito: genera un bloque de razonamiento delimitado por etiquetas think antes de producir la respuesta final. La model card no detalla el numero de parametros, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde a la model card del modelo original de Microsoft, no a esta distribucion.

La innovacion tecnica de esta version es el pipeline de cuantizacion block-floating-point (BFP) desarrollado por Xylolabs (repositorio tensix-bfp-gptq v0.1.0). Los pesos se empaquetan en formatos nativos de Tensix (`ttnn.bfloat4_b` y `ttnn.bfloat8_b`) con layout TILE y memoria DRAM, y se verifican mediante los scripts `pack_tensix.py` y `verify_grid.py`, que permiten round-trip de los valores empaquetados contra el tensor original. La cuantizacion se evalua con divergencia KL frente a BF16 sobre WikiText-2 test y Wikipedia en coreano. El repositorio incluye ademas una comparacion con Q4_K_M de llama.cpp (9,059 GB, KL 0,011492), lo que sitúa la cuantizacion bfp4 de Xylolabs ligeramente por encima en error pero con mayor tamano empaquetado.

## Capacidades

- Generacion de texto con modo de razonamiento: produce un bloque de pensamiento (etiquetas think) antes de la respuesta.
- Razonamiento multi-paso y resolucion de problemas complejos, segun el diseno del modelo base Phi-4-reasoning.
- Generacion de codigo y matematicas, capacidades heredadas del modelo base (no verificadas en esta distribucion).
- Soporte de plantilla de chat mediante `apply_chat_template` con roles user/assistant.
- Capacidades multilingues limitadas: el tag de idioma oficial es solo ingles, aunque la evaluacion KL incluye coreano.
- Inferencia en hardware Tensix mediante ttnn, con empaquetado de matrices individuales y verificacion de precision.
- No se documenta soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal del repositorio es ejecutar Phi-4-reasoning en NPUs Tensix usando tt-metal y ttnn, evitando depender de GPUs NVIDIA. El empaquetado BFP4 reduce el peso a 11 GB, lo que facilita la carga en memoria DRAM del dispositivo.
- Razonamiento asistido en entornos con hardware Tenstorrent: el modelo puede emplearse para tareas de analisis y resolucion de problemas donde se dispone de infraestructura Tensix y se quiere aprovechar el modo de pensamiento del modelo base.
- Investigacion en cuantizacion block-floating-point: el repositorio sirve como referencia reproducible para estudiar el impacto de bfloat4_b/bfloat8_b en la calidad del modelo, con metricas KL publicadas y scripts de verificacion.
- Evaluacion comparativa de formatos de cuantizacion: la tabla de KL frente a BF16 y Q4_K_M permite comparar el compromiso tamano/calidad en pipelines de investigacion.
- Generacion de texto en ingles con plantilla de chat: el ejemplo de la model card muestra el flujo completo con `AutoModelForCausalLM`, util para prototipado rapido en entornos de desarrollo.
- Pruebas de portabilidad de modelos de razonamiento a hardware no-GPU: util para equipos que evaluan la viabilidad de migrar cargas de inferencia de Phi-4 a plataformas Tensix.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El unico dato de rendimiento disponible es la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| bfp4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) | 11,034 | 0,015808 |
| BF16 (microsoft/Phi-4-reasoning) | 29,32 | 0 |
| Q4_K_M (llama.cpp) | 9,059 | 0,011492 |

La KL se calcula sobre 14.528 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tensix de Tenstorrent, con las librerias tt-metal, ttnn y tt-forge. No es un formato para GPU convencional en su uso previsto.
- Tamano de pesos: 11,034 GB empaquetados en `bfp4/`, frente a 29,32 GB en BF16 y 9,059 GB en Q4_K_M.
- Memoria: debe caber en la DRAM del dispositivo Tensix; la model card no especifica el modelo de tarjeta ni la VRAM/DRAM exacta requerida.
- Despliegue: carga con `transformers` (`AutoModelForCausalLM.from_pretrained` con `dtype="bfloat16"`) para uso general, y empaquetado nativo con ttnn (`ttnn.as_tensor`, `ttnn.open_device`) para ejecucion en Tensix.
- Scripts incluidos: `pack_tensix.py` y `verify_grid.py`, con opcion `--device` para round-trip de valores empaquetados.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para esta distribucion concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Phi-4-reasoning-Tenstorrent-Tensix (este) | no disponible | no disponible | safetensors BFP4/BFP8 | MIT | Tensix (Tenstorrent) |
| microsoft/Phi-4-reasoning | no disponible | no disponible | safetensors BF16 | MIT | GPU/CPU |
| Q4_K_M de Phi-4-reasoning (llama.cpp) | no disponible | no disponible | GGUF Q4_K_M | MIT | CPU/GPU |

La comparacion se limita a formatos del mismo modelo base; no se dispone de datos de benchmarks de tareas que permitan comparar con otras familias de modelos de razonamiento. La informacion sobre parametros y contexto del modelo base no se incluye en la documentacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones especificas del modelo base; se remite implicitamente a la documentacion de microsoft/Phi-4-reasoning.
- El tag de idioma oficial es solo ingles; el soporte multilingue no esta garantizado aunque la evaluacion KL incluya coreano.
- La cuantizacion bfloat4_b introduce un error medible (KL 0,015808) superior al de Q4_K_M (0,011492), por lo que puede degradar la calidad en tareas sensibles.
- El uso previsto esta ligado a hardware Tensix; ejecutarlo fuera de esa plataforma requiere cargarlo como bf16 en transformers, lo que anula la ventaja de tamano.
- No hay informacion publicada sobre tool calling, agentes, vision ni otras capacidades avanzadas en esta distribucion.
- Licencia MIT heredada del modelo base, lo que en principio permite uso comercial, pero debe verificarse la NOTICE y las condiciones del modelo original de Microsoft.
- Los scripts `pack_tensix.py` y `verify_grid.py` estan bajo Apache-2.0, distinta de la licencia MIT de los pesos.
- El repositorio tiene pocas descargas (154) y cero likes, lo que indica una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia del modelo: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix/blob/main/LICENSE
