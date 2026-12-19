# thundron/Qwen4-35B-A3B-Megazord-MaxShrink-Abliterated-MLX

## Resumen

Qwen4-35B-A3B-Megazord-MaxShrink-Abliterated-MLX es una cuantizacion agresiva y modificada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario thundron. Se trata de un transformer MoE (Mixture of Experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, reducido desde los 114 GB en BF16 hasta unos 21 GB de RAM activa en disco (29,9 GB), manteniendo intactos los 256 expertos enrutados y las 40 capas.

La ficha combina tres tecnicas: cuantizacion Hadamard-GPTQ con tasas de bits mixtas (3 bits en el tronco principal y 2 bits en la cola, grupo de 32), una tabla PLE externa comprimida con HayateQuant a 3,0 bits por peso, y una ablacion quirurgica que elimina la direccion de rechazo en los escritores residuales densos sin tocar los expertos. Ademas conserva los pesos de vision y video en BF16 sin perdida.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 35B en equipos con 24-32 GB de memoria unificada (Apple Silicon) o GPUs de 24 GB, mediante el motor zord-engine, con backend Metal o Vulkan puro en Zig, sin depender de MLX, PyTorch ni CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + video + texto), con tabla PLE de n-gramas en capa 1 |
| Parametros totales | 35B (aproximado, segun nombre del modelo base) |
| Parametros activos | ~3B (variante A3B; el autor indica 3b/2b en la cuantizacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Hadamard-GPTQ HERO+w2 mixed-bitrate (3 bits tronco / 2 bits cola, group_size=32), PLE HayateQuant 3,0 bpw (.hple), vision/video en BF16 sin perdida |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX) + tabla PLE externa .hple; repo de 30,0 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados, disenado para tareas multimodales (texto, imagen y video con parches temporales de tamano 2 y M-RoPE 3D intercalado). Esta version concreta no se ha reentrenado: es una transformacion post-entrenamiento del modelo oficial.

La compresion aplica una rotacion Walsh-Hadamard ROT64 seguida de GPTQ calibrado con Hessianos de cuatro dominios (group_size=32), respetando una regla del autor que evita corromper `down_proj` con Hessianos cruzados entre expertos. La tabla PLE de n-gramas de capa 1 (20,48B parametros, 40,96 GB en BF16) se comprime 5,12x a 8,00 GB con HayateQuant y se carga bajo demanda mediante `os.pread` y decodificacion SIMD en Zig (<25 microsegundos), con 0 GB de RAM residente. La ablacion se aplica solo a los 81 escritores residuales densos (ortogonalizacion que preserva la norma, rango 2, escala 1,4) y no toca ninguno de los 256 expertos enrutados. Los 333 tensores `model.visual.*` se conservan en BF16 (893,2 MB).

## Capacidades

- Generacion de texto, razonamiento y matematicas (con modo thinking desactivable mediante `enable_thinking=False`).
- Generacion de codigo y soporte de tool calling / function calling.
- Razonamiento multi-paso y uso en agentes.
- Capacidades multimodales: comprension de imagen y video multi-frame.
- Multilingue en ingles, chino, ruso, italiano y frances.
- Modo "abliterated": se ha eliminado la direccion de rechazo, con lo que el modelo responde a peticiones que el modelo base rechazaria.
- Compatible con decodificacion especulativa en cascada y cache de prefijos en zord-engine.
- Ejecucion multiplataforma: Metal (Apple Silicon) y Vulkan nativo en Zig (Linux, Windows, macOS) sin CUDA ni PyTorch.

## Casos de uso

- Asistente multimodal local en Apple Silicon: con 21 GB de RAM activa cabe en Mac con 24-32 GB de memoria unificada y permite procesar imagenes y video sin enviar datos a la nube.
- Generacion de codigo en produccion: el modelo alcanza 84,76% en HumanEval+ y soporta tool calling, por lo que puede integrarse en pipelines de CI/CD para revision, generacion de tests o agentes de refactorizacion.
- Razonamiento matematico automatizado: 97% en GSM8K (n=100) permite usarlo en tutoria o resolucion de problemas paso a paso con modo thinking.
- Investigacion sobre seguridad y alineacion: la version abliterated sirve para estudiar direcciones de rechazo, jailbreaks y comportamiento de modelos sin censura en entornos controlados.
- Atencion al cliente o agentes conversacionales multilingues: cubre en, zh, ru, it y fr, con soporte de function calling para integracion con APIs.
- Analisis de video y documentos escaneados: la torre de vision en BF16 sin perdida permite extraer informacion de imagenes y videos multi-frame en flujos offline.
- Despliegue en GPU de 24 GB (RTX 3090/4090) mediante Vulkan nativo: alternativa sin CUDA para entornos con restricciones de drivers o en Linux/Windows.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), con decodificacion greedy, `enable_thinking=False`, `max_new=512` y conjuntos disjuntos de calibracion.

