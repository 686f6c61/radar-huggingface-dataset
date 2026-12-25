# WaveCut/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-NInfer-all

## Resumen

Muse Glimmer 1.5 30B Uncensored NVFP4 NInfer-all es un paquete de inferencia en un unico archivo publicado por WaveCut que empaqueta los pesos NVFP4 de Meta Muse Glimmer 1.5 30B, la torre de vision, el drafter DFlash2 de la version original y la edicion de ablation direccional de OpenUncensored, que elimina los rechazos del modelo. El modelo base parte de Muse Glimmer 1.5 30B de Meta, un modelo multimodal de 30.000 millones de parametros con capacidad de entrada de texto e imagen y decodificacion especulativa.

La relevancia de esta publicacion es operativa: reduce a un solo fichero de 17,98 GiB (19,3 GB de repositorio) todo lo necesario para ejecutar inferencia multimodal con cuantizacion NVFP4 en una unica GPU NVIDIA, mediante el motor NInfer-all en su version 2026-12-19.6 o posterior. La conversion preserva los pesos originales de Meta tal como estan almacenados (codigos E2M1, escalas de bloque E4M3 y multiplicador FP32 en las matrices de texto; MXFP8 y NVFP4 en la torre de vision) y anade los vectores de ablation en FP32.

Al tratarse de un artefacto cuantizado y no de un entrenamiento nuevo, la ficha se centra en las caracteristicas de la distribucion: formato propietario del motor NInfer, licencia Apache 2.0 heredada, soporte unicamente en NInfer-all y ausencia de benchmarks publicados por el autor de la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision) con drafter DFlash2 para decodificacion especulativa; no se detalla en la informacion disponible si emplea MoE |
| Parametros totales | 30.000 millones (segun el nombre del modelo y la model card del base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecucion usa `--max-context 8192` |
| Tipos de cuantizacion | NVFP4 (texto y fc1 de vision), MXFP8 (matrices de la torre de vision), BF16 (tensores de vision y convolucion/selector del drafter), FP32 (vectores de ablation) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v4; un unico fichero de 17,98 GiB) |

## Arquitectura y entrenamiento

El paquete no introduce entrenamiento nuevo. Segun la model card, consiste en la conversion NInfer v4 del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, que a su vez es Meta Muse Glimmer 1.5 30B con la ablation direccional de OpenUncensored aplicada en tiempo de ejecucion. Un unico fichero contiene cuatro componentes: el modelo de texto NVFP4 de Meta, la torre de vision, el drafter DFlash2 de la version y el componente de ablation.

La conversion mantiene intactos los bytes de peso: cada matriz de texto conserva sus codigos E2M1, sus escalas de bloque E4M3 y su multiplicador FP32, y los MLP conservan sus escalas de entrada calibradas. La torre de vision mantiene matrices MXFP8 con escalas E8M0, una capa fc1 en NVFP4 y tensores BF16. La tabla de tokens y la cabeza de salida ganan 64 filas a cero hasta llegar a 202.112 entradas. El drafter DFlash2 conserva sus palabras NVFP4 y su convolucion y selector en BF16. El componente de ablation se materializa como un vector unitario v y una fuerza s por capa para atencion y MLP, en FP32; el motor calcula o − s·v·(v·o) sobre la salida de cada sublayer antes de su post norm, replicando la edicion que OpenUncensored aplica en tiempo de ejecucion. Se incluye el tokenizer y la plantilla de chat de la version original.

## Capacidades

- Generacion de texto multimodal: el pipeline declarado es `image-text-to-text`, con entrada de texto e imagen.
- Decodificacion especulativa integrada mediante el drafter DFlash2 incluido en el mismo fichero.
- Modo de razonamiento configurable: la interfaz de NInfer expone `--reasoning-effort` (el ejemplo usa `low`).
- Comportamiento sin rechazos por la ablation direccional aplicada a atencion y MLP en cada capa.
- Plantilla de chat y tokenizer incluidos en el artefacto.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.
- Multilingue: no disponible; la model card no lista idiomas.

## Casos de uso

- Despliegue de inferencia multimodal en una unica GPU: el fichero `.ninfer` agrupa pesos, torre de vision y drafter, por lo que se puede servir un modelo de 30.000 millones con cuantizacion NVFP4 desde un solo volumen de 17,98 GiB sin ensamblar componentes por separado.
- Generacion especulativa de baja latencia: el drafter DFlash2 incluido permite acelerar la decodificacion en el motor NInfer sin descargar un modelo asistente adicional.
- Analisis de imagenes con texto asociado: el pipeline `image-text-to-text` admite tareas de descripcion, extraccion de informacion de capturas o documentos y respuesta a preguntas sobre imagenes, siempre que se configure el motor con una ventana suficiente (el ejemplo parte de 8192 tokens).
- Aplicaciones de investigacion que requieren respuestas sin filtros de rechazo: la ablation elimina las negativas del modelo base, util en estudios de comportamiento, evaluacion de sesgos o generacion creativa sin restricciones; requiere revision legal y etica propia.
- Evaluacion comparativa de cuantizacion: al existir una version hermana sin ablation (Muse-Glimmer-1.5-30B-NVFP4-NInfer-all) con los mismos bytes de peso, sirve para medir el efecto aislado de la ablation sobre calidad y seguridad.
- Integracion en contenedores con CUDA: la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta) permite empaquetar el modelo en pipelines de despliegue reproducibles.
- Ejecucion en GPUs de gama media mediante variantes cuantizadas del mismo modelo: las versiones IQ3_XXS (16 GB), IQ2_S e IQ2_XS (12 GB) cubren escenarios donde el NVFP4 no cabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la conversion de pesos y el procedimiento de ejecucion, pero no aporta puntuaciones de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales, ni comparaciones numericas con la version sin cuantizar.

