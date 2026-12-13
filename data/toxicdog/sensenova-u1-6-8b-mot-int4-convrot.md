# toxicdog/SenseNova-U1.6-8B-MoT-INT4-ConvRot

## Resumen

SenseNova-U1.6-8B-MoT INT4 ConvRot es una cuantizacion de 4 bits (W4A4) del modelo generativo de imagenes SenseNova-U1.6-8B-MoT, desarrollado por SenseNova (OpenSenseNova). El modelo original es un sistema de generacion y edicion de imagenes en espacio de pixeles que emplea una arquitectura NEO-unify con mezcla de expertos (MoT), sin codificador de texto ni VAE separados: un unico checkpoint contiene todo el modelo.

Esta version concreta la publica el usuario toxicdog con el objetivo de probar el modelo en su aplicacion de macOS Radiant Canvas, que incluye un motor de inferencia propio en C++/MLX que ejecuta SenseNova sin Python, PyTorch ni ComfyUI. El archivo usa el formato nativo `convrot_w4a4` de ComfyUI, por lo que tambien es cargable en ComfyUI con una build reciente que soporte SenseNova-U1.6 y ConvRot W4A4.

La relevancia de esta ficha radica en que permite ejecutar un modelo de generacion de imagenes de 8B parametros en hardware mas modesto, incluido Apple Silicon, gracias a la cuantizacion INT4 con rotacion Hadamard. No obstante, el propio autor lo describe como una conversion de prueba y recomienda verificar la calidad de salida antes de confiar en ella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoT), NEO-unify, espacio de pixeles |
| Parametros totales | 8B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 ConvRot (W4A4), grupo de rotacion 256, grupo de cuantizacion 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file, formato `convrot_w4a4` de ComfyUI) |

## Arquitectura y entrenamiento

El modelo base SenseNova-U1.6-8B-MoT emplea la arquitectura NEO-unify, un diseno de transformer con mezcla de expertos (MoT) que opera directamente en espacio de pixeles. Al no disponer de codificador de texto ni VAE separados, el checkpoint unico integra las proyecciones lineales del decodificador (42 capas), las cabezas de atencion, los modulos de embedding de vision, los embedders de timestep y escala de ruido, y la cabeza de pixeles `fm_head`.

La cuantizacion de esta version cuantiza 588 capas: todas las proyecciones lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) tanto del conjunto de comprension como del conjunto de generacion `*_mot_gen`. Se mantienen en BF16 `embed_tokens`, `lm_head`, todas las normalizaciones RMSNorm (incluidas las cabezas `q_norm_hw`/`k_norm_hw`), los modulos de embedding de vision, los embedders de timestep y ruido, y `fm_head`. El metodo aplica una transformacion Hadamard regular con grupo 256 sobre los pesos antes de cuantizar a INT4 con signo (±7) y una escala FP32 por fila de salida, empaquetando dos codigos por byte. Las activaciones se rotan y cuantizan en tiempo de ejecucion. El error de reconstruccion de pesos respecto a BF16 en las capas 0, 20 y 41 presenta un coseno de 0,979 a 0,988 y un error relativo del 16 % al 21 %.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en espacio de pixeles.
- Edicion de imagenes (image-editing).
- Inferencia sin codificador de texto ni VAE externos: el checkpoint es autonomo.
- Compatibilidad con ComfyUI mediante el cargador estandar de checkpoints.
- Compatibilidad con el motor C++/MLX de Radiant Canvas en macOS (Apple Silicon).
- Soporte de modo destilado de 8 pasos mediante LoRA adicional (no incluido en este archivo).
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio o modo thinking: no disponible (el modelo es de generacion de imagenes, no un LLM conversacional).

## Casos de uso

