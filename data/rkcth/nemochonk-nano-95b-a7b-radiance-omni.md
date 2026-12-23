# rkcth/NemoChonk-Nano-95B-A7B-Radiance-Omni

## Resumen
NemoChonk-Nano-95B-A7B-Radiance-Omni es un paquete cuantizado en un único archivo (formato `.omni` v1.0/v3.1.0) del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario `rkcth` para el motor de inferencia Radiance Omni v3.1.0 (derivado de `StillDeadcode/radiance`). El modelo base es un transformer MoE de Mistral con 95.000 millones de parámetros totales y 7.000 millones activos, con torre de visión y capacidad image-text-to-text.

La aportación del paquete es de ingeniería de despliegue más que de entrenamiento: cuantización IQ8R-RTN con capas lineales rotadas por Hadamard (W8A8), MoE MXFP4 de 512 expertos, caché KV nativa en FP8, decodificación especulativa mediante un drafter MTP acoplado (`d=3`) y perfiles HATS embebidos (enrutado CAST de 4 dominios en la capa 15 y proyección opcional de rechazo para el modo `auto_uncensored`). El resultado es un único archivo de 55,16 GiB que cabe en configuraciones de 2×32 GB, 1×96 GB, 1×32 GB + 64 GB de RAM e incluso 1×16 GB + 64 GB de RAM mediante colocación `expert_tiered`.

Es relevante porque demuestra inferencia práctica de un MoE multimodal de 95B en GPUs de consumo y de gama profesional AMD ROCm y NVIDIA Blackwell, con cifras de rendimiento verificadas por el autor (677 tok/s en batch con TP=2; 47,3 tok/s en 16 GB + RAM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con torre de visión y drafter MTP acoplado (`d=3`) |
| Parametros totales | 95B (según denominación del modelo base) |
| Parametros activos | 7B (MoE de 512 expertos) |
| Longitud de contexto | Hasta 131.072 tokens (128K) en perfiles de 2×32 GB y 96 GB; 32.768 en perfil 32 GB+RAM; 16.384 en perfil 16 GB+RAM |
| Tipos de cuantizacion | IQ8R-RTN (W8A8 con rotación Hadamard) para capas lineales; MXFP4 para expertos MoE; caché KV FP8 nativa |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Contenedor único `.omni` v1.0 (55,16 GiB, 59.232.604.736 bytes); repo de 59,2 GB |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos (MoE) de 512 expertos y 7B parámetros activos, con capacidad de visión (pipeline `image-text-to-text`). Este repositorio no entrena el modelo: empaqueta una cuantización del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview` realizada por `StillDeadcode` (`mistral-5-nano-iq8r-rtn`), con capas lineales W8A8 rotadas mediante Hadamard y expertos en MXFP4.

Sobre esa base se añaden componentes de inferencia: un drafter MTP acoplado de profundidad 3 para decodificación especulativa, caché KV en FP8 nativa (con un 100,00 % de acuerdo top-1 entre 1K, 32K y 64K, 18/18 en RULER hasta 128K y una reducción del 92,3 % en el derrame de expertos a memoria host), perfiles HATS v3.1.0 embebidos con enrutado CAST de 4 dominios en la capa 15 (100 % de validación cruzada) y un modo opcional `auto_uncensored` basado en proyección de rechazo de rango 1 en las capas B12..B28 / L21..51. El perfil por defecto usa etiquetas think con `think_exit` y `reserve_output_tokens=3072`, y muestreo oficial de Mistral 5 Nano (T=1.0, top_p=1.0, min_p=0.005). No se dispone de datos sobre volumen de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento multi-paso, con modo de pensamiento mediante etiquetas think y salida reservada de 3072 tokens.
- Razonamiento matemático de competición (96,67 % en AIME según el autor).
- Generación de código (79,43 % en LiveCodeBench v6).
- Cumplimiento de instrucciones estricto (93,72 % en IFEval Strict; 95,38 % en modo Loose).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`, torre de visión incluida en el paquete).
- Decodificación especulativa nativa mediante drafter MTP acoplado, con verificación de tokens.
- Enrutado de dominio interno (CAST de 4 dominios) con guiado suave hacia `coding_math` y sin guiado en prosa.
- Modo opcional `auto_uncensored` por petición, con proyección de rechazo quirúrgica.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso
- Razonamiento matemático y competiciones: el modelo alcanza un 96,67 % en AIME según el autor, por lo que es adecuado para resolución de problemas de nivel olímpico con cadenas de razonamiento largas y salida reservada de 3072 tokens.
- Generación de código en entornos con GPU limitada: con 79,43 % en LiveCodeBench v6 y colocación `expert_tiered` en 16 GB de VRAM más RAM, permite servir asistencia de código en estaciones de trabajo modestas.
- Asistentes de instrucciones con formato estricto: el 93,72 % en IFEval Strict lo hace apto para pipelines que exigen salida conforme a esquemas y plantillas, con guiado de prosa desactivado para no degradar el cumplimiento.
- Análisis de documentos con imagen y texto: la torre de visión y el contexto de hasta 128K permiten procesar capturas, diagramas o páginas escaneadas junto con texto largo en un solo pase.
- Despliegue en clúster de dos GPUs de consumo: con TP=2 y 28,3 GiB por tarjeta, el perfil `2x32gb-tp2` sirve 677 tok/s en batch (1.324 peticiones en 65,7 minutos), útil para evaluación masiva o generación offline.
- Servicio interactivo en una sola GPU de 32 GB: el perfil `32gb-tiered` ofrece 79–110 tok/s con concurrencia 1 y 197 tok/s con concurrencia 4 sobre PCIe 4.0 x16, suficiente para chat interactivo con expertos en RAM.
- Prototipado en GPU de 16 GB: el perfil `16gb-tiered` sostiene 47,3 tok/s con 10,4 GiB de pesos en VRAM y unos 60 GiB en RAM, válido para demos y pruebas de integración.
- Evaluación comparativa de cuantizaciones: el contenedor incluye verificación de integridad (`omni-cvec verify --full`) y perfiles de muestreo fijados, lo que facilita reproducir resultados frente al modelo sin cuantizar.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AIME | 96,67 % | Según el autor |
| IFEval Strict | 93,72 % | 95,38 % en modo Loose |
| LiveCodeBench v6 | 79,43 % | Según el autor |
| Media de 5 benchmarks | 77,79 % | Según el autor |
| Total Pass Rate | 82,85 % (1.097/1.324) | +29 resoluciones netas, p = 0,0093 |
| RULER | 18/18 hasta 128K | Con caché KV FP8 |
| Acuerdo top-1 de caché KV FP8 | 100,00 % | Entre 1K, 32K y 64K |

