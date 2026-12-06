# thousandml/Qwen3.5-397B-A17B-CQ-4bit

## Resumen

Qwen3.5-397B-A17B-CQ-4bit es una versión cuantizada a 4 bits del modelo Qwen3.5-397B-A17B, un mixture of experts multimodal de 397 000 millones de parámetros totales con 17 000 millones activos por token. La cuantización la ha realizado thousandml mediante su método propietario CQ, que no requiere datos de calibración y que deja en 16 bits las capas más sensibles (embeddings, normalizaciones, routers, capa de salida y codificador visual), mientras que las capas lineales —incluidos todos los expertos enrutados— se almacenan en 4 bits.

El interés de esta ficha radica en que permite ejecutar un modelo de escala frontier en hardware multi-GPU relativamente asequible: el repositorio ocupa 216,6 GB, frente a los aproximadamente 800 GB que ocuparían los pesos en BF16. El modelo base es un MoE multimodal de la familia Qwen3.5, por lo que hereda capacidades de texto, razonamiento, código y visión, además de un contexto largo propio de esa generación.

La relevancia práctica está en el ecosistema de despliegue: se sirve con vLLM mediante un plugin de cuantización CQ y paralelismo de pipeline (no de tensor), y admite ajuste fino con adaptadores GCMP sobre la base congelada en 4 bits. Es, por tanto, una opción orientada a equipos con 4 u 8 GPU que quieran servir o adaptar un MoE de gran escala sin renunciar al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture of experts (MoE) multimodal, familia Qwen3.5 (tipo `qwen3_5_moe`) |
| Parametros totales | 397 000 millones (modelo base); el Hub reporta 7 808 206 832 tensores empaquetados en 4 bits, no los pesos reales |
| Parametros activos | 17 000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CQ 4 bits en capas lineales y expertos enrutados; 16 bits en embeddings, norms, routers, capa de salida y codificador visual; matrices con error superior a -22 dB (NMSE) se mantienen en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); componentes compilados CQ y GCMP bajo licencia de Training Factory; los kernels nativos requieren comprobación de licencia ThousandML (gratuita en early access) |
| Formato de pesos | safetensors (cuantización CQ empaquetada) |

## Arquitectura y entrenamiento

El modelo base es un mixture of experts multimodal: un transformer con expertos enrutados por token, de los cuales se activan 17 000 millones de parámetros por forward pass sobre un total de 397 000 millones. Incluye un codificador visual que, en esta versión cuantizada, se conserva íntegramente en 16 bits para preservar la calidad de las representaciones de imagen. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original; esa información correspondería a la model card de Qwen/Qwen3.5-397B-A17B.

La innovación técnica de esta ficha es el método de cuantización CQ de ThousandML: es data-free (no necesita calibración), cuantiza a 4 bits todas las capas lineales incluidos los expertos enrutados y aplica una verificación por matriz tras la cuantización. Cualquier matriz cuyo error normalizado cuadrático medio supere el umbral de -22 dB se revierte automáticamente a 16 bits y se carga sin intervención manual. El resultado es una mezcla heterogénea de precisión que prioriza la fidelidad numérica en las partes críticas del grafo.

En el plano del despliegue, CQ solo admite paralelismo de pipeline en vLLM, no paralelismo de tensor, lo que condiciona la topología multi-GPU. Para el ajuste fino, GCMP sustituye a LoRA: entrena muchos menos parámetros que este, mantiene la base congelada en 4 bits y permite servir múltiples adaptadores desde un único servidor vLLM seleccionándolos por nombre en cada petición.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base Qwen3.5.
- Generación de código y matemáticas (capacidad declarada del modelo base; sin benchmarks publicados en esta ficha).
- Procesamiento multimodal de imagen gracias al codificador visual conservado en 16 bits.
- Soporte de tool calling y function calling a través de la API compatible con OpenAI de vLLM.
- Flujos de agente con razonamiento encadenado, sujeto a la ventana de contexto del modelo base (no especificada aquí).
- Capacidades multilingües del modelo base (lista de idiomas no disponible en esta ficha).
- Ajuste fino con adaptadores GCMP y servicio multi-adaptador concurrente.
- Cuantización sin calibración: no requiere dataset de calibración para producir los pesos 4 bits.

## Casos de uso

