# RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF es una cuantización móvil del modelo base openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo mezcla de expertos (MoE) con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, según indica el nombre del modelo. El autor de esta distribución es RTorney (Ruben Torney), que publica una familia de cuantizaciones optimizadas para dispositivos Android de gama alta bajo la marca Tarkh, orientadas a ejecutarse íntegramente en un Samsung Galaxy S24 Ultra con 12 GB de RAM.

El problema que resuelve esta ficha es el despliegue local de un modelo MoE de 15B en hardware móvil con memoria unificada limitada. Para ello, el autor aplica una estrategia de cuantización con cero poda de expertos (160 de 160 expertos conservados), bloques híbridos de mayor precisión en 8 capas críticas y atención dispersa MSA-2 con KV de tipo K8V4, además de un bloqueo de RAM no intercambiable mediante Vulkan KGSL. El resultado declarado es un consumo de 5,74 GiB de RAM activa y 15,69 tok/s a 16K de contexto en el dispositivo de referencia.

Es relevante ahora porque demuestra que un MoE de 15B puede operar con calidad "viva" razonable en un teléfono de 12 GB sin swap, algo que hasta hace poco requería servidores o GPUs de escritorio. La licencia es Apache 2.0 y los pesos se distribuyen en formato GGUF, con un compañero opcional en safetensors para precarga de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 160 expertos, sin poda (160/160) |
| Parametros totales | 15.002.556.640 (15,0B) |
| Parametros activos | ~2,5B (indicado en el nombre del modelo) |
| Longitud de contexto | Hasta 32K verificado en el dispositivo de referencia (16K y 32K en benchmarks) |
| Tipos de cuantizacion | GGUF con bloques híbridos (Hybrid8L y Hybrid4L), Q4Core, Q2SymExp, PerBlockPV, KV K8V4; safetensors para prefetch de 2 capas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (principal); safetensors (compañero de precarga) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 160 expertos y aproximadamente 2,5B de parámetros activos sobre 15B totales. La model card de esta distribución no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO; esa información correspondería al modelo base openbmb/MiniCPM5-15B-A2.5B y no se incluye aquí.

La innovación técnica de esta distribución es la capa de cuantización y ejecución. El autor conserva los 160 expertos sin poda y aplica bloques híbridos de mayor precisión en 8 capas críticas (Hybrid8L) o 4 capas (Hybrid4L), con PerBlockPV y un esquema Q2SymExp para los expertos menos sensibles. Sobre la inferencia, incorpora atención dispersa MSA-2 (y QSA en el material gráfico), KV de tipo K8V4, un bloqueo de RAM no intercambiable vía Vulkan KGSL (--vk-lock) y un prefetcher de expertos de 2 capas (Prefetch2L-ML8) distribuido como safetensors auxiliar de 32,5 MiB. El autor declara una reducción de KLD ciega del 31,0% (0,2332) frente a la versión v1.2.0 y una mejora de calidad en 5 prompts de 8,1 a 8,8 sobre 10.

## Capacidades

- Generación de texto conversacional multi-turno, con etiquetas think para razonamiento explícito según el ecosistema MiniCPM.
- Razonamiento y matemáticas: el autor posiciona la variante Hybrid8L como la mejor en coding, math y calidad a 32K dentro de su lineup móvil.
- Generación y depuración de código: la variante Hybrid4L reporta 9,5/10 en depuración de C++ en la evaluación de 5 prompts del autor.
- Soporte de contexto largo verificado hasta 32K tokens en el dispositivo de referencia, con decodificación sostenida de 12,84 tok/s.
- Integración con herramientas de desarrollo mediante servidor compatible con endpoints: el autor indica conexión con OpenCode, VS Code y Claude Code sobre USB-C o Bluetooth.
- Ejecución local en Android ARM64 con doble ISA (i8mm y dotprod), sin permisos especiales y con importación por carpeta cero-copia.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en movilidad: el modelo se conecta como servidor local (quanta_core) a VS Code u OpenCode por USB-C o Bluetooth, permitiendo autocompletado y depuración sin enviar código a la nube, gracias a sus 32K de contexto y a la variante Hybrid8L optimizada para coding.
- Depuración de C++ sobre el terreno: la variante Hybrid4L reporta 9,5/10 en depuración de C++, adecuada para revisar errores de compilación o trazas en un portátil o teléfono sin conexión.
- Chat privado en dispositivo: conversaciones multi-turno con contexto largo (hasta 32K) ejecutadas íntegramente en un Galaxy S24 Ultra, sin salida de datos a servidores externos.
- Servidor de inferencia portátil para Raspberry Pi 5 o escritorio: el autor documenta continuidad con Tarkh Desktop y Raspberry Pi 5, útil para demos o entornos de desarrollo sin GPU dedicada.
- Razonamiento matemático asistido en campo: resolución de problemas paso a paso con etiquetas think, aprovechando el modo de razonamiento del modelo base para tareas de análisis.
- Prototipado de agentes multi-paso: al exponer una API compatible con endpoints, se puede integrar en pipelines de agentes que encadenen llamadas a herramientas desde un cliente móvil.
- Evaluación de cuantizaciones en hardware real: investigadores pueden comparar Hybrid8L frente a Hybrid4L en KLD y tok/s sobre el mismo dispositivo, usando los datos publicados como referencia.

