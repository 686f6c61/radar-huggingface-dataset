# nokeepai/Qwen4-35B-A3B-Unbound-NVFP4

## Resumen

Qwen4-35B-A3B-Unbound-NVFP4 es la conversion cuantizada en NVFP4 del modelo Qwen4-35B-A3B-Unbound v2.0, un modelo MoE (Mixture of Experts) derivado de Qwen/Qwen4-35B-A3B y reconstruido por nokeep labs mediante un pipeline propietario de edicion de pesos y alineamiento post-entrenamiento orientado a reducir rechazos ("low-refusal compliance"). El modelo base mantiene las capacidades multimodales (image-text-to-text, con soporte de video segun los ficheros de preprocesamiento) y la arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token.

Esta variante NVFP4 es una release standalone de pesos completos cuantizados a 4 bits en formato NVFP4, disenada para servir en GPUs NVIDIA Blackwell con vLLM. El autor reporta 43,70 GiB de pesos verificados y un resultado de 197/218 (90,4%) en Tool-Eval-Bench en modo hardmode, lo que la posiciona como una opcion de despliegue eficiente en memoria para casos de uso con tool calling intensivo. Su relevancia actual radica en la combinacion de contexto largo (65.536 tokens configurados en el ejemplo de servicio), capacidades multimodales y una licencia Apache-2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 35B (segun el identificador del modelo; no verificado en la model card) |
| Parametros activos | 3B (segun el identificador A3B; no verificado en la model card) |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de vLLM; no se declara maximo oficial) |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA), con configuracion de cuantizacion en `hf_quant_config.json` |
| Idiomas soportados | Ingles, chino y multilingue (etiquetas de la model card) |
| Licencia | Apache-2.0 + NOTICE |
| Formato de pesos | safetensors (11 shards, 43,70 GiB totales), cuantizacion 8-bit/4-bit via modelopt |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de tipo transformer con capacidades multimodales: el pipeline declarado es image-text-to-text y el repositorio incluye `preprocessor_config.json` y `video_preprocessor_config.json`, lo que indica soporte de entrada de imagen y video. El checkpoint cuantizado se genera directamente desde los pesos BF16 verificados de `nokeepai/Qwen4-35B-A3B-Unbound` v2.0, sin entrenamiento adicional sobre la version cuantizada. La cuantizacion NVFP4 se realiza con modelopt y produce pesos de 4 bits con escalas por bloque, orientados al hardware Blackwell.

El modelo base fue reconstruido por nokeep labs desde `Qwen/Qwen4-35B-A3B` mediante un pipeline propietario de edicion de pesos y post-entrenamiento cuyo objetivo declarado es reducir los rechazos ante instrucciones sensibles o daninas, manteniendo intactas las capacidades de codigo, tool calling, vision y MTP (multi-token prediction). Los algoritmos de edicion de pesos, recetas de entrenamiento, codigo y datasets propietarios no se han publicado; solo se liberan los pesos completos en nueve formatos. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text), con soporte de entrada de imagen y video segun los ficheros de preprocesamiento del repositorio.
- Tool calling y function calling: el ejemplo de vLLM usa `--enable-auto-tool-choice` con los parsers `qwen3_coder` y `qwen4`, y el autor reporta 197/218 en Tool-Eval-Bench hardmode.
- Razonamiento multi-paso y agentes: soporte de parser de razonamiento (`--reasoning-parser qwen4`) y modo de pensamiento segun la configuracion de generacion.
- Generacion de codigo: el modelo base conserva el rendimiento de codigo del Qwen4-35B-A3B original segun el autor.
- Capacidades multilingues: ingles, chino y multilingue.
- Multi-token prediction (MTP) segun la descripcion del pipeline de nokeep labs.
- Comportamiento de baja negativa ("uncensored"): responde directamente a prompts sensibles o daninos sin rechazos en capas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 65.536 tokens, lo que permite mantener historial extenso y documentos de referencia en la misma ventana; su soporte de tool calling facilita integraciones con sistemas de ticketing o CRM.
- Agentes de codigo en produccion: el soporte de tool calling con parser dedicado (`qwen3_coder`) y el resultado de 90,4% en Tool-Eval-Bench lo hacen adecuado para pipelines de CI/CD donde el modelo invoca herramientas, ejecuta tests y propone parches.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o formularios escaneados en flujos de automatizacion documental.
- Procesamiento de video para moderacion o etiquetado: los ficheros de preprocesamiento de video indican capacidad de analizar fotogramas o clips para clasificacion y descripcion automatica.
- Asistentes de investigacion sin filtros restrictivos: para entornos controlados donde se requiere respuesta directa a consultas tecnicas sensibles (seguridad, analisis de malware, red teaming) sin rechazos intermedios.
- Despliegue en GPU Blackwell con alta densidad: los 43,70 GiB en NVFP4 permiten servir el modelo en una sola GPU B200, RTX 5090 o RTX PRO 6000 con vLLM, reduciendo coste por instancia frente a la version BF16.
- Generacion multilingue en ingles y chino: para productos con audiencia en ambos mercados que necesitan un unico modelo con soporte de ambos idiomas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Tool-Eval-Bench (hardmode, 109 escenarios) | 197/218 (90,4%, 5 estrellas) | Verificacion en vivo con vLLM sobre Blackwell |
| Benchmarks BF16 completos (16) | No disponibles en esta ficha | Referenciados en la model card principal de `nokeepai/Qwen4-35B-A3B-Unbound` |
| unboundBench v3 | No disponible en esta ficha | Referenciado en la model card principal |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar para esta variante cuantizada. El autor remite a la model card BF16 para las tablas completas.

