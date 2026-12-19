# Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-VQ3-64-CPU-GGUF

## Resumen

NVIDIA-Nemotron-3.5-30B-A3B-VQ3-64-CPU-GGUF es una cuantizacion GGUF del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por el usuario Synchopate. Se trata de un checkpoint de 13,30 GiB disenado especificamente para inferencia en CPU en equipos con 16 GB de RAM, combinando dos tipos de tensor personalizados: LUT-VQ3-64 (3,00 bits por peso) y Fractal-64 (3,75 bits por peso). El modelo base es un hibrido Mamba-2 + Mixture-of-Experts con 31,58 mil millones de parametros totales y 3,5 mil millones activos por token, con 52 bloques (23 Mamba-2 SSM, 23 MoE dispersos y 6 de atencion GQA-2).

La relevancia de esta ficha radica en que la cuantizacion emplea tipos de tensor no estandar (GGML_TYPE_FRACTAL_64 = 44 y GGML_TYPE_VQ3_64 = 45) que no funcionan en llama.cpp upstream, Ollama ni LM Studio; requieren el runtime llama-modchip v4.2.0 o superior. El autor reporta una perplejidad de 6,761 en wiki-alt medido en CPU Zen 5 y un rendimiento de 24,2 a 28,2 tokens por segundo en modo monousuario. El modelo soporta contextos de hasta 256K tokens, aunque con 16 GB de RAM el regimen medido se situa en torno a 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido Mamba-2 SSM + Mixture-of-Experts (MoE) con atencion GQA-2; 52 bloques (23 Mamba-2, 23 MoE, 6 atencion) |
| Parametros totales | 31.577.940.288 (31,58B) |
| Parametros activos | 3,5B por token (Top-6) |
| Longitud de contexto | Hasta 256K tokens (regimen medido en 16 GB: ~32K) |
| Tipos de cuantizacion | GGML_TYPE_VQ3_64 (tipo 45, 3,00 bpw) y GGML_TYPE_FRACTAL_64 (tipo 44, 3,75 bpw); ftype 44 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (401 tensores, 14.282.559.040 bytes / 13,30 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido que combina capas Mamba-2 de espacio de estados con capas de Mixture-of-Experts dispersas y un pequeno numero de capas de atencion GQA-2. La configuracion tiene 52 bloques: 23 bloques Mamba-2, 23 bloques MoE y 6 bloques de atencion, con enrutamiento Top-6 sin poda. Esta arquitectura reduce el coste computacional por token al activar solo 3,5B de los 31,58B parametros totales, lo que permite inferencia en CPU con requisitos de memoria moderados.

La cuantizacion aplicada por Synchopate migra 46 tensores MoE personalizados (27 a Fractal-64 y 19 a LUT-VQ3-64) sin modificar los bytes de payload respecto a la version v2.5.4 del repositorio, manteniendo los tipos upstream GGML_TYPE_Q2_0 (42) y GGML_TYPE_F8_E4M3 (43) intactos. El autor no proporciona detalles sobre el dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO en el modelo base. La plantilla Jinja por defecto activa razonamiento con etiquetas think, por lo que se recomienda max_tokens >= 4096 cuando el modo pensamiento esta habilitado, o desactivarlo con chat_template_kwargs={"enable_thinking": false}.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso mediante etiquetas think.
- Modo de razonamiento configurable: activado por defecto en la plantilla Jinja, desactivable para respuestas directas o JSON conciso.
- Capacidad de codigo y uso en entornos tipo Claude Code, segun los tags del repositorio.
- Soporte de decodificacion especulativa en el runtime llama-modchip.
- Inferencia en CPU con AVX-512 y AVX2, y soporte de aceleradores hibridos (Metal en macOS Apple Silicon, CUDA en Windows, NEON en ARM64).
- Cache de MoE en RAM sin GPU (0-GPU CPU-RAM MoE Cache) y clustering multi-nodo en llama-modchip.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en estacion de trabajo sin GPU: el modelo puede ejecutarse en un equipo con 16 GB de RAM y CPU AVX-512, integrándose en flujos tipo Claude Code para autocompletado, explicacion de codigo y generacion de parches, gracias a sus 3,5B parametros activos y al runtime llama-modchip.
- Razonamiento local con modo pensamiento: para tareas de analisis y planificacion multi-paso en entornos sin conexion, activando las etiquetas think con max_tokens >= 4096 y aprovechando el contexto de hasta 256K cuando la RAM lo permita.
- Procesamiento de documentos largos en servidor de 16 GB: con contextos de 32K medidos en 16 GB de RAM, el modelo puede resumir contratos, informes tecnicos o transcripciones sin depender de servicios en la nube.
- Chat conversacional multiusuario en CPU: el rendimiento medido de 24,2 a 28,2 tokens por segundo en Zen 5 permite atender conversaciones interactivas con latencia aceptable en un unico equipo.
- Despliegue en entornos air-gapped: al ser un GGUF autocontenido con runtime open source (Apache 2.0), puede instalarse en infraestructura sin acceso a internet para cumplir requisitos de confidencialidad.
- Prototipado de agentes con decodificacion especulativa: el runtime llama-modchip incluye RouteCrack 2.0 y decodificacion especulativa, adecuado para experimentar con agentes multi-paso en hardware modesto.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de VQ3-64 frente a Fractal-64 o BF16 en tareas concretas, ya que el autor publica variantes con la misma base.

## Benchmarks y rendimiento

| Metrica / Regimen (16C AMD Zen 5) | BF16 maestro | Fractal-64 (14,36 GiB) | VQ3-64 (13,30 GiB, este repo) |
|---|---|---|---|
| Perplejidad wiki-alt (ciega) | no disponible en el extracto | no disponible en el extracto | 6,761 |
| Throughput monousuario | no disponible | no disponible | 24,2 - 28,2 tok/s |
| RAM medida a 32K contexto | no disponible | no disponible | ~14,6 - 16,0 GiB |

El extracto de la model card menciona una tabla de perplejidad WikiText-2 y KLD de logits frente a BF16, pero los valores concretos de esas columnas no aparecen en la informacion proporcionada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 13,30 GiB en disco; el autor mide ~14,6 a 16,0 GiB de RAM a 32K de contexto. Contextos superiores hasta 256K requieren RAM adicional.
- GPU recomendadas: no es un modelo pensado para GPU; el runtime llama-modchip soporta CUDA en Windows y Metal en macOS Apple Silicon como aceleradores hibridos, pero el regimen objetivo es CPU.
- Cabe en consumer: si, en equipos con 16 GB de RAM y CPU con AVX-512 o AVX2 (medido en AMD Zen 5). El preset del instalador por defecto en hosts de 21-29 GB con AVX-512 VBMI es nemotron-vq3; en hosts de 20 GB o menos se selecciona MaxQ-16GB.
- Opciones de despliegue: exclusivamente llama-modchip v4.2.0+ (v3.1.1+ minimo) por los tipos personalizados 44/45. No funciona en llama.cpp upstream, Ollama ni LM Studio. Para esos runtimes existe el gemelo estandar Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-MaxQ-16GB-GGUF (13,39 GiB, tipos estandar <= 42).
- Latencia y throughput: 24,2 a 28,2 tokens por segundo en monousuario sobre CPU Zen 5 de 16 nucleos, segun medicion del autor.
- Instalacion: ./install.sh --preset nemotron-vq3 en el repositorio llama-modchip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-30B-A3B-VQ3-64-CPU-GGUF (este) | 31,58B totales / 3,5B activos | hasta 256K | GGUF con tipos 44/45, requiere llama-modchip | OpenMDW-1.1 | 13,30 GiB, orientado a CPU 16 GB |
| Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-MaxQ-16GB-GGUF | 31,58B totales / 3,5B activos | hasta 256K | GGUF estandar (tipos <= 42), llama.cpp/Ollama/LM Studio | OpenMDW-1.1 | 13,39 GiB, gemelo universal |
| Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-Fractal-64-CPU-GGUF | 31,58B totales / 3,5B activos | hasta 256K | GGUF con tipo Fractal-64, requiere llama-modchip | OpenMDW-1.1 | 14,36 GiB, mayor precision que VQ3-64 |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 31,58B totales / 3,5B activos | hasta 256K | BF16 original | OpenMDW-1.1 | Modelo base sin cuantizar |

## Limitaciones y advertencias

- Requiere llama-modchip v4.2.0+ (v3.1.1+ minimo); no es compatible con llama.cpp upstream, Ollama ni LM Studio por el uso de tipos de tensor personalizados 44 y 45.
- La cuantizacion sub-4-bit introduce una delta de precision frente a BF16 que el autor reconoce explicitamente.
- Con 16 GB de RAM el contexto practico medido es de ~32K; los 256K nominales exigen mas memoria.
- El modo pensamiento esta activado por defecto en la plantilla Jinja; sin max_tokens >= 4096 o sin desactivarlo, las respuestas pueden truncarse o ser excesivamente verbosas.
- Licencia OpenMDW-1.1: es necesario revisar los terminos comerciales en https://openmdw.ai/license/1-1/ antes de uso en produccion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada; como modelo cuantizado de 3,5B activos, cabe esperar degradacion en tareas de razonamiento complejo frente al BF16.
- Idiomas soportados no disponibles en la ficha; no asumir cobertura multilingue sin validacion.
- El repositorio tiene solo 4 likes y 1491 descargas; el ecosistema de usuarios y pruebas independientes es reducido.
- La variante Abliterated-VQ3-64 existe como opcion separada; no debe confundirse con este checkpoint safety-aligned.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-VQ3-64-CPU-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Gemelo GGUF estandar: https://huggingface.co/Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-MaxQ-16GB-GGUF
- Variante Fractal-64: https://huggingface.co/Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-Fractal-64-CPU-GGUF
- Variante Abliterated-VQ3-64: https://huggingface.co/Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-Abliterated-VQ3-64-CPU-GGUF
- Runtime llama-modchip: https://github.com/synchopate/llama-modchip
- Release llama-modchip v4.2.0: https://github.com/synchopate/llama-modchip/releases/tag/v4.2.0
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
