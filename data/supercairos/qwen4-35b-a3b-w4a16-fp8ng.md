# supercairos/Qwen4-35B-A3B-W4A16-FP8NG

## Resumen

Qwen4-35B-A3B-W4A16-FP8NG es una cuantizacion del modelo Qwen4-35B-A3B (desarrollado por Qwen/Alibaba) publicada por el usuario supercairos. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 256 expertos enrutados por capa, que combina atencion clasica con capas Gated DeltaNet (arquitectura hibrida) y una tabla de embeddings n-gram de gran tamano (20.500 millones de parametros). El objetivo de esta version es reducir los requisitos de memoria: los expertos enrutados se almacenan en int4 (W4A16, group size 128) y la tabla de embeddings n-gram se convierte a FP8 E4M3, lo que reduce su huella de aproximadamente 41 GB a unos 20,5 GB.

El resultado es un checkpoint que cabe en un presupuesto de 48 GB de RAM de host en lugar de los aproximadamente 96 GB del modelo original en BF16, manteniendo la atencion, el experto compartido, el router, el encoder de vision y el lm_head en BF16. En GPU, vLLM mantiene la tabla n-gram en RAM de host, por lo que los pesos en VRAM ocupan unos 24 GB. La calidad se mantiene practicamente intacta segun el autor: 1282 aciertos en GSM8K completo (1319 preguntas) frente a 1284 con la tabla en BF16.

Es relevante para desarrolladores que quieran desplegar un MoE de gran tamano con contexto largo (hasta 131.072 tokens) en hardware de gama profesional (por ejemplo, 2x RTX A4500 con 20 GB cada una), usando decodificacion especulativa MTP y cuantizacion de KV cache en FP8. Requiere una imagen de vLLM especifica (`vllm/vllm-openai:qwen4`) porque las wheels publicadas aun no cargan la arquitectura `qwen4_moe`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Gated DeltaNet y tabla de embeddings n-gram (qwen4_moe) |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (indicado en el nombre A3B); no disponible el desglose exacto |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de servicio) |
| Tipos de cuantizacion | Expertos enrutados int4 simetrico W4A16 (group size 128, RTN); tabla n-gram FP8 E4M3 con escala global BF16; resto en BF16; KV cache FP8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (`pack-quantized`), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados por capa (incluida la capa MTP), un experto compartido, atencion clasica y capas Gated DeltaNet, ademas de un encoder de vision y una tabla de embeddings n-gram de 20.500 millones de parametros. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion de esta publicacion es exclusivamente de cuantizacion: los expertos enrutados se almacenan en int4 simetrico con group size 128 y redondeo al mas cercano, mientras que la tabla n-gram se convierte a FP8 E4M3 con una unica escala global BF16, manteniendo el mismo layout que la version oficial FP8 de Qwen. La tabla se desquantiza en cada lookup y vLLM la mantiene en RAM de host. El resto de componentes (atencion, Gated DeltaNet, experto compartido, router, encoder de vision y lm_head) permanece en BF16. El autor reporta que la decodificacion especulativa MTP con 3 tokens especulativos y el async scheduling con profundidad 4 elevan la decodificacion de un solo usuario de aproximadamente 65 a 100 tok/s en una RTX A4500.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con parser de razonamiento `qwen4` en vLLM.
- Generacion de codigo y matematicas; el autor valida con GSM8K completo (1319 preguntas).
- Vision: el checkpoint conserva el encoder de vision en BF16, por lo que el modelo base es multimodal.
- Tool calling y function calling, con `--enable-auto-tool-choice` y parser `qwen4`.
- Soporte de agentes y razonamiento multi-paso mediante tool calling y modo thinking.
- Contexto largo de hasta 131.072 tokens, apto para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa MTP integrada en vLLM para acelerar la inferencia.
- Capacidades multilingues: no disponible el detalle de idiomas.

## Casos de uso

