# semalt/NTC-2.0-heretic-GGUF

## Resumen

NTC-2.0-heretic-GGUF es una cuantización en formato GGUF de un modelo de lenguaje de gran tamano publicado por el usuario semalt en Hugging Face. El modelo base pertenece a la familia Qwen4 MoE (según la etiqueta `qwen4_moe`) y cuenta con 55.518.065.792 parámetros totales según los pesos safetensors del repositorio original. La variante "heretic" indica que se ha aplicado un proceso de abliteración o decensurado, es decir, una modificación de los pesos orientada a eliminar los mecanismos de rechazo alineados del modelo base.

El repositorio tiene un tamano de 150,1 GB, lo que es coherente con un modelo MoE de ~55B parámetros cuantizado en varios niveles (probablemente Q4, Q5 y Q8 en distintos ficheros GGUF). El acceso está restringido: requiere aceptar condiciones en Hugging Face antes de poder descargar los pesos. La licencia es "other", sin que se detallen sus términos en la información disponible.

La relevancia de esta ficha es limitada por la escasez de datos publicados: no hay información sobre el pipeline, idiomas soportados, benchmarks ni detalles del proceso de abliteración. Se trata de un modelo derivado, no oficial, de un modelo Qwen4 MoE, y su uso en producción exige verificar la licencia del modelo base y las implicaciones éticas del decensurado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de la familia Qwen4, según etiqueta `qwen4_moe` |
| Parámetros totales | 55.518.065.792 (~55,5B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | other (términos no detallados) |
| Formato de pesos | GGUF (repositorio); safetensors en el modelo base |
| Acceso | restringido (gated) |
| Tamano del repositorio | 150,1 GB |

## Arquitectura y entrenamiento

La etiqueta `qwen4_moe` indica que el modelo base es una arquitectura transformer con mezcla de expertos (MoE) de la familia Qwen4. No se dispone de información sobre el número de parámetros activos por token, el número de expertos, la longitud de contexto nativa ni la composición del dataset de entrenamiento. Tampoco se documentan fases de RLHF, DPO u otras etapas de alineación posteriores al preentrenamiento.

La modificación "heretic" o "abliterated" consiste en una intervención sobre los pesos orientada a suprimir la dirección de rechazo aprendida durante la alineación. Este tipo de intervención se aplica habitualmente mediante la identificación de direcciones en el espacio de activaciones y su proyección fuera de los pesos, sin reentrenamiento adicional. No se detalla en la información disponible qué método concreto se ha empleado, sobre qué checkpoint se aplicó ni qué evaluación se realizó para medir la pérdida de capacidades.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational`.
- Razonamiento y respuesta multi-turno, asumiendo las capacidades heredadas del modelo base Qwen4 MoE (no verificadas en esta ficha).
- Compatibilidad declarada con endpoints (`endpoints_compatible`), lo que sugiere que puede servirse mediante APIs compatibles con el formato de Hugging Face.
- Ausencia de mecanismos de rechazo alineados (decensored/abliterated), lo que implica que el modelo responderá a peticiones que el modelo base rechazaría.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente el efecto de la abliteración sobre las capacidades y los sesgos, comparando respuestas con el modelo base original en tareas controladas.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles y que el modelo base rechazaría por sus políticas de alineación.
- Despliegue local en formato GGUF: al estar cuantizado en GGUF, puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo con suficiente memoria, sin depender de servicios en la nube.
- Evaluación de robustez de filtros: probar sistemas de moderación y clasificadores de contenido frente a un modelo que no aplica rechazos, para medir su cobertura.
- Experimentación con MoE de ~55B: estudiar el comportamiento de un modelo de mezcla de expertos de este tamano en tareas de razonamiento, siempre que se disponga de hardware adecuado.
- Servicio de API compatible con endpoints: integración en pipelines internos que requieran un modelo conversacional servido mediante una API compatible con Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con ~55,5B parámetros, una cuantización Q4 requiere en torno a 30-35 GB de VRAM o memoria unificada; Q5 en torno a 38-42 GB; Q8 en torno a 58-62 GB. Estas cifras son estimaciones por tamano y no proceden de la información proporcionada.
- GPU recomendadas: para Q4/Q5, una RTX 4090 (24 GB) no es suficiente para cargar el modelo completo en VRAM; se requiere A100 80 GB, H100 80 GB, o dos GPU de 48 GB en paralelo. Con memoria unificada, un Mac Studio con 64-128 GB podría ejecutar cuantizaciones bajas.
- Cabe en GPU de consumo: no de forma completa en una sola GPU de 24 GB; sí mediante offloading parcial a RAM con llama.cpp, con latencia elevada.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que habría que reconvertir a safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NTC-2.0-heretic-GGUF | ~55,5B (MoE) | no disponible | other (gated) | Hugging Face, acceso restringido |
| Modelo base Qwen4 MoE | ~55,5B (MoE) | no disponible | no disponible | no disponible en la información |
| Alternativas abliterated de la familia Qwen | variable | variable | variable | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- El decensurado elimina los rechazos alineados, lo que aumenta el riesgo de generar contenido dañino, ilegal o sexualmente explícito; no es apto para aplicaciones orientadas al público general sin filtros externos.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos abliterated pueden degradar capacidades de razonamiento y veracidad tras la intervención en los pesos.
- Licencia "other" sin términos detallados: es imprescindible verificar la licencia del modelo base Qwen4 antes de cualquier uso comercial, ya que la licencia del derivado no puede ser más permisiva que la del original.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el despliegue automatizado.
- Idiomas y contexto no documentados: no se puede garantizar el comportamiento multilingüe ni la ventana de contexto real.
- Sin benchmarks publicados: no hay evidencia de rendimiento que respalde su uso en producción.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria de la calidad de la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/semalt/NTC-2.0-heretic-GGUF
