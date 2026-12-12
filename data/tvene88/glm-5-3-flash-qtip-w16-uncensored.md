# Tvene88/GLM-5.3-Flash-QTIP-W16-Uncensored

## Resumen

GLM-5.3-Flash-QTIP-W16-Uncensored es una compilación cuantizada y "abliterated" (sin mecanismos de rechazo) del modelo GLM-5.3-Flash de Z.ai, publicada por el usuario Tvene88 bajo el nombre de proyecto APEX-FOLD R4.0. El modelo parte del checkpoint FP8 de dealignai, al que se le eliminó el comportamiento de rechazo en origen, y lo comprime mediante una combinación de poda de expertos, codificación trellis QTIP y un formato de slabs personalizado para que pueda ejecutarse en una única GPU de consumo de 32 GB.

Se trata de un modelo de mezcla de expertos (MoE) de arquitectura transformer, del que la model card no detalla el número total de parámetros ni la longitud de contexto nativa, aunque las pruebas de salud reportadas alcanzan un límite conjunto de 524.288 tokens. El conjunto de pesos ejecutable ocupa 86,76 GB en decimal y emplea una anchura efectiva de aproximadamente 2,386 bits por peso enrutado.

Su relevancia es doble: por un lado, demuestra técnicas agresivas de compresión (poda de expertos más cuantización trellis de 2 y 3 bits) para llevar un MoE grande a hardware de consumo; por otro, al heredar el comportamiento sin rechazo del checkpoint base, plantea consideraciones importantes de seguridad y responsabilidad en su uso. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con poda de expertos y codificacion trellis QTIP |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo conserva 10.174 expertos de tronco retenidos) |
| Longitud de contexto | no disponible en la model card; las pruebas alcanzan un limite conjunto de 524.288 tokens |
| Tipos de cuantizacion | Pesos enrutados a 2 bits trellis; proyeccion down completa y 128 filas de gate/up a 3 bits; backbone compartido en FP8; anchura efectiva ~2,386 bits por peso enrutado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, slabs personalizados (`layer_*_qtip_hyb_r40.slab`), manifiestos JSON, routers en bf16 (`merged_routers_bf16.pt`) |

## Arquitectura y entrenamiento

El modelo es una compilacion cuantizada del checkpoint FP8 de dealignai, que a su vez deriva del GLM-5.3-Flash de Z.ai. No se ha reentrenado desde cero: la intervencion consiste en una poda de expertos (se retienen 10.174 expertos de tronco con la mascara de poda W16 de la version R3.9) y una cuantizacion trellis basada en QTIP (arXiv:2406.11235). La version R4.0 codifica la proyeccion down completa y 128 filas en cada una de las proyecciones gate y up a 3 bits, mientras que el resto de pesos enrutados mantienen codificacion trellis de 2 bits, resultando en una anchura efectiva de aproximadamente 2,386 bits por peso enrutado.

El runtime lee un formato de slabs personalizado y transmite los expertos comprimidos desde la RAM del host por PCIe. El perfil probado emplea una RTX 5090 (32 GiB de VRAM), 128 GB de RAM de sistema, un pool de expertos en GPU de 16,25 GiB, unos 71,12 GiB de pesos de expertos registrados en RAM del host, caché KV de 8 bits y MTP desactivado. El backbone compartido se distribuye en FP8 dentro del directorio `GLM53-backbone-r34h/`. No se documentan en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base GLM-5.3-Flash.
- Generacion de codigo: la model card reporta 8/8 en HumanEval en pruebas puntuales.
- Razonamiento matematico: 28/32 en GSM8K en la version R4.0.
- Soporte de tool calling / function calling, verificado en las pruebas de humo del autor.
- Soporte de continuacion con cache y reinicio en frio, segun las pruebas de humo.
- Manejo de contexto largo: prueba nativa hasta 524.288 tokens conjuntos y recuperacion (recall) superada en las tres pruebas a unos 262K tokens.
- Comportamiento sin rechazo (abliterated/uncensored): responde sin las barreras de rechazo del modelo original de Z.ai.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada (la model card indica que es una build solo de texto).

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y asistentes de programacion, apoyandose en su soporte de tool calling y en los resultados reportados en HumanEval para tareas de completado y refactorizacion.
- Procesamiento de documentos largos: gracias a la ventana de contexto probada hasta 524.288 tokens, es adecuado para resumir o extraer informacion de codigos, expedientes o libros completos en una sola pasada.
- Analisis de repositorios completos: la ventana larga y el recall verificado a ~262K permiten razonar sobre bases de codigo extensas sin trocear en exceso el contexto.
- Investigacion sobre alineacion y seguridad: al ser un modelo sin rechazo, sirve para estudiar comportamiento abliterated, medir tasas de rechazo y analizar sesgos en entornos controlados de laboratorio.
- Despliegue en estacion de trabajo unica: el formato APEX-FOLD permite ejecutar un MoE grande en una sola RTX 5090 de 32 GiB, util para prototipado local sin clúster.
- Experimentacion con cuantizacion extrema: como referencia practica de poda de expertos y codificacion trellis de 2-3 bits para investigadores que estudien compresion de MoE.
- Asistentes conversacionales de dominio acotado: en entornos internos donde se requiera baja latencia (del orden de 16-18 tok/s en decodificacion) y control total del despliegue.

