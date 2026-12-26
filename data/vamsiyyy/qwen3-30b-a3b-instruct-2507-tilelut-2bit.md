# Vamsiyyy/Qwen3-30B-A3B-Instruct-2507-TileLUT-2bit

## Resumen

Qwen3-30B-A3B-Instruct-2507-TileLUT-2bit es una version cuantizada a 2 bits del modelo Qwen3-30B-A3B-Instruct-2507 de Alibaba Qwen, publicada por el usuario Vamsiyyy. Se distribuye en el formato propietario F3BM (v1) para TileLUT, un motor de inferencia en Swift y Metal disenado para Apple Silicon, sin dependencias de Python en tiempo de ejecucion.

El modelo base es un transformer MoE de 30,5B parametros totales con unos 3,3B activos por token, 48 capas y 128 expertos con enrutamiento top-8. La cuantizacion comprime el original BF16 de 61,04 GB a un unico fichero de 8,272 GB con 2,01 bits por peso, mediante Reverse-Cholesky LDLQ con codebooks compartidos a nivel de experto (gate_proj y up_proj compartidos entre los 128 expertos, down_proj por experto) y embeddings y lm_head en INT8 por grupos de 32.

Su relevancia es practica: permite ejecutar un MoE de 30B en un MacBook Air de 16 GB de RAM, donde una cuantizacion estandar de 4 bits desborda a swap en SSD. El autor publica mediciones en Metal con un M4 de 10 nucleos GPU (45,5 tok/s en decodificacion B=1, carga en 174 ms).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 128 expertos, enrutamiento top-8) |
| Parametros totales | 30,5B (modelo base) |
| Parametros activos | ~3,3B por token |
| Longitud de contexto | No especificada en la model card; el motor CLI de ejemplo usa 8.192 tokens de KV cache |
| Tipos de cuantizacion | 2 bits por peso (2,01 b/w) sobre pesos lineales; embeddings y lm_head en INT8 por grupos de 32; codebooks residuales FP16 |
| Idiomas soportados | Ingles y multilingue (segun tags del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | F3BM v1 (flash3b_qwen3_30b_a3b.f3bm, 8.271.904.768 bytes) |

## Arquitectura y entrenamiento

El modelo parte del Qwen3-30B-A3B-Instruct-2507, un transformer con mezcla de expertos: 48 capas, 128 expertos en total y activacion top-8 por token. La cuantizacion a 2 bits se realiza sin backpropagation (0 pasos de gradiente) mediante Reverse-Cholesky LDLQ con streaming a disco, sobre un conjunto de calibracion de 32 x 256 = 8.192 tokens extraidos de WikiText-2, la libreria estandar de Python y el split auxiliar de entrenamiento de MMLU.

Los detalles del formato incluyen V=8, dos codebooks residuales FP16 de 256 entradas, indices uint8 y codebooks compartidos a nivel de capa para gate_proj y up_proj entre todos los 128 expertos, con codebooks down_proj especificos por experto. El resultado se empaqueta como un fichero F3BM de 8,272 GB alineado a paginas de 16 KB, pensado para mmap de copia cero con `makeBuffer(bytesNoCopy:)` en el motor TileLUT.

No se detalla la composicion del dataset de preentrenamiento del modelo base ni si hubo RLHF o DPO; esa informacion corresponde a la model card original de Qwen, no a esta cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno (el motor incluye modo `--chat` con cache de 8K tokens).
- Capacidades multilingues heredadas del modelo base (tag multilingual).
- Razonamiento y conocimiento general, medido en el propio repositorio con ARC-Easy, ARC-Challenge, MMLU y BoolQ.
- Ejecucion rapida en Apple Silicon: 45,5 tok/s en decodificacion con B=1 en un M4 de 10 nucleos GPU.
- Paridad con PyTorch razonable tras cuantizar a 2 bits: similitud coseno 0,999856 y Top-5 5/5.
- No se documentan en la informacion disponible capacidades especificas de tool calling, function calling, agentes, vision ni audio; dependen del modelo base y no estan verificadas en esta cuantizacion.
- No se menciona un modo de razonamiento explicito ni etiquetas think en la model card de esta cuantizacion.

## Casos de uso

- Inferencia local en MacBook Air de 16 GB: el fichero de 8,27 GB deja unos 7,7 GB libres para macOS y KV cache, lo que permite cargar un MoE de 30B en un equipo donde una cuantizacion de 4 bits no cabria en RAM.
- Prototipado de asistentes conversacionales fuera de linea: el binario `flash3b_lut_moe_engine` con `--chat --ctx 8192` permite tener un chat multi-turno local sin Python ni servicios externos.
- Evaluacion de cuantizacion en investigacion: la paridad medida frente a PyTorch (coseno 0,999856, perplejidad 11,56 en stdlib y 11,79 en WikiText-2) ofrece una referencia reproducible para estudiar el impacto de 2 bits en un MoE.
- Herramientas de linea de comandos y scripts en Apple Silicon: al compilarse en unos 3 segundos con Swift y Metal, se puede integrar como motor de generacion en utilidades locales sin entorno Python.
- Despliegue en equipos de desarrollo con RAM limitada: carga en 174 ms en caliente con mmap de copia cero, adecuada para escenarios interactivos donde el arranque repetido importa.
- Analisis de sensibilidad a cuantizacion extrema: util para comparar formatos F3BM frente a GGUF o safetensors BF16 en tareas de conocimiento (ARC, MMLU, BoolQ) y medir la degradacion exacta.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en un Apple M4 MacBook Air (GPU de 10 nucleos, 16 GB de RAM):

| Metrica | Valor | Notas |
|---|---|---|
| Tamano de fichero | 8,272 GB (8.271.904.768 B) | mmap de copia cero alineado a 16 KB |
| Tiempo de carga | 174 ms en caliente / 207 ms con 8K KV | `makeBuffer(bytesNoCopy:)` |
| Velocidad de decodificacion (B=1) | 45,5 tok/s wall (46,5 GPU) | 54,4 tok/s solo bloques, 37,0 GB/s LUT activo, 106,2 GB/s en lm_head INT8 |
| Paridad PyTorch | Coseno 0,999856, Top-5 5/5 | MeanErr 0,05288, Top-1 PASS |
| Perplejidad | 11,56 stdlib / 11,79 WikiText-2 | Sobre 10 x 192 tokens, 0 pasos de gradiente |
| ARC-Easy | 97,20% (±1,48%, n=500) | 486/500 |
| ARC-Challenge | 91,13% (±1,63%, n=1.172) | 1.068/1.172 |
| MMLU | 72,98% (±3,64%, n=570) | 10 x 57 asignaturas |
| BoolQ | 85,40% (±3,10%, n=500) | 427/500 |
| Media zero-shot de 4 tareas | 86,68% | 2.742 preguntas, preset `tight` en Metal |

No se incluyen en la informacion disponible mediciones del modelo base sin cuantizar para comparar directamente.

## Requisitos de hardware

- VRAM/RAM estimada: ~8,27 GB para el fichero de pesos; el autor indica que encaja en un MacBook Air de 16 GB dejando ~7,7 GB libres para el sistema y la KV cache.
- Plataforma: exclusivamente Apple Silicon macOS con Metal y Xcode Command Line Tools (`swiftc`). No hay build documentado para GPU NVIDIA, AMD ni CPU x86.
- GPU recomendadas: no aplica el catalogo habitual (A100, H100, RTX 4090); el motor TileLUT esta orientado a los SoC M-series de Apple. El autor valida en M4 de 10 nucleos GPU.
- Encaje en GPU consumer: si, en Apple Silicon con 16 GB o mas de memoria unificada.
- Opciones de despliegue: motor propio `flash3b_lut_moe_engine` del repositorio tile-lut. No se ofrece soporte para vLLM, llama.cpp, Ollama, TGI ni safetensors.
- Latencia y throughput: 45,5 tok/s en decodificacion B=1 (46,5 en GPU) y carga de 174 ms en caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-Instruct-2507-TileLUT-2bit | 30,5B totales, ~3,3B activos | 8.192 tokens en el ejemplo CLI; no especificado en model card | 2 bits F3BM | Apache-2.0 | Hugging Face (0 descargas, 0 likes al momento del informe) |
| Qwen3-30B-A3B-Instruct-2507 (base) | 30,5B totales, ~3,3B activos | no disponible | BF16 safetensors, 61,04 GB | Apache-2.0 | Hugging Face, oficial de Qwen |
| Cuantizacion de 4 bits del mismo MoE | 30,5B totales | depende del formato | 4 bits (GGUF u otros) | segun repositorio | Segun el autor, desborda a swap en 16 GB |

No se dispone de datos de rendimiento de terceros comparables en la informacion suministrada.

## Limitaciones y advertencias

- La cuantizacion a aproximadamente 2 bits introduce perdida de calidad: la perplejidad medida es 11,56–11,79 y la similitud coseno frente a PyTorch es 0,999856, no identidad.
- El motor CLI usa tokenizacion por coincidencia de prefijo mas largo sobre el vocabulario embebido, no fusiones BPE completas, y prefill con T=1; esto puede degradar la calidad respecto al modelo base real.
- La longitud de contexto no esta explicitada en la model card de esta cuantizacion; 8.192 tokens es el valor del ejemplo, no una garantia del modelo.
- Soporte de hardware muy restringido: solo Apple Silicon macOS con Metal. No sirve en servidores NVIDIA ni en arquitecturas x86.
- No se documentan capacidades de tool calling, vision, audio ni agentes en esta cuantizacion; si se necesitan, conviene validarlas con el modelo base.
- Licencia Apache-2.0 permisiva, heredada del base, sin restricciones declaradas para uso comercial.
- Riesgo de alucinacion inherente a un modelo de lenguaje de 30B cuantizado; en despliegues en produccion conviene validar la salida, especialmente en contextos largos donde la degradacion por 2 bits puede acentuarse.
- El repositorio de esta cuantizacion aparece con 0 descargas y 0 likes; su mantenimiento y soporte dependen de un unico autor externo.
- El checksum publicado es `89939feaa74737262caf6468de6c9ab95dd171cb27f11315e7c6522936395e80` para `flash3b_qwen3_30b_a3b.f3bm`; conviene verificarlo tras la descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Vamsiyyy/Qwen3-30B-A3B-Instruct-2507-TileLUT-2bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Motor TileLUT: https://github.com/vamsiy78/tile-lut
- Especificacion del formato F3BM: https://github.com/vamsiy78/tile-lut/blob/main/FORMATS.md
- Script de cuantizacion: https://github.com/vamsiy78/tile-lut/blob/main/lut/training/flash3b_lut_moe_stream30b.py
