# Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-Context-abliterated

## Resumen

Selenite-Qwen3.8-27B-Abliterated-Clear (publicado originalmente como Qwen3.8-27B-GeoRefine-Context-abliterated) es un checkpoint de la serie Selenite desarrollado por Tsotchke Corporation. No se trata de un modelo entrenado desde cero, sino de un empaquetado con compresion sin perdida y bit-exacta del checkpoint BF16 de huihui-ai/Huihui-Qwen3.8-27B-abliterated, que a su vez deriva del Qwen3.8-27B de Alibaba. El modelo conserva intactas las capacidades del padre: texto, torre de vision y componentes de prediccion multi-token (MTP), con arquitectura transformer multimodal del linaje Qwen3.5.

La relevancia de esta publicacion es fundamentalmente de infraestructura: demuestra un contenedor reversible (BCTX + PPCX, codec GeoRefine Context v2) que reduce el almacenamiento del checkpoint de 55,586 GB a 36,320 GB (ratio 1,530448x) sin cuantizacion, sin poda y sin modificar un solo peso. Cada tensor BF16 se recupera bit a bit tras la restauracion. Es, por tanto, una pieza util para distribucion y versionado de pesos, no una mejora de capacidad del modelo.

El modelo base es de tipo abliterated (se han eliminado direcciones de rechazo del espacio de activaciones), lo que afecta a su comportamiento en seguridad. La licencia es Apache 2.0, heredada del padre. El repositorio tiene un uso muy reducido (42 descargas, 1 like) y fue creado el 1 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (linaje Qwen3.5), con torre de vision y prediccion multi-token (MTP) |
| Parametros totales | 27B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 bit-exacto en el checkpoint restaurado; el paquete usa compresion sin perdida BCTX/PPCX (no es cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `bitexact-predictive-context-package-v1` (frames BCTX y PPCX); tras restaurar, safetensors BF16 |
| Tamano del repositorio | 36,3 GB (paquete comprimido); 55,586 GB restaurado |
| Pipeline | image-text-to-text |
| Libreria | transformers (solo tras restaurar a safetensors) |

## Arquitectura y entrenamiento

El checkpoint no introduce entrenamiento nuevo: es una transformacion de almacenamiento del padre huihui-ai/Huihui-Qwen3.8-27B-abliterated (revision 739e3c5b89849f6c238ce1e5b70008612ae42cdd), que a su vez es una variante abliterated del Qwen3.8-27B. La arquitectura subyacente es un transformer multimodal con torre de vision y cabezas de prediccion multi-token, orientado a tareas image-text-to-text. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La innovacion tecnica de esta publicacion es el codec GeoRefine Context v2 (GLC v2), que combina frames BCTX (contexto) con frames predictivos PPCX condicionados por referencia. El resultado es un contenedor reversible que restaura cada tensor BF16 del padre con verificacion de hash por tensor y por shard de safetensors. El paquete incluye metadatos, codigo fuente del decodificador, licencias y evidencia de release. La restauracion requiere Python 3.10 o superior, NumPy y un compilador C++17, y no puede cargarse directamente con `transformers.from_pretrained` sin restaurar antes.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del linaje Qwen3.8-27B.
- Procesamiento multimodal image-text-to-text: la torre de vision se conserva integra en el paquete.
- Prediccion multi-token (MTP), util para decodificacion especulativa y aceleracion de inferencia.
- Comportamiento abliterated: el padre ha eliminado direcciones de rechazo, lo que reduce las negativas del modelo en contenido sensible (sin garantia de cero rechazos, segun el propio autor).
- Restauracion bit-exacta verificable: capacidad de infraestructura que permite auditar la integridad de los pesos.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible, aunque es plausible por el linaje Qwen.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Distribucion y archivado de checkpoints de 27B: el paquete reduce el almacenamiento un 34,7 % (de 55,586 GB a 36,320 GB) manteniendo restauracion bit-exacta, lo que abarata el almacenamiento en registros de modelos y copias de seguridad.
- Versionado reproducible en investigacion: los hashes por tensor y por shard permiten verificar que un checkpoint restaurado coincide exactamente con el padre, util en estudios de reproducibilidad.
- Pipelines de CI/CD para modelos: el decodificador `predictor_package.py verify` se puede integrar como paso de validacion antes de desplegar un checkpoint en produccion.
- Investigacion sobre modelos abliterated: al conservar intacto el checkpoint del padre, sirve para estudiar el efecto de la abliteration en seguridad y alineamiento sin artefactos de cuantizacion.
- Prototipado multimodal local: tras restaurar a BF16, el modelo se puede cargar con la arquitectura Transformers del padre y su plantilla de chat original para tareas de imagen-texto.
- Evaluacion de codecs de compresion sin perdida: el par BCTX/PPCX y el ratio 1,530448x constituyen una referencia medible frente a otros esquemas de compresion de pesos.
- Despliegue en entornos con almacenamiento limitado: la restauracion bajo demanda permite mantener el paquete comprimido en frio y expandirlo solo en el nodo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de compresion y fidelidad de restauracion:

| Metrica | Valor |
|---|---|
| Checkpoint padre (BF16) | 55.586.059.962 bytes (55,586 GB) |
| Paquete comprimido completo | 36.320.115.845 bytes (36,320 GB) |
| Ratio de compresion | 1,530448x |
| Fidelidad de restauracion | BF16 bit-exacta, hashes de tensor y shard verificados |
| Modalidades retenidas | Texto, vision y MTP |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54-56 GB solo para pesos, mas overhead de activaciones y cache KV; se requiere por tanto un nodo multi-GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB con tensor parallelism, aunque limitadas por el contexto).
- No cabe en una GPU de consumo individual en BF16. La model card menciona modelos de telefono cuantizados como release separada no certificada, con metricas de memoria y latencia pendientes.
- Almacenamiento: se necesitan 36,3 GB para el paquete comprimido y 55,6 GB adicionales para el checkpoint restaurado, es decir, unos 92 GB libres durante la restauracion.
- Opciones de despliegue: el paquete no se carga con `transformers.from_pretrained`; hay que restaurarlo primero y despues usar la arquitectura Transformers del padre. Para servir el checkpoint restaurado son aplicables vLLM, TGI o llama.cpp (este ultimo solo tras convertir a GGUF).
- Latencia y throughput: no disponibles; la model card indica que las mediciones de serving acelerado estan pendientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Abliterated-Clear | ~27B | no disponible | BCTX/PPCX (restaurable a BF16) | Apache 2.0 | Compresion bit-exacta 1,53x |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | ~27B | no disponible | safetensors BF16 | Apache 2.0 | Padre directo, sin comprimir (55,6 GB) |
| Qwen/Qwen3.8-27B | ~27B | no disponible | safetensors | Apache 2.0 | Modelo original, sin abliteration |
| Selenite-Qwen3.8-27B-Facet | ~27B | no disponible | `.glcu` (BW16) | Apache 2.0 | 20,944 GB, ratio 2,6124x, compresion certificada SAE |