## Benchmarks y rendimiento

| Medicion | R3.9 W16 | R4.0 |
|---|---:|---:|
| KL medio de prompt respecto al profesor FP8 | 0,10910 nats | 0,08125 nats |
| Decodificacion natural mediana, pool de expertos 16,25 GiB | 21,837 tok/s | 18,540 tok/s |
| Decodificacion con continuacion fija, pool 16,25 GiB | 21,017 tok/s | 17,933 tok/s |
| Decodificacion natural mediana, pool 12 GiB | 19,790 tok/s | 16,775 tok/s |
| Decodificacion con continuacion fija, pool 12 GiB | 19,142 tok/s | 16,357 tok/s |
| HumanEval | 8/8 | 8/8 |
| GSM8K | 30/32 | 28/32 |

La retencion de 24 prompts midio una reduccion media emparejada de KL de 0,02785 nats, con intervalo bootstrap del 95 % de 0,01315 a 0,04343 nats. No se han publicado resultados de benchmarks estandar completos (MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: perfil probado con 32 GiB (RTX 5090), incluyendo un pool de expertos en GPU de 16,25 GiB; tambien validado con pool de 12 GiB.
- RAM del sistema: 128 GB en el perfil probado, con unos 71,12 GiB de pesos de expertos en RAM del host.
- GPU recomendadas: RTX 5090 (32 GiB) como plataforma de referencia; no se documentan pruebas en A100, H100 u otras.
- GPU de consumo: si cabe en una RTX 5090; no se confirma compatibilidad con GPUs de menor VRAM.
- Despliegue: requiere runtime personalizado Python/CUDA (`runtime/r40/serve_r40.py`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: descarga de 153 GB en el repositorio; conjunto de pesos ejecutable de 86,76 GB.
- Latencia y throughput: decodificacion mediana de 18,540 tok/s (natural, pool 16,25 GiB) y 16,775 tok/s (pool 12 GiB), en peticiones unicas y prompts cortos.
- Caché KV de 8 bits y MTP desactivado en el perfil probado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-QTIP-W16-Uncensored (R4.0) | no disponible (MoE, 10.174 expertos retenidos) | hasta 524.288 tokens en pruebas | HumanEval 8/8; GSM8K 28/32; 18,5 tok/s | MIT | Hugging Face, runtime propio |
| GLM-5.3-Flash (zai-org) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| dealignai/GLM-5.3-Flash-UNCENSORED-FP8 | no disponible | no disponible | no disponible | MIT (segun la model card) | Hugging Face |
| R3.9 W16 (build anterior de Tvene88) | no disponible | no disponible | HumanEval 8/8; GSM8K 30/32; 21,8 tok/s | MIT | Hugging Face (rama r39) |

No se dispone de datos suficientes para comparar con modelos de otros desarrolladores de la misma categoria.

## Limitaciones y advertencias

- Modelo sin rechazo (abliterated/uncensored): no aplica las barreras de seguridad del GLM-5.3-Flash original; el autor no ha medido las tasas de rechazo y la responsabilidad del uso recae en el usuario.
- Riesgo de contenido nocivo: al eliminar los mecanismos de rechazo, puede generar contenido inapropiado, ofensivo o peligroso sin filtros.
- Alucinacion: como todo modelo generativo, puede producir informacion falsa; la cuantizacion extrema (2-3 bits) puede aumentar la degradacion respecto al profesor FP8 (KL medio de 0,08125 nats).
- Perdida de fidelidad por compresion: la poda de expertos y la cuantizacion trellis introducen divergencia respecto al modelo original; el GSM8K baja de 30/32 a 28/32 entre R3.9 y R4.0.
- Idiomas: no se documenta la cobertura linguistica; no se garantiza un rendimiento multilingue.
- Contexto: la longitud nativa no esta especificada; el limite de 524.288 tokens corresponde a una prueba concreta y no a una garantia de calidad en toda la ventana.
- Dependencia de runtime propietario: requiere el runtime Python/CUDA del autor y un formato de slabs no estandar; no es compatible directamente con ecosistemas como vLLM o llama.cpp.
- Requisitos de hardware elevados: 32 GiB de VRAM y 128 GB de RAM en el perfil probado; no se confirma funcionamiento en GPUs menores.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias y exime de responsabilidad sobre el contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/Tvene88/GLM-5.3-Flash-QTIP-W16-Uncensored
- Modelo base FP8: https://huggingface.co/dealignai/GLM-5.3-Flash-UNCENSORED-FP8/tree/d5822b068da8ddb301665b48c58718e6e18a2c3a
- GLM-5.3-Flash original: https://huggingface.co/zai-org/GLM-5.3-Flash
- Paper QTIP: https://arxiv.org/abs/2406.11235
- Runtime y lanzador: https://github.com/Tvene88/glm53-flash-apex-fold/tree/main/runtime/r40
- Notas de la version R4.0: https://github.com/Tvene88/glm53-flash-apex-fold/releases/tag/r40-889
- Rama R3.9: https://huggingface.co/Tvene88/GLM-5.3-Flash-APEX-FOLD-R40-Uncensored/tree/r39
