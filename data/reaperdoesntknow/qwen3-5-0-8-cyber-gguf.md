# reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF

## Resumen

Qwen3.5-0.8-Cyber-GGUF es una distribucion cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario reaperdoesntknow dentro de su coleccion denominada CIx cybersecurity models. No se trata de un modelo entrenado desde cero, sino de una escalera de cuantizaciones (BF16, Q8_0, Q6_K, Q4_K_M, Q2_K_L) pensada para inferencia local en llama.cpp y Ollama. El modelo base cuenta con 752.393.024 parametros reales segun los safetensors del repositorio original, lo que lo situa en la categoria de modelos ultraligeros para edge.

La relevancia de esta publicacion es practica: ofrece variantes de 484 MB a 1,52 GB que permiten ejecutar un modelo conversacional de la familia Qwen3.5 en CPU o en GPUs de gama baja, con un punto de entrada recomendado de Q4_K_M (529 MB). El autor advierte explicitamente que la etiqueta "Cyber" debe leerse como nombre de variante del repositorio y no como una afirmacion verificada de capacidades en ciberseguridad, y que no se han publicado resultados de evaluacion ni la receta de fine-tuning.

Conviene subrayar que la model card no documenta el dataset de ajuste, no incluye benchmarks y senala que la ruta multimodal (artefacto mmproj de 207 MB) no ha sido validada de extremo a extremo. Por tanto, esta ficha debe interpretarse como una descripcion de un artefacto de cuantizacion, no como la de un modelo con capacidades demostradas mas alla de las del Qwen3.5-0.8B subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-0.8B; detalles no disponibles) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, Q2_K_L (mas artefacto BF16-mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (conversion via Unsloth / llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no aporta informacion sobre la arquitectura interna del modelo base Qwen3.5-0.8B mas alla de su pertenencia a la familia Qwen3.5 y su naturaleza de transformer para generacion de texto. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. La model card indica de forma explicita que "the fine-tuning dataset and training recipe are not documented in the public files reviewed for this card".

Lo unico verificable a nivel de entrenamiento es el proceso de cuantizacion: el autor registra el uso de herramientas de Unsloth y llama.cpp para generar las variantes GGUF. La presencia de un fichero mmproj BF16 de 207 MB y de componentes de vision en la configuracion sugiere que el modelo base podria tener capacidad multimodal, pero la propia card aclara que esto solo demuestra la existencia del artefacto proyector, no que la ruta multimodal completa haya sido validada en esta release.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3.5-0.8B.
- Ejecucion local en llama.cpp y Ollama mediante ficheros GGUF, con soporte de plantillas Jinja (`--jinja`).
- Escalones de cuantizacion que permiten intercambiar tamano por calidad segun el hardware disponible.
- Posible soporte multimodal (entrada de imagen) por la presencia de mmproj, aunque no verificado y desaconsejado en produccion sin pruebas locales.
- Capacidades de tool calling, agentes o razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Capacidades multilingues: no documentadas; los idiomas soportados figuran como no disponibles.
- Modo thinking u otras capacidades especiales: no documentadas.

## Casos de uso

- Prototipado en CPU: ejecutar la variante Q4_K_M (529 MB) con llama.cpp en portatiles sin GPU para validar flujos conversacionales antes de escalar a modelos mayores.
- Experimentacion en dispositivos edge: desplegar Q2_K_L (484 MB) en entornos con memoria muy limitada, aceptando la perdida de calidad que el propio autor advierte.
- Comparacion reproducible de cuantizaciones: usar la escalera BF16, Q8_0, Q6_K, Q4_K_M y Q2_K_L para medir el impacto de la cuantizacion en la calidad de salida sobre el mismo modelo base.
- Pruebas de integracion con Ollama: lanzar `ollama run hf.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF:Q4_K_M` para evaluar la compatibilidad de la plantilla y el formato en pipelines locales.
- Educacion y demostraciones: mostrar el funcionamiento de un LLM cuantizado en talleres o clases con hardware modesto, dado el reducido tamano de los ficheros.
- Evaluacion de la ruta multimodal (con cautela): probar el artefacto mmproj en local para determinar si la entrada de imagen funciona, tal como el autor recomienda verificar antes de depender de ella.
- Base para experimentos de ajuste ligero: partir del BF16 (1,52 GB) como referencia de maxima fidelidad en flujos de investigacion sobre modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que "no benchmark results or comparison baselines are published in this repository".

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,5 GB para Q2_K_L, 0,6 GB para Q4_K_M, 0,7 GB para Q6_K, 0,9 GB para Q8_0 y 1,6 GB para BF16, sin contar overhead del runtime ni el contexto KV cache.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente para las variantes cuantizadas; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050 Ti en adelante) e incluso en CPU pura.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama; otros runtimes compatibles con GGUF como llama-cpp-python no se mencionan pero son plausibles.
- Latencia y throughput: no disponibles; dependen fuertemente del hardware y del nivel de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8-Cyber-GGUF | 752 M | no disponible | Apache-2.0 | GGUF | Variante cuantizada de Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B | 752 M | no disponible | Apache-2.0 | safetensors | Modelo base original, sin cuantizar |
| Otros modelos ultraligeros (p. ej. familias Qwen 0.5B/1.5B o Llama 1B) | ~0,5-1,5 B | no disponible | variable | safetensors, GGUF | Alternativas de tamano comparable; datos concretos no disponibles en la informacion proporcionada |

No se dispone de datos de rendimiento comparado para establecer diferencias de calidad entre estas opciones.

## Limitaciones y advertencias

- La etiqueta "Cyber" no implica capacidades verificadas en ciberseguridad; es solo el nombre de la variante del repositorio.
- No hay benchmarks publicados ni receta de fine-tuning documentada, por lo que no puede evaluarse la mejora o degradacion respecto al modelo base.
- La cuantizacion reduce el uso de memoria pero puede alterar la calidad de las salidas; el autor advierte mayor perdida en Q2_K_L.
- La ruta multimodal no ha sido validada de extremo a extremo; debe probarse localmente antes de depender de ella.
- Riesgo de alucinacion, sesgos y salidas incorrectas o inseguras, reconocido por el propio autor.
- El modelo no debe usarse como fuente autoritativa para decisiones de seguridad, legales, medicas u operativas.
- Licencia Apache-2.0: permite uso comercial, pero el comprador debe verificar las condiciones del modelo base Qwen3.5-0.8B y las obligaciones de atribucion.
- Idiomas soportados y longitud de contexto no documentados, lo que limita la planificacion de despliegues multilingues o de contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
