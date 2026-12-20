# rkcth/Qwen3.8-27B-Radiance-Omni

## Resumen

Qwen3.8-27B-Radiance-Omni es un paquete de inferencia en un unico fichero (formato `.omni` v1.0) construido sobre el modelo multimodal Qwen/Qwen3.8-27B, publicado por el usuario rkcth. No es un modelo entrenado desde cero, sino una distribucion cuantizada y empaquetada para el motor Radiance Omni (fork de StillDeadcode/radiance), orientada a GPUs AMD con ROCm y arquitectura RDNA4.

El paquete integra pesos cuantizados IQ8R (W8A8 int8 GPTQ con rotacion Hadamard), la torre de vision en BF16, un borrador de decodificacion especulativa por difusion de bloques (z-lab/Qwen3.8-27B-DFlash2) y perfiles de vectores de control HATS v3.0.0 que ajustan el comportamiento de razonamiento, codigo y matematicas por peticion.

Su relevancia radica en que reduce la huella del modelo a 28,77 GiB en un unico contenedor autocontenido, permitiendo ejecucion completamente en GPU en una tarjeta de 32 GB o en modo estratificado por capas con 16 GB de VRAM y 48 GB de RAM, con mejoras declaradas de rendimiento frente a los pesos sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de vision; decodificacion especulativa por difusion de bloques (DFlash2) |
| Parametros totales | 27B (segun el nombre del modelo base Qwen3.8-27B; no se detalla el desglose) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K con cache KV i8 (valor recomendado en la model card) |
| Tipos de cuantizacion | IQ8R: W8A8 int8 GPTQ con rotacion Hadamard; torre de vision en BF16; cache KV en i8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.omni` v1.0 de un solo fichero (28,77 GiB / 30.894.973.504 bytes) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer multimodal de 27.000 millones de parametros con capacidad de procesamiento de imagen y texto. Sobre esa base, esta distribucion aplica cuantizacion IQ8R (int8 simetrico para pesos y activaciones, W8A8) con transformada de Hadamard para rotar los canales antes de cuantizar y reducir el error de cuantizacion, un esquema GPTQ. La torre de vision se mantiene en BF16 para preservar la calidad de la senal visual.

El paquete anade un borrador especulativo DFlash2 de z-lab, que genera propuestas de tokens mediante difusion de bloques y acelera la decodificacion autoregresiva. Ademas incorpora perfiles HATS v3.0.0 (vectores de control estaticos) con dos modos: `auto`, activo por defecto, que enruta cada peticion por perfiles ajustados de razonamiento, codigo, matematicas y formato; y `auto_uncensored`, que aplica una proyeccion de rechazo en las capas 10 a 58 con escala 1.0 de forma opcional por peticion. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento ajustable mediante perfiles HATS.
- Comprension de imagenes (pipeline image-text-to-text) con torre de vision en BF16.
- Generacion de codigo y resolucion de problemas matematicos, con perfiles especificos activados automaticamente en modo `auto`.
- Soporte de function calling y herramientas: el benchmark BFCL Tools reporta un 89,75% con los perfiles activos.
- Seguimiento estricto de instrucciones y formato (IFEval Strict del 92,24%).
- Despliegue como servidor compatible con la API `/v1/chat/completions` de estilo OpenAI.
- Suite opcional de herramientas de co-procesador (`omni_math`, `omni_sym`, `omni_lua`, `omni_kb_search`, `omni_kb_get`) mediante `radiance-omni-proxy`.
- Control por peticion del grado de censura mediante el campo `control_vector` (`auto_uncensored` o `false`).

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) gracias a su torre de vision y a una ventana de 32K tokens con cache KV i8, suficiente para historiales largos.
- Generacion de codigo en produccion: con un 64,00% en LiveCodeBench v6 y soporte de function calling, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o correccion automatica de errores.
- Analisis de documentos e imagenes tecnicas: extraccion de informacion de diagramas, planos o capturas de pantalla combinando entrada visual y texto en una sola peticion.
- Razonamiento matematico asistido: el modo `auto` eleva AIME 2024+2025 del 61,67% al 81,67%, lo que lo hace adecuado para tutoria o resolucion de problemas paso a paso con menos truncamientos a 16K tokens.
- Agentes con herramientas: el 89,75% en BFCL Tools y la suite `omni_*` permiten construir agentes que invocan calculo simbolico, busqueda en base de conocimiento o ejecucion de scripts Lua.
- Generacion creativa con control de estilo: el modo `auto_uncensored` por peticion permite escenas de ficcion o contenido sensible sin reiniciar el servidor ni afectar a otras peticiones.
- Despliegue en estaciones de trabajo AMD: el contenedor unico de 28,77 GiB cabe en una GPU de 32 GB (por ejemplo, Radeon AI PRO R9700) o en modo estratificado con 16 GB de VRAM y 48 GB de RAM, util para entornos con hardware ROCm.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 2x AMD Radeon AI PRO R9700 (gfx1201), con `tp=1`, `c=4/GPU`, contexto de 32K, temperatura 0,6, semilla 42 y `max_tokens=16384`. La comparacion es entre los pesos sin ajustar (`off`) y los perfiles Radiance Omni v3.0.0:

| Benchmark (N) | Stock (`off`) | Radiance Omni v3.0.0 | Ganancia relativa |
|---|---:|---:|---:|
| AIME 2024+2025 (60) | 61,67% (37/60) | 81,67% (49/60) | +32,43% |
| BFCL Tools (400) | 89,50% (358/400) | 89,75% (359/400) | +0,28% |
| IFEval Strict (541) | 91,68% (496/541) | 92,24% (499/541) | +0,61% |
| BigCodeBench-Hard (148) | 20,27% (30/148) | 31,08% (46/148) | +53,33% |
| LiveCodeBench v6 (175) | 52,57% (92/175) | 64,00% (112/175) | +21,74% |
| Macro de 5 suites (1.324) | 63,14% | 71,75% | +13,64% |
| Micro de 5 suites (1.324) | 76,51% (1.013/1.324) | 80,44% (1.065/1.324) | +5,14% |
| Truncamientos a 16K | 169 | 42 | -75,15% |
| Tokens totales generados | 5.272.595 | 4.042.514 | -23,33% |
| Tiempo total (2x R9700) | 15.337 s | 8.778 s | -42,77% |

Estos datos comparan el paquete con y sin perfiles de control sobre el mismo modelo base; no se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 28,77 GiB de pesos en GPU para residencia completa (una GPU de 32 GB con `tp: 1`); alternativa estratificada por capas con 16 GB de VRAM y 48 GB de RAM del sistema.
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, RDNA4) con ROCm, donde el autor ha validado el rendimiento; el paquete esta etiquetado para AMD/ROCm.
- Compatibilidad con GPU de consumo: no se indica soporte para GPUs NVIDIA ni para tarjetas consumer de 16 GB en modo completamente residente; con 16 GB solo es viable el modo estratificado con 48 GB de RAM.
- Opciones de despliegue: motor Radiance Omni (binario nativo `radiance --config radiance.yaml` o imagen Docker `ghcr.io/rkcth/radiance-omni:latest` con ROCm), mas `radiance-omni-proxy` para la suite de herramientas `omni_5`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras directas de tokens por segundo; como referencia, 1.324 peticiones de benchmark completaron en 8.778 s sobre 2x R9700 con los perfiles activos frente a 15.337 s sin ellos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Radiance-Omni (este) | 27B | 32K (KV i8) | Apache-2.0 | Contenedor `.omni` unico, 28,77 GiB | Cuantizado IQ8R + DFlash2 + HATS v3; orientado a ROCm/RDNA4 |
| Qwen/Qwen3.8-27B | 27B | No disponible | Apache-2.0 | Pesos originales en Hugging Face | Modelo base sin cuantizar ni perfiles de control |
| StillDeadcode/qwen3.8-27b-iq8r-dflash | 27B | No disponible | No disponible | Contenedor `.rad` | Misma cuantizacion IQ8R y DFlash2, sin empaquetado `.omni` ni HATS |
| z-lab/Qwen3.8-27B-DFlash2 | No disponible | No disponible | No disponible | Pesos del borrador especulativo | Solo el drafter de difusion de bloques, no un modelo completo |

## Limitaciones y advertencias

- El paquete no ha sido entrenado por el autor: hereda los sesgos y limitaciones de Qwen/Qwen3.8-27B, que no se documentan en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 27B; los benchmarks muestran truncamientos a 16K tokens (42 con perfiles activos), lo que indica que el razonamiento largo puede agotar presupuesto.
- La cuantizacion W8A8 int8 introduce perdida de precision frente a BF16; no se publican evaluaciones comparativas con los pesos originales.
- El modo `auto_uncensored` desactiva proyecciones de rechazo en las capas 10 a 58: su uso en produccion puede generar contenido inapropiado o contrario a politicas de uso y requiere controles propios.
- La licencia Apache-2.0 cubre el modelo base y el paquete, pero no se detallan las condiciones de los componentes de terceros (DFlash2, motor Radiance) en la informacion disponible.
- Dependencia fuerte del ecosistema Radiance y de ROCm/RDNA4: no hay soporte documentado para CUDA, vLLM ni llama.cpp, lo que limita la portabilidad.
- El modelo no declara idiomas soportados; no se puede asumir cobertura multilingue verificada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por la comunidad es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/rkcth/Qwen3.8-27B-Radiance-Omni
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Borrador especulativo DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Contenedor IQ8R upstream: https://huggingface.co/StillDeadcode/qwen3.8-27b-iq8r-dflash
- Motor Radiance Omni: https://github.com/rkcth/radiance-omni
- Motor Radiance upstream: https://codeberg.org/StillDeadcode/radiance