## Benchmarks y rendimiento

Datos declarados por el autor en un Samsung Galaxy S24 Ultra con 12 GB de RAM:

| Variante | RAM activa | Poda | KLD ciega | Decode corto (B=1) | Decode 16K / 32K | Calidad 5 prompts |
|---|---|---:|---:|---:|---:|---:|
| Hybrid8L-1KChat-v13PV | 5,74 GiB (5,88 GiB con --vk-lock) | 0% (160E) | 0,2332 (-31,0%) | 24,13 tok/s | 15,69 / 12,84 tok/s | 8,8 / 10 |
| Hybrid4L-Q4Core-Q2SymExp-PV | 5,10 GiB | 0% (160E) | 0,3380 | 27,5–29,5 tok/s | 25,5 / 23,9 tok/s | 8,1 / 10 (C++ Debug 9,5/10) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son mediciones del autor sobre el dispositivo de referencia y no comparaciones con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada: 5,10 GiB (Hybrid4L) a 5,74 GiB (Hybrid8L) de RAM activa; 5,88 GiB con el bloqueo --vk-lock.
- Dispositivo de referencia: Samsung Galaxy S24 Ultra con 12 GB de RAM, ejecución 100% bloqueada sin swap (0,0 MiB).
- GPU recomendadas: no se especifican GPU de escritorio; el autor documenta Vulkan KGSL en Android y continuidad con Raspberry Pi 5 y Tarkh Desktop.
- Cabe en GPU de consumo: no confirmado en la información; el foco es memoria unificada móvil ARM64 con doble ISA (i8mm y dotprod).
- Opciones de despliegue: app Tarkh v1.3.1 para Android (APK de 19,7 MB), CLI quanta_core con modo servidor compatible con endpoints, y prefetcher opcional en safetensors.
- Latencia y throughput: 24,13 tok/s en decode corto, 15,69 tok/s a 16K y 12,84 tok/s a 32K para Hybrid8L; 27,5–29,5 tok/s en corto y 25,5/23,9 tok/s a 16K/32K para Hybrid4L.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Tarkh-Mobile (este) | 15,0B totales / ~2,5B activos | 32K verificado | 24,13 tok/s corto; 15,69/12,84 tok/s a 16K/32K | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B-Tarkh-Mobile (mismo autor) | 35B totales / ~3B activos | No disponible | No disponible | No disponible | GGUF en Hugging Face |
| Inkling-2-Mini-Tarkh-Mobile (128K) | No disponible | 128K | No disponible | No disponible | GGUF en Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15,0B totales / ~2,5B activos | No disponible | No disponible | Apache 2.0 | Pesos originales |

La comparativa con modelos de otros autores no está disponible en la información proporcionada; las alternativas listadas son del mismo autor y familia Tarkh.

## Limitaciones y advertencias

- Las cifras de rendimiento y calidad (KLD, tok/s, 8,8/10) son mediciones del autor en un dispositivo concreto y no han sido replicadas de forma independiente.
- La evaluación de calidad se basa en 5 prompts, una muestra muy reducida que no permite extrapolar a producción general.
- Los benchmarks estándar (MMLU, HumanEval, GSM8K) no están publicados en esta distribución.
- Los idiomas soportados no están documentados; el comportamiento multilingüe es incierto.
- La cuantización agresiva (Q2SymExp en expertos, bloques híbridos) puede degradar tareas sensibles fuera de coding y matemáticas.
- El despliegue está atado al runtime Tarkh (quanta_core) y a la app v1.3.1; la portabilidad a otros motores GGUF (llama.cpp, Ollama, vLLM) no está confirmada.
- Riesgo de alucinación inherente a modelos de este tamaño y a la cuantización; no se documentan mitigaciones específicas.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base openbmb/MiniCPM5-15B-A2.5B antes de uso comercial.
- El bloqueo --vk-lock requiere reserva manual de RAM (5.880 MiB en el ejemplo) y puede fallar en dispositivos con menos de 12 GB.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GitHub del runtime Tarkh: https://github.com/RubenTorney/tarkh
- Releases (APK v1.3.1): https://github.com/RubenTorney/tarkh/releases/latest
- Guía de la app: https://github.com/RubenTorney/tarkh/blob/main/docs/APP-GUIDE.md
- Servidor de cómputo USB-C y Bluetooth: https://github.com/RubenTorney/tarkh/blob/main/docs/USB-COMPUTE-SERVER.md
- Perfil del autor: https://huggingface.co/RTorney
- Web del autor: https://rubentorney.com
- Modelo hermano Qwen4-35B-A3B-Tarkh-Mobile: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF
- Modelo hermano Inkling-2-Mini-Tarkh-Mobile: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile
