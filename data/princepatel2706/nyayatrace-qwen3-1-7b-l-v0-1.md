# PrincePatel2706/NyayaTrace-Qwen3-1.7B-L-v0.1

## Resumen

NyayaTrace-Qwen3-1.7B-L-v0.1 es un adaptador LoRA de tipo QLoRA entrenado sobre el modelo base Qwen/Qwen3-1.7B y publicado por el usuario PrincePatel2706 en Hugging Face. Forma parte del proyecto de investigación MICO-NYAYA-TRACE y está orientado experimentalmente al ámbito del derecho penal indio. No es un modelo independiente: se distribuye como adaptador PEFT que requiere cargar el modelo base Qwen3-1.7B para funcionar.

El adaptador se entrenó con un conjunto extremadamente reducido: 8 sentencias judiciales y 48 ejemplos de instrucción procedentes del dataset PrincePatel2706/NyayaTrace-Indian-Criminal-Law-v0.1. La configuración de entrenamiento emplea LoRA con rango 16 y alpha 32, con cuantización QLoRA. El tamaño del repositorio es de 0,1 GB, coherente con un adaptador y no con pesos completos.

Su relevancia es fundamentalmente metodológica y documental: el propio autor lo describe como un artefacto de investigación exploratoria y advierte de que la experimentación 001 no logró demostrar razonamiento jurídico fiable ni superioridad frente al modelo base. Con 23 descargas y 0 likes en el momento de la consulta, se trata de un checkpoint de uso interno de proyecto, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre transformer Qwen3-1.7B; el modelo base emplea una arquitectura Qwen3 con capacidades de razonamiento y modo think |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-1.7B tiene 1.700 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; el adaptador se publica en safetensors y el modelo base admite las cuantizaciones habituales del ecosistema Qwen3, aunque no se detallan en la ficha |
| Idiomas soportados | No disponibles en la ficha del adaptador; el modelo base Qwen3 soporta multiples idiomas, pero no se especifica cobertura para los datos de ajuste |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen3-1.7B en safetensors o su equivalente cuantizado |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo LoRA con rango 16 y alpha 32, entrenado mediante QLoRA sobre Qwen/Qwen3-1.7B en la revisión 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e. El repositorio contiene únicamente los pesos del adaptador (0,1 GB), lo que confirma que no se ha fusionado con el modelo base. La librería declarada es peft y el pipeline es text-generation.

Los datos de entrenamiento proceden del dataset PrincePatel2706/NyayaTrace-Indian-Criminal-Law-v0.1 y consisten en 8 sentencias judiciales y 48 ejemplos de instrucción. No se documenta el número de tokens, la composición detallada del corpus, ni si se aplicó RLHF, DPO o algún método de alineación posterior. Tampoco se describen innovaciones técnicas adicionales más allá del ajuste LoRA sobre el modelo base.

## Capacidades

- Generación de texto conversacional en el dominio del derecho penal indio, según los datos de ajuste declarados.
- Razonamiento jurídico experimental: el autor indica explícitamente que la experimentación 001 no estableció un razonamiento legal fiable.
- Hereda del modelo base Qwen3-1.7B las capacidades generales de generación de texto y conversación, aunque el adaptador puede degradar o sesgar el comportamiento fuera del dominio de ajuste.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor no reporta mejoras en este aspecto.
- Capacidades multilingües: no disponibles en la ficha; los idiomas del adaptador no se especifican.
- Capacidades especiales (modo think, visión, audio): no disponibles para el adaptador; el modelo base Qwen3 incorpora modo de razonamiento con etiquetas think, pero el impacto del ajuste sobre ese comportamiento no está documentado.

## Casos de uso