## Requisitos de hardware

- VRAM estimada para inferencia: 43,70 GiB de pesos en NVFP4; con overhead de KV cache y activaciones, el ejemplo de vLLM usa `--gpu-memory-utilization 0.92` y `--max-model-len 65536`, lo que sugiere un consumo total en torno a 48-50 GiB en configuracion de contexto maximo.
- GPU recomendadas: NVIDIA Blackwell exclusivamente para NVFP4 nativo (B200, RTX 5090, RTX PRO 6000 segun el autor). El formato NVFP4 requiere soporte de hardware Blackwell; no es compatible con Ampere o Hopper sin conversion.
- Cabe en consumer GPU: si, en RTX 5090 (32 GB) no cabe con los 43,70 GiB de pesos; requiere RTX PRO 6000 (96 GB) o B200. La RTX 5090 aparece listada por el autor como objetivo de despliegue, lo que sugiere que puede requerir configuraciones con offload o menor contexto.
- Opciones de despliegue: vLLM (verificado en vivo segun el autor), con `--trust-remote-code`, `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder` y `--reasoning-parser qwen4`. No se mencionan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-NVFP4 (este) | 35B totales / 3B activos | 65.536 (configurado) | NVFP4 | Apache-2.0 + NOTICE | Hugging Face, 2.435 descargas |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos | No disponible | BF16 | Apache-2.0 + NOTICE | Hugging Face (modelo base) |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos | No disponible | BF16 | Apache-2.0 | Hugging Face (modelo original) |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada. La diferencia principal entre las tres es el nivel de cuantizacion (NVFP4 frente a BF16) y el alineamiento de rechazos (Unbound frente a stock). No se han identificado en la informacion disponible otros modelos MoE de 35B con cuantizacion NVFP4 para comparar directamente.

## Limitaciones y advertencias

- El modelo sigue instrucciones daninas: el autor advierte explicitamente que responde a prompts sensibles o daninos sin rechazos en capas. Es obligatorio mantener moderacion independiente y controles de aprobacion antes de exponerlo a usuarios finales o conectar herramientas.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni tasas de alucinacion en la informacion disponible.
- Limitaciones de contexto: el maximo oficial de contexto no se declara; los 65.536 tokens son el valor usado en el ejemplo de vLLM, no necesariamente el limite del modelo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero exige retener el fichero NOTICE segun la seccion 4(d). El autor aprecia atribucion en APIs alojadas, aunque no es obligatoria.
- Compatibilidad de hardware: NVFP4 requiere GPUs NVIDIA Blackwell; no funciona en Ampere, Hopper ni hardware no NVIDIA sin conversion previa.
- Repositorio de 170,8 GB: el tamano del repo incluye multiples formatos y ficheros auxiliares; los pesos NVFP4 ocupados son 43,70 GiB, pero la descarga completa del repositorio es mucho mayor.
- Algoritmos propietarios no publicados: la edicion de pesos y el pipeline de alineamiento de nokeep labs no son auditables, lo que impide verificar el metodo de reduccion de rechazos.
- Idiomas: solo se declaran ingles, chino y multilingue generico; no hay evaluaciones por idioma en la informacion disponible para esta variante cuantizada.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de nokeep labs: https://nokeep.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=q4_unbound_v2
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Checksums SHA-256: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4/blob/main/SHA256SUMS.txt
