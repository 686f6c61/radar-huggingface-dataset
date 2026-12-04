# Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix

## Resumen

Qwen3.5-0.8B-Tenstorrent-Tensix es una cuantizacion del modelo Qwen/Qwen3.5-0.8B, desarrollada por Xylolabs, especificamente empaquetada para su ejecucion en aceleradores Tenstorrent Tensix (NPUs). El modelo base pertenece a la familia Qwen3.5 del equipo Qwen, orientada a agentes multimodales nativos, y esta version concreta aplica cuantizacion en bloque de punto flotante (block-floating-point, formato bfloat4_b) sobre las proyecciones de atencion, DeltaNet y MLP, manteniendo el resto de tensores en bf16 o float32.

El repositorio ocupa 2,3 GB e incluye una unica carpeta `bfp4/` con los pesos cuantizados a 4 bits empaquetados para el stack de software de Tenstorrent (tt-metal, ttnn, tt-forge). El pipeline declarado es image-text-to-text, lo que indica que el modelo base conserva capacidades multimodales de vision y texto, aunque la model card no detalla el componente visual mas alla de la referencia al modelo original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 0,8B parametros en hardware NPU de Tenstorrent con un peso empaquetado de 0,79 GB (frente a 1,51 GB en BF16), con una degradacion medida de KL de 0,0864 y un top-1 del 83,04 % respecto al modelo en BF16 sobre 16.312 posiciones de texto en ingles y coreano. Es, por tanto, una opcion de despliegue en el borde (edge) sobre aceleradores Tensix mas que un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion, DeltaNet y MLP (arquitectura del modelo base Qwen3.5); pesos empaquetados para Tensix |
| Parametros totales | 0,8B (segun el identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) en atencion, DeltaNet y MLP; resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluacion cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para ttnn/Tensix) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B es un transformer que, segun la model card, incorpora capas de atencion, DeltaNet y MLP. La version de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento en formato block-floating-point bfloat4_b sobre las proyecciones de atencion, DeltaNet y MLP, dejando el resto de tensores en bf16 o float32. El fichero `quant4.json` documenta el formato asignado a cada proyeccion.

El proceso de cuantizacion se apoya en la herramienta tensix-bfp-gptq (v0.4.1) de Xylolabs, que incluye los scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los pesos contra el layout de tiles de ttnn. La evaluacion de calidad se realizo sobre 16.312 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), tanto en texto plano como con la plantilla de chat, midiendo divergencia KL y top-1 frente al modelo en BF16. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat (el ejemplo de la model card usa `apply_chat_template`).
- Capacidades multimodales de imagen y texto, segun el pipeline declarado `image-text-to-text` del modelo base.
- Razonamiento y codigo: no disponible de forma explicita en la informacion proporcionada; heredadas del modelo base Qwen3.5-0.8B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo base se presenta como orientado a agentes multimodales nativos, pero la model card de esta cuantizacion no detalla el soporte concreto.
- Capacidades multilingues: la evaluacion incluye ingles y coreano; el resto de idiomas no esta documentado.
- Capacidades especiales: empaquetado nativo para NPU Tensix con ttnn (tile layout, DRAM memory config).

## Casos de uso

- Despliegue en el borde sobre aceleradores Tenstorrent: el modelo empaquetado en bfp4 (0,79 GB) cabe en la memoria de un NPU Tensix, lo que permite ejecutar generacion de texto en hardware de bajo consumo sin GPU dedicada.
- Prototipado de pipelines multimodales en NPU: al conservar el pipeline image-text-to-text del modelo base, sirve para validar flujos de imagen y texto sobre el stack tt-metal/tt-forge antes de escalar a modelos mayores.
- Asistentes conversacionales ligeros: con 0,8B parametros y plantilla de chat, es adecuado para respuestas de baja latencia en dispositivos con NPU Tensix.
- Verificacion de cuantizacion en produccion: los scripts `pack_tensix.py` y `verify_grid.py` permiten comprobar que los pesos empaquetados coinciden con los originales, util en pipelines de CI para validar releases de modelos cuantizados.
- Investigacion en cuantizacion block-floating-point: el par (modelo BF16, modelo bfp4) con metricas KL y top-1 documentadas sirve como referencia para estudiar el impacto de BFP4 en modelos pequenos.
- Evaluacion de hardware Tenstorrent: permite medir throughput y latencia de un transformer de 0,8B en Tensix con pesos ya empaquetados, sin necesidad de convertir formatos manualmente.
- Educacion y demos: el tamano reducido (2,3 GB de repo, 0,79 GB de pesos) facilita su distribucion y ejecucion en entornos de demostracion.

## Benchmarks y rendimiento

| Metrica | bfp4 | BF16 (base) |
|---|---|---|
| Tamano empaquetado (GB) | 0,790 | 1,51 |
| KL media frente a BF16 | 0,0864 | 0 |
| Top-1 (%) | 83,04 | 100 |

Las metricas cubren 16.312 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), en texto plano y con plantilla de chat, calculadas con `tensix_bfp.kl`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU: los pesos bfp4 empaquetados ocupan 0,790 GB; el modelo BF16 de referencia ocupa 1,51 GB. La memoria efectiva depende del layout de tiles y de las copias en DRAM del dispositivo Tensix.
- Hardware objetivo: NPUs Tenstorrent Tensix con soporte de tt-metal, ttnn y tt-forge.
- GPU consumer: no es el objetivo del empaquetado; los pesos estan pensados para Tensix. La model card muestra un ejemplo con `transformers` y `device_map="auto"` sobre el directorio `bfp4/`, pero el empaquetado real para inferencia requiere el stack ttnn.
- Opciones de despliegue: ttnn (tt-metal) para ejecucion en Tensix; los scripts de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) se ejecutan con Python y ttnn.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix | 0,8B | no disponible | Apache 2.0 | safetensors bfp4 para Tensix |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Apache 2.0 | safetensors BF16 |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | 0,8B | no disponible | Apache 2.0 | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion bfp4 introduce degradacion medible: KL media de 0,0864 y top-1 del 83,04 % frente a BF16, por lo que no es equivalente al modelo original en tareas sensibles a la precision.
- La evaluacion de calidad solo cubre ingles y coreano; el comportamiento en castellano u otros idiomas no esta documentado.
- El empaquetado esta orientado a Tensix; no es un artefacto listo para vLLM, llama.cpp u Ollama sin conversion adicional.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto del modelo base en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero cada carpeta incluye su propio LICENSE y NOTICE con los cambios realizados; conviene revisarlos antes de redistribuir.
- El modelo base tiene 0,8B parametros, por lo que su capacidad de razonamiento complejo es limitada en comparacion con modelos mayores de la misma familia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Herramientas v0.4.1: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.4.1/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
