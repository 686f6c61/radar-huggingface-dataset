# ponzles/Qwen4-35B-A3B-hermes-adapted-xhigh-Q6_K_XL-GGUF

## Resumen

Qwen4-35B-A3B-hermes-adapted-xhigh-Q6_K_XL-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B publicada por el usuario ponzles en Hugging Face. El modelo base, desarrollado por el equipo Qwen (Alibaba), es un transformer de tipo mixture-of-experts (MoE) con 35 000 millones de parámetros totales y aproximadamente 3000 millones de parámetros activos por token, según se deduce de la nomenclatura A3B. Esta versión concreta incorpora un adaptador de tipo harness-adapter orientado a eficiencia de tokens, razonamiento y uso agéntico, según las etiquetas de la model card.

La relevancia de esta publicación radica en que ofrece el modelo en formato GGUF con cuantización Q6_K_XL, lo que permite ejecutarlo en llama.cpp y LM Studio sobre hardware de consumo, algo imposible con los pesos completos. El repositorio ocupa 30,5 GB y acumula 253 descargas en el momento de la consulta, lo que indica un interés moderado pero real dentro de la comunidad de inferencia local.

La información pública disponible es limitada: la model card consiste principalmente en estilos CSS y metadatos, sin secciones descriptivas sobre arquitectura, datos de entrenamiento o benchmarks. Por tanto, muchos campos de esta ficha se marcan como no disponibles, y las estimaciones se basan en la nomenclatura del modelo y en convenciones habituales de la familia Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE), según etiqueta `moe` de la model card |
| Parametros totales | 35 000 millones (35B, según nombre del modelo) |
| Parametros activos | Aproximadamente 3000 millones (A3B, según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K_XL (esta publicación); el modelo base admite otras cuantizaciones GGUF no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos cuantizados para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35 000 millones de parámetros totales y alrededor de 3000 millones activos por token, lo que reduce el coste computacional de la inferencia manteniendo una capacidad de representación propia de un modelo mucho mayor. Las etiquetas de la model card indican que el adaptador incorporado se entrenó con técnicas de aprendizaje por refuerzo, concretamente GRPO y async-GRPO, orientadas a mejorar el razonamiento, el comportamiento agéntico y la eficiencia en el uso de tokens.

La model card menciona también las etiquetas `harness-adapter` y `token-efficiency`, que sugieren un ajuste específico para entornos de evaluación o ejecución de agentes con un consumo de tokens optimizado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni detalles sobre el proceso de alineación (RLHF o DPO) del modelo base. La cuantización Q6_K_XL es una variante de 6 bits con mezcla de tipos, típica de llama.cpp, que busca un equilibrio entre calidad y tamaño.

## Capacidades

- Generación de texto y razonamiento: las etiquetas `reasoning` y `reasoning` en la model card indican soporte para cadenas de razonamiento, presumiblemente mediante etiquetas think.
- Comportamiento agéntico: la etiqueta `agent` sugiere capacidad para tareas multi-paso y uso de herramientas, aunque no se detalla el soporte concreto de function calling.
- Eficiencia de tokens: el adaptador `token-efficiency` apunta a un uso más compacto del contexto en tareas de razonamiento.
- Ajuste mediante RL: el entrenamiento con GRPO y async-GRPO está orientado a mejorar la calidad de las respuestas en tareas verificables.
- Ejecución local: al estar en formato GGUF, es compatible con llama.cpp y LM Studio para inferencia en CPU y GPU.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente de razonamiento en local: el modelo puede ejecutarse en llama.cpp o LM Studio sobre una estación de trabajo con GPU de consumo, permitiendo cadenas de razonamiento sin enviar datos a la nube, gracias a su cuantización Q6_K_XL de 30,5 GB.
- Agente autónomo con uso de herramientas: las etiquetas `agent` y `harness-adapter` lo hacen adecuado para orquestar tareas multi-paso en entornos de evaluación controlados, donde la eficiencia de tokens reduce el coste por episodio.
- Prototipado de pipelines agénticos: investigadores pueden integrarlo en frameworks de agentes para validar flujos de razonamiento y llamadas a herramientas antes de pasar a modelos mayores.
- Generación de código asistida: aunque no se detalla soporte específico, un modelo de 35B con adaptador de razonamiento puede emplearse para completar y revisar código en entornos de desarrollo integrados con backend local.
- Evaluación comparativa de cuantizaciones: el formato Q6_K_XL permite medir la degradación de calidad frente a los pesos originales en tareas de razonamiento, un caso de uso habitual en investigación de inferencia eficiente.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en hardware propio, es apto para procesar documentación sensible sin salida de datos, siempre que se valide su comportamiento en el dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 30,5 GB, por lo que se necesitan al menos 32 GB de VRAM o memoria unificada para cargarlo completo en Q6_K_XL; con offloading parcial a CPU puede ejecutarse con menos VRAM a costa de latencia.
- GPU recomendadas: A100 40 GB, H100, RTX A6000 (48 GB) o configuraciones multi-GPU. En consumer, una RTX 4090 (24 GB) requeriría offloading parcial.
- Cabe en GPU de consumo: parcialmente; en tarjetas de 24 GB solo con descarga de capas a RAM del sistema, lo que reduce el throughput.
- Opciones de despliegue: llama.cpp, LM Studio (ambos etiquetados en la model card); vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que se requeriría el modelo base en safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hermes-adapted-xhigh (esta ficha) | 35B / ~3B | no disponible | Apache 2.0 | GGUF Q6_K_XL | Adaptador RL para razonamiento y agentes |
| Qwen4-35B-A3B (base) | 35B / ~3B | no disponible | Apache 2.0 | safetensors | Sin adaptador; requiere cuantización propia |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; se desconoce el comportamiento del adaptador en dominios sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje; el adaptador de razonamiento puede producir cadenas de pensamiento plausibles pero incorrectas, sin que haya benchmarks publicados que lo cuantifiquen.
- No se especifican los idiomas soportados, por lo que el rendimiento en castellano no está garantizado ni documentado.
- La licencia Apache 2.0 permite uso comercial, pero al ser una modificación de un modelo base conviene verificar las condiciones del modelo Qwen4-35B-A3B original y citar adecuadamente.
- El adaptador `harness-adapter` está orientado a entornos de evaluación concretos; su comportamiento fuera de esos entornos no está validado.
- La cuantización Q6_K_XL introduce una pérdida de calidad respecto a los pesos originales que no ha sido medida públicamente.
- El repositorio tiene muy poca tracción (253 descargas, 1 like) y fue creado en diciembre de 2026; no hay evidencia de mantenimiento a largo plazo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ponzles/Qwen4-35B-A3B-hermes-adapted-xhigh-Q6_K_XL-GGUF)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