## Requisitos de hardware

- Tamano del artefacto: 17,98 GiB en un unico fichero `.ninfer` (19,3 GB de repositorio); el ejemplo de la model card indica ejecucion en una unica GPU NVIDIA.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los pesos, el NVFP4 completo exige una GPU con mas de 18 GB libres para pesos, mas la cache KV y los buffers del drafter.
- Variantes para tarjetas menores: IQ3_XXS orientada a GPUs de 16 GB; IQ2_S e IQ2_XS orientadas a GPUs de 12 GB.
- GPUs recomendadas: no se listan modelos concretos; la documentacion menciona CUDA 13.4 como imagen principal y CUDA 12.9 para Pascal y Volta, lo que implica soporte de arquitecturas antiguas con la imagen adecuada.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-19.6 o posterior (binarios para Linux y Windows o imagen Docker); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor | Notas |
|---|---|---|---|---|---|---|
| WaveCut/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-NInfer-all (este) | 30B | No disponible (ejemplo con 8192) | NVFP4 + MXFP8 + BF16 + FP32 | Apache 2.0 | NInfer-all | Incluye ablation direccional |
| WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all | 30B | No disponible | NVFP4 + MXFP8 + BF16 | Apache 2.0 | NInfer-all | Mismos bytes de peso sin ablation |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | No disponible | Pesos originales + `abliteration_edit.safetensors` | No disponible | Multiples | Edicion aplicada en tiempo de ejecucion |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | No disponible | NVFP4 | No disponible | Multiples | Pesos NVFP4 originales de Meta |
| WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-NInfer-all | 30B | No disponible | IQ3_XXS | Apache 2.0 | NInfer-all | Para GPUs de 16 GB |
| WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_S / IQ2_XS-NInfer-all | 30B | No disponible | IQ2_S, IQ2_XS | Apache 2.0 | NInfer-all | Para GPUs de 12 GB |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor: el formato `.ninfer` solo se ejecuta en NInfer-all 2026-12-19.6 o posterior; no hay rutas de despliegue alternativas documentadas.
- Sesgos y alucinacion: la model card no documenta evaluaciones de sesgo ni de alucinacion; al tratarse de un modelo abliterated, la supresion de rechazos puede aumentar la generacion de contenido inapropiado o no verificado.
- La ablation se calcula en FP32 en tiempo de ejecucion sobre la salida de cada sublayer, lo que anade coste computacional frente a la version sin ablation, aunque con los mismos bytes de peso.
- Restricciones legales: la licencia declarada es Apache 2.0, pero la ausencia de filtros de seguridad traslada al operador la responsabilidad sobre el contenido generado y su conformidad con la normativa aplicable.
- Idiomas soportados no documentados: no se puede asumir un rendimiento uniforme fuera del ingles sin evaluacion propia.
- Contexto maximo no documentado: el ejemplo usa 8192 tokens; no se confirma cual es el limite real del modelo base.
- El autor solicita patrocinio para costear las GPU de desarrollo del motor; no afecta a la licencia pero conviene tenerlo en cuenta para la sostenibilidad del proyecto.
- Las 64 filas a cero anadidas a la tabla de tokens y a la cabeza (hasta 202.112) requieren el tokenizer y la plantilla incluidos en el fichero; usar otro tokenizer puede producir resultados incorrectos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-NInfer-all
- Pesos NVFP4 en NInfer v4 (fichero principal): https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-NInfer-all/blob/main/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-ninferall-v4.ninfer
- Modelo base sin cuantizar con ablation: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Pesos NVFP4 originales de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter original DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version hermana sin ablation en NInfer v4: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all
- Variante IQ3_XXS (16 GB): https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-NInfer-all
- Variante IQ2_S (12 GB): https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_S-NInfer-all
- Variante IQ2_XS (12 GB): https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS-NInfer-all
- Motor NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release concreta 2026-12-19.6: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-19.6
- Guia de Muse Glimmer (texto, imagenes, video, drafting y formatos KV): https://iamwavecut.github.io/ninfer-all/docs/muse-glimmer.html
- Contacto del autor para patrocinio: https://selit.ski/#contact
