# orcarouter/GLM-5.3-Flash-Uncensored-GGUF

## Resumen

GLM-5.3-Flash-Uncensored-GGUF es una versión "abliterated" (sin censura) del modelo zai-org/GLM-5.3-Flash, publicada por el usuario orcarouter en Hugging Face. Se distribuye exclusivamente en formato GGUF para su uso con llama.cpp y derivados, e incluye un proyector multimodal (mmproj) que habilita capacidades de visión-lenguaje. El modelo base es un Mixture-of-Experts de la familia GLM-5 de Z.ai (Zhipu AI), con 320.759.404.382 parámetros totales según los pesos en safetensors del modelo original.

La relevancia de esta ficha radica en que combina tres características poco habituales en un mismo artefacto: un modelo MoE de gran escala, capacidades multimodales (image-text-to-text) y un proceso de abliteration orientado a eliminar los rechazos del alignment. Está etiquetado explícitamente para red-teaming y AI red-team, lo que orienta su uso hacia investigación en seguridad y evaluación de robustez más que hacia despliegue comercial convencional.

El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es MIT, aunque al derivar de un modelo base con sus propias condiciones, conviene verificar la compatibilidad de licencias antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con proyector multimodal (mmproj) para visión-lenguaje |
| Parametros totales | 320.759.404.382 (320,8 mil millones, dato de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (múltiples niveles; el repo incluye variantes cuantizadas con imatrix) |
| Idiomas soportados | en, zh |
| Licencia | MIT (modelo derivado); verificar licencia del modelo base |
| Formato de pesos | GGUF (con mmproj separado para visión) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash pertenece a la familia GLM-5 de Z.ai y emplea una arquitectura Mixture-of-Experts, según indican las etiquetas del repositorio (`moe`, `glm5-next`). El artefacto publicado aquí no es un entrenamiento nuevo, sino una conversión a GGUF del modelo base tras aplicar una técnica de abliteration, que consiste en identificar y neutralizar las direcciones de activación asociadas al comportamiento de rechazo, de modo que el modelo deja de declinar peticiones que el modelo original rechazaría.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de alignment. Tampoco se detalla el método exacto de abliteration aplicado ni el proceso de cuantización más allá de la mención a `imatrix` (importance matrix), que se usa habitualmente en llama.cpp para preservar calidad en cuantizaciones agresivas. El repositorio incluye un fichero `mmproj`, lo que confirma que la torre visual del modelo base se ha conservado y convertido para su uso con llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento explícito (etiqueta `reasoning`), presumiblemente con modo de pensamiento del modelo base.
- Function calling / tool calling, según la etiqueta `function-calling` y `endpoints_compatible`.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con soporte multimodal vía mmproj.
- Comportamiento sin rechazos (uncensored/abliterated): no aplica las negativas del alignment original.
- Orientación declarada a red-teaming y evaluación de seguridad.
- Compatibilidad con llama.cpp y servidores compatibles con la API de endpoints.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.

## Casos de uso

- Red-teaming de sistemas de IA: el modelo permite generar respuestas que un modelo alineado rechazaría, lo que facilita la construcción de conjuntos de prompts adversarios y la evaluación de filtros de seguridad en pipelines propios.
- Investigación en alineación y abliteration: sirve para estudiar empíricamente qué comportamientos se ven afectados al eliminar las direcciones de rechazo y cómo varía la calidad general del modelo.
- Evaluación de robustez de clasificadores de contenido: al producir texto sin censura de forma controlada, se puede usar como generador de casos límite para probar moderadores automáticos.
- Análisis multimodal en local: con el mmproj incluido, permite describir imágenes y responder preguntas sobre ellas en un entorno GGUF sin dependencia de API externa.
- Experimentación con MoE de gran escala en llama.cpp: útil para medir el rendimiento real de un MoE de 320,8 mil millones de parámetros totales en hardware propio y comparar configuraciones de cuantización con imatrix.
- Asistencia bilingüe inglés-chino en flujos internos: conversación y generación de texto en ambos idiomas para equipos que trabajan con documentación en chino.
- Pruebas de function calling en agentes: validar el comportamiento de tool calling del modelo base en entornos controlados antes de adoptar la versión alineada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 320,8 mil millones de parámetros totales, incluso en cuantizaciones de 4 bits el peso de los pesos supera con holgura los 150 GB, por lo que no cabe en GPU de consumo.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el despliegue realista requiere múltiples aceleradores de datacenter (A100 80 GB, H100 80 GB) o configuraciones con memoria unificada de gran capacidad.
- GPU de consumo: no cabe en RTX 4090 ni en tarjetas de 24 GB, ni siquiera en cuantizaciones agresivas, dado el número de parámetros totales.
- Opciones de despliegue: llama.cpp y servidores compatibles con endpoints; el formato GGUF y la presencia de mmproj apuntan a llama.cpp como vía principal. No se confirma soporte de vLLM o TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-GGUF (este) | 320,8 mil millones | no disponible | MIT (derivado) | GGUF + mmproj | Abliterated, multimodal, acceso gated |
| zai-org/GLM-5.3-Flash (base) | 320,8 mil millones | no disponible | no disponible en esta ficha | safetensors | Modelo original alineado, sin abliteration |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La abliteration elimina los rechazos del alignment: el modelo puede producir contenido dañino, ilegal o inseguro sin filtro. No es apto para exposición directa a usuarios finales sin moderación adicional.
- Riesgo elevado de alucinación y de afirmaciones no verificadas, agravado por la pérdida de calidad que puede introducir la abliteration y la cuantización.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no documentada en esta ficha; no se debe asumir una ventana concreta sin verificarla en el repositorio.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción a la automatización de descargas.
- La licencia MIT se declara sobre el derivado, pero el modelo base puede tener condiciones adicionales; verificar antes de uso comercial.
- El tamaño del repositorio (1068,1 GB) implica requisitos de almacenamiento y ancho de banda considerables para la descarga completa.
- No hay información publicada sobre sesgos específicos del modelo base ni sobre cómo la abliteration los modifica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/orcarouter/GLM-5.3-Flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
