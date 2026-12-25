# nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit

## Resumen

Qwen4-35B-A3B-Unbound-MLX-6bit es una cuantizacion en 6 bits para Apple MLX de Qwen4-35B-A3B-Unbound v2.0, un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) derivado del Qwen4-35B-A3B original de Qwen y reconstruido por nokeep labs mediante un pipeline propietario de edicion de pesos y alineamiento post-entrenamiento. El modelo conserva el procesador multimodal `Qwen4Processor`, por lo que acepta entradas de imagen y texto, y se distribuye como conversion autonoma de pesos completos a partir de los pesos BF16 verificados de la version base.

La variante MLX-6bit ocupa 43,56 GiB repartidos en 26 ficheros verificados (nueve shards de safetensors mas un fichero `model-mtp.safetensors` de prediccion multi-token) y esta pensada para Macs con 64 GB o mas de memoria unificada, ejecutandose con `mlx-vlm`. Su rasgo diferencial frente al modelo original es la reduccion deliberada de rechazos: segun la model card, sigue instrucciones sensibles o daninas sin capas de negativa, lo que la propia ficha advierte como un riesgo que exige moderacion independiente.

El modelo es relevante ahora porque permite desplegar localmente en Apple Silicon un MoE de 35B parametros totales con 3B activos, capacidades de vision y decodificacion especulativa (MTP), sin depender de CUDA ni de APIs externas. La licencia Apache 2.0 con fichero NOTICE permite uso comercial, redistribucion y servicios alojados con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (family `qwen4_moe`), multimodal image-text-to-text, con cabeza MTP |
| Parametros totales | 35B (segun nomenclatura del modelo; recuento no verificado en la informacion disponible) |
| Parametros activos | 3B (segun nomenclatura A3B; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (unica variante en este repositorio; 43,56 GiB) |
| Idiomas soportados | en, zh, multilingual (tags); pruebas en vivo en ingles, aleman y ruso |
| Licencia | Apache 2.0 + NOTICE (Apache-2.0 §4(d)) |
| Formato de pesos | safetensors (MLX, 9 shards + `model-mtp.safetensors`), tokenizer JSON y plantilla Jinja |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un transformer MoE con atencion multimodal y una cabeza auxiliar de prediccion multi-token (`model-mtp.safetensors`, 678,4 MiB) que habilita decodificacion especulativa en tiempo de inferencia. Nokeep labs no ha publicado los detalles internos de su pipeline: la model card afirma que la reconstruccion se hizo "limpiamente" desde los pesos originales mediante edicion de pesos y alineamiento post-entrenamiento propietarios, con el objetivo de reducir rechazos manteniendo intactas las capacidades de codigo, uso de herramientas, vision y MTP. No se especifican numero de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF, DPO u otra tecnica de optimizacion preferencial.

La cuantizacion MLX-6bit es una conversion directa desde BF16 sin reentrenamiento adicional, con verificacion de SHA-256 por fichero (listada en `SHA256SUMS.txt`) y pruebas en vivo con `mlx-vlm` en tres sondas (ingles, aleman y ruso) que confirmaron que el procesador multimodal sigue operativo. No se documentan innovaciones de atencion lineal ni cambios estructurales respecto al modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Jinja.
- Comprension de imagen y texto (pipeline `image-text-to-text`); el repositorio incluye `preprocessor_config.json` y `video_preprocessor_config.json`, lo que sugiere soporte de video, aunque no se detalla su alcance.
- Capacidades de codigo y uso de herramientas segun la model card ("intact coding/tool/vision/MTP performance"), sin benchmarks publicados en esta ficha.
- Decodificacion especulativa mediante la cabeza MTP incluida en el repositorio.
- Multilingue: ingles y chino como idiomas declarados, con sondas de generacion verificadas en aleman y ruso.
- Comportamiento de baja negativa ("uncensored"): responde a instrucciones sensibles o daninas sin capas de rechazo, segun advertencia explicita del autor.

## Casos de uso

- Asistencia conversacional local en macOS: el modelo se ejecuta con `mlx-vlm` en Macs de 64 GB o mas, gestionando dialogos multi-turno sin enviar datos a la nube ni requerir GPU NVIDIA.
- Analisis de imagenes en escritorio: el procesador multimodal intacto permite describir capturas, extraer texto de imagenes o razonar sobre diagramas dentro de un flujo local en Apple Silicon.
- Investigacion sobre seguridad y comportamiento de modelos: la ausencia deliberada de capas de rechazo lo convierte en una herramienta para estudiar cumplimiento de instrucciones daninas y calibrar sistemas de moderacion externos.
- Prototipado de agentes con herramientas: la preservacion de tool calling y la cabeza MTP permiten validar flujos multi-paso y decodificacion especulativa en entornos de desarrollo con memoria unificada.
- Generacion de codigo en equipos de desarrollo: al activar solo 3B parametros por token, el coste por inferencia es inferior al de un modelo denso de 35B, adecuado para autocompletado y explicacion de codigo en local.
- Redaccion y traduccion multilingue: soporte de ingles, chino y otros idiomas (verificado en aleman y ruso) para tareas de reescritura y traduccion en entornos sin conexion.
- Servicios alojados de terceros: la licencia Apache 2.0 con NOTICE permite ofrecer el modelo como API, siempre que se retenga el aviso y, de forma recomendada, se atribuya a nokeep.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta variante MLX-6bit. La model card remite al repositorio BF16 principal (`nokeepai/Qwen4-35B-A3B-Unbound`) para 16 benchmarks emparejados, tablas de chat en 10 idiomas y el desglose por categoria de `unboundBench v3`; ninguno de esos valores se reproduce en la informacion proporcionada. Si hay un dato positivo verificable: la prueba en vivo con `mlx-vlm` supero 3 de 3 sondas (ingles, aleman y ruso).

## Requisitos de hardware

- Almacenamiento: 43,56 GiB de pesos verificados (el repositorio ocupa 223,5 GB por incluir tambien ficheros complementarios y versiones auxiliares), mas espacio para tokenizer y plantillas.
- Memoria para inferencia: Apple Silicon con 64 GB o mas de memoria unificada, segun la model card; no se publica la huella exacta en tiempo de ejecucion ni la latencia medida.
- GPU compatibles: exclusivamente Apple Silicon via MLX (`mlx-vlm`). No hay soporte documentado para CUDA, ROCm ni CPU x86.
- Encaje en GPU de consumo: no aplica al ecosistema NVIDIA; en Macs, los modelos con 64 GB o mas de memoria unificada (por ejemplo, configuraciones de Mac Studio o MacBook Pro de gama alta) son el minimo indicado por el autor.
- Despliegue: `mlx-vlm` es el runtime verificado (comando `python -m mlx_vlm.generate`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. La cabeza MTP incluida puede acelerar la decodificacion especulativa, pero el autor no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit | 35B totales, 3B activos | no disponible | no disponible (benchmarks en el repo BF16) | Apache 2.0 + NOTICE | MLX 6-bit, 43,56 GiB, Apple Silicon |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35B totales, 3B activos | no disponible | 16 benchmarks en la model card BF16 | Apache 2.0 + NOTICE | safetensors BF16, requiere mas memoria |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, 3B activos | no disponible | no disponible | no disponible en esta busqueda | no disponible en esta ficha |

La comparativa detallada con modelos de categorias equivalentes no esta disponible en la informacion proporcionada. La diferencia documentada frente al BF16 base es exclusivamente el formato y el tamano (43,56 GiB cuantizados) y la verificacion en vivo con `mlx-vlm`; frente al Qwen4 original no se publica comparativa en esta ficha.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo sigue instrucciones daninas y responde a prompts sensibles sin negativas escalonadas; es obligatorio mantener moderacion y controles de aprobacion independientes antes de exponerlo a usuarios finales o conectarle herramientas.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fidelidad; el comportamiento "uncensored" puede reducir las cautelas verbales del modelo en contextos ambiguos.
- No hay datos sobre longitud de contexto, sesgos conocidos ni evaluaciones de seguridad publicadas en esta informacion.
- La cuantizacion de 6 bits puede degradar tareas sensibles a precision numerica (matematicas, codigo); no se documenta la perdida frente al BF16.
- Licencia Apache 2.0 con NOTICE: el uso comercial esta permitido, pero debe retenerse el fichero NOTICE (§4(d)); la atribucion a nokeep para APIs alojadas es una recomendacion, no una obligacion.
- El modelo solo es ejecutable en Apple Silicon con MLX; no hay soporte de otras plataformas en esta variante.
- Repositorio de 223,5 GB: la descarga del directorio completo puede ser inviable en muchos entornos, conviene descargar unicamente los ficheros de la revision `v2.0`.
- El recuento de parametros de 35B/3B no esta verificado y no debe inferirse de el el tamano de pesos ni la VRAM sin medir el modelo.
- Se recomienda verificar integridad con `SHA256SUMS.txt` tras la descarga, dado que se distribuye sin codigo de entrenamiento ni auditoria independiente del pipeline de edicion de pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio de nokeep labs: https://nokeep.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=q4_unbound_v2
- API de nokeep (referencia en la model card): https://nokeep.ai/qwen4-35b-private-uncensored-api?ref=hf-qwen4
- Checksums del repositorio: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit/blob/main/SHA256SUMS.txt
- No se han encontrado papers, blogs ni repositorios adicionales en la informacion disponible.
