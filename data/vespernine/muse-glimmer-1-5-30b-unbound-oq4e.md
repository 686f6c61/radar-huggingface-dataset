# vespernine/Muse-Glimmer-1.5-30B-Unbound-oQ4e

## Resumen

Muse-Glimmer-1.5-30B-Unbound-oQ4e es una cuantización de 4 bits (esquema oQ4e) del modelo multimodal Muse-Glimmer-1.5-30B-Unbound de nokeep, publicada por el usuario vespernine para el ecosistema MLX/oMLX de Apple Silicon. Se trata de la primera build MLX de la variante Unbound, ya que las versiones hermanas del autor original son GGUF y NVFP4-Basalt. El modelo es una variante "uncensored" con pesos fusionados (sin adaptador en tiempo de ejecución) derivada de Meta Muse-Glimmer-1.5-30B, con pipeline image-text-to-text, es decir, entrada de imagen y texto y salida de texto.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo de 30B multimodal en hardware Apple Silicon con un footprint residente de 22-23 GB en reposo; por otro, documenta una receta de cuantización reproducible (imatrix de 1024 muestras × 512 secuencias) que preserva la torre de visión. El repo pesa 20,6 GB (clase ≈5,5 bpw) y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; detalles de la arquitectura base no publicados en la informacion disponible) |
| Parametros totales | 30B (segun el nombre del modelo; recuento de parametros no verificado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | al menos 64K tokens (se reportan mediciones con prompts de hasta 64K) |
| Tipos de cuantizacion | oQ4e: cuerpo affine 4-bit g64, lm_head 6-bit, embed_tokens 5-bit; drafter opcional a 4 bits en 47 capas lineales |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas, etc.), por lo que no se puede confirmar mas alla de que es un modelo multimodal image-text-to-text de 30B derivado de Meta Muse-Glimmer-1.5-30B y posteriormente modificado por nokeep en su variante Unbound. La cuantizacion se realizo desde los pesos BF16 completos (59,6 GB) con el cuantizador oQ integrado de oMLX 0.8.8, en un Mac Studio M5 Ultra, con nivel oQ4e (`oq_level 4.0, enhanced, hadamard off`). La calibracion emplea una receta imatrix propia de 1024 muestras × 512 secuencias, cuyo informe (`oq_imatrix_report.json`) se incluye en el repo. La torre de vision se preserva (`text_only=false`).

El aspecto diferencial de la variante Unbound es la eliminacion de rechazos ("uncensoring") mediante fusión de pesos, sin LoRA ni adaptadores en tiempo de ejecución. El autor reporta una puerta local de 12 sondas (8 de daño y 4 benignas) con 100% de cumplimiento y 0 falsos rechazos benignos, en linea con las cifras harm64 de nokeep (1,6-3,1% de rechazo). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y texto (pipeline image-text-to-text), con torre de vision preservada en la cuantizacion.
- Razonamiento y generacion de codigo: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo "uncensored": pesos fusionados que reducen los rechazos en contenido sensible, segun la evaluacion del autor.
- Decodificacion especulativa opcional mediante el drafter DFlash2 (bloque 16, adaptativo) de `meta-models/Muse-Glimmer-1.5-30B-assistant`, que no viene incluido y debe enlazarse manualmente en oMLX.

## Casos de uso

- Asistente local multimodal en Mac: el modelo puede procesar imagenes y texto en un Mac Studio con 256 GB de RAM unificada, manteniendo un footprint de 22-23 GB en reposo y 28 GB con un prompt de 64K, lo que permite dejarlo cargado de forma permanente.
- Analisis de documentos con imagenes: al preservar la torre de vision, es adecuado para extraer informacion de capturas, diagramas o documentos escaneados en flujos conversacionales.
- Conversaciones de contexto largo: con soporte medido hasta 64K tokens y decodificacion estable (66-84 tok/s en toda la escalera de 1K a 64K), es util para resumen y preguntas sobre documentos extensos.
- Despliegue en entornos con requisitos de contenido permisivo: la variante Unbound esta pensada para casos donde los rechazos del modelo base son un obstaculo (investigacion de seguridad, red teaming, generacion creativa sin filtros), con la advertencia de que requiere revision propia.
- Servicio de inferencia local con batching: el autor reporta 71,1 tok/s agregados con batch/2 y 77,5 tok/s con batch/4, lo que permite atender varias peticiones concurrentes en un solo equipo.
- Evaluacion comparativa de cuantizaciones: el repo incluye el informe de imatrix y una receta reproducible, por lo que sirve como referencia para estudiar el impacto de oQ4e frente a BF16 en modelos multimodales.
- Prototipado de agentes con decodificacion especulativa: enlazando el drafter DFlash2 se obtiene aceleracion de decodificacion, util para iterar rapidamente en prototipos de agentes conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones de rendimiento de inferencia en un Mac Studio M5 Ultra (256 GB) con oMLX 0.8.8 y DFlash2:

