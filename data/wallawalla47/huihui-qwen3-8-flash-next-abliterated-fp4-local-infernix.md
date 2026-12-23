# wallawalla47/Huihui-Qwen3.8-Flash-Next-abliterated-FP4-Local-Infernix

## Resumen

Huihui-Qwen3.8-Flash-Next-abliterated-FP4-Local-Infernix es un checkpoint cuantizado en FP4/MXFP8 preparado por wallawalla47 para el motor de inferencia Infernix (C++/CUDA). Deriva de la cuantizacion FP4-Local de NVIDIA del modelo Qwen3.8-Flash-Next, a la que edp1096 transfirio los cambios de la version "abliterated" de Huihui, que elimina el comportamiento de rechazo del modelo base. El artefacto esta empaquetado en tres ficheros `.infernix` que suman unos 77,4 GB.

El modelo es un transformer MoE multimodal con 48 capas, 512 expertos enrutados por capa (top 10) y un drafter MTP para decodificacion especulativa, ademas de torre de vision. Su interes practico es que permite ejecutar un MoE de gran escala en una unica RTX 5090 de 32 GB: los 24.576 expertos enrutados residen en RAM de host fijada (pinned), una cache en VRAM mantiene los mas usados, la CPU calcula parte de los fallos de cache y una tabla PLE de n-gramas de 29 GB se lee desde un NVMe.

