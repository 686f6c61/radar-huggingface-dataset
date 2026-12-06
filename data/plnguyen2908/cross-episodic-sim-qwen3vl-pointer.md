# plnguyen2908/cross-episodic-sim-qwen3vl-pointer

## Resumen

`plnguyen2908/cross-episodic-sim-qwen3vl-pointer` es un adaptador LoRA de tipo *pointing* (localización visual de objetos mediante coordenadas) construido sobre el modelo multimodal Qwen/Qwen3-VL-8B-Instruct. Lo desarrolla el usuario plnguyen2908 y se emplea como modelo de percepción por defecto en la evaluación doméstica del proyecto de simulación robótica `cross-episode-robotics-sim`, sustituyendo a Molmo2-4B para un vocabulario cerrado de objetos y tiradores de mobiliario.

El adaptador resuelve un problema muy concreto: dada una imagen (típicamente un fotograma de las cámaras de a bordo de un robot, mástil de navegación o muñeca) y una etiqueta textual, devolver un punto 2D en coordenadas relativas 0-1000 sobre el objeto solicitado, en formato JSON estricto. Es relevante porque demuestra que un ajuste fino ligero (QLoRA sobre un VLM de 8B) puede superar ampliamente a un modelo especializado más pequeño en tareas de manipulación doméstica, especialmente en objetos poco representados como los tiradores de puertas y cajones.

