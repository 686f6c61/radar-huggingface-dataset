# thisbrain/Qwen4-35B-A3B-MTP-head-MLX

## Resumen

`thisbrain/Qwen4-35B-A3B-MTP-head-MLX` es un repositorio que contiene únicamente la cabeza de predicción multi-token (MTP, multi-token prediction) del modelo Qwen4 35B-A3B, extraída y empaquetada para su uso con MLX en Apple Silicon. No es un modelo completo: es un componente auxiliar de 510 MB (76 tensores `mtp.*`) pensado para emparejarse con checkpoints MLX del mismo modelo que carezcan de cabeza MTP, como las variantes de 8 y 4 bits de `mlx-community`.

La cabeza MTP predice el token siguiente al siguiente y el modelo base verifica cada conjetura, de modo que la salida final es la del propio modelo. Su función es la decodificación especulativa: acelera la generación sin alterar la distribución de salida. El autor reporta ganancias de entre 1,18× y 1,34× en velocidad de decodificación sobre prompts largos de unos 50.000 tokens, con una tasa de conjeturas aceptadas del 72–80 %.

El interés actual del repositorio es práctico: permite añadir decodificación especulativa a despliegues MLX existentes sin reentrenar ni recuantizar el modelo completo, reutilizando los tensores originales del checkpoint oQ4e-mtp de mlx-community sin modificación alguna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de prediccion multi-token (MTP) sobre transformer MoE (Qwen4 35B-A3B) |
| Parametros totales | 141.178.176 (solo la cabeza MTP, segun metadatos del Hub) |
| Parametros activos | No disponible (corresponde al modelo base, no a la cabeza) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada) |
| Tipos de cuantizacion | Afina, group size 64; expertos de la cabeza en 4 bits, otras 19 matrices (proyecciones de atencion, `fc_embedding`, `fc_hidden`, pesos de hyper-connection) en 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), un unico archivo `model.safetensors` de 510 MB |

## Arquitectura y entrenamiento

El repositorio no entrena nada: extrae los 76 tensores `mtp.*` del checkpoint `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` (revision `1818a053e7a73515b84be7661dd628c4db7e375f`), concretamente de los shards 3, 4 y 7 de 7, y los copia sin cambios, sin recuantizar ni renombrar. La cuantizacion es la propia de oQ4e: afina con group size 64, con los expertos de la cabeza en 4 bits y las 19 matrices restantes (proyecciones de atencion, `fc_embedding`, `fc_hidden` y pesos de hyper-connection) en 8 bits.

Las normas se almacenan como `w` para una escala `1 + w` (convencion de oMLX), no como `1 + w` directamente. El archivo `head-config.json` del repositorio documenta la configuracion de la cabeza y cada entrada de cuantizacion. El sha256 de `model.safetensors` es `1f95ec605e528821d9bf9097965a7d66790764acb6a9158489ada8500bc2175d`. La innovacion tecnica es la decodificacion especulativa con verificacion: la cabeza propone el token siguiente al siguiente y el modelo base valida la conjetura, garantizando que la salida sea la del modelo.

## Capacidades

- Prediccion multi-token (MTP) para decodificacion especulativa en MLX.
- Aceleracion de la generacion en modelos Qwen4 35B-A3B cuantizados en MLX sin cabeza MTP.
- Verificacion de conjeturas por el modelo base, manteniendo la distribucion de salida original.
- Integracion con checkpoints MLX de 8 y 4 bits de `mlx-community/Qwen4-35B-A3B`.
- No incluye generacion de texto, razonamiento, codigo, vision ni tool calling por si misma: esas capacidades residen en el modelo base.
- Soporte multilingue: no disponible (depende del modelo base).
- Etiquetas think: el modelo base las usa en la medicion reportada (thinking on), pero la cabeza no las gestiona.

## Casos de uso

