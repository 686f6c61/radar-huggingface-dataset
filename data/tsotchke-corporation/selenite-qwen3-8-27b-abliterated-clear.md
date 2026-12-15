# Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Clear

## Resumen

Selenite-Qwen3.8-27B-Abliterated-Clear es un checkpoint de la serie Selenite publicado por Tsotchke Corporation que empaqueta, mediante el códec GeoRefine Context v2 (BCTX/PPCX), una copia comprimida sin pérdida del modelo huihui-ai/Huihui-Qwen3.8-27B-abliterated, a su vez derivado de Qwen/Qwen3.8-27B. No es un modelo nuevo: es un contenedor reversible que reduce el almacenamiento de 55,586 GB a 36,320 GB (ratio 1,530448x) y permite reconstruir tensor a tensor el BF16 original, incluidas las componentes de texto, torre de visión y multi-token prediction (MTP).

El interés práctico está en la distribución: mantiene el modelo multimodal image-text-to-text con licencia Apache 2.0 y capacidades de razonamiento, código y uso agéntico del Qwen3.8-27B, pero con una huella en disco un 35 % menor y verificación criptográfica de integridad. La contrapartida es operativa: los pesos no están en safetensors densos, sino en frames BCTX/PPCX, por lo que transformers, vLLM, llama.cpp o MLX no pueden cargarlos directamente sin ejecutar antes el decodificador de referencia.

El checkpoint se publicó el 1 de noviembre de 2026 y se actualizó el 15 de diciembre de 2026; cuenta con 47 descargas y 1 like en Hugging Face. La model card advierte de que las mediciones de memoria, latencia y servicio acelerado para el modelo padre siguen pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión) con componente MTP; arquitectura Qwen3.8-27B heredada del padre |
| Parametros totales | 27B (según el nombre del modelo; no se detalla desglose por componente) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 sin cuantización (restauración bit-exact); empaquetado con códec GeoRefine Context v2 (BCTX/PPCX) |
| Idiomas soportados | inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `bitexact-predictive-context-package-v1` (frames BCTX + PPCX); tras restaurar, safetensors BF16 |
| Tamaño del repositorio | 36,3 GB (paquete comprimido); 55,586 GB restaurado |
| Pipeline | image-text-to-text |
| Librería declarada | transformers |
| Modelo base | huihui-ai/Huihui-Qwen3.8-27B-abliterated (revisión 739e3c5b89849f6c238ce1e5b70008612ae42cdd) y Qwen/Qwen3.8-27B |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer multimodal de 27.000 millones de parámetros con torre de visión y un componente de multi-token prediction (MTP), según los componentes retenidos que cita la model card. Sobre esa base, huihui-ai publicó una variante "abliterated" que elimina o atenúa las direcciones de rechazo en los pesos; el autor del paquete no documenta el procedimiento de abliteración, solo lo hereda del padre.

Tsotchke Corporation no ha entrenado ni ajustado el modelo: su aportación es el códec GeoRefine Context v2, un esquema de compresión predictiva con contexto de referencia que combina frames BCTX y frames predictivos PPCX. La restauración es bit-exact: cada tensor BF16, cada shard safetensors reconstruido y su hash se verifican, con cero cuantización, cero poda y cero modificación de pesos. No hay datos sobre tokens de entrenamiento, composición del dataset ni si el padre usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento, según las etiquetas del modelo (reasoning, conversational).
- Generación de código y tareas de programación (tag coding).
- Flujos agénticos y razonamiento multi-paso (tag agentic).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text, tag vision).
- Componente de multi-token prediction (MTP) retenido del padre.
- Multilingüe con foco en inglés y chino.
- Variante abliterated: el publicador upstream la describe como tal, pero la model card aclara que no se ha establecido ninguna garantía universal de ausencia de rechazos.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Archivo y distribución de checkpoints en entornos con ancho de banda limitado: el paquete de 36,3 GB sustituye al padre de 55,586 GB con ratio 1,530448x y verificación bit-exact, útil para espejos internos o réplicas de laboratorio.
- Auditoría de integridad de pesos: el decodificador verifica el hash de cada tensor y de cada shard safetensors reconstruido, lo que permite certificar que un modelo servido en producción coincide exactamente con la revisión fijada del padre.
- Reproducibilidad de experimentos: al restaurar el BF16 exacto se elimina la deriva numérica que introducen las cuantizaciones, adecuado para comparativas de evaluación entre revisiones del mismo modelo.
- Evaluación multimodal en investigación: tras restaurar, el checkpoint se carga con la arquitectura Transformers del padre y su plantilla de chat original, sirviendo para tareas de imagen-texto con el modelo Qwen3.8-27B abliterated.
- Generación de código y asistentes de desarrollo: las etiquetas coding y agentic del padre apuntan a integración en asistentes de programación, siempre que el equipo acepte el coste de restauración previo.
- Despliegue en clústeres con almacenamiento compartido: reducir 19,266 GB por réplica libera espacio en NFS o en registros de modelos internos cuando se sirven varias copias del mismo checkpoint.
- Base para las otras tiers de la serie: el paquete Clear sirve como referencia bit-exact frente a las variantes Facet (20,944 GB, 2,6124x) y Focal, permitiendo validar que las versiones más agresivas no degradan el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de almacenamiento y fidelidad de restauración:

| Medición | Valor |
|---|---|
| Checkpoint padre fijado | 55.586.059.962 bytes (55,586 GB) |
| Paquete comprimido completo | 36.320.115.845 bytes (36,320 GB) |
| Ratio de compresión | 1,530448x (mínimo verificado 1,53x) |
| Fidelidad de restauración | BF16 bit-exact, hashes de tensor y shard verificados |
| Modalidades retenidas | Texto, visión y MTP |

## Requisitos de hardware

- VRAM para inferencia en BF16: no disponible en la información proporcionada; por el tamaño del padre (55,586 GB de pesos) el despliegue en BF16 excede con holgura cualquier GPU de consumo.
- Almacenamiento durante la restauración: se necesitan simultáneamente 36,3 GB para el paquete comprimido y 55,6 GB para el BF16 restaurado, es decir, alrededor de 92 GB libres en el destino.
- Dependencias del decodificador: Python 3.10 o superior, NumPy y un compilador C++17; la model card solo documenta el decodificador de referencia para Linux.
- GPUs recomendadas: no disponible. No hay mediciones de servicio para este padre; la model card indica que las mediciones de memoria, latencia y servicio acelerado están pendientes.
- Opciones de despliegue: los tags mencionan vLLM, MLX y llama-cpp, pero solo son aplicables tras restaurar el checkpoint a safetensors BF16; `transformers.from_pretrained` no puede cargar el paquete comprimido directamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamaño en disco | Licencia | Notas |
|---|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Abliterated-Clear | 27B | no disponible | BCTX/PPCX (restaura a safetensors BF16) | 36,320 GB | Apache 2.0 | Compresión bit-exact 1,53x del padre abliterated |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B | no disponible | safetensors BF16 | 55,586 GB | Apache 2.0 | Padre directo, carga estándar con transformers |
| Qwen/Qwen3.8-27B | 27B | no disponible | safetensors | no disponible | Apache 2.0 | Modelo base original, sin abliteración |
| Selenite-Qwen3.8-27B-Facet | 27B | no disponible | `.glcu` (BW16) | 20,944 GB | Apache 2.0 | Misma serie, compresión 2,6124x, 63 de 63 tensores certificados SAE |

## Limitaciones y advertencias

- No es un modelo entrenado ni ajustado por Tsotchke Corporation: cualquier comportamiento, sesgo o capacidad proviene del padre huihui-ai/Huihui-Qwen3.8-27B-abliterated y, en última instancia, de Qwen/Qwen3.8-27B.
- La abliteración del padre puede degradar la calidad en tareas que dependen de rechazos calibrados; la model card no ofrece garantía de ausencia de rechazos ni evaluación de seguridad.
- Riesgo de alucinación: no evaluado en la información disponible; no hay benchmarks publicados para este paquete.
- El paquete no se puede cargar con `transformers.from_pretrained`, vLLM, llama.cpp ni MLX sin ejecutar antes el decodificador de referencia y restaurar el BF16 completo.
- El decodificador documentado es para Linux con Python 3.10+, NumPy y C++17; no se documentan alternativas para Windows o macOS.
- Requiere unos 92 GB de disco libres durante la restauración (paquete más padre restaurado) y un directorio de destino nuevo.
- No hay mediciones de VRAM, latencia ni throughput para el modelo padre; no se puede planificar capacidad de servicio con los datos publicados.
- El contexto máximo y el soporte real de tool calling o modo thinking no están documentados en la información disponible.
- Licencia Apache 2.0 heredada: permite uso comercial, pero conviene revisar los términos y avisos retenidos en `model-assets.tar.xz` dentro de `package/`.
- El repositorio tiene muy poca tracción (47 descargas, 1 like) y una fecha de actualización reciente; no hay evidencia comunitaria de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Clear
- Repositorio del códec GeoRefine: https://github.com/Tsotchke-Corporation/GeoRefine
- Variante Clear sin abliteración: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Clear
- Variante Facet: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Facet
- Modelo padre abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
