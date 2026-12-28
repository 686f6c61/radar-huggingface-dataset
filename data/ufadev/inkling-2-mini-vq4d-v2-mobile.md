# ufadev/Inkling-2-Mini-VQ4D-v2-Mobile

## Resumen
Inkling-2-Mini-VQ4D-v2-Mobile es una cuantizacion vectorial compacta del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario ufadev. El modelo base es un MoE con "looping" de 26.400 millones de parametros totales, y esta variante aplica tecnicas de cuantizacion vectorial en lattice (`VQ8D`) para reducir el peso del repositorio a unos 4,4 GiB, pensando en dispositivos con poca memoria como un iPhone 15 Pro Max (8 GB de RAM), un Mac de 8 GB o una RTX 4060 de 8 GB.

La propuesta es llevarlo todo 100 % residente en esos entornos: aplica `VQ8D-11b-sgn` (1,500 bits por peso) en el nucleo en bucle y `VQ8D-u8` (1,125 bits por peso) en las capas externas, con LoRA de recuperacion (`r=32`) destilada con KL sobre una mezcla de Python, matematicas y chat.

Es relevante ahora porque explora un camino distinto al de las cuantizaciones escalares habituales (GGUF/AWQ), orientado al runtime `lattice-ml` y a aceleracion Metal/CUDA, y porque demuestra que un MoE de ese tamano puede caber en movil con margen de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas en bucle (looped MoE) sobre transformer; cuantizacion vectorial en lattice VQ8D |
| Parametros totales | 26.400 millones (modelo base Inkling-2-Mini) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VQ8D-11b-sgn (1,500 bpw, nucleo L06..L17), VQ8D-u8 (1,125 bpw, capas L00..L05 y L18..L23); LoRA r=32 de recuperacion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (+ directorio `lora/`) |

## Arquitectura y entrenamiento
El modelo base es un MoE de 26,4 mil millones de parametros con un nucleo en bucle (capas `L06..L17` aplicadas en 3 pasadas) y capas externas `L00..L05` y `L18..L23`. Esta variante no reentrena el modelo: lo cuantiza con cuantizacion vectorial en lattice, un esquema de codebooks/LUT por capa ajustados a los pesos reales.

- Nucleo en bucle: codebook `1024x8D`, 1,500 bpw, 7,17 dB de SQNR.
- Capas externas: codebook `256x8D`, 1,125 bpw, 4,98 dB de SQNR.
- Recuperacion: LoRA `r=32` destilada con KL durante 400 pasos sobre 40 % Python, 30 % matematicas y 30 % chat, con perdida que baja de 2,389 a 0,603.
- Tamano total del repositorio: 4,9 GB, con pesos residentes de ~4,4 GiB.

## Capacidades
- Generacion de texto y chat (segun la mezcla de destilacion, con foco en chat).
- Generacion de codigo Python, presente explicitamente en los datos de la LoRA de recuperacion.
- Razonamiento matematico, tambien en los datos de la LoRA.
- Capacidad de inferencia en dispositivo: pensado para iPhone 15 Pro Max, Mac de 8 GB y RTX 4060 de 8 GB con backend `lattice-ml` (Metal y CUDA declarados en etiquetas).
- Tool calling, capacidades de agente, multilingue y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso
- Inferencia local en iPhone: el paquete pesa ~4,4 GiB y el modelo cabe 100 % residente en 8 GB de RAM, por lo que se puede usar en apps de chat o asistencia offline sin llamadas a red.
- Portatiles con 8 GB de memoria unificada: un Mac de 8 GB puede cargar los pesos con 3+ GiB de margen, util para asistentes de codigo o chat local.
- Desarrollo de codigo en escritorio con RTX 4060 8 GB: carga los pesos completos con margen de VRAM, adecuado para autocompletado y generacion de scripts Python.
- Prototipado de cuantizacion vectorial en lattice: como referencia practica de VQ8D con SQNR medido (7,17 dB / 4,98 dB) y LoRA de recuperacion reproducible en 400 pasos.
- Inferencia privada sin nube: al ejecutarse en local sobre Metal/CUDA, los datos no salen del dispositivo, para textos sensibles o entornos sin conectividad.
- Investigacion sobre MoE en bucle: permite medir el efecto de cuantizar por separado el nucleo reutilizado y las capas externas en un MoE con pasadas repetidas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos numeros de calidad reportados son el SQNR de los codebooks (7,17 dB y 4,98 dB) y la perdida de la LoRA de recuperacion (2,389 -> 0,603).

## Requisitos de hardware
- VRAM/RAM estimada: ~4,4 GiB de pesos residentes; aproximadamente 3+ GiB de margen en dispositivos de 8 GB (sin contar cache KV, no documentada).
- Dispositivos objetivo: iPhone 15 Pro Max (8 GB), Mac de 8 GB (memoria unificada), RTX 4060 de 8 GB.
- Cabe en GPU de consumo: si, en RTX 4060 8 GB y por debajo solo si cabe el paquete de 4,4 GiB mas contexto; no se indica compatibilidad con GPU de 4-6 GB.
- Despliegue: runtime `lattice-ml` con backends Metal y CUDA (segun la model card). vLLM, llama.cpp, Ollama y TGI: no disponibles para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-VQ4D-v2-Mobile (este) | 26,4B (MoE base) | no disponible | safetensors VQ8D + LoRA (~4,4 GiB) | Apache 2.0 | Hugging Face, runtime lattice-ml |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B | no disponible | pesos completos sin cuantizar | no disponible en la informacion | Hugging Face |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Modelo recien publicado: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa ni benchmarks.
- La cuantizacion a 1,500 y 1,125 bpw es agresiva; el SQNR de 4,98 dB en capas externas sugiere perdida apreciable de fidelidad en esas capas.
- La LoRA de recuperacion solo cubre 400 pasos con mezcla Python/matematicas/chat; puede degradar tareas fuera de ese dominio.
- Requiere el runtime `lattice-ml`, no estandar: no es directamente compatible con ecosistemas como vLLM, llama.cpp u Ollama.
- Longitud de contexto, idiomas y parametros activos no documentados; no se puede planificar memoria de cache KV ni cobertura multilingue.
- Riesgo de alucinacion no evaluado por el autor.
- Licencia Apache 2.0 en el repo de cuantizacion; la licencia del modelo base debe verificarse antes de uso comercial, ya que no aparece documentada aqui.

## Enlaces
- Hugging Face: https://huggingface.co/ufadev/Inkling-2-Mini-VQ4D-v2-Mobile
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime lattice-ml: https://github.com/neolite/lattice-ml