Rendimiento de inferencia declarado por el autor:

| Configuración | Tokens/s | Notas |
|---|---|---|
| 2×32 GB, TP=2 | 677 (batch) | 1.324 peticiones en 65,7 min, 1,78× más rápido que el modelo de referencia |
| 1×32 GB + 64 GB RAM | 79–110 (c=1) / 197 (c=4) | Colocación `expert_tiered`, PCIe 4.0 x16 |
| 1×16 GB + 64 GB RAM | 47,3 | Decodificación verificada en motor |

No se han publicado resultados de benchmarks independientes en la información disponible; todas las cifras proceden de la model card del autor.

## Requisitos de hardware
- VRAM para inferencia: 28,3 GiB por tarjeta en TP=2; residencia completa en 96 GB; 30,8 GiB de VRAM más 42,5 GiB de RAM en el perfil de 32 GB; 10,4 GiB de pesos más 310 MiB de caché KV y unos 60 GiB de RAM en el perfil de 16 GB.
- GPU recomendadas: 2× Radeon R9700 o 2× RTX 5090 (32 GB cada una); RTX PRO 6000 de 96 GB; RTX 5070 Ti, RTX 5060 Ti o RX 9070 para el perfil de 16 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB y 32 GB con al menos 64 GB de RAM del sistema y colocación `expert_tiered`.
- Opciones de despliegue: Radiance Omni v3.1.0 mediante imágenes Docker `ghcr.io/rkcth/radiance-omni:v3.1.0` (AMD ROCm) y `ghcr.io/rkcth/radiance-omni:blackwell-v3.1.0` (NVIDIA Blackwell). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 677 tok/s en batch con TP=2; 79–110 tok/s con concurrencia 1 y 197 tok/s con concurrencia 4 en 32 GB + RAM; 47,3 tok/s en 16 GB + RAM. No se proporcionan latencias por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Radiance-Omni (este) | 95B totales / 7B activos | Hasta 128K | `mistral-5-ecosystem-open-weight` | Contenedor `.omni` en Hugging Face, 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | No disponible | Modelo base en Hugging Face |
| StillDeadcode/mistral-5-nano-iq8r-rtn | 95B totales / 7B activos | No disponible | No disponible | Pesos cuantizados IQ8R-RTN en Hugging Face |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | No disponible | No disponible | Variante sin censura en Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias
- Las cifras de benchmarks y rendimiento proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validación de la comunidad.
- La licencia `mistral-5-ecosystem-open-weight` (etiquetada como `other`) impone condiciones que no se detallan en la información disponible; es necesario revisar el texto completo antes de cualquier uso comercial.
- El modo `auto_uncensored` modifica el comportamiento de rechazo del modelo; su uso en producción puede implicar riesgos de cumplimiento normativo y de seguridad.
- El perfil `auto` incluye enrutado CAST y guiado de dominio hacia `coding_math`, lo que puede sesgar el comportamiento en tareas fuera de esos dominios.
- Los idiomas soportados no están documentados, por lo que no se garantiza un rendimiento multilingüe.
- El despliegue depende de un motor específico (Radiance Omni v3.1.0) y de un formato propietario `.omni`; no hay conversión documentada a GGUF ni compatibilidad con otros runners.
- En los perfiles `expert_tiered`, el rendimiento depende del ancho de banda de PCIe y de la cantidad de RAM del sistema; el perfil de 16 GB reduce el contexto a 16.384 tokens y la concurrencia a 2.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El paquete incluye un drafter MTP y perfiles de muestreo fijados; cambiar esos parámetros invalida las cifras de rendimiento declaradas.

## Enlaces
- Hugging Face: https://huggingface.co/rkcth/NemoChonk-Nano-95B-A7B-Radiance-Omni
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pesos cuantizados: https://huggingface.co/StillDeadcode/mistral-5-nano-iq8r-rtn
- Variante sin censura: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Repositorio Radiance Omni: https://github.com/rkcth/radiance-omni
- Repositorio upstream Radiance: https://codeberg.org/StillDeadcode/radiance