- Investigación académica sobre ajuste LoRA en dominios jurídicos de baja recursos: el adaptador sirve como caso reproducible de QLoRA con 48 ejemplos de instrucción sobre un modelo de 1,7B, útil para estudiar el efecto del ajuste con datos escasos y la degradación respecto al modelo base.
- Reproducción de experimentos del proyecto MICO-NYAYA-TRACE: al publicarse el ID del dataset y la revisión del modelo base, otros investigadores pueden replicar el entrenamiento y comparar resultados con el checkpoint publicado.
- Evaluación comparativa de adaptadores pequeños en derecho penal indio: permite medir, frente al Qwen3-1.7B sin ajustar, si el adaptador aporta terminología jurídica o si solo sobreajusta a las 8 sentencias del corpus. El autor ya advierte de que no se observó superioridad.
- Prototipado educativo y demostraciones controladas: se puede usar en entornos de aula o laboratorio para mostrar la diferencia entre un modelo base y un adaptador de nicho, con supervisión humana y sin uso en decisiones reales.
- Estudio de riesgos de alucinación en asistentes legales de baja escala: el adaptador constituye un caso de estudio sobre cómo un ajuste mínimo puede generar confianza aparente en un dominio sensible, relevante para diseñar evaluaciones de seguridad jurídica.
- Base para entrenamiento incremental del adaptador: al estar en formato PEFT y safetensors, se puede continuar el ajuste con más sentencias y ejemplos de instrucción, validando cada iteración contra el modelo base antes de su uso.
- No se recomienda para atención a usuarios finales, asesoría legal profesional, redacción de escritos ni decisiones judiciales en ninguno de estos casos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria del adaptador: los pesos LoRA ocupan aproximadamente 0,1 GB en disco y una cantidad reducida de VRAM al cargarse junto al modelo base.
- VRAM estimada para inferencia con el modelo base Qwen3-1.7B en precisión FP16/BF16: alrededor de 3,4-4 GB solo para los pesos, más overhead de contexto y activaciones (del orden de 1-2 GB adicionales según la longitud de secuencia).
- VRAM estimada en cuantización de 4 bits: del orden de 1,5-2 GB para los pesos, con margen adicional para el contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A5000, A100 o H100 para despliegues con mayor throughput; el modelo cabe con holgura en GPU de consumo de 8 GB o más en cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas de 8-12 GB con el modelo base cuantizado; en GPUs de 4 GB el margen es muy ajustado.
- Opciones de despliegue: transformers + peft para cargar el adaptador sin fusionar; llama.cpp, GGUF, Ollama o vLLM requieren fusionar primero el adaptador con el modelo base y, en su caso, cuantizar el resultado; TGI es posible tras la fusión.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para el modelo base de 1,7B se esperan decenas de tokens por segundo en GPUs de consumo, pero no se ha publicado medición alguna para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NyayaTrace-Qwen3-1.7B-L-v0.1 | Adaptador LoRA sobre 1,7B | No disponible | Derecho penal indio experimental, 48 ejemplos de instrucción | Apache 2.0 | Hugging Face, 23 descargas |
| Qwen/Qwen3-1.7B (modelo base) | 1.700 millones | No disponible en la informacion proporcionada | Generación de texto y razonamiento general | Apache 2.0 | Hugging Face, amplia adopción |
| Otros adaptadores LoRA jurídicos sobre modelos de 1-2B | No disponible | No disponible | Ajuste de dominio legal con datos escasos | Variables | Repositorios PEFT dispersos en Hugging Face |

La comparación relevante es frente a su propio modelo base: el autor indica que el adaptador no superó al Qwen3-1.7B original en razonamiento jurídico fiable, por lo que, salvo para reproducir el experimento, el modelo base es la alternativa natural más segura y disponible.

## Limitaciones y advertencias

- Artefacto experimental: el autor lo describe explícitamente como un checkpoint exploratorio de investigación, no apto para uso profesional.
- Datos de entrenamiento mínimos: 8 sentencias judiciales y 48 ejemplos de instrucción; el riesgo de sobreajuste y de generalización pobre es alto.
- Revisión legal no independiente: los datos de entrenamiento no han sido revisados por expertos legales independientes, por lo que pueden contener errores, sesgos o referencias normativas desactualizadas.
- Razonamiento jurídico no fiable: la experimentación 001 no demostró capacidad de razonamiento legal ni superioridad sobre el modelo base.
- Riesgo de alucinación elevado: al combinar un modelo de 1,7B con un ajuste escaso en un dominio normativo, es esperable que genere citas, artículos o sentencias inexistentes.
- Prohibición de uso en asesoría legal profesional o decisiones judiciales: el autor declara explícitamente que el modelo no está destinado a asesoría legal profesional ni a decisiones judiciales.
- Idiomas no documentados: la ficha no especifica qué idiomas cubre el adaptador, por lo que el comportamiento en castellano o en idiomas distintos del inglés o del hindi no está garantizado.
- Licencia Apache 2.0: permite uso comercial del adaptador y del modelo base conforme a sus términos, pero la licencia no exime de la responsabilidad por los errores jurídicos ni de las advertencias del autor sobre su uso profesional.
- Repositorio con muy baja adopción (23 descargas, 0 likes) y sin benchmarks publicados, lo que impide evaluar su rendimiento de forma objetiva.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/PrincePatel2706/NyayaTrace-Qwen3-1.7B-L-v0.1
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset declarado en la model card: https://huggingface.co/datasets/PrincePatel2706/NyayaTrace-Indian-Criminal-Law-v0.1
- Paper, blog, repositorio de código o demo del proyecto MICO-NYAYA-TRACE: no disponibles en la información proporcionada.