- Servicio de inferencia multi-GPU en producción: desplegar el modelo con `vllm serve --quantization cq --pipeline-parallel-size 4` sobre 4 GPU permite atender una API compatible con OpenAI con un MoE de 397 000 millones de parámetros ocupando 216,6 GB de pesos, lo que reduce el coste por GPU frente a la versión BF16.
- Asistente de código en pipelines de CI/CD: la capacidad de tool calling y el tamaño del modelo base permiten integrarlo como revisor automático de pull requests o generador de tests, invocando herramientas del repositorio mediante function calling.
- Atención al cliente con contexto largo: el modelo base de la familia Qwen3.5 está diseñado para conversaciones multi-turno; conviene verificar la longitud de contexto real antes de fijar el diseño del prompt.
- Análisis de documentos con imágenes: el codificador visual en 16 bits permite extraer información de capturas, diagramas o documentos escaneados combinándola con razonamiento textual.
- Personalización por cliente con GCMP: entrenar adaptadores pequeños sobre la base congelada en 4 bits y servirlos todos desde un mismo servidor vLLM, seleccionando el adaptador por nombre en cada petición; útil para dominios verticales con datos propietarios.
- Ajuste fino en hardware limitado: `--split-model` reparte las capas entre todas las GPU visibles, de modo que un equipo con varias GPU de 24 o 48 GB puede entrenar adaptadores sobre un modelo que no cabe en una sola tarjeta (con la advertencia de que las GPU se turnan y no se gana velocidad).
- Investigación sobre cuantización: el mecanismo de reversión automática a 16 bits por umbral de error permite estudiar el impacto de la precisión mixta en tareas específicas comparando contra el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 216,6 GB en el repositorio; el modelo no cabe en una sola GPU. Se necesita un mínimo de 4 GPU de 80 GB (A100/H100) para pipeline parallelism de 4, tal como indica la model card, más margen para KV cache y activaciones.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; el despliegue de referencia usa `--pipeline-parallel-size 4`.
- GPU de consumo: no es viable en RTX 4090 (24 GB) ni en configuraciones de una sola tarjeta consumer; requeriría agregar muchas GPU para acercarse a los 216,6 GB de pesos más overhead.
- Paralelismo: solo pipeline parallelism en vLLM; tensor parallelism no está soportado por CQ, lo que limita las topologías posibles.
- Opciones de despliegue: imagen Docker `docker.io/thousandml/cq:4bit-main` con vLLM y plugin CQ, o vLLM instalado vía Training Factory (`./install.sh`). En Windows con WSL2 hay que añadir `-e VLLM_WSL2_ENABLE_PIN_MEMORY=1`.
- Ajuste fino: Training Factory con adaptadores GCMP y `--split-model` para repartir capas entre GPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| thousandml/Qwen3.5-397B-A17B-CQ-4bit | 397B totales / 17B activos | no disponible | CQ 4 bits (mixta con 16 bits) | Apache 2.0 + licencia de componentes | vLLM con plugin CQ, pipeline parallel |
| Qwen/Qwen3.5-397B-A17B (base) | 397B totales / 17B activos | no disponible | BF16 | Apache 2.0 | vLLM estándar, tensor o pipeline parallel |
| Alternativas de escala similar (p. ej. otros MoE de ~400B) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es contra el modelo base sin cuantizar: misma arquitectura y capacidades, pero aproximadamente una cuarta parte del espacio en disco y requisitos de VRAM mucho menores, a cambio de una pérdida de precisión acotada por el umbral de -22 dB y de la dependencia del plugin CQ y de los kernels con verificación de licencia.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce degradación numérica; el umbral de -22 dB NMSE acota el error por matriz, pero no garantiza paridad exacta con el modelo BF16 en tareas de razonamiento fino o generación de código.
- El recuento de parámetros del Hub (7 808 206 832) no refleja el tamaño real del modelo, ya que cuenta tensores empaquetados en 4 bits; no debe usarse para dimensionar hardware.
- CQ no soporta tensor parallelism en vLLM, solo pipeline parallelism, lo que restringe las configuraciones de despliegue y puede empeorar la latencia frente a TP.
- Los kernels nativos requieren una comprobación de licencia de ThousandML; aunque es gratuita en early access, introduce una dependencia externa en producción.
- La licencia Apache 2.0 cubre los pesos, pero Training Factory y sus componentes compilados tienen su propia licencia, distinta de Apache 2.0.
- No se dispone de lista de idiomas soportados ni de longitud de contexto en esta ficha; deben consultarse en la model card del modelo base antes de diseñar prompts largos o despliegues multilingües.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no hay evaluación publicada específica para esta versión cuantizada.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base.
- El ajuste fino con `--split-model` no acelera el entrenamiento: las GPU se turnan, por lo que la velocidad no supera la de una sola GPU.
- El modelo solo tiene 615 descargas y 1 like en el momento de la consulta, lo que implica poca validación comunitaria de la calidad de la cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thousandml/Qwen3.5-397B-A17B-CQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Repositorio Training Factory: https://github.com/thousandml/training-factory
- Licencia de Training Factory: https://github.com/thousandml/training-factory/blob/main/LICENSE.md
- Issues y soporte: https://github.com/thousandml/training-factory/issues
- Contacto: contact@thousandml.com