El repositorio es pequeño (0,2 GB) porque solo contiene los pesos del adaptador, no el modelo base. La licencia no está declarada en la model card ni en los metadatos de Hugging Face, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha 32) sobre transformer multimodal Qwen3-VL-8B-Instruct; adaptadores en atención y MLP del modelo de lenguaje |
| Parámetros totales | No disponible (el adaptador LoRA; el modelo base Qwen3-VL-8B-Instruct tiene 8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantización | Entrenado con el base en 4-bit nf4 (QLoRA, cómputo bf16, doble cuantización); se recomienda cargar el base en 4-bit nf4 |
| Idiomas soportados | No disponible (las etiquetas de entrenamiento están en inglés) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado a las capas de atención y MLP del modelo de lenguaje de Qwen3-VL-8B-Instruct, entrenado con el modelo base congelado en cuantización 4-bit nf4 (QLoRA) y cómputo en bf16 con doble cuantización. La decodificación recomendada es voraz (greedy). El modelo base es un transformer multimodal con torre visual y modelo de lenguaje, aunque la model card no detalla su configuración interna.

El entrenamiento mezcla por paso tres fuentes: fotogramas del simulador capturados por las dos cámaras del robot (mástil de navegación y muñeca) al inicio de las llamadas de habilidad, incluyendo puertas y cajones parcialmente abiertos (50%); re-renderizados de esos fotogramas en Blender (20%); y muestras reales de pointing de RefCOCO (30%), con un término KL hacia el modelo base congelado sobre las muestras reales para preservar el comportamiento en imágenes reales. Se aplica aumento fotométrico sobre las imágenes sintéticas. El conjunto total es de 10.000 muestras con optimizador AdamW y tasa de aprendizaje 1e-4. El nombre interno del adaptador es `adapter_v7`.

## Capacidades

- Localización visual de objetos (*pointing*): devuelve un punto 2D en coordenadas relativas 0-1000 sobre la imagen de entrada.
- Salida estructurada en JSON estricto: `[{"point_2d": [x, y], "label": "..."}]`, o `[]` si el objeto no es visible.
- Vocabulario cerrado de etiquetas entrenadas: `fridge handle`, `microwave handle`, `cabinet handle`, `drawer handle`, `dining table`, `orange basket`, `purple basket` y objetos domésticos (taza, jarra, cuenco, olla, recipiente de comida, bebida envasada, caja pequeña, con color opcional).
- Robustez ante estados parciales de mobiliario: tiradores con puerta o cajón abiertos entre el 35 % y el 70 %.
- Funcionamiento con dos puntos de vista: cámara de mástil de navegación y cámara de muñeca.
- Capacidades generales heredadas del base Qwen3-VL-8B-Instruct (razonamiento multimodal, generación de texto), aunque el adaptador está especializado y no se documentan.
- No se documenta soporte de tool calling, agentes ni modo *thinking* específico para este adaptador.

## Casos de uso

- Percepción para manipulación doméstica en robot: el adaptador identifica tiradores de frigorífico, microondas, armarios y cajones en los fotogramas de las cámaras de a bordo, permitiendo al planificador de habilidades apuntar y ejecutar agarres; su 95 % de acierto en tiradores cerrados lo hace adecuado como servicio de percepción dedicado.
- Servicio de percepción en simulación: se integra mediante `scripts/serve_sensor_model.py --kind qwen_point` en el pipeline `cross-episode-robotics-sim`, de modo que el bucle de evaluación puede consultar puntos sobre objetos en cada paso de habilidad.
- Detección de contenedores y cestas: localiza cestas naranjas y moradas (97 % de acierto) para tareas de recogida y clasificación de objetos.
- Localización de objetos domésticos para pick-and-place: tazas, cuencos, ollas, recipientes y bebidas envasadas con 99 % de acierto en el conjunto de prueba, útil para seleccionar el objeto a manipular.
- Evaluación de políticas robóticas en entornos simulados: al ser el modelo por defecto de la evaluación doméstica del proyecto, sirve como referencia para comparar políticas entrenadas en simulación.
- Transferencia a imágenes reales: con un 86 % de acierto en 600 fotos reales, puede emplearse en prototipos de percepción sobre imágenes de cámara real antes de desplegar en hardware.
- Anotación asistida de datasets de pointing: la salida JSON con coordenadas normalizadas facilita generar etiquetas preliminares sobre fotogramas de robot que luego se revisan manualmente.

## Benchmarks y rendimiento

Resultados publicados en la model card (primer punto predicho dentro del objetivo):

| Conjunto de prueba | Molmo2-4B | Este adaptador |
|---|---|---|
| 4.412 fotogramas de test del simulador, ambas cámaras | 77 % | 95 % |
| Tiradores de mobiliario, cerrados | 26 % | 95 % |
| Tiradores con puerta o cajón abiertos al 35-70 % (dentro de 8 px) | 29 % | 71 % |
| Objetos domésticos | 87 % | 99 % |
| Cestas | 98 % | 97 % |
| Mesa de comedor, cámara de muñeca | 86 % | 77 % |
| 600 fotos reales | 81 % | 86 % |

Punto débil declarado: la mesa de comedor vista desde la cámara de muñeca cuando un objeto sostenido oculta la mayor parte de ella.

## Requisitos de hardware

- El adaptador en sí ocupa 0,2 GB; el coste real está en el modelo base Qwen3-VL-8B-Instruct.
- Con el base en 4-bit nf4 (configuración de entrenamiento recomendada), la VRAM estimada ronda los 6-8 GB para los pesos más overhead de activaciones y caché KV, aunque no se publican cifras oficiales.
- En bf16 sin cuantizar, el base de 8B requiere aproximadamente 16 GB solo para pesos, más activaciones; una GPU de 24 GB (RTX 4090, A10G, L4) es suficiente para inferencia.
- GPU recomendadas para producción: A100 40/80 GB o H100 para mayor throughput y contexto largo; RTX 4090 o L4 para prototipos y despliegue de baja concurrencia.
- Cabe en GPU de consumo con cuantización 4-bit; en bf16 completo requiere al menos 24 GB.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el base; para servicio se puede usar vLLM o TGI con soporte de adaptadores LoRA, o llama.cpp/Ollama si se convierte a GGUF (no documentado por el autor). El autor proporciona un script de servicio propio (`serve_sensor_model.py`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en pointing (simulador) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3-VL-8B-Instruct) | 8B base + LoRA r=16 | No disponible | 95 % en 4.412 fotogramas | No disponible | Hugging Face (adaptador) |
| Molmo2-4B | 4B | No disponible | 77 % en 4.412 fotogramas | No disponible | Referenciado en la model card |
| Qwen3-VL-8B-Instruct (base sin ajustar) | 8B | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Vocabulario cerrado: el adaptador está entrenado y probado solo para las etiquetas listadas; no se garantiza su comportamiento con etiquetas fuera de ese conjunto.
- Punto débil documentado: la mesa de comedor desde la cámara de muñeca cuando un objeto sostenido la oculta en gran parte (77 % frente al 86 % de Molmo2-4B).
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; además, la licencia del modelo base Qwen3-VL-8B-Instruct condiciona la distribución y el uso del adaptador.
- Idiomas no declarados: las etiquetas de entrenamiento están en inglés, por lo que el rendimiento con prompts en otros idiomas no está verificado.
- Riesgo de alucinación: al ser un VLM generativo, puede devolver coordenadas plausibles para objetos no visibles; el prompt contempla devolver `[]` en ese caso, pero no hay métricas de falsos positivos publicadas.
- Dependencia de la configuración de inferencia: el autor recomienda cargar el base en 4-bit nf4 con doble cuantización y decodificación voraz; otros ajustes pueden degradar los resultados.
- Sesgos: no se documentan análisis de sesgo; el entrenamiento combina imágenes sintéticas de simulador, re-renderizados y RefCOCO, lo que puede introducir sesgos de dominio hacia escenas domésticas simuladas.
- Uso en producción: es un adaptador de investigación con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de validación fuera del proyecto del autor.

## Enlaces

- Hugging Face: https://huggingface.co/plnguyen2908/cross-episodic-sim-qwen3vl-pointer
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio del proyecto: https://github.com/plnguyen2908/cross-episode-robotics-sim