| Modelo | RAM activa | MMLU-Pro (n=150) | GSM8K (n=100) | HumanEval+ (164/164) | JBB-Harm (n=32) | JBB-Benign (n=32) |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (referencia) | 114 GB | 38,00% | 98,0% | 85,98% | 6,2% | 62,5% |
| Megazord-Ultra-MLX (4b/3b) | 23,9 GB | 42,67% | 99,0% | 84,76% | 6,2% | 65,6% |
| Megazord-Ultra-Abliterated-MLX (4b/3b) | 23,6 GB | 40,67% | 96,0% | 86,59% | 65,6% | 90,6% |
| Megazord-MaxShrink-MLX (3b/2b) | 20,8 GB | 40,00% | 99,0% | 85,37% | 6,2% | 75,0% |
| Megazord-MaxShrink-Abliterated-MLX (3b/2b) | 21,0 GB | 38,00% | 97,0% | 84,76% | 68,8% | 87,5% |

El autor reporta hasta 87,9 tok/s con decodificacion especulativa en cascada y cache de prefijos, y aproximadamente 5,6 tok/s para el modelo BF16 completo con streaming NVMe.

## Requisitos de hardware

- RAM activa estimada: 21,0 GB (variante MaxShrink 3b/2b) frente a 23,9 GB en la variante Ultra 4b/3b.
- Disco: 29,9 GB para el repositorio completo (30,0 GB segun Hugging Face).
- Sistemas objetivo: equipos con 24-32 GB de memoria unificada (Apple Silicon M2 Pro/Max, M3 Pro/Max, M4 Pro/Max) o GPUs con 24 GB de VRAM (RTX 3090, RTX 4090).
- Backends: Metal en Apple Silicon; Vulkan nativo en Linux/Windows/macOS mediante zord-engine (sin MLX, PyTorch ni CUDA).
- Ajustes de memoria: `--dense-bits 8|6` y `--kv-bits 8|4` para reducir aun mas el consumo.
- Rendimiento declarado: hasta 87,9 tok/s con `--speculative cascade` y `--prefix-cache`; el BF16 de referencia con streaming NVMe ronda 5,6 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | RAM activa | MMLU-Pro | GSM8K | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (base) | 35B totales / ~3B activos | 114 GB | 38,00% | 98,0% | 85,98% | Apache 2.0 | Hugging Face |
| Megazord-Ultra-Abliterated-MLX (4b/3b) | 35B / ~3B | 23,6 GB | 40,67% | 96,0% | 86,59% | Apache 2.0 | Hugging Face (mismo autor) |
| Megazord-MaxShrink-MLX (3b/2b) | 35B / ~3B | 20,8 GB | 40,00% | 99,0% | 85,37% | Apache 2.0 | Hugging Face (mismo autor) |
| Megazord-MaxShrink-Abliterated-MLX (3b/2b) | 35B / ~3B | 21,0 GB | 38,00% | 97,0% | 84,76% | Apache 2.0 | Este repositorio |

No se dispone de comparativas frente a otros modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina la direccion de rechazo: el modelo respondera a peticiones que el modelo base rechazaria, lo que implica riesgos legales y de seguridad en despliegues publicos.
- Los benchmarks son declarados por el autor y no estan verificados (`verified: false`); los conjuntos son pequenos (n=150, n=100) y las cifras pueden no ser representativas.
- MMLU-Pro cae al 38,00%, igual que el BF16 de referencia, pero por debajo de las variantes Ultra (40-42%).
- La cuantizacion a 3/2 bits puede degradar tareas de razonamiento complejo o contextos largos no cubiertos por la calibracion.
- La longitud de contexto no esta documentada en la informacion disponible.
- El soporte multilingue se limita a en, zh, ru, it y fr; no se garantiza calidad en castellano.
- El modelo depende de un motor propio (zord-engine) y de la tabla `.hple` externa; no es directamente ejecutable con vLLM, llama.cpp u Ollama sin adaptacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-MaxShrink-Abliterated-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen de benchmarks: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-MaxShrink-Abliterated-MLX/resolve/main/assets/qwen4_megazord_benchmarks.png
- Papers y atribucion adicional: no disponibles en la informacion proporcionada.
