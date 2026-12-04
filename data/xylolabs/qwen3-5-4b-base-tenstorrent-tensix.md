# Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix

## Resumen

Qwen3.5-4B-Base-Tenstorrent-Tensix es una cuantizacion del modelo base Qwen3.5-4B-Base de Alibaba Qwen, adaptada por Xylolabs para su ejecucion sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura original de Qwen3.5-4B-Base, un transformer multimodal con 4.000 millones de parametros y modulos DeltaNet, pero sus pesos se han recodificado en formatos de coma flotante por bloques (block floating point, BFP) compatibles con el stack tt-metal/ttnn de Tenstorrent.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: permite ejecutar un LLM de 4B en hardware Tenstorrent sin GPU convencional, con dos variantes de cuantizacion (BFP4 y BFP8) que ocupan entre 3,28 GB y 5,07 GB empaquetados. El repositorio incluye scripts de empaquetado (`pack_tensix.py`) y verificacion (`verify_grid.py`) para transferir los pesos a la NPU y comprobar su integridad.

El modelo base es de tipo pretrained (no instruction-tuned), por lo que su uso directo es continuacion de texto; el tokenizador mantiene la plantilla de chat del modelo original, pero no se ha aplicado ajuste por instrucciones. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con modulos DeltaNet (base Qwen3.5-4B-Base), cuantizado en block floating point para Tensix |
| Parametros totales | 4.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion/MLP, bfloat8_b en DeltaNet a/b), BFP8 (bfloat8_b en atencion, DeltaNet y MLP), BF16 de referencia, Q4_K_M de referencia (llama.cpp) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantizacion (`quant4.json`, `model.safetensors.index.json`); carpetas `bfp4/` y `bfp8/` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base pertenece a la familia Qwen3.5, descrita por el equipo Qwen como orientada a "agentes multimodales nativos". La arquitectura combina capas de atencion con modulos DeltaNet (una variante de atencion lineal/estado recurrente) y capas MLP, segun se deduce de la nomenclatura de las claves de cuantizacion del repositorio (`model.language_model.layers.N.mlp.down_proj`, `DeltaNet a/b`). El pipeline declarado es `image-text-to-text`, lo que indica capacidades multimodales de entrada imagen y texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base dentro de la informacion proporcionada. Esta ficha cubre exclusivamente el artefacto cuantizado: Xylolabs no ha reentrenado el modelo, solo ha recodificado los pesos en formatos BFP para Tensix. La innovacion tecnica destacable es el uso de block floating point (bfloat4_b y bfloat8_b) compatible con tt-metal/ttnn, con una evaluacion de divergencia KL frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). Los valores de KL medio son 0,03398 para BFP4 y 0,00072 para BFP8, con un limite de 1,5 veces la referencia Q4_K_M (cuyo KL es 0,02929).

## Capacidades

- Generacion de texto y continuacion de texto (modelo pretrained, no instruction-tuned).
- Procesamiento multimodal imagen-texto segun el pipeline declarado (`image-text-to-text`).
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen3.5-4B-Base, no verificadas en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo base se presenta como orientado a agentes, pero el artefacto es pretrained.
- Capacidades multilingues: no disponible; la evaluacion KL cubre ingles y coreano.
- Capacidad especial: despliegue nativo en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal/ttnn y tt-forge.
- No incluye modo thinking ni etiquetas think en esta variante.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar un LLM de 4B en NPU Wormhole o Blackhole sin GPU, usando la carpeta `bfp8/` para mayor fidelidad o `bfp4/` para menor huella (3,28 GB empaquetados).
- Prototipado en entornos sin GPU: usar el formato BFP8 (5,07 GB) en una maquina con NPU Tenstorrent para tareas de continuacion de texto y evaluacion de calidad.
- Investigacion en cuantizacion: comparar la divergencia KL de BFP4 y BFP8 frente a BF16 y Q4_K_M sobre corpus bilingue (ingles y coreano) para estudiar el impacto de la cuantizacion por bloques.
- Validacion de pipelines tt-metal/ttnn: emplear `pack_tensix.py` y `verify_grid.py` para verificar el empaquetado de matrices y la integridad de los pesos en la NPU antes de desplegar modelos mayores.
- Base para fine-tuning posterior: al ser un modelo pretrained con licencia Apache 2.0, puede servir como punto de partida para ajuste por instrucciones o tareas especificas, aunque requeriria reempaquetado a BFP para Tensix.
- Evaluacion de modelos multimodales en aceleradores: probar el pipeline image-text-to-text sobre Tensix para medir latencia y throughput en tareas de descripcion de imagenes o VQA.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 | BF16 (referencia) | Q4_K_M (referencia) |
|---|---|---|---|---|
| Tamano empaquetado (GB) | 3,283 | 5,065 | 8,41 | 2,783 |
| KL medio a BF16 | 0,03398 | 0,00072 | 0 | 0,02929 |

La evaluacion KL cubre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano, con un limite de KL medio de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU: el modelo esta pensado para NPU Tenstorrent Tensix (Wormhole, Blackhole), no para GPU convencional. La carpeta `bfp4/` ocupa 3,283 GB empaquetados y `bfp8/` 5,065 GB; el repo completo pesa 17,7 GB.
- GPU recomendadas: no aplica para el despliegue objetivo; el modelo se ejecuta en Tensix. Para inspeccion o conversion se puede usar cualquier maquina con suficiente RAM.
- Cabe en consumer GPU: la variante BFP8 (5,07 GB) y BFP4 (3,28 GB) caben en GPUs consumer de 8 GB o mas si se cargan como bfloat16, pero el objetivo es la NPU Tenstorrent.
- Opciones de despliegue: tt-metal/ttnn (via `ttnn.as_tensor` con `ttnn.bfloat4_b` o `ttnn.bfloat8_b`), tt-forge, y transformers para carga en bfloat16. Tambien existe una referencia Q4_K_M para llama.cpp.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix | 4B | no disponible | BFP4, BFP8 | Apache 2.0 | Hugging Face (192 descargas) |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-Base Q4_K_M (llama.cpp) | 4B | no disponible | Q4_K_M | Apache 2.0 | Referencia en la model card |
| Otros modelos 4B para Tensix | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo pretrained: no esta ajustado por instrucciones; su uso directo es continuacion de texto, no dialogo ni tareas de instruccion.
- Divergencia de cuantizacion: BFP4 presenta un KL medio de 0,03398, superior al de Q4_K_M (0,02929); puede degradar la calidad en tareas sensibles.
- Hardware especifico: el despliegue optimizado requiere NPU Tenstorrent (Wormhole, Blackhole) y el stack tt-metal/ttnn; no es un artefacto para GPU convencional.
- Idiomas: la evaluacion KL solo cubre ingles y coreano; no hay datos de rendimiento en castellano ni en otros idiomas.
- Contexto: no se ha publicado la longitud de contexto en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios respecto al modelo base.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
