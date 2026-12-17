# netprojects/Ternary-Bonsai-1.7B-mlx-1.75bit

## Resumen

Ternary-Bonsai-1.7B-mlx-1.75bit es un reempaquetado sin pérdida (lossless) del modelo prism-ml/Ternary-Bonsai-1.7B-mlx-2bit de PrismML, publicado por NetProjects para Apple Silicon. El modelo original es ternario: cada peso empaquetado vale -1, 0 o +1 multiplicado por una escala por grupo. El reempaquetado almacena 5 pesos por byte (1,75 bits por peso incluyendo la escala fp16 de grupo), lo que reduce el tamaño de los ficheros de pesos un 20 % respecto al build MLX de 2 bits (de 0,48 GB a 0,40 GB).

No se recuantiza nada: los pesos empaquetados son exactamente los originales y, según el autor, los primeros 32 tokens greedy coinciden con el modelo base en ambos modos. El modelo está pensado exclusivamente para Apple Silicon mediante la librería mlx-ternary-pack, que aporta el loader necesario porque mlx-lm y mlx-vlm estándar no pueden cargar esta carpeta por sí solos. Su relevancia radica en que permite ejecutar un modelo de 1.7B en memoria muy reducida en hardware de consumo de Apple, manteniendo la calidad del modelo ternario original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags) |
| Parametros totales | 1.7B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria 1,75 bits (pesos -1/0/+1 con escala fp16 por grupo; 5 pesos por byte) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado MLX ternario, librería mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 1.7B parámetros de la familia Qwen3, según los tags del repositorio. La innovación del build es la cuantización ternaria: los pesos se restringen a tres valores (-1, 0, +1) multiplicados por una escala por grupo en fp16. El build original de PrismML almacena esos pesos como códigos de 2 bits; este reempaquetado los almacena a 1,75 bits por peso (5 pesos por byte), con 196 capas empaquetadas, logrando un 20 % menos de tamaño sin recuantizar.

El repositorio no aporta detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. Tampoco se describe ninguna técnica de decodificación especulativa ni atención lineal. La única particularidad técnica documentada es el formato de empaquetado ternario y el loader de mlx-ternary-pack, que ofrece dos modos de ejecución: `small` (pesos empaquetados en memoria, menor uso de memoria, ~90-95 % de la velocidad del 2-bit original) y `fast` (desempaquetado a 2-bit MLX al cargar, velocidad y memoria del original).

## Capacidades

- Generación de texto y conversación (pipeline text-generation, tag conversational).
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen3, aunque no se documentan métricas en esta ficha.
- Soporte multilingüe: no disponible (el repositorio no lista idiomas).
- Tool calling / function calling: no documentado en la información disponible.
- Modo thinking: no documentado; si el modelo base lo incluye, no se especifica aquí.
- Ejecución local en Apple Silicon con mlx-ternary-pack (CLI generate, chat y servidor compatible con OpenAI).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx-ternary-pack chat` en un Mac con Apple Silicon, gestionando conversaciones multi-turno con un consumo de memoria muy bajo gracias al empaquetado de 1,75 bits.
- Servidor compatible con OpenAI en local: `mlx-ternary-pack server --port 8080` permite exponer el modelo como endpoint HTTP y conectarlo a clientes que usen la API de OpenAI, útil para prototipos y pruebas de integración sin GPU dedicada.
- Generación de texto en dispositivos con memoria limitada: el tamaño de 0,40 GB de pesos permite cargar el modelo en Macs de gama de entrada, ideal para demos, notebooks y entornos de desarrollo.
- Automatización de tareas de texto en pipelines de datos: el modo `small` reduce el uso de memoria y permite procesar lotes de prompts en segundo plano en un equipo Apple.
- Evaluación e investigación de cuantización ternaria: el reempaquetado sirve para estudiar el impacto del formato 1,75 bits frente al 2 bits original, ya que los pesos son idénticos y se puede comparar rendimiento y calidad directamente.
- Chatbot de bajo coste para entornos educativos: la licencia Apache 2.0 y el reducido footprint facilitan su uso en aulas y talleres de IA sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los primeros 32 tokens greedy coinciden con el modelo original en ambos modos y que las cifras de calidad del modelo base se mantienen sin cambios, pero no se aportan tablas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 0,40 GB para los pesos en modo `small` (empaquetado 1,75 bits); en modo `fast` se desempaqueta a 2 bits, con el footprint del modelo original (ficheros de 0,48 GB).
- GPU recomendadas: Apple Silicon exclusivamente (MLX); no hay soporte documentado para CUDA ni ROCm.
- Cabe en consumer GPU: no aplica a GPU NVIDIA/AMD; está diseñado para Macs con chip Apple (M1/M2/M3/M4 y variantes Pro/Max/Ultra).
- Opciones de despliegue: mlx-ternary-pack (CLI generate/chat/server, servidor compatible con OpenAI). mlx-lm y mlx-vlm estándar no pueden cargar la carpeta sin el loader de mlx-ternary-pack (o llamando a `mlx_ternary_pack.patch_mlx_lm()` antes de `mlx_lm.load`).
- Latencia y throughput: no disponibles; el autor indica que el modo `small` decodifica al ~90-95 % de la velocidad del build 2-bit original y el modo `fast` iguala la velocidad del original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-1.7B-mlx-1.75bit (este) | 1.7B | no disponible | Ternaria 1,75 bits | Apache 2.0 | Hugging Face (mlx-ternary-pack) |
| prism-ml/Ternary-Bonsai-1.7B-mlx-2bit | 1.7B | no disponible | Ternaria 2 bits | Apache 2.0 | Hugging Face (MLX estándar) |
| Modelos Qwen3 1.7B en MLX (referencia) | 1.7B | no disponible | 4/8 bits típicos | Apache 2.0 | Hugging Face (mlx-lm) |

La ventaja principal frente al 2-bit original es un 20 % menos de tamaño de pesos (0,40 GB frente a 0,48 GB) con pesos idénticos; la contrapartida es que requiere mlx-ternary-pack en lugar de mlx-lm estándar.

## Limitaciones y advertencias

- Requiere Apple Silicon y la librería mlx-ternary-pack; no es cargable con mlx-lm o mlx-vlm estándar sin el loader.
- El recuento de parámetros de 1.7B no está verificado; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- No se documentan idiomas soportados, longitud de contexto ni capacidades de tool calling.
- Riesgo de alucinación y sesgos: no documentados; son los heredados del modelo base Qwen3 de 1.7B, que no se detallan en este repositorio.
- Licencia Apache 2.0: permite uso comercial, pero se conservan las licencias y avisos originales de PrismML en el repositorio.
- El modo `small` reduce ligeramente la velocidad de decodificación (~90-95 % del original); el modo `fast` consume más memoria (2 bits).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 17 de diciembre de 2026, lo que sugiere un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-1.7B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-1.7B-mlx-2bit
- Librería mlx-ternary-pack: https://github.com/internet-projects/mlx-ternary-pack
- NetProjects: https://netprojects.com