- Atencion al cliente automatizada: con 131.072 tokens de contexto puede mantener conversaciones multi-turno muy largas y consultar historiales completos sin truncar, con tool calling para integracion con CRM.
- Generacion de codigo en produccion: el soporte de tool calling y el parser `qwen4` permiten integrarlo en pipelines de CI/CD para revision de codigo, generacion de tests y explicacion de errores.
- Analisis de documentos extensos: informes, contratos o bases de codigo que superan los 100.000 tokens caben en una sola ventana, evitando tecnicas de chunking y perdida de contexto.
- Agentes autonomos multi-paso: el modo thinking y el tool calling permiten construir agentes que planifican, ejecutan herramientas y verifican resultados en cadena.
- Asistente de investigacion con vision: al conservar el encoder de vision, puede procesar figuras, tablas e imagenes junto con texto largo en tareas de sintesis cientifica.
- Despliegue en hardware de gama profesional: con unos 24 GB de pesos en GPU y 48 GB de RAM de host, es viable en 2x RTX A4500 (20 GB) o configuraciones similares, reduciendo coste frente a soluciones en BF16.
- Razonamiento matematico y evaluacion: util para generar y verificar soluciones paso a paso en entornos educativos o de evaluacion automatica.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| GSM8K completo (1319) | 1282 aciertos | 1284 con tabla n-gram en BF16 (misma configuracion, nivel de ruido) |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 24 GB de pesos en GPU (la tabla n-gram reside en RAM de host).
- RAM de host: aproximadamente 48 GB (frente a unos 96 GB del modelo en BF16).
- GPU probadas: 2x RTX A4500 (Ampere SM86) con tensor-parallel-size 2.
- FP8 KV cache y tabla n-gram FP8 funcionan sin parches en SM86; NVFP4 KV y el indexer FP8 requieren SM89 o superior.
- En tarjetas de 20 GB, el contexto de 128k requiere ECC desactivado; con ECC activado quedan unos 0,6 GiB de KV tras el warmup (maximo aproximado de 48k).
- Despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (las wheels publicadas no cargan `qwen4_moe`).
- Throughput: aproximadamente 100 tok/s en decodificacion de un solo usuario en A4500 con async scheduling depth 4 (frente a unos 65 tok/s sin el).
- Opciones alternativas como llama.cpp u Ollama: no disponible para esta arquitectura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| supercairos/Qwen4-35B-A3B-W4A16-FP8NG | 56,8B totales / 3B activos | 131.072 | int4 W4A16 + FP8 n-gram | apache-2.0 | Hugging Face, vLLM |
| supercairos/Qwen4-35B-A3B-W4A16 | 56,8B totales / 3B activos | 131.072 | int4 W4A16, n-gram BF16 | apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales / 3B activos | 131.072 | BF16 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales / 3B activos | 131.072 | FP8 | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes mas alla del GSM8K reportado.

## Limitaciones y advertencias

- La cuantizacion int4 de los expertos y FP8 de la tabla n-gram puede introducir degradacion adicional en tareas distintas de GSM8K; no se han publicado evaluaciones mas amplias.
- Requiere una imagen de vLLM no estandar (`vllm/vllm-openai:qwen4`); las wheels publicadas no cargan la arquitectura `qwen4_moe`, lo que complica el despliegue en entornos gestionados.
- El contexto de 128k en tarjetas de 20 GB exige desactivar ECC; con ECC activado el contexto maximo baja a aproximadamente 48k.
- NVFP4 KV y el indexer FP8 no funcionan en SM86; requieren SM89 o superior.
- La tabla n-gram en RAM de host anade latencia en cada lookup por la desquantizacion y depende del ancho de banda de memoria del host.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de sesgo o robustez para esta cuantizacion.
- Idiomas soportados no documentados; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Licencia apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- [Hugging Face: supercairos/Qwen4-35B-A3B-W4A16-FP8NG](https://huggingface.co/supercairos/Qwen4-35B-A3B-W4A16-FP8NG)
- [Variante W4A16: supercairos/Qwen4-35B-A3B-W4A16](https://huggingface.co/supercairos/Qwen4-35B-A3B-W4A16)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Version FP8 oficial: Qwen/Qwen4-35B-A3B-FP8](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8)
