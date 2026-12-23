# reaperdoesntknow/Qwen3.5-4B-Coder

## Resumen

Qwen3.5-4B-Coder es un checkpoint afinado de Qwen3.5-4B publicado por el usuario reaperdoesntknow en Hugging Face. Se distribuye en formato Safetensors fragmentado en dos shards, con tokenizador, procesador y plantilla de chat incluidos, y esta pensado para su uso con Transformers. La arquitectura registrada en `config.json` es `Qwen3_5ForConditionalGeneration`, con configuracion tanto de texto como de vision, lo que lo situa en la categoria de modelos image-text-to-text.

El nombre del repositorio sugiere un enfoque hacia asistencia de programacion, pero la model card no documenta conjunto de datos de entrenamiento, receta de ajuste fino ni informe de benchmarks, por lo que la denominacion "Coder" no debe interpretarse como evidencia de mejora en tareas de codigo. El modelo base registrado es `unsloth/Qwen3.5-4B`, con licencia Apache-2.0 y metadatos que declaran unicamente el idioma ingles.

Su relevancia actual es limitada pero practica: ofrece un checkpoint de 4,66 mil millones de parametros con licencia permisiva, util para experimentacion local y evaluacion de asistencia de codigo en entornos con recursos moderados, siempre que el usuario valide el comportamiento real del checkpoint antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal texto+vision) |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; existe un repositorio GGUF separado del mismo autor |
| Idiomas soportados | ingles (segun metadatos del repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (dos shards con indice de pesos) |

## Arquitectura y entrenamiento

La configuracion registrada corresponde a `Qwen3_5ForConditionalGeneration`, una arquitectura de transformer con componentes de texto y vision. El dtype configurado para el texto es bfloat16, aunque la model card aclara explicitamente que se trata de un valor de configuracion y no de una afirmacion sobre el dtype de todos los tensores almacenados; la plantilla original de exportacion etiquetaba el modelo como FP16. La configuracion guardada registra Transformers 5.3.0 como procedencia, no como version minima verificada.

En cuanto al entrenamiento, la model card original identifica Unsloth y Hugging Face TRL como herramientas de ajuste, pero no documenta la composicion del dataset, el preprocesado, los hiperparametros, la duracion del entrenamiento ni los criterios de seleccion de checkpoint. Tampoco se aporta evaluacion de seguridad ni comparacion con lineas base. No hay informacion disponible sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal en este checkpoint.

## Capacidades

- Generacion de texto conversacional, con plantilla de chat incluida en el repositorio.
- Asistencia de codigo declarada por el nombre del repositorio, sin evidencia documentada de mejora respecto al modelo base.
- Configuracion multimodal (texto e imagen) presente en `config.json`, aunque la model card advierte que no se ha establecido un rendimiento probado en comprension de imagenes.
- Compatibilidad con text-generation-inference y endpoints, segun las etiquetas del repositorio.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: los metadatos declaran unicamente ingles.

## Casos de uso

- Experimentacion local con asistencia de codigo: el checkpoint puede cargarse en Transformers para probar sugerencias de codigo en un entorno de desarrollo, con revision manual obligatoria de las salidas antes de aplicarlas.
- Evaluacion comparativa de checkpoints afinados: util como punto de partida para medir, con un conjunto de pruebas propio, si el ajuste aporta mejoras frente a `unsloth/Qwen3.5-4B` en tareas de programacion.
- Prototipado de pipelines multimodales: la configuracion incluye vision, por lo que puede emplearse para explorar flujos image-text-to-text, siempre que se valide el rendimiento real en la carga de trabajo concreta.
- Integracion en servicios compatibles con text-generation-inference: las etiquetas del repositorio indican compatibilidad con endpoints, lo que facilita desplegarlo detras de una API estandar de generacion de texto.
- Generacion de borradores de codigo en herramientas internas: con la licencia Apache-2.0 y un tamano de 4,66 B, encaja en entornos de desarrollo con GPU de gama media para autocompletado o explicacion de fragmentos.
- Base para ajuste fino adicional: al estar en Safetensors y con tokenizador y plantilla de chat incluidos, sirve como punto de partida para nuevos ajustes con Unsloth o TRL en dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se suministra ningun benchmark reproducible de codigo, comparacion con lineas base ni evaluacion de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma documentada; como referencia orientativa, un modelo de 4,66 B en bfloat16 requiere del orden de 9-10 GB solo para pesos, mas overhead de contexto y activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 12-16 GB o mas en bfloat16, o con cuantizacion en tarjetas de 8 GB; no hay confirmacion del autor.
- Opciones de despliegue: Transformers (requiere una version que soporte la arquitectura Qwen3.5), text-generation-inference segun las etiquetas; existe un repositorio GGUF separado del mismo autor para llama.cpp u Ollama, sin relacion de conversion documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Coder (este) | 4,66 B | no disponible | no disponible | Apache-2.0 | Hugging Face, Safetensors |
| unsloth/Qwen3.5-4B (base) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| qwen3.5-4B-Code-GGUF (mismo autor) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face, GGUF |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria; la unica comparacion posible es estructural (mismo modelo base y formato distinto).

## Limitaciones y advertencias

- No hay benchmarks ni evaluacion de seguridad publicados; el rendimiento en codigo no esta verificado.
- La model card advierte que las salidas pueden ser incorrectas, inseguras o incompatibles con las dependencias del usuario; no ejecutar codigo o comandos generados con acceso a secretos o sistemas de produccion sin revision.
- La presencia de configuracion de vision no implica rendimiento probado en comprension de imagenes.
- Los metadatos declaran solo ingles; el comportamiento en otros idiomas no esta documentado.
- No se documenta la receta de entrenamiento ni el dataset, lo que dificulta evaluar sesgos o riesgos de alucinacion especificos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y las dependencias de la arquitectura Qwen3.5 deben verificarse por separado.
- El repositorio GGUF relacionado no registra la revision de origen de la conversion, por lo que no se puede afirmar una correspondencia exacta con este checkpoint.
- La configuracion registra Transformers 5.3.0 como procedencia; no hay version minima probada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Repositorio GGUF relacionado: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF
