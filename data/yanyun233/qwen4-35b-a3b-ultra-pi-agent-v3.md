# Yanyun233/Qwen4-35B-A3B-Ultra-Pi-Agent-v3

## Resumen

Qwen4-35B-A3B-Ultra-Pi-Agent-v3 es un merge comunitario, no oficial, que combina el adaptador LoRA Pi-Agent v3 de James Arslan con el paquete cuantizado Strata Ultra del modelo Qwen4-35B-A3B. El resultado es un artefacto de inferencia nativa para el motor Strata, distribuido como un unico fichero de pesos de 28,1 GB con formato propietario `.strata`. Lo publica el usuario Yanyun233 y no cuenta con el respaldo de Qwen ni de strata-engine.

El modelo parte de una arquitectura Qwen4-35B-A3B, es decir, un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B. La intervencion concreta del merge afecta a 310 proyecciones del tronco (trunk), dejando intactos los expertos enrutados, lo que preserva el comportamiento del modelo base en la mayor parte del computo.

Su relevancia es acotada pero concreta: esta orientado a tool calling y a despliegue sobre GPUs AMD con ROCm, un nicho poco cubierto por los lanzamientos oficiales. El autor reporta mejoras en dos particiones de BFCL v3 (parallel y parallel_multiple) y un perfil de contexto largo de hasta 1.048.576 tokens, aunque estas cifras proceden de una evaluacion propia y limitada en hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), merge de tronco sobre pack cuantizado Strata |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura 35B) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 1.048.576 tokens (perfil de release); presupuesto de salida por defecto de 262.144 tokens |
| Tipos de cuantizacion | Pack cuantizado Strata (int8 KV cache en la evaluacion); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (motor Strata); no es GGUF ni safetensors estandar |

## Arquitectura y entrenamiento

El modelo es un merge, no un entrenamiento desde cero. Se parte del pack cuantizado Strata Ultra de Qwen4-35B-A3B-Strata y se integra el adaptador Pi-Agent v3 en 310 proyecciones del tronco, manteniendo sin cambios los expertos enrutados del MoE. Esta estrategia busca incorporar el comportamiento de agente y tool calling del adaptador sin alterar el reparto de expertos ni el coste de computo por token.

No se dispone de informacion sobre el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card menciona el uso de un fork de Strata (Niko1221/Strata con el fork de ajuste mingzi206-gh) y de un sidecar opcional RadixArk DFlash2 para decodificacion especulativa, que no esta integrado en los pesos. El perfil ajustado para Radeon emplea DFlash2 en solitario y desactiva el MTP nativo.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Tool calling y function calling, reforzados por el adaptador Pi-Agent v3; es la capacidad en la que se centra la evaluacion del autor.
- Razonamiento multi-paso orientado a agentes, segun el proposito declarado del adaptador.
- Contexto largo: el perfil de release declara 1.048.576 tokens, con una prueba sintetica de recuperacion sobre 998.441 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes con tool calling en produccion: el merge mejora las particiones parallel y parallel_multiple de BFCL v3 en la evaluacion del autor, lo que lo hace adecuado para orquestacion de llamadas a funciones en pipelines de agentes.
- Procesamiento de documentos extensos: con un contexto declarado de hasta 1.048.576 tokens, permite ingerir repositorios, expedientes o corpus largos en una sola ventana, si bien la prueba real solo cubre una sonda de recuperacion sintetica.
- Despliegue sobre GPUs AMD con ROCm: es uno de los pocos artefactos pensados explicitamente para ROCm 7.2.4 y Radeon, lo que lo hace util en entornos sin NVIDIA.
- Edicion de codigo asistida: el autor reporta latencia de decodificacion de unos 209 tok/s en cuatro ediciones de codigo identicas en bytes sobre Radeon W7900D, util para asistentes de edicion interactivos.
- Automatizacion de tareas con comandos: la model card advierte de aplicar politicas de minimo privilegio y revisar comandos antes de ejecutarlos, lo que encaja en flujos de agente con ejecucion controlada.
- Investigacion sobre merges de LoRA: sirve como caso de estudio reproducible de integracion de adaptadores en proyecciones del tronco sin tocar expertos.