## Limitaciones y advertencias

- No es cargable directamente con `transformers.from_pretrained`: requiere descargar el paquete, ejecutar el decodificador en Linux con Python 3.10+, NumPy y C++17, y restaurar a un directorio nuevo antes de usar.
- La restauracion necesita espacio para el paquete (36,3 GB) y el checkpoint completo (55,6 GB) de forma simultanea.
- El modelo es abliterated: se han eliminado direcciones de rechazo, lo que puede aumentar la probabilidad de respuestas inapropiadas o dañinas. El autor no establece ninguna garantia de cero rechazos ni de comportamiento seguro.
- Riesgo de alucinacion propio de los modelos de 27B del linaje Qwen; no se documentan mitigaciones especificas.
- Idiomas soportados y longitud de contexto no documentados en la informacion disponible.
- Las metricas de memoria, latencia y serving acelerado estan pendientes segun la propia model card.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento abliterated traslada al desplegador la responsabilidad de filtrado y moderacion.
- El codec y el contenedor son propietarios de Tsotchke Corporation; la portabilidad a otras herramientas del ecosistema depende del decodificador publicado en el repositorio GeoRefine.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-Context-abliterated
- Modelo padre: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Release Selenite Clear (sin abliteration): https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Clear
- Release Selenite Facet: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Facet
- Repositorio del codec GeoRefine: https://github.com/Tsotchke-Corporation/GeoRefine
