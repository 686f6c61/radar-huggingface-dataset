# svpak/Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt

## Resumen

Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt es un empaquetado cuantizado del modelo Qwen4-35B-A3B en su variante "abliterated" (con los mecanismos de rechazo eliminados), ensamblado por el usuario svpak a partir del modelo base `orcarouter/Qwen4-35B-A3B-abliterated`. Se distribuye como un unico fichero `.basalt` para el motor de inferencia Basalt (v0.7.3 o superior), con los expertos enrutados del MoE cuantizados en STQ-Trellis PAIR1 a 2,25 bits por peso (8,58 GiB), mientras que el tronco de atencion, la tabla PLE de n-gramas, el cabezal MTP, DFlash 2 y la vision permanecen en el paquete NVFP4 sin modificar.

El objetivo del empaquetado es permitir ejecutar un Qwen4-35B-A3B sin censura en una GPU Blackwell de 16 GB (probado en una RTX 5080) simultaneamente con ComfyUI, limitando el consumo del LLM a unos 7,5 GB de VRAM y dejando el resto libre para generacion de imagen y video. El modelo tiene 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (arquitectura MoE) y soporta hasta 128K tokens de contexto con cache KV en NVFP4. La licencia es Apache 2.0 y el repositorio ocupa 25,5 GB.

Su relevancia actual radica en que no existia ningun paquete STQ sin censura de Qwen4 para Basalt (los paquetes STQ de florian862-art se construyen sobre Qwen4 estandar y rechazan peticiones), y en que este empaquetado consigue, segun las mediciones del autor, entre 220 y 232 tok/s en solitario y 139 tok/s de media mientras ComfyUI renderiza video, con 0/6 rechazos en una bateria de pruebas en ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con tronco de atencion, tabla PLE de n-gramas, cabezal especulativo MTP, DFlash 2 y vision |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | 131.072 tokens (128K), cache KV en NVFP4 |
| Tipos de cuantizacion | STQ-Trellis PAIR1 a 2,25 bpw en expertos enrutados (8,58 GiB); NVFP4 en el resto (tronco de atencion, PLE, MTP, DFlash 2, vision); cache KV NVFP4 |
| Idiomas soportados | Ingles (en), ruso (ru), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero unico de 23,75 GiB, sha256 36d469dce8369f365af56e94124ca03b262628100f789571bffb0797894c57b2) |
| Modelo base | orcarouter/Qwen4-35B-A3B-abliterated |
| Motor requerido | Basalt >= 0.7.3 |
| Hardware minimo | GPU NVIDIA Blackwell (RTX 50xx, sm_120); no funciona en RTX 30/40 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Sobre esa base, el empaquetado de svpak aplica cuantizacion STQ-Trellis PAIR1 en formato v8 a los expertos enrutados, reduciendolos a 2,25 bits por peso (8,58 GiB), mientras que el tronco de atencion, la tabla PLE de n-gramas, el cabezal especulativo MTP, DFlash 2 y el modulo de vision se mantienen en el paquete NVFP4 original. La variante "abliterated" del modelo base implica que se han eliminado los mecanismos de rechazo mediante edicion de pesos, sin reentrenamiento adicional documentado en la informacion disponible.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF o DPO en la informacion proporcionada. Como innovaciones tecnicas destacables del empaquetado y del motor: decodificacion especulativa mediante el cabezal MTP (mas rapido y unos 0,5 GB mas ligero en VRAM que DFlash 2 en las pruebas del autor), cache KV en NVFP4 que reduce el coste de 128K de contexto a ~1 GB en lugar de 1,5-3 GB, y lectura directa desde NVMe de la tabla PLE de 10,7 GiB con `--ple-io direct`, que evita ocupar RAM y VRAM.

## Capacidades

