# Xylolabs/gemma-4-12B-Tenstorrent-Tensix

## Resumen

Gemma 4 12B Tenstorrent Tensix es una version cuantizada del modelo google/gemma-4-12B, preparada por Xylolabs especificamente para su ejecucion sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El repositorio distribuye los pesos en dos formatos de coma flotante por bloques (block floating point): bfloat4_b y bfloat8_b, aplicados a las capas de atencion y MLP, mientras el resto de componentes permanece en bf16. Se trata de un artefacto de despliegue, no de un modelo nuevo: hereda la arquitectura y el conocimiento del modelo base de Google.

La relevancia de esta ficha reside en que ejemplifica el patron de publicacion de pesos optimizados para hardware no convencional (NPU en lugar de GPU), un nicho creciente para inferencia de bajo consumo. El pipeline declarado es any-to-any, lo que sugiere que el modelo base es multimodal, si bien la model card solo documenta generacion de texto y advierte que se trata del modelo preentrenado, sin plantilla de chat.

El tamano del repositorio es de 47,8 GB en total, aunque cada carpeta de formato se descarga por separado (8,146 GB para BFP4 y 13,596 GB para BFP8, empaquetados). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-12B); cuantizacion block floating point para Tensix |
| Parametros totales | 12B (segun nomenclatura del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con packing especifico a ttnn (TILE_LAYOUT) para Tensix |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-12B, un transformer de 12.000 millones de parametros descrito en el informe tecnico Gemma 4 (arXiv:2607.02770). Esta publicacion no aporta detalles adicionales sobre la arquitectura interna, el numero de tokens de entrenamiento ni la composicion del dataset; esa informacion corresponde al modelo original de Google y no se reproduce aqui.

La contribucion tecnica de esta version es el proceso de cuantizacion block floating point (BFP) desarrollado en el repositorio tensix-bfp-gptq v0.1.0. Las matrices de atencion y MLP se convierten a bfloat4_b o bfloat8_b, formatos nativos de los tensores Tensix de Tenstorrent, y el resto de pesos se mantiene en bf16. La fidelidad de la cuantizacion se mide con divergencia KL media frente a BF16 sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media fijado en 1,5 veces la referencia Q4_K_M. Los valores reportados son 0,07334 para BFP4 y 0,00201 para BFP8. El repositorio incluye scripts (pack_tensix.py, verify_grid.py) para empaquetar y verificar los pesos en DRAM del dispositivo.

## Capacidades

- Generacion de texto autoregresiva: la model card demuestra continuacion de texto ("The capital of France is").
- Modelo preentrenado: no incluye plantilla de chat ni ajuste por instrucciones segun la propia model card.
- Pipeline any-to-any declarado: sugiere capacidades multimodales heredadas del modelo base, aunque no se documentan ejemplos ni modalidades concretas en esta publicacion.
- Soporte multilingue: la evaluacion KL incluye ingles y coreano, lo que indica cobertura al menos de esos idiomas, sin lista oficial.
- Tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia sobre hardware Tenstorrent: el caso principal es desplegar Gemma 4 12B en NPU Tensix con los formatos BFP4 o BFP8, usando los scripts de packing incluidos para cargar los pesos en DRAM del dispositivo.
- Despliegue con restricciones de memoria: la variante BFP4 ocupa 8,146 GB empaquetada, lo que permite ejecutar un modelo de 12B en aceleradores con DRAM limitada, a costa de una KL media de 0,07334.
- Generacion de texto por lotes sin interfaz conversacional: al ser un modelo preentrenado, encaja en tareas de continuacion, completado y generacion de documentos donde no se requiere dialogo con turnos.
- Investigacion en cuantizacion: el repositorio sirve como referencia reproducible para estudiar el impacto de BFP4 frente a BFP8 en calidad, con metricas KL publicadas y utilidades de verificacion.
- Prototipado en entornos edge o de bajo consumo: el uso de NPU Tensix apunta a escenarios donde el consumo energetico y la disponibilidad de GPU son limitantes.
- Evaluacion comparativa de hardware: permite medir el rendimiento de un mismo modelo base en Tensix frente a despliegues en GPU, manteniendo los pesos en safetensors y el flujo de packing documentado.
- Traduccion o procesamiento de texto en ingles y coreano: los idiomas cubiertos por la evaluacion KL son los unicos con evidencia empirica de fidelidad de cuantizacion.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 8,146 | 13,596 |
| KL media frente a BF16 | 0,07334 | 0,00201 |
| Posiciones evaluadas | 8.184 (WikiText-2 test + Wikipedia coreano) | 8.184 (WikiText-2 test + Wikipedia coreano) |
| Limite de referencia | 1,5 x KL de Q4_K_M | 1,5 x KL de Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparacion completa, pero su contenido no se incluye en los datos proporcionados.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent con arquitectura Tensix; los formatos bfloat4_b y bfloat8_b son nativos de ttnn y no estan pensados para GPU convencional.
- Memoria: BFP4 requiere al menos 8,146 GB de almacenamiento empaquetado y su equivalente en DRAM del dispositivo; BFP8 requiere 13,596 GB.
- GPU consumer: no aplica como destino principal; la carga en transformers con device_map="auto" es posible en bf16 pero no aprovecha la cuantizacion Tensix.
- Despliegue: ttnn (tt-metal) para carga en dispositivo, con pack_tensix.py y verify_grid.py del repositorio tensix-bfp-gptq v0.1.0; transformers para generacion de texto en el ejemplo de la model card.
- vLLM, llama.cpp, Ollama, TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Destino |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-Tenstorrent-Tensix | 12B | no disponible | BFP4 / BFP8 | Apache 2.0 | NPU Tensix |
| google/gemma-4-12B (base) | 12B | no disponible | bf16 | Apache 2.0 (segun esta card) | GPU/CPU |
| Referencia Q4_K_M (mencionada en la card) | no disponible | no disponible | Q4_K_M | no disponible | GPU/CPU |

No se dispone de datos de rendimiento en tareas que permitan comparar calidad entre estas variantes; la unica metrica publicada es la KL media frente a BF16.

## Limitaciones y advertencias

- Modelo preentrenado sin plantilla de chat: no esta ajustado para seguir instrucciones ni para dialogos multi-turno.
- La cuantizacion BFP4 introduce una divergencia medible (KL media 0,07334), superior a la de BFP8 (0,00201); para tareas sensibles a la fidelidad conviene usar BFP8.
- La evaluacion de fidelidad solo cubre ingles y coreano; el comportamiento en castellano no esta verificado.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de seguridad en esta publicacion.
- Dependencia de hardware Tenstorrent: los pesos estan empaquetados para ttnn y no son directamente utilizables en ecosistemas GPU sin reconversion.
- La licencia Apache 2.0 se hereda del modelo base segun la model card; conviene verificar los terminos originales de Gemma antes de uso comercial.
- El pipeline any-to-any sugiere multimodalidad, pero no se aportan ejemplos ni garantias de funcionamiento de esas capacidades en esta version cuantizada.
- El repositorio tiene 138 descargas y 0 likes en el momento de la consulta, lo que indica validacion comunitaria escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Codigo de cuantizacion (tensix-bfp-gptq v0.1.0): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de packing: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix/blob/main/LICENSE
