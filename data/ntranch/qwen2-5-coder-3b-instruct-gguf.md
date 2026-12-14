# NTRanch/Qwen2.5-Coder-3B-Instruct-GGUF

## Resumen

Este repositorio contiene un espejo sin modificaciones del fichero `qwen2.5-coder-3b-instruct-q4_k_m.gguf`, una cuantización Q4_K_M del modelo Qwen2.5-Coder-3B-Instruct desarrollado por Qwen (Alibaba). El autor del repositorio, NTRanch, se limita a alojar una copia byte a byte del original publicado en el repositorio oficial de Qwen, verificada mediante el hash LFS de upstream, con fines de archivo y redescarga.

El modelo subyacente es un transformer decoder-only de 3.397.103.616 parámetros (aproximadamente 3.400 millones) especializado en generación de código, con variante Instruct afinada para seguir instrucciones. Forma parte de la familia Qwen2.5-Coder, que cubre tamaños desde 0,5B hasta 32B y está pensada para tareas de autocompletado, generación, razonamiento sobre código y uso como base para asistentes de programación.

La relevancia de esta ficha es doble: por un lado, documenta las características del modelo original Qwen2.5-Coder-3B-Instruct, que es el artefacto técnicamente interesante; por otro, advierte de que este repositorio concreto es solo un espejo de un único fichero GGUF cuantizado, no una publicación independiente con model card propia, benchmarks ni garantías adicionales. Para uso en producción conviene acudir siempre al repositorio oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5-Coder), no disponible el detalle exacto de capas y dimensiones en la informacion proporcionada |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-3B-Instruct soporta contexto largo, pero el valor exacto no se confirma aqui) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado en este repositorio); el repositorio oficial de Qwen ofrece otras variantes GGUF |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `qwen2.5-coder-3b-instruct-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-Coder-3B-Instruct es un transformer decoder-only denso de aproximadamente 3.400 millones de parámetros, perteneciente a la generación Qwen2.5 de Alibaba. La variante Coder se entrena con un énfasis fuerte en corpus de código y texto técnico, y la variante Instruct incorpora un ajuste supervisado y preferencias alineadas para seguir instrucciones conversacionales. La model card de este repositorio no aporta detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; esa información, si existe, corresponde al repositorio oficial de Qwen.

El artefacto aquí publicado es únicamente una cuantización Q4_K_M del modelo original, es decir, una reducción de precisión de los pesos a 4 bits por parámetro con una mezcla de cuantización K-quant que preserva determinadas capas en mayor precisión. No hay modificaciones, fine-tuning adicional ni cambios en la arquitectura: el autor declara que el fichero es byte-idéntico al de upstream y verificado por hash. Cualquier innovación técnica (atención con RoPE, GQA, decodificación especulativa u otras) sería la del modelo Qwen original, no la de este espejo.

## Capacidades

- Generación de texto y código en múltiples lenguajes de programación, heredadas del modelo Qwen2.5-Coder-3B-Instruct.
- Razonamiento sobre código: explicación, refactorización, depuración y traducción entre lenguajes.
- Cumplimiento de instrucciones en formato conversacional (variante Instruct).
- Rellenado de código (fill-in-the-middle) y autocompletado, capacidades típicas de la familia Coder, aunque no se confirman explícitamente en la información disponible.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada para esta variante de 3B.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles; el modelo es solo texto.

## Casos de uso

- Autocompletado en editores de código: el modelo puede integrarse en extensiones de VS Code o Neovim mediante llama.cpp u Ollama para sugerir líneas y bloques mientras se escribe, aprovechando su tamaño reducido para inferencia local.
- Asistente de refactorización en local: un desarrollador puede enviar fragmentos de código y recibir propuestas de simplificación o reescritura sin enviar código propietario a la nube, gracias a que el GGUF Q4_K_M cabe en equipos de consumo.
- Generación de tests unitarios: dado un módulo, el modelo puede producir casos de prueba en el lenguaje correspondiente y servir como primer borrador que el equipo revisa.
- Explicación de código heredado: útil para documentar funciones o traducir lógica entre lenguajes en proyectos de migración, con la ventaja de poder ejecutarse en una estación de trabajo sin GPU dedicada de gama alta.
- Chatbot técnico interno: desplegado con llama.cpp u Ollama en un servidor pequeño, puede responder dudas de API y sintaxis a un equipo, con la limitación de que su conocimiento es el del modelo base y no está actualizado en tiempo real.
- Prototipado rápido de pipelines de IA: al ser un GGUF compatible con endpoints, sirve para validar integraciones antes de escalar a modelos mayores de la misma familia, manteniendo la misma interfaz de prompts.
- Educación y experimentación: investigadores pueden estudiar el comportamiento de un modelo Coder de 3B cuantizado en entornos con recursos limitados, comparándolo con el original en precisión completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio es un aviso de espejo y no incluye métricas; los benchmarks del modelo base Qwen2.5-Coder-3B-Instruct, si se consultan, corresponden al repositorio oficial de Qwen y no a esta cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa aproximadamente 2,1 GB en disco (tamaño total del repo), por lo que la inferencia requiere del orden de 2,5 a 3,5 GB de memoria, dependiendo del backend y de la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutarlo; una RTX 3060 de 12 GB o superior ofrece margen amplio para contextos largos. En A100 o H100 se puede servir con alta concurrencia, aunque el modelo es pequeño para esas GPUs.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050, RTX 3060, RTX 4060, RTX 4090 y equivalentes; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa, por lo que requerirían el modelo en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-3B-Instruct (este espejo, Q4_K_M) | 3.397.103.616 | no disponible | Apache 2.0 | GGUF | Espejo de un solo fichero, sin benchmarks propios |
| Qwen2.5-Coder-3B-Instruct (original Qwen) | 3.397.103.616 | no disponible en esta ficha | Apache 2.0 | safetensors y GGUF | Fuente oficial, con model card completa y benchmarks |
| Qwen2.5-Coder-7B-Instruct | no disponible | no disponible | Apache 2.0 | safetensors y GGUF | Misma familia, mayor tamaño y presumiblemente mejor rendimiento en código |
| Modelos Coder de ~3B de otros proveedores | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial de un único fichero; no aporta model card técnica, benchmarks ni garantías más allá de la verificación de hash declarada por el autor.
- El modelo base puede alucinar APIs, funciones y fragmentos de código plausibles pero incorrectos; el código generado debe revisarse y probarse siempre.
- Sesgos conocidos: no documentados en la información proporcionada; se heredan los del modelo Qwen2.5-Coder-3B-Instruct original.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada; conviene consultar el repositorio oficial de Qwen para los valores exactos.
- La cuantización Q4_K_M introduce una pérdida de precisión respecto al modelo en BF16/FP16; en tareas de código muy sensibles puede degradar ligeramente la exactitud.
- Licencia Apache 2.0 permite uso comercial, pero al ser un espejo conviene verificar la licencia en el repositorio oficial antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad; para producción es preferible descargar desde Qwen/Qwen2.5-Coder-3B-Instruct-GGUF.

## Enlaces

- Repositorio espejo: https://huggingface.co/NTRanch/Qwen2.5-Coder-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Repositorio oficial GGUF de Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct-GGUF
- Organización Qwen en Hugging Face: https://huggingface.co/Qwen
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