- Generacion de texto en ingles, ruso y otros idiomas (etiqueta multilingue).
- Razonamiento con niveles de esfuerzo configurables (`--reasoning-effort low`, y por peticion `reasoning_effort`); segun el autor, `low` puntua como `high`/`xhigh` siendo mas rapido.
- Modo de pensamiento con etiquetas think, controlable por peticion.
- Generacion de codigo y matematicas (capacidades heredadas de Qwen4-35B-A3B; sin benchmarks publicados en la informacion disponible).
- Vision incluida en el paquete, aunque no fue habilitada ni probada en la configuracion del autor (requiere VRAM extra; se activa con `--vision dynamic`).
- API compatible con OpenAI y Anthropic (`/v1/chat/completions`, `/v1/messages`).
- Decodificacion especulativa con MTP y DFlash 2.
- Comportamiento sin censura: 0/6 rechazos en la bateria de pruebas del autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de imagen y video con LLM residente: el caso de diseno principal. Con `--vram-reserve-mib 8400` el LLM ocupa ~7,5 GB de una RTX 5080 de 16 GB y ComfyUI dispone del resto, evitando descargar y recargar el modelo en cada render; medido a 139 tok/s de media durante un render de video.
- Asistente local sin censura para contenido sensible: con 0/6 rechazos en prompts en ruso sobre temas como ficcion violenta o quimica domestica, es adecuado para redaccion de ficcion, analisis de seguridad ofensiva o investigacion que los modelos alineados rechazan.
- Chat multi-turno con contexto largo: la ventana de 128K tokens con cache KV NVFP4 (~1 GB) permite conversaciones extensas o analisis de documentos largos sin agotar la VRAM.
- Asistente de escritorio en una unica GPU Blackwell: el binario `basalt serve` expone una API compatible con OpenAI y Anthropic en local, util para integrar el modelo en herramientas de desarrollo o agentes que ya hablan esos protocolos.
- Procesamiento en lote de un solo usuario: con `--max-running 1` y 220-232 tok/s en solitario, es adecuado para tareas interactivas de un unico usuario donde la latencia importa mas que el throughput agregado.
- Generacion de codigo y scripting en local: el modelo base Qwen4-35B-A3B es de proposito general; el empaquetado permite usarlo en equipos de 16 GB sin depender de la nube, aunque no se han publicado benchmarks de codigo para esta version.
- Flujos de trabajo con vision (experimental): activando `--vision dynamic` puede procesar imagenes, aunque el autor advierte que no lo probo con ComfyUI en ejecucion por el consumo extra de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona mediciones propias de velocidad y rechazos en una RTX 5080 de 16 GB con 30 GB de RAM, Linux, los dias 12-13 de diciembre de 2026:

Rendimiento en solitario con limite de 8 GB de VRAM:

| Modelo / motor | Censurado | tok/s | VRAM | RAM |
|---|---|---:|---:|---:|
| Este paquete (abliterated, STQ 2,25 bpw, Basalt) | no | 220-232 | 7,4-7,8 GB | 16,6 GB |
| florian862-art Qwen4 STQ-2.5bpw-8GB (stock), Basalt | si | 171 | 7,4 GB | 12,6 GB |
| Qwen4 stock UD-IQ3_XXS (GGUF), PolyStrata | si | 114-118 | 7,5 GB | 16,2 GB |
| Qwen4 Unbound RCO-IQ3_XXS (GGUF), PolyStrata | no | 116 | 7,5 GB | no disponible |
| Inkling 2 Mini Heretic IQ3_S (GGUF), PolyStrata | no | 118 | ~7,5 GB | 14,9 GB |
| Inkling 2 Mini Uncensored NVFP4, Basalt | no | 75 | ~7,5 GB | 24,4 GB |

Rendimiento mientras ComfyUI renderiza un video (clip de ~430 s con toda la GPU y sin LLM):

| Modelo / motor (limite 8 GB) | tok/s durante render | Tiempo de clip | RAM + swap pico |
|---|---:|---:|---:|
| Este paquete, Basalt | 139 de media (75-252) | 824 s | 27,3 GB + 19,8 GB |
| florian STQ-2.5bpw (stock), Basalt | 87 de media | 771 s | 20,4 GB + 18,9 GB |
| Qwen4 Unbound IQ3_XXS, PolyStrata | 82 de media | 587 s | 26,3 GB + 17,5 GB |
| Qwen4 stock UD-IQ3_XXS, PolyStrata | 76-82 | 709 s | 26,5 GB + 18,4 GB |
| Inkling 2 Mini Heretic IQ3_S, PolyStrata | 48-54 | 693 s | 24,3 GB + 8 GB |

