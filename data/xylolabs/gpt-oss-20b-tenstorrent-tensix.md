# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix

## Resumen

gpt-oss-20b-Tenstorrent-Tensix es una cuantizacion del modelo abierto gpt-oss-20b de OpenAI, publicada por Xylolabs, especificamente empaquetada para su ejecucion sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante el stack tt-metal/ttnn/tt-forge. No es un modelo nuevo, sino una distribucion de pesos cuantizados en formatos de bloque de coma flotante (block floating point, BFP) que aprovechan el hardware de Tenstorrent, un acelerador de inferencia no-GPU. El modelo base es un transformer disperso de tipo mixture-of-experts (MoE) con 21 000 millones de parametros totales y 3600 millones activos por token.

La relevancia de esta ficha esta en que demuestra la portabilidad de un modelo abierto de gran tamano hacia hardware alternativo al ecosistema NVIDIA, un aspecto clave para quien evalua costes de despliegue y diversificacion de proveedores. El repositorio ofrece dos variantes de cuantizacion (BFP4 y BFP8) en carpetas separadas, cada una con su propio tamano empaquetado y su divergencia KL respecto a BF16, lo que permite al desarrollador escoger entre huella de memoria reducida o mayor fidelidad numerica.

El modelo base gpt-oss-20b esta disenado por OpenAI para razonamiento, tareas agenticas y casos de uso de desarrollador, se entrena sobre el formato de respuesta harmony y se distribuye bajo licencia Apache 2.0. Esta cuantizacion conserva esa licencia y anade scripts de empaquetado y verificacion propios de Xylolabs. La fecha de creacion del repositorio (2026-11-11) y su actualizacion (2026-12-08) situan esta version como reciente dentro del ecosistema gpt-oss.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) del modelo base gpt-oss-20b, cuantizado para NPU Tensix |
| Parametros totales | 21 000 millones (modelo base) |
| Parametros activos | 3600 millones (modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en expertos enrutados, bfloat8_b en atencion y LM head, resto bf16) y BFP8 (bfloat8_b en atencion, expertos enrutados y LM head, resto bf16) |
| Idiomas soportados | no disponible (el calculo de KL cubre texto en ingles y coreano, pero no se declara un listado oficial de idiomas) |
| Licencia | Apache 2.0 (con USAGE_POLICY del modelo base) |
| Formato de pesos | safetensors, con metadatos de cuantizacion en quant4.json, indice model.safetensors.index.json y scripts pack_tensix.py / verify_grid.py |

## Arquitectura y entrenamiento

El modelo base gpt-oss-20b es un transformer con arquitectura de mezcla de expertos (MoE): 21 000 millones de parametros totales con 3600 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un denso del mismo tamano. OpenAI lo entreno sobre su formato de respuesta harmony, y la model card advierte que el modelo debe usarse exclusivamente con ese formato, ya que de lo contrario no funciona correctamente. El modelo esta pensado para razonamiento, tareas agenticas y casos de uso generales de desarrollador; la variante de 120 000 millones se orienta a produccion en una sola GPU de 80 GB, mientras que la de 20 000 millones busca baja latencia y despliegue local o especializado.

Sobre el entrenamiento original (numero de tokens, composicion del dataset, si hubo RLHF o DPO) la informacion proporcionada no aporta detalles mas alla de la referencia al paper arXiv:2508.10925 y al blog de OpenAI. La innovacion tecnica de esta publicacion concreta no reside en el entrenamiento, sino en la cuantizacion: Xylolabs aplica un esquema de block floating point (BFP) especifico para Tensix, con formatos bfloat4_b y bfloat8_b, y distribuye los pesos ya empaquetados por capa. La carpeta bfp4 ocupa 13,218 GB empaquetados y presenta una divergencia KL media de 0,0636 respecto a BF16; la carpeta bfp8 ocupa 22,773 GB con una KL media de 0,0488. La metrica KL se calcula sobre 8188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). Se incluyen scripts para empaquetar una matriz con ttnn y verificar el round-trip de los valores empaquetados en dispositivo.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base gpt-oss-20b, orientado a razonamiento y tareas de desarrollador.
- Codigo y matematicas: el modelo base esta disenado para casos de uso de desarrollador; no se detallan puntuaciones concretas en la informacion disponible.
- Formato harmony: debe usarse con el formato de respuesta harmony de OpenAI; fuera de el el modelo no funciona correctamente.
- Tool calling y function calling: no se detalla explicitamente en la informacion proporcionada, aunque el modelo base esta orientado a tareas agenticas.
- Razonamiento multi-paso y agentes: el modelo base se presenta para tareas agenticas; la cuantizacion no altera la semantica del modelo, solo la precision numerica.
- Multilingue: el calculo de KL incluye texto en ingles y coreano, pero no se declara un listado oficial de idiomas soportados.
- Ejecucion en NPU Tensix: capacidad especifica de esta distribucion, con soporte para Wormhole y Blackhole mediante tt-metal, ttnn y tt-forge.
- Dos niveles de fidelidad: BFP4 para menor huella y BFP8 para mayor fidelidad numerica.

