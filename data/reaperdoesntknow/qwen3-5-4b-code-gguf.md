# reaperdoesntknow/qwen3.5-4B-Code-GGUF

## Resumen
qwen3.5-4B-Code-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen3.5 4B en su variante orientada a codigo, publicadas por reaperdoesntknow. Los archivos estan pensados para ejecutarse en llama.cpp y otros runtimes compatibles con GGUF, e incluyen tres cuantizaciones del modelo de lenguaje (Q4_0, Q4_K_M y Q8_0) mas un proyector multimodal BF16 (BF16-mmproj.gguf) que habilita entradas de imagen en runtimes con soporte multimodal.

Segun los metadatos del Hub, el checkpoint completo tiene 4.326.350.848 parametros y el repositorio ocupa 10,7 GB. La model card original indica que la conversion se realizo con Unsloth, aunque no documenta la revision exacta del checkpoint de origen, el comando de conversion ni la herramienta de cuantizacion empleada. El atractivo practico es disponer de un modelo de 4B con capacidad de codigo y vision, ejecutable en hardware local de consumo mediante llama.cpp.

La ficha no puede confirmar calidad de codigo ni rendimiento multimodal: la model card no publica benchmarks, evaluaciones de seguridad ni comparativa entre cuantizaciones. Este repositorio debe tratarse como material de experimentacion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (componentes de texto y vision) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q8_0 (modelo de lenguaje); BF16 (proyector multimodal) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no declarada en los metadatos GGUF) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El config.json incluido identifica la clase Qwen3_5ForConditionalGeneration, con componentes de texto y de vision, coherente con la etiqueta vision-language-model del repositorio. La configuracion de texto especifica bfloat16, dato que describe el checkpoint de origen y no la precision de almacenamiento de los archivos GGUF cuantizados. El proyector multimodal BF16-mmproj.gguf se entrega como pieza separada y no puede sustituir al archivo principal del modelo de lenguaje.

No hay documentacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO. Tampoco se declara tecnicas como decodificacion especulativa, atencion lineal o un modo de razonamiento explicito. La model card solo confirma que la conversion se realizo con Unsloth y que las etiquetas Q4_0, Q4_K_M y Q8_0 siguen los nombres publicados, sin auditoria a nivel de tensor.

## Capacidades
- Generacion de texto conversacional (tag conversational en el Hub).
- Generacion de codigo en teoria, por el nombre Code del repositorio, aunque no hay evaluacion publicada que lo respalde.
- Capacidad multimodal de imagen: el proyector BF16-mmproj.gguf permite entradas de imagen en runtimes compatibles (llama-mtmd-cli en llama.cpp).
- Compatibilidad con endpoints: etiqueta endpoints_compatible en el Hub.
- Soporte de tool calling y function calling: no confirmado en la model card.
- Uso en agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento (etiquetas think): no mencionado.

## Casos de uso
- Autocompletado y generacion de codigo en local: cargar Q4_K_M o Q8_0 en llama.cpp para asistencia de codigo sin salida a la nube, con 4B de parametros y huella de memoria adecuada para un portatil con GPU de consumo.
- Revisions de imagenes con salida textual: usando el proyector BF16-mmproj.gguf y llama-mtmd-cli, describir o extraer informacion de capturas, diagramas o documentos escaneados en flujos locales.
- Experimentacion academica con cuantizaciones: comparar Q4_0, Q4_K_M y Q8_0 sobre el mismo prompt para medir deriva de calidad y coste de memoria en entornos de investigacion.
- Prototipado de asistentes conversacionales offline: el tag conversational y el formato GGUF facilitan integrar un chatbot en aplicaciones de escritorio o en entornos sin conexion con llama.cpp.
- Despliegue en entornos con restricciones de red: ejecutar el modelo en infraestructura aislada mediante repositorio local de GGUF, sin depender de APIs externas.
- Evaluacion de pipelines multimodales de bajo coste: probar un flujo imagen-pregunta-respuesta en local antes de escalar a modelos mayores, aceptando la falta de benchmarks publicados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card senala explicitamente que no incluye benchmark de codigo, comparativa entre cuantizaciones ni evaluacion de seguridad, y advierte de que el nombre Code y una conversion correcta no implican mejora medida de capacidad.

## Requisitos de hardware
- VRAM estimada (orientativa por tamano, no publicada en la model card): Q4_0 y Q4_K_M en el entorno de 3-4 GB adicionales sobre el modelo de 4,3B parametros, Q8_0 en el entorno de 5-6 GB, mas overhead del runtime y del contexto.
- Proyector multimodal BF16: peso adicional pequeno en comparacion con el modelo principal; la card no documenta su tamano exacto.
- GPUs recomendadas: no documentadas por el autor. Por tamano, GPU de consumo de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) pueden alojar Q8_0; GPUs profesionales (A10, L4, A100) sobredimensionadas para esta carga.
- Cabe en GPU de consumo: si, presumiblemente en tarjetas con 6-8 GB o mas para Q4_K_M y con 8-12 GB para Q8_0, sin validacion oficial.
- Opciones de despliegue: llama.cpp (llama-cli y llama-mtmd-cli segun la card original, con --jinja), llama-cpp-python, Ollama u otros runtimes que soporten GGUF y, para vision, Qwen3.5.
- Latencia y throughput: no disponibles. La model card no documenta pruebas de inferencia ni requisitos de memoria por hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones GGUF | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|---|
| reaperdoesntknow/qwen3.5-4B-Code-GGUF | 4.326.350.848 | no disponible | Q4_0, Q4_K_M, Q8_0 | Si (proyector BF16) | no declarada | Sin benchmarks publicados |
| reaperdoesntknow/Qwen3.5-4B-Coder | no disponible | no disponible | no disponible | no disponible | no disponible | Repositorio Transformers relacionado segun la card |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | La informacion proporcionada no incluye modelos comparables |

## Limitaciones y advertencias
- Licencia no declarada en los metadatos GGUF: confirmar los terminos del modelo de origen (Qwen) antes de redistribuir o usar comercialmente.
- No hay benchmark de codigo ni comparativa entre cuantizaciones; la calidad de code de las exportaciones no esta demostrada.
- No se ha publicado evaluacion de seguridad; el codigo generado puede contener errores o vulnerabilidades.
- La card advierte de no exponer secretos ni sistemas de produccion a codigo generado sin revision.
- La cuantizacion puede alterar las salidas: evaluar exactamente el archivo y la revision del runtime empleados.
- El proyector multimodal BF16 requirere un runtime que implemente el flujo mtmd de llama.cpp; sin el, no hay capacidad de vision.
- Se desconoce el checkpoint de origen exacto, la revision de la herramienta de cuantizacion y la ventana de contexto; no asumir un contexto largo sin verificar.
- No hay documentacion sobre sesgos, idiomas soportados ni sobre uso en agentes o tool calling.
- El repositorio no publica pruebas de inferencia ni requisitos de memoria: los valores de VRAM citados son estimaciones basadas en el tamano de los parametros.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF
- Archivos: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF/tree/main
- Repositorio Transformers relacionado: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion multimodal de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/master/tools/mtmd
