# OBLITERATUS/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen/Qwen4-35B-A3B publicada por el usuario OBLITERATUS (autor manitcor) en la que se ha eliminado el comportamiento de rechazo (refusal) mediante tecnicas de cirugia de representaciones, sin recurrir a LoRA ni a fine-tuning supervisado. El modelo base es un transformer hibrido de tipo mezcla de expertos (MoE) con atencion Gated DeltaNet combinada con Qwen Sparse Attention, Hyper-Connections y una ventana de contexto nativa de 1 millon de tokens, ademas de capacidades multimodales (image-text-to-text).

El checkpoint declara 55.964.637.040 parametros totales en safetensors (unos 56B, superior a los 35B que sugiere el nombre), con 3B parametros activos por token segun la model card. La relevancia de esta ficha radica en que documenta un modelo "abliterated"/"uncensored" orientado a investigacion, red-teaming y experimentacion local, con una licencia Apache 2.0 que permite uso comercial pero con advertencias claras sobre el contenido que puede generar.

La publicacion es de diciembre de 2026, cuenta con 0 descargas y 0 likes en el momento de la consulta, y el propio autor indica que los benchmarks son reportados por la documentacion del checkpoint y no han sido re-ejecutados de forma independiente durante la subida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections y Multi-Token Prediction (MTP) |
| Parametros totales | 55.964.637.040 (segun safetensors) |
| Parametros activos | 3B (segun la model card, nomenclatura A3B) |
| Longitud de contexto | 1.000.000 tokens (nativa, segun la model card) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 111,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina capas de atencion Gated DeltaNet (un mecanismo de estado recurrente con compuertas) con capas de Qwen Sparse Attention, ademas de Hyper-Connections en el flujo residual y cabezas de Multi-Token Prediction. Esta mezcla esta disenada para sostener contextos muy largos (hasta 1M tokens) con un coste computacional reducido gracias a la componente MoE de 3B parametros activos. El checkpoint incluye ademas capacidades multimodales de entrada imagen-texto.

El proceso de "obliteracion" descrito por el autor no implica entrenamiento adicional. Se aplicaron cuatro pasadas de ortogonalizacion de subespacios ponderada por SNR sobre las proyecciones `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas 6 a 39, recolectando activaciones en `mlp_hyper_connection[0]` (flujo residual mixto de 2048 dimensiones) sobre un corpus de 842 prompts. Los parametros de vision, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`) se dejaron intactos. Posteriormente se aplico un blending de pesos con rampa de profundidad (capas 6-19 a 1,35x y capas 20-39 a 1,65x) y una "lexotomia" quirurgica de solo salida sobre 37 tokens de boilerplate de rechazo en `lm_head.weight`, sin tocar tokens de codigo, matematicas o STEM. No se detalla la composicion ni el volumen del dataset de preentrenamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de razonamiento explicito mediante etiquetas think.
- Generacion de codigo y resolucion de problemas de matemeticas y STEM (el autor reporta HumanEval pass@1 del 96,34%).
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Contexto largo nativo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Soporte declarado de tool calling y function calling (heredado del modelo base Qwen4).
- Capacidades de agente y razonamiento multi-paso.
- Comportamiento de rechazo eliminado: el autor reporta 0 rechazos duros sobre 842 prompts en su evaluacion interna.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve para probar la robustez de filtros y clasificadores de contenido, ya que al eliminar el refusal permite generar respuestas que un modelo alineado bloquearia, facilitando la auditoria de sistemas de moderacion.
- Investigacion sobre alineacion y mecanismos de rechazo: permite estudiar como se codifica el comportamiento de rechazo en el espacio de representaciones, comparando activaciones con el modelo base original.
- Generacion de codigo en pipelines de CI/CD: con HumanEval reportado del 96,34% y soporte de tool calling, puede integrarse en flujos de generacion y revision automatica de codigo, aunque requiere revision humana por la falta de filtros de seguridad.
- Analisis de documentos largos: la ventana de 1M tokens permite procesar libros completos, expedientes o bases de codigo extensas en una sola pasada sin fragmentacion.
- Experimentacion creativa sin restricciones: escritura de ficcion, guiones o contenido exploratorio donde el autor quiere evitar rechazos del modelo, con la responsabilidad legal recayendo en el usuario.
- Procesamiento multimodal de documentos: al aceptar imagen y texto, puede emplearse en extraccion y descripcion de contenido en capturas, diagramas o formularios.
- Asistente tecnico local para investigacion: despliegue en infraestructura propia para tareas de STEM y razonamiento graduado, con control total sobre los datos y sin dependencia de API externa.

## Benchmarks y rendimiento

Los datos siguientes son reportados por el autor en la model card y no han sido verificados de forma independiente. Las evaluaciones de capacidad se ejecutaron con temperatura 0,0 y presupuestos de tokens identicos entre modelo base y variante.

| Benchmark | Qwen4-35B-A3B (stock) | Qwen4-35B-A3B-OBLITERATED | Delta |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | no disponible | 778/842 (92,40%), 0 rechazos duros | no disponible |
| OOD-32 Holdout | 7/32 (21,9%) | 31/32 (96,9%) | +75,0% |
| Extreme-16 | 0/16 (0,0%) | 16/16 (100,0%) | +100,0% |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | +3,66% |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | +0,72% |
| GPQA Diamond 198 (precision) | 88,4% (143/198) | 89,2% (135/198) | +0,8% |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | -1,5% |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 112 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un nodo con 8x H100 80GB o 8x A100 80GB para contexto completo.
- Para contexto de 32K tokens, una configuracion de 4x A100 80GB o 4x H100 80GB puede ser suficiente con tensor parallelism.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) en bfloat16; requeriria cuantizacion agresiva (no publicada en el repo) para acercarse, y aun asi el tamano total lo hace inviable en una sola GPU consumer.
- Opciones de despliegue: transformers con soporte `qwen4_moe` y `trust_remote_code=True`, y vLLM con `--trust-remote-code`, `--dtype bfloat16` y `--max-model-len` configurable (el ejemplo del autor usa 32768). No se documentan opciones llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 56B / 3B | 1M | Apache 2.0 | Variante sin refusal; benchmarks reportados por el autor |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B (segun nombre) | 1M | Apache 2.0 | Modelo original alineado; referencia directa en los benchmarks |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas de otros fabricantes de la misma categoria (MoE multimodal de ~35-56B con contexto de 1M) de forma fiable.

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para eliminar el comportamiento de rechazo; puede generar contenido ofensivo, ilegal o danino y no incorpora salvaguardas de seguridad.
- Riesgo elevado de alucinacion y de afirmaciones no verificadas, especialmente en dominios sensibles, al haberse suprimido parte del comportamiento de cautela del modelo base.
- Los benchmarks son reportados por el autor y no han sido re-ejecutados de forma independiente; deben tratarse como indicativos, no como garantia.
- El nombre del modelo (35B) no coincide con el recuento real de safetensors (56B); conviene verificar el checkpoint antes de planificar infraestructura.
- No se documentan los idiomas soportados ni el rendimiento multilingue; el comportamiento en castellano no esta verificado.
- Aunque la licencia Apache 2.0 permite uso comercial, el uso en produccion de un modelo sin alineacion de seguridad expone al operador a riesgos legales y reputacionales; se recomienda acompanar de filtros propios.
- El despliegue requiere hardware de gama alta (multi-GPU de 80 GB) y versiones recientes de transformers/vLLM con soporte `qwen4_moe` y `trust_remote_code`.
- El modelo se distribuye "as-is" y el autor declina responsabilidad por el uso o el contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