Es relevante ahora porque representa un caso extremo de ingenieria de despliegue local: cuantizacion NVFP4/MXFP8 para Blackwell, offloading hibrido CPU/GPU y decodificacion especulativa, todo orientado a hardware de consumo. Conviene senalar que el autor declara que el artefacto y la receta se hicieron con asistencia de IA y que es trabajo de aficionado, potencialmente incompleto o inexacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (48 capas, 512 expertos enrutados por capa, top 10, 24.576 expertos enrutados en total) con drafter MTP y torre de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top 10 de 512 expertos por capa) |
| Longitud de contexto | no disponible como cifra oficial; la validacion del checkpoint base recupero informacion a 1.048.056 tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 (formato de NVIDIA); el repo base ofrece tambien FP8, BF16 e IQ4_NL en otros volumenes |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-agreement (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.infernix` (3 particiones: 32 GB + 32 GB + 13,38 GB), mas tabla PLE n-grama externa `.ngram` de 29 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 48 capas y 512 expertos enrutados por capa, de los que se activan 10 por token. Incorpora un drafter MTP (multi-token prediction) para decodificacion especulativa, un drafter adicional DFlash2 y una torre de vision, lo que habilita el pipeline `image-text-to-text`. El checkpoint incluye tambien un mecanismo PLE (n-gram) implementado como tabla de 29 GB que se consulta desde disco.

El entrenamiento original corresponde al modelo Qwen3.8-Flash-Next y a su cuantizacion FP4-Local de NVIDIA; no se dispone de datos sobre numero de tokens, composicion del dataset ni fases de RLHF/DPO. La modificacion de edp1096 afecta a 96 proyecciones (la proyeccion de salida de atencion o GDN y la proyeccion down del experto compartido en cada una de las 48 capas): cada una se decodifico, se desplazo por la diferencia entre el GGUF Q8_0 abliterated de Huihui y el GGUF Q8_0 de Unsloth del modelo original, se redondeo a BF16 y se recodifico en MXFP8. El resto de pesos (expertos enrutados y sus escalas, normas, tabla n-grama, drafter MTP, vision, tokenizer y config) es identico byte a byte al checkpoint de NVIDIA. La conversion de wallawalla47 es bit-exacta respecto al checkpoint de edp1096 y solo difiere del artefacto equivalente de NVIDIA en esos 96 objetos de peso (859.668.480 bytes) y en el identificador del artefacto.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y matematicas: el checkpoint base supero pruebas de ejecucion de codigo y JSON estructurado en la validacion de edp1096.
- Generacion de codigo con ejecucion verificada en pruebas del autor del checkpoint base.
- Vision: pipeline `image-text-to-text`, con torre de vision incluida en el artefacto.
- Tool calling y function calling: validado en el checkpoint base.
- Recuperacion de informacion en contexto muy largo (hasta 1.048.056 tokens en la prueba de retrieval).
- Decodificacion especulativa mediante drafter MTP y drafter DFlash2 (solo afecta a velocidad; el modelo completo verifica cada borrador).
- Modo "uncensored": la abliteracion elimina el comportamiento de rechazo del modelo base, por lo que responde a peticiones que las versiones de Qwen y NVIDIA declinan.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la informacion disponible.

## Casos de uso

- Inferencia local de un MoE grande en una sola GPU de consumo: el diseno de Infernix (expertos en RAM fijada, cache en VRAM, calculo parcial en CPU y tabla n-grama en NVMe) permite ejecutar el modelo en una RTX 5090 de 32 GB, algo inviable con carga completa en VRAM.
- Analisis de documentos e imagenes de gran extension: con recuperacion validada a mas de un millon de tokens, es adecuado para resumir o consultar corpus extensos y capturas o escaneos combinados con texto.
- Asistentes conversacionales sin filtros editoriales: la abliteracion lo hace apto para entornos de investigacion sobre seguridad, red teaming o generacion de contenido que los modelos alineados rechazan, siempre bajo responsabilidad del operador.
- Automatizacion con tool calling: la validacion del checkpoint base incluyo llamadas a herramientas y salida JSON estructurada, lo que permite integrarlo en pipelines que consultan APIs o ejecutan acciones.
- Generacion y verificacion de codigo: la prueba de ejecucion de codigo superada en el checkpoint base lo hace utilizable en tareas de programacion asistida, aunque con las cautelas de un modelo abliterated.
- Experimentacion en cuantizacion de baja precision: sirve como banco de pruebas para recetas NVFP4/MXFP8, calibracion de escalas de activacion y decodificacion especulativa con drafters MTP en Blackwell.
- Evaluacion comparativa de abliteracion: al conservar byte a byte todo el checkpoint de NVIDIA salvo 96 proyecciones, permite aislar el efecto de la abliteracion sobre calidad y comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion cualitativa registrada es la del checkpoint base de edp1096 en DGX Spark (`runtime_validated: false`, estado "completed with findings"): supero retrieval a 1.048.056 tokens, ejecucion de codigo, JSON estructurado, tool calls y una prueba de imagen, y fallo una comprobacion (una respuesta correcta que ignoro una instruccion de solo enteros).

## Requisitos de hardware

- VRAM: 32 GB en una RTX 5090, gracias al offloading de los 24.576 expertos enrutados a RAM de host fijada y a una cache en VRAM para los expertos calientes.
- RAM de host: no disponible como cifra exacta; debe alojar los expertos enrutados en memoria fijada (pinned), por lo que se recomienda un volumen amplio.
- Almacenamiento: NVMe para la tabla PLE n-grama de 29 GB (se pasa con `--ngram-volume`), mas los 77,4 GB del checkpoint.
- GPU recomendadas: RTX 5090 (Blackwell) es el objetivo declarado; los formatos NVFP4/MXFP8 y los kernels de Infernix estan orientados a Blackwell. Otras GPU no estan documentadas.
- Despliegue: exclusivamente mediante el motor Infernix (C++/CUDA, repositorio en GitHub). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; la model card indica `inference: false` en el pipeline estandar de Hugging Face.
- Latencia y throughput: no disponibles. La decodificacion especulativa con MTP y DFlash2 esta pensada para mejorar la velocidad, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-Flash-Next-abliterated-FP4-Local-Infernix (este) | MoE, 48 capas, 512 expertos/capa (top 10) | no disponible (retrieval validado a 1.048.056 tokens) | `.infernix`, motor Infernix | nvidia-open-model-agreement | Hugging Face, 119 descargas, 2 likes |
| Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix | misma arquitectura | no disponible | `.infernix`, motor Infernix | nvidia-open-model-agreement | Hugging Face (Wallawalla47) |
| edp1096/Huihui-Qwen3.8-Flash-Next-abliterated-FP4-Local | misma arquitectura | no disponible | checkpoint FP4-Local de NVIDIA modificado | nvidia-open-model-agreement | Hugging Face |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF | misma arquitectura | no disponible | GGUF (Q8_0 y otras) | no disponible en la informacion | Hugging Face |

La diferencia frente al artefacto de NVIDIA es de 96 objetos de peso (859.668.480 bytes) y el identificador; frente al checkpoint de edp1096, la conversion es bit-exacta. La version GGUF de Huihui es la fuente de la transferencia de abliteracion, pero no esta empaquetada para Infernix.

## Limitaciones y advertencias

- Modelo "uncensored": la abliteracion elimina el comportamiento de rechazo; puede producir contenido que Qwen y NVIDIA declinan y su salida no esta filtrada. La responsabilidad de uso recae en el operador.
- Artefacto de aficionado: el autor declara que el artefacto, la receta y buena parte de la model card se hicieron con asistencia de IA (Claude Opus 5.5) y que es probable que no sea completo ni exacto.
- Requiere un volumen PLE n-grama externo de 29 GB que no esta en el repositorio; sin el, el modelo no funciona correctamente. El checkpoint conserva la tabla de NVIDIA byte a byte.
- Escalas de activacion de los expertos enrutados no recalibradas: son las de NVIDIA, calibradas sobre el modelo original, y solo afectan con `--expert-a4-activations`; con activaciones de 16 bits por defecto no se usan.
- Los drafters MTP y DFlash2 no se reentrenaron tras la abliteracion; solo afectan a velocidad, no a la salida, porque el modelo completo verifica cada borrador.
- Validacion incompleta: edp1096 marca el checkpoint como `runtime_validated: false` y "completed with findings"; fallo una comprobacion (ignoro una instruccion de solo enteros). No hubo nuevo entrenamiento QAD ni calibracion.
- Dependencia de hardware y software: solo funciona con el motor Infernix y, segun la documentacion, con GPU Blackwell; no hay soporte para stacks estandar.
- Licencia: nvidia-open-model-agreement, con las restricciones que impone dicho acuerdo; conviene revisar sus terminos antes de uso comercial.
- Idiomas soportados no disponibles; no se documenta cobertura multilingue.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el modelo base es un MoE abliterated sin datos de benchmarks en esta ficha.
- El repositorio ocupa 77,4 GB y requiere NVMe para la tabla n-grama, lo que condiciona el despliegue en equipos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/wallawalla47/Huihui-Qwen3.8-Flash-Next-abliterated-FP4-Local-Infernix
- Modelo base (edp1096): https://huggingface.co/edp1096/Huihui-Qwen3.8-Flash-Next-abliterated-FP4-Local
- Checkpoint de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-FP4-Local
- Version abliterated v2 GGUF de Huihui: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF
- Volumen PLE n-grama recomendado: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix/blob/main/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix.ngram
- Repositorio del checkpoint NVIDIA empaquetado para Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