- Generacion de imagenes local en Apple Silicon: el formato INT4 ConvRot permite cargar el modelo en el motor MLX de Radiant Canvas sin Python ni PyTorch, reduciendo el uso de memoria frente a BF16 y haciendo viable la inferencia en equipos con memoria unificada limitada.
- Edicion de imagenes en flujos de ComfyUI: al usar el formato nativo `convrot_w4a4`, se puede integrar en los flujos de text-to-image y image-edit de Comfy-Org para retocar o transformar imagenes dentro de un pipeline de nodos existente.
- Prototipado rapido de aplicaciones de generacion de imagenes: al ser un unico archivo de 10,77 GB, simplifica el despliegue y evita la gestion de multiples componentes (text encoder, VAE, etc.).
- Pruebas de cuantizacion y calidad: util para investigadores que quieran evaluar el impacto de la cuantizacion W4A4 con rotacion Hadamard sobre la calidad de salida de un modelo de difusion en espacio de pixeles.
- Despliegue en entornos con VRAM limitada: la reduccion a INT4 permite ejecutar un modelo de 8B en GPUs de consumo que no admitirian la version BF16.
- Evaluacion comparativa de motores de inferencia: sirve para comparar el rendimiento del motor MLX de Radiant Canvas frente a ComfyUI con el mismo checkpoint.
- Generacion de imagenes en modo destilado de 8 pasos: combinando este checkpoint con el LoRA de 8 pasos de Comfy-Org o sensenova, se puede reducir el numero de pasos de inferencia para aplicaciones interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 10,77 GB en INT4; se necesita al menos esa cantidad de memoria mas el overhead de activaciones y buffers. En BF16 el modelo base ocuparia aproximadamente el doble.
- GPU recomendadas: no disponible de forma explicita; por tamano, cabe en GPUs con 16 GB o mas de VRAM (por ejemplo, RTX 4080/4090, A100, H100).
- Cabe en consumer GPU: si, en GPUs con 16 GB o mas de VRAM.
- Apple Silicon: soportado mediante el motor C++/MLX de Radiant Canvas, que ejecuta el modelo sin Python ni PyTorch.
- Opciones de despliegue: ComfyUI (con soporte nativo de SenseNova-U1.6 y ConvRot W4A4), Radiant Canvas en macOS. vLLM, llama.cpp, Ollama o TGI no se mencionan como soportados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-U1.6-8B-MoT INT4 ConvRot (este) | 8B | no disponible | INT4 W4A4 | Apache 2.0 | Hugging Face |
| SenseNova-U1.6-8B-MoT (BF16) | 8B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Comfy-Org SenseNova-U1.6-8B-MoT (INT8 ConvRot) | 8B | no disponible | INT8 ConvRot | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion de prueba: el autor la describe explicitamente como test conversion y recomienda verificar la calidad de salida para prompts y flujos propios antes de confiar en ella.
- Perdida de precision: el error relativo de reconstruccion de pesos es del 16 % al 21 % y el coseno de 0,979 a 0,988, lo que puede degradar la calidad de imagen frente a BF16.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible (aplica a modelos generativos de imagen de forma distinta a los LLM).
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el archivo cuantizado es una version modificada de los pesos originales y debe conservarse el aviso de licencia.
- Dependencia de builds recientes: en ComfyUI requiere una version reciente con soporte nativo de SenseNova-U1.6 y ConvRot W4A4; en macOS requiere el motor de Radiant Canvas.
- El modo destilado de 8 pasos requiere un LoRA adicional que no esta incluido en este archivo.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/toxicdog/SenseNova-U1.6-8B-MoT-INT4-ConvRot
- Modelo base: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT
- Repack de Comfy-Org: https://huggingface.co/Comfy-Org/SenseNova-U1
- LoRAs de SenseNova: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT-LoRAs
- Repositorio GitHub: https://github.com/OpenSenseNova/SenseNova-U1
- Paper SenseNova-U1.5: https://arxiv.org/abs/2609.11929
- Paper SenseNova-U1: https://arxiv.org/abs/2605.12500
- Blog de arquitectura NEO-unify: https://huggingface.co/blog/sensenova/neo-unify
- Demo SenseNova-U: https://unify.light-ai.top/
- ModelScope: https://modelscope.cn/models/SenseNova/SenseNova-U1.6-8B-MoT
- Coleccion Hugging Face U1.6: https://huggingface.co/collections/sensenova/sensenova-u16
- Radiant Canvas (Mac App Store): https://apps.apple.com/us/app/radiant-canvas-ai-image-gen/id6802973075
- Discord: https://discord.com/invite/BuTXPH