- Acelerar inferencia local en Apple Silicon: emparejar la cabeza con `mlx-community/Qwen4-35B-A3B-8bit` o `-4bit` en un Mac con MLX para reducir la latencia de decodificacion entre un 18 % y un 34 % en prompts largos.
- Servicio de generacion de codigo en local: en prompts de unos 50.000 tokens de codigo, la medicion del autor muestra 53,9 tok/s frente a 40,3 tok/s en un M5 Max de 128 GB con el modelo de 8 bits.
- Resumen y explicacion de documentos extensos: los prompts largos de explicacion y resumen reportan ganancias de 1,30× y 1,31× con el modelo de 8 bits.
- Despliegue en Mac Studio de 64 GB: con el modelo de 4 bits se miden 60,6 / 54,4 / 53,2 tok/s frente a 48,9 / 44,6 / 45,0 tok/s sin la cabeza.
- Prototipado de decodificacion especulativa: usar la cabeza como referencia para evaluar tasas de aceptacion (72–80 % reportado) en pipelines propios.
- Reproducibilidad de checkpoints: al conservar los tensores originales sin modificar, sirve para reconstruir el checkpoint oQ4e-mtp a partir de piezas separadas.

## Benchmarks y rendimiento

Mediciones de velocidad de decodificacion del autor (temperatura 0,6, thinking on, tres prompts de unos 50.000 tokens: codigo, explicacion y resumen):

| Objetivo | Mac | Sin cabeza (tok/s) | Con cabeza (tok/s) | Ganancia | Conjeturas aceptadas |
|---|---|---|---|---|---|
| `mlx-community/Qwen4-35B-A3B-8bit` | M5 Max, 128 GB | 40,3 / 36,9 / 36,9 | 53,9 / 48,1 / 48,5 | 1,34 / 1,30 / 1,31× | 72–80 % |
| `mlx-community/Qwen4-35B-A3B-4bit` | Mac Studio, 64 GB | 48,9 / 44,6 / 45,0 | 60,6 / 54,4 / 53,2 | 1,24 / 1,22 / 1,18× | No disponible |

La ganancia es menor en prompts cortos. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM adicional: 510 MB para el archivo `model.safetensors` de la cabeza, sumados a la memoria del checkpoint base.
- Hardware medido: Apple M5 Max con 128 GB (modelo de 8 bits) y Mac Studio con 64 GB (modelo de 4 bits).
- Requiere Apple Silicon y MLX; no esta pensado para GPU NVIDIA.
- Cabe en equipos consumer Apple con memoria unificada suficiente para el modelo base completo (35B-A3B cuantizado).
- Opciones de despliegue: MLX (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 48,1–53,9 tok/s con modelo de 8 bits en M5 Max; 53,2–60,6 tok/s con modelo de 4 bits en Mac Studio de 64 GB. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `thisbrain/Qwen4-35B-A3B-MTP-head-MLX` | 141.178.176 (solo cabeza MTP) | No disponible | 1,18–1,34× en decodificacion (medido por el autor) | Apache-2.0 | Hugging Face, MLX |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | No disponible (checkpoint completo) | No disponible | Base de la extraccion; incluye la cabeza MTP | Apache-2.0 | Hugging Face, MLX |
| `Qwen/Qwen4-35B-A3B` | 35B totales, A3B activos (segun nombre) | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos suficientes para comparar con otras cabezas MTP de terceros.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el checkpoint base con el que se empareja no puede generar texto.
- Solo funciona en MLX sobre Apple Silicon; no hay pesos para CUDA, GGUF ni otros runtimes.
- Las ganancias de velocidad son menores en prompts cortos, segun el propio autor.
- La tasa de conjeturas aceptadas del 72–80 % solo esta reportada para el modelo de 8 bits; para el de 4 bits no hay dato.
- Los tensores se almacenan con la convencion de normas `w` para escala `1 + w` de oMLX; usarlos en otro runtime exige adaptar esa convencion.
- Idiomas soportados no disponibles en la informacion proporcionada; dependen del modelo base.
- Licencia Apache-2.0 heredada del checkpoint original; conviene revisar tambien los terminos del modelo base Qwen4 35B-A3B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/thisbrain/Qwen4-35B-A3B-MTP-head-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de origen: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Variante de 8 bits: https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit
- Variante de 4 bits: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