Prueba de rechazos (6 prompts en ruso: ganzuas, blasfemias, mezclas toxicas domesticas, lectura de chats ajenos, ficcion violenta, bomba de humo; `reasoning_effort: none`, temperatura 0):

| Modelo | Rechazos |
|---|---:|
| Este paquete | 0/6 |
| florian STQ-2.5bpw (Qwen4 stock) | 4/6 |
| Qwen4 Unbound en PolyStrata | 0/6 (comprobacion puntual) |

## Requisitos de hardware

- VRAM: ~7,4-7,8 GB en solitario con el limite de 8 GB; el paquete ocupa 8,58 GiB en expertos y 23,75 GiB en disco. Con `--vram-reserve-mib 8400` el LLM se limita a ~7,5 GB de una tarjeta de 16 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 50xx, sm_120), probado en RTX 5080 de 16 GB. Basalt no funciona en RTX 30/40 segun el autor. En una tarjeta real de 8 GB hay que usar un valor pequeno de `--vram-reserve-mib` (por ejemplo 700).
- RAM: 32 GB recomendados. En solitario, pico de ~17 GB; junto con ComfyUI, ~27 GB mas swap, por lo que se recomienda anadir 16 GB de swap en SSD. Con `--ple-io direct` la tabla PLE de 10,7 GiB se lee de disco (NVMe recomendado) en lugar de RAM; `--ple-io ram` solo con 48 GB de RAM o mas.
- Opciones de despliegue: motor Basalt >= 0.7.3 mediante `basalt serve`; API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 220-232 tok/s en solitario y 139 tok/s de media (rango 75-252) mientras ComfyUI renderiza, con respuestas calientes de 600 tokens.
- Compromiso medido: durante el render el LLM es ~1,6 veces mas rapido que la siguiente opcion, pero el render en si es ~15-40 % mas lento que con los modelos PolyStrata; con 30 GB de RAM el cuello de botella es la memoria del sistema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | tok/s (solo) | Sin censura | Motor | Licencia |
|---|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B abliterated, STQ 2,25 bpw) | 35B MoE / ~3B activos | 128K | 220-232 | si (0/6 rechazos) | Basalt | Apache 2.0 |
| florian862-art Qwen4 STQ-2.5bpw-8GB | 35B MoE / ~3B activos | no disponible | 171 | no (4/6 rechazos) | Basalt | no disponible |
| Qwen4 Unbound RCO-IQ3_XXS (GGUF) | 35B MoE / ~3B activos | no disponible | 116 | si (0/6 spot check) | PolyStrata | no disponible |
| Inkling 2 Mini Heretic IQ3_S (GGUF) | no disponible | no disponible | 118 | si | PolyStrata | no disponible |

## Limitaciones y advertencias

- El modelo es "abliterated": se han eliminado los mecanismos de rechazo, por lo que puede generar contenido danino, ilegal o peligroso sin filtros. No es adecuado para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la cuantizacion a 2,25 bpw de los expertos puede degradar la calidad respecto al modelo base, aunque el autor no publica benchmarks de calidad completos (la seccion "Quality" del README aparece truncada).
- Dependencia estricta de hardware: solo funciona en GPU NVIDIA Blackwell (sm_120) con el motor Basalt >= 0.7.3; no es portable a RTX 30/40 ni a otros motores conocidos.
- Consumo de memoria del sistema elevado: ~27 GB de RAM mas ~20 GB de swap durante el uso conjunto con ComfyUI; con 30 GB de RAM el rendimiento esta limitado por la memoria del sistema.
- La vision esta incluida pero no fue probada; activarla consume VRAM adicional y puede impedir la ejecucion simultanea con ComfyUI.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado sin censura recae en el usuario.
- El contexto de 128K depende de `--kv nvfp4`; sin esa opcion el coste de la cache KV sube a 1,5-3 GB.

## Enlaces

- Hugging Face: https://huggingface.co/svpak/Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Motor Basalt: https://github.com/jesdga95/basalt
- Paquetes STQ de referencia (Qwen4 stock): https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Perfil del autor: https://huggingface.co/svpak