## Benchmarks y rendimiento

Datos de la evaluacion independiente del autor (Radeon W7900D 48 GiB, ROCm 7.2.4, mismo fork de Strata, Q8 PLE, int8 KV, contexto de 8K, DFlash2 activado, MTP nativo desactivado):

| Evaluacion | Ultra original ajustado | Merge |
|---|---:|---:|
| BFCL v3 parallel | 124/200 | 186/200 |
| BFCL v3 parallel_multiple | 152/200 | 177/200 |
| HumanEval+ pass@1 | 147/164 | 147/164 |
| Decodificacion mediana en cuatro ediciones de codigo | 203,33 tok/s | 209,22 tok/s |

El autor aclara que el 69,0% → 90,75% cubre solo esas dos particiones de BFCL y no el leaderboard completo, y que no se observo una mejora general de codificacion. HumanEval+ se evaluo con casos oficiales y un grader WASM independiente, sin ejecutar herramientas reales. En contexto largo, una sonda sintetica de recuperacion de 998.441 tokens encontro los tres marcadores en orden en 1.147,99 segundos.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 28,1 GB; se probo en una GPU de 48 GiB con margen para KV cache int8.
- GPU recomendadas: Radeon W7900D 48 GiB es la unica configuracion verificada; no hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay confirmacion de que quepa en GPUs consumer; 28,1 GB de pesos exceden los 24 GB de una RTX 4090.
- Opciones de despliegue: motor Strata (fork Niko1221/Strata con el fork de ajuste mingzi206-gh), con ROCm 7.2.4; no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Sidecar opcional RadixArk DFlash2 para decodificacion especulativa, no incluido en los pesos.
- Latencia y throughput: unos 209 tok/s de decodificacion mediana en el escenario descrito; 1.147,99 s para la sonda de contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ultra-Pi-Agent-v3 | 35B totales / 3B activos (aprox.) | 1.048.576 tokens (declarado) | Reforzado (BFCL v3) | Apache 2.0 | `.strata` |
| Qwen4-35B-A3B-Strata (base) | 35B totales / 3B activos (aprox.) | no disponible | Base | Apache 2.0 | Strata |
| Qwen4-35B-A3B-Pi-Agent-LoRA (adaptador) | LoRA sobre 35B | no disponible | Especializado en agente | no disponible | LoRA |

No se dispone de datos de rendimiento comparables de terceros para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Merge comunitario no oficial: no cuenta con validacion de Qwen ni de strata-engine.
- Formato propietario `.strata`: requiere el motor Strata y no es portable a ecosistemas estandar como GGUF o safetensors.
- Evaluacion limitada: solo dos particiones de BFCL v3 y HumanEval+ en una unica GPU Radeon; no hay datos de otros dispositivos ni de razonamiento en contexto largo.
- La sonda de contexto largo es sintetica y no demuestra razonamiento ni rendimiento multimodal en ventanas largas.
- El presupuesto de salida de 262.144 tokens comparte ventana con la entrada; el API acepto el parametro pero no genero esa cantidad.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero debe revisarse `NOTICE` por las atribuciones de los modelos base y el adaptador.
- Advertencia operativa del autor: aplicar politicas de minimo privilegio y revisar comandos antes de ejecutarlos en flujos de agente.

## Enlaces

- Hugging Face: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Ultra-Pi-Agent-v3
- Repositorio con receta de merge y evaluaciones: https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Modelo base Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Q8 PLE y tokenizer upstream: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/tree/be0314cb8e869650794a139c336a62af475ec561
- Adaptador Pi-Agent v3: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Sidecar DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata: https://github.com/Niko1221/Strata
- Fork de ajuste de Strata: https://github.com/mingzi206-gh/Strata/tree/cd8e33cf07d7428e3ea7613bd649d695fd1a0685