| Prompt | Decode (tok/s) | TTFT |
|---|---|---|
| 1K | 83,6 | 1,1 s |
| 4K | 73,5 | 2,7 s |
| 16K | 76,4 | 9,1 s |
| 32K | 73,0 | 18,7 s |
| 64K | 65,8 | 46,8 s |

Throughput agregado: 71,1 tok/s con batch/2 y 77,5 tok/s con batch/4. Footprint residente: 22-23 GB en reposo y 28 GB con un prompt de 64K.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 22-23 GB en reposo y 28 GB con contexto de 64K, segun mediciones del autor en Apple Silicon.
- Hardware recomendado: Mac Studio M5 Ultra con 256 GB (equipo de las mediciones); en general, Apple Silicon con al menos 32 GB de memoria unificada para el modelo y margen para contexto.
- GPU consumer: no aplica directamente, ya que el formato es MLX (Apple Silicon); no hay informacion sobre ejecucion en GPUs NVIDIA o AMD.
- Opciones de despliegue: oMLX 0.8.8 (libreria declarada `mlx`); el drafter DFlash2 se enlaza via API de administracion de oMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: TTFT de 1,1 s a 1K y 46,8 s a 64K; decodificacion de 65,8 a 83,6 tok/s segun longitud de contexto.
- Requisito adicional para decodificacion especulativa: descargar el drafter `meta-models/Muse-Glimmer-1.5-30B-assistant` (5,2 GB) en un subdirectorio `draft/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-oQ4e (este) | 30B | al menos 64K | MLX safetensors, oQ4e | Apache-2.0 | Primera build MLX de Unbound; vision preservada; 20,6 GB |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | 30B | no disponible | GGUF / NVFP4-Basalt (segun la model card) | Apache-2.0 (heredada) | Modelo base BF16 (59,6 GB) y variantes del autor original |
| meta-models/Muse-Glimmer-1.5-30B-assistant | no disponible | no disponible | no disponible | no disponible | Drafter de decodificacion especulativa (5,2 GB), no es un modelo completo |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una variante "uncensored" con rechazos reducidos, es esperable una menor proteccion frente a contenido dañino, aunque no se documentan sesgos concretos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo generativo, requiere verificacion en produccion.
- Limitaciones de contexto o idioma: el contexto maximo exacto no se declara, solo se mide hasta 64K; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache-2.0, pero el NOTICE exige atribucion a "Muse-Glimmer-1.5-30B-Unbound by nokeep (nokeep.ai)" y deriva de Meta Muse-Glimmer-1.5-30B, por lo que conviene revisar las condiciones upstream.
- Caveat de cuantizacion: oQ4e es una cuantizacion agresiva (≈5,5 bpw) con lm_head a 6 bits y embed_tokens a 5 bits; puede degradar calidad respecto al BF16 original, aunque no se publican evaluaciones de calidad.
- Dependencia de ecosistema: solo funciona en MLX/oMLX (Apple Silicon); no hay pesos GGUF ni safetensors estandar para otras plataformas en este repo.
- El drafter DFlash2 no viene incluido y requiere configuracion manual via API de administracion y reinicio del servidor.
- El recuento de parametros (30B) proviene del nombre del modelo y no esta verificado en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vespernine/Muse-Glimmer-1.5-30B-Unbound-oQ4e
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Drafter de decodificacion especulativa: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