## Casos de uso

- Despliegue en hardware Tenstorrent: usar la carpeta bfp4 o bfp8 para ejecutar gpt-oss-20b sobre NPU Wormhole o Blackhole, aprovechando el empaquetado BFP nativo del acelerador y evitando depender de GPUs NVIDIA.
- Evaluacion de portabilidad de modelos abiertos: comparar la divergencia KL de BFP4 (0,0636) y BFP8 (0,0488) frente a BF16 para decidir que formato encaja en un pipeline con restricciones de memoria.
- Inferencia de baja latencia en local: el modelo base de 21 000 millones con 3600 millones activos esta pensado para baja latencia y despliegue local o especializado; la variante BFP4 reduce la huella a 13,218 GB empaquetados.
- Prototipado de razonamiento y tareas agenticas: emplear el formato harmony para construir asistentes que resuelvan tareas de varios pasos, validando primero la fidelidad de la cuantizacion en el dominio objetivo.
- Verificacion numerica en dispositivo: usar pack_tensix.py y verify_grid.py para comprobar el round-trip de los pesos empaquetados en la NPU antes de poner el modelo en produccion.
- Investigacion sobre cuantizacion BFP: estudiar el impacto de bfloat4_b y bfloat8_b en la calidad de un MoE de 21 000 millones, usando las metricas KL publicadas como referencia reproducible.
- Integracion en pipelines de generacion de texto: cargar la carpeta correspondiente con transformers y AutoModelForCausalLM para tareas de generacion con plantilla de chat, tal como muestra la model card.

## Benchmarks y rendimiento

La informacion proporcionada incluye unicamente metricas de fidelidad de cuantizacion (divergencia KL media respecto a BF16 sobre 8188 posiciones de texto en ingles y coreano), no resultados de benchmarks de tareas como MMLU, HumanEval o GSM8K.

| Variante | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | Expertos enrutados bfloat4_b; atencion y LM head bfloat8_b; resto bf16 | 13,218 | 0,0636 |
| Xylolabs BFP8 | Atencion, expertos enrutados y LM head bfloat8_b; resto bf16 | 22,773 | 0,0488 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole, mediante tt-metal, ttnn y tt-forge.
- Huella de pesos: 13,218 GB empaquetados en BFP4 y 22,773 GB en BFP8, mas el resto de capas en bf16.
- VRAM/DRAM estimada: no disponible de forma explicita; depende del empaquetado en DRAM de la NPU y del resto de capas en bf16.
- GPU consumer: la distribucion esta pensada para Tensix, no para GPU; la model card muestra un ejemplo generico con transformers y device_map="auto", pero no garantiza rendimiento optimo fuera de Tensix.
- Opciones de despliegue: ttnn/tt-metal sobre Tensix; transformers como via generica de carga; scripts pack_tensix.py y verify_grid.py para empaquetado y verificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|---|
| gpt-oss-20b-Tenstorrent-Tensix (BFP4/BFP8) | 21 000 M | 3600 M | no disponible | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) | Cuantizacion BFP de Xylolabs, KL 0,0636 / 0,0488 |
| openai/gpt-oss-20b | 21 000 M | 3600 M | no disponible | Apache 2.0 | GPU (BF16) | Modelo base sin cuantizar |
| openai/gpt-oss-120b | 117 000 M | 5100 M | no disponible | Apache 2.0 | GPU de 80 GB (H100, MI300X) | Variante mayor para produccion |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos estan empaquetados para Tensix; su uso fuera de esa NPU no aprovecha el formato BFP y puede requerir reconversion.
- Perdida de fidelidad por cuantizacion: BFP4 presenta una KL media de 0,0636 y BFP8 de 0,0488 respecto a BF16; la calidad en tareas sensibles puede degradarse, especialmente en BFP4.
- Formato harmony obligatorio: el modelo base no funciona correctamente fuera del formato de respuesta harmony de OpenAI.
- Idiomas: no se declara un listado oficial; la metrica KL solo cubre ingles y coreano.
- Contexto: la longitud de contexto no se detalla en la informacion proporcionada, por lo que no puede garantizarse para conversaciones de contexto largo.
- Sesgos y alucinacion: no se documentan en la informacion proporcionada; deben asumirse los del modelo base gpt-oss-20b.
- Licencia: Apache 2.0 con la USAGE_POLICY del modelo base; conviene revisar ambas antes de uso comercial.
- Madurez del repositorio: 238 descargas y 0 likes en el momento de la consulta; la propia model card indica que las carpetas BFP4 y BFP8 se unificaron el 2026-11-27, lo que sugiere una distribucion reciente y poco contrastada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base mayor: https://huggingface.co/openai/gpt-oss-120b
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper del modelo base: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Formato harmony: https://github.com/openai/harmony
- Guias de gpt-oss: https://cookbook.openai.com/topic/gpt-oss
- Sitio de gpt-oss: https://gpt-oss.com
