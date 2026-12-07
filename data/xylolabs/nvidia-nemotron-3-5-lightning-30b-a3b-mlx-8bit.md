# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (MLX) del modelo nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 31.577.935.872 parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun indica el sufijo A3B del nombre. Esta version cuantizada reduce el peso a 33,56 GB en formato MLX safetensors, pensada para ejecutarse en Macs con memoria unificada de 48 GB o mas.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo MoE de 30B en hardware de consumo Apple Silicon sin GPU dedicada; por otro, la model card publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a la referencia BF16, algo poco habitual en cuantizaciones comunitarias. La cuantizacion usa 8 bits afines con grupo de 64 y normas, escalas y sesgos en BF16.

No se dispone de informacion sobre el entrenamiento del modelo base, los idiomas soportados ni los benchmarks de capacidad en la informacion proporcionada. Esta ficha se centra en lo que se puede verificar: arquitectura, cuantizacion, fidelidad y requisitos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `nemotron_h`), modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B |
| Parametros totales | 31.577.935.872 (31,58 B) |
| Parametros activos | ~3 B (inferido del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | Hasta 32K en Mac con 64 GB o mas; 8K en Mac con 48 GB (segun model card) |
| Tipos de cuantizacion | 8-bit affine, grupo de 64, normas/escalas/sesgos en BF16; existe variante 4-bit OBS del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; consultar terminos de NVIDIA) |
| Formato de pesos | safetensors para MLX (libreria `mlx`) |
| Tamano del repo | 33,6 GB (8-bit); variante 4-bit: 18,87 GB |
| Fidelidad vs BF16 | KL WikiText-2 0,004752; top-1 97,17 %; KL held-out 0,005568; top-1 97,06 % |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) identificado con el tag `nemotron_h`. El nombre indica 30B parametros totales y 3B activos, lo que implica enrutamiento disperso por token: solo una fraccion de los expertos se activa en cada paso, reduciendo el coste computacional de inferencia frente a un denso de 30B. No se dispone de informacion sobre el numero de expertos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO.

La aportacion de esta publicacion es la cuantizacion. Xylolabs aplica cuantizacion affine de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar estabilidad numerica. La model card reporta metricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,004752 y acuerdo top-1 del 97,17 % en WikiText-2, y 0,005568 / 97,06 % en prosa reservada. La variante 4-bit (OBS) del mismo autor baja a KL 0,0195 y top-1 94,25 %, lo que cuantifica el compromiso tamano-fidelidad.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables del modelo base Nemotron, aunque no verificadas en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.
- Ejecucion local en Apple Silicon mediante MLX, sin dependencia de CUDA.

## Casos de uso

- Inferencia local en Mac: ejecutar un MoE de 30B en un MacBook Pro o Mac Studio con 48-128 GB de memoria unificada usando `mlx_lm.generate`, sin GPU dedicada ni servicios en la nube.
- Prototipado de asistentes conversacionales: aprovechar la ventana de hasta 32K tokens en equipos de 64 GB o mas para mantener contexto de conversacion largo en desarrollo local.
- Evaluacion de cuantizaciones: usar las metricas KL y top-1 publicadas como referencia para comparar estrategias de cuantizacion (8-bit affine frente a 4-bit OBS) antes de desplegar en produccion.
- Desarrollo offline y privacidad: procesar texto sensible en local en un Mac, evitando enviar datos a APIs externas, gracias a que el modelo corre integramente en el dispositivo.
- Generacion de codigo en estaciones de trabajo Apple: integrar el modelo en editores o scripts locales para autocompletado y explicacion de codigo, siempre que se valide su calidad real en la tarea.
- Fines educativos e investigacion: estudiar el comportamiento de un MoE cuantizado y su degradacion respecto a BF16 con las metricas publicadas.
- Despliegue en flotas de Mac: servir el modelo con MLX en equipos con 64 GB o mas para tareas de generacion de texto de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas de fidelidad de cuantizacion:

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 33,56 GB | 18,87 GB |
| WikiText-2 KL | 0,004752 | 0,019470 |
| WikiText-2 top-1 | 97,17 % | 94,25 % |
| Held-out KL | 0,005568 | 0,019010 |
| Held-out top-1 | 97,06 % | 94,65 % |

## Requisitos de hardware

- VRAM/memoria unificada: 33,56 GB de pesos en 8-bit; se recomienda 48 GB minimo para contexto de 8K y 64 GB o mas para 32K.
- Hardware validado en la model card: MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra con memoria unificada de 48, 64, 128 o 256 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato es MLX para Apple Silicon, no CUDA.
- Cabe en GPU de consumo: solo en Apple Silicon con memoria unificada suficiente; no en GPUs discretas de consumo.
- Despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit`). No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs MLX 8-bit (este) | 31,58 B totales / ~3 B activos | 8K-32K segun RAM | MLX safetensors | other | KL 0,004752; 33,56 GB |
| Xylolabs MLX 4-bit (OBS) | 31,58 B totales / ~3 B activos | no disponible | MLX safetensors | other | KL 0,019470; 18,87 GB |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 31,58 B totales / ~3 B activos | no disponible | BF16 safetensors | other | Referencia sin cuantizar |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a GPUs discretas.
- La cuantizacion 8-bit introduce degradacion: top-1 del 97,17 % frente a BF16, con perdida de aproximadamente 3 puntos porcentuales de acuerdo en el siguiente token.
- La licencia es "other" y hereda las condiciones del modelo base de NVIDIA; es imprescindible revisar los terminos de NVIDIA antes de cualquier uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo base en la documentacion disponible.
- El modelo base es de tipo MoE: el rendimiento real depende del enrutamiento y puede variar entre prompts.
- No se confirma soporte de tool calling, agentes ni modo thinking; no asumir estas capacidades sin validacion.
- Con 48 GB de memoria unificada el contexto queda limitado a 8K; para 32K se necesitan 64 GB o mas.
- Repositorio con muy poca traccion (66 descargas, 0 likes) en el momento de la consulta; considerar la madurez del proyecto.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
