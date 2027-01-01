# Xylolabs/Ornith-1.5-9B-NPU40

## Resumen

Ornith-1.5-9B-NPU40 es el decodificador de texto del modelo Ornith-1.5-9B, un transformer de 9.000 millones de parámetros derivado de la familia Qwen3.5, compilado por Xylolabs Inc. para ejecutarse en tarjetas NPU PCIe concretas mediante su cadena de herramientas propietaria. No se trata de un modelo nuevo: es una versión cuantizada y empaquetada del modelo base `ornith-ai/Ornith-1.5-9B` (revisión `489cb97981b8654bcfcf30ce1f94ed1b62e07b53`), orientada a despliegue en hardware acelerador específico en lugar de GPU convencional.

El paquete contiene un único artefacto en formato `.n40pack` con pesos de 8 bits, activaciones de 16 bits y un parámetro de precisión global de 8 (denominado `w8a16o16_global8`), con un tamaño de 10,07 GB. Se carga con `xylo-npu-runtime` v0.16.0 o posterior y se genera con `xylo-npu-compiler`. Resulta relevante ahora porque muestra la aparición de formatos de pesos y runtimes propietarios para NPUs discretas, un nicho distinto del ecosistema GGUF/safetensors dominante en inferencia local.

La disponibilidad es muy limitada: 0 descargas y 1 like en el momento de la consulta, licencia propietaria sobre los ficheros compilados y ausencia total de datos de benchmarks, idiomas o hardware detallado en la información publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según tags del repositorio); detalles internos no disponibles |
| Parametros totales | 9B (nombre del modelo, no se detalla el desglose) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Un único paquete: `ornith15_9b_w8a16o16_global8.n40pack` (pesos 8 bits, activaciones 16 bits, precisión global 8) |
| Idiomas soportados | No disponibles |
| Licencia | `xylolabs-proprietary-1.0` sobre los ficheros compilados; modelo original MIT; Qwen3.5 upstream Apache 2.0 |
| Formato de pesos | `.n40pack` (formato propietario para NPU); 10,07 GB |
| Tamano del repositorio | 10,1 GB |
| Carga y ejecución | `xylo-npu-runtime` v0.16.0 o superior |
| Compilación | `xylo-npu-compiler` |
| Tarea declarada | `text-generation` |
| Hardware objetivo | Tarjeta NPU PCIe |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B es un transformer de 9.000 millones de parámetros construido sobre Qwen3.5, según el tag `qwen3_5` y la referencia explícita a la licencia Apache 2.0 de Qwen3.5. Esta versión NPU40 no incorpora entrenamiento adicional: los tags `base_model_relation: quantized` y la descripción de la model card dejan claro que se trata de una compilación del decodificador de texto del modelo original, no de un modelo reentrenado. No se publican datos sobre número de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO, ni para el modelo base en esta información.

La innovación técnica reside en el formato de destino. El compilador `xylo-npu-compiler` traduce los pesos a `.n40pack`, un contenedor ejecutable para NPU con cuantización mixta: pesos de 8 bits, activaciones de 16 bits y un ajuste global de 8 bits. El parámetro `global8` sugiere una cuantización global de escala o de estadísticos, pero el esquema exacto no está documentado en la información disponible. El runtime `xylo-npu-runtime` v0.16.0 o superior es necesario para cargar el paquete. No consta soporte de decodificación especulativa, atención lineal ni otras optimizaciones indicadas en la model card.

## Capacidades

- Generación de texto en modo autocompletado o completado, según la tarea declarada `text-generation`.
- Ejecución en tarjetas NPU PCIe de Xylolabs, fuera del ecosistema GPU habitual.
- Carga mediante `xylo-npu-runtime` v0.16.0 o posterior.
- Capacidad de razonamiento y conocimiento general heredada del modelo base Ornith-1.5-9B, aunque el paquete solo incluye el decodificador de texto.
- No consta soporte explícito de tool calling o function calling en la información publicada.
- No consta soporte de agentes ni de razonamiento multi-paso documentado.
- No consta capacidad multimodal: la card indica explícitamente que los ficheros contienen el decodificador de texto.
- Idiomas no disponibles.
- No se declara modo de razonamiento ni etiquetas think en la model card.

## Casos de uso

- Prototipado en NPUs PCIe de Xylolabs: permitir la carga de un modelo de 9B con cuantización de 8 bits en tarjetas no-GPU, para validar pipelines de inferencia antes de pasar a producción.
- Puesta en marcha de nuevas tarjetas NPU: el paquete funciona como aplicación de referencia para comprobar que `xylo-npu-runtime` v0.16.0 o superior y los drivers PCIe están correctamente instalados.
- Inferencia de texto offline en entornos con restricciones de GPU: al ejecutarse sobre NPU dedicada, puede ocupar un nodo de servidor donde la GPU está reservada para otras cargas.
- Integración de un decodificador de texto de 9B en sistemas de generación documental cuya infraestructura ya sea NPU de Xylolabs.
- Evaluación comparativa del impacto de la cuantización w8a16o16_global8 frente a la versión original en safetensors, para medir degradación de calidad y velocidad.
- Generación de respuestas conversacionales en aplicaciones de asistente interno, siempre que la ventana de contexto y los idiomas del modelo base se confirmen previamente, ya que no están documentados aquí.
- Base para pipelines de ajuste fino posterior sobre el modelo original Ornith-1.5-9B, usando este paquete solo como referencia de despliegue cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ningún otro dato de evaluación, ni tampoco mediciones de throughput o latencia en la NPU objetivo.

## Requisitos de hardware

- Tarjeta NPU PCIe compatible con `xylo-npu-compiler` y con el formato `.n40pack`; el modelo de tarjeta concreto no está especificado en la información disponible.
- Espacio de almacenamiento de 10,07 GB para el archivo `ornith15_9b_w8a16o16_global8.n40pack`.
- Runtime `xylo-npu-runtime` v0.16.0 o superior.
- No consta versión GGUF, safetensors propia ni paquete para GPU, CPU o Apple Silicon; el único artefacto publicado está orientado a NPU.
- No es ejecutable en GPU de consumo (RTX 4090, etc.) con este repositorio: el formato `.n40pack` requiere el runtime de Xylolabs.
- Opciones de despliegue: únicamente `xylo-npu-runtime`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-9B-NPU40 | 9B | No disponible | `.n40pack` (w8a16o16) | Xylolabs Proprietary 1.0 (compilados); MIT (base) | NPU PCIe Xylolabs | Repo público, 0 descargas, 1 like |
| Modelo base Ornith-1.5-9B | 9B | No disponible | No disponible en esta ficha | MIT | GPU/CPU genérico | No consultado en esta ficha |
| Qwen3.5 (familia) | Variable | No disponible | Por confirmar | Apache 2.0 | GPU genérico | Referencia upstream |

La comparativa cuantitativa con alternativas de la misma categoría no está disponible: no se han publicado benchmarks ni especificaciones de contexto y rendimiento.

## Limitaciones y advertencias

- Sesgos desconocidos: no hay documentación sobre datos de entrenamiento del modelo base ni evaluación de sesgos.
- Riesgo de alucinación no cuantificado: al no haber benchmarks ni evaluaciones publicadas, no es posible acotar la calidad frente al modelo original.
- Idiomas y contexto no documentados: cualquier caso de uso multilingüe o con ventanas grandes exige verificarlo antes con el modelo base.
- Licencia restrictiva sobre los artefactos compilados: la Xylolabs Proprietary License 1.0 impide asumir los mismos derechos que la licencia MIT del modelo original; es necesario revisar el fichero `LICENSE` antes de uso comercial.
- Dependencia fuerte del ecosistema propietario: formato `.n40pack` y runtime `xylo-npu-runtime` v0.16.0 o superior, además de hardware NPU específico, lo que complica la portabilidad.
- El paquete solo contiene el decodificador de texto: si el modelo base tenía componentes adicionales (visión, etc.), no están incluidos.
- Versión muy reciente y sin adopción verificable: 0 descargas y 1 like en el momento de la consulta, lo que hace recomendable validar el funcionamiento en pruebas controladas antes de producción.
- No se proporciona información sobre la degradación de calidad esperada al pasar de la precisión original a w8a16o16_global8.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-NPU40
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/tree/489cb97981b8654bcfcf30ce1f94ed1b62e07b53
- Repositorio `xylo-npu-compiler`: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio `xylo-npu-runtime`: https://github.com/XylolabsInc/xylo-npu-runtime
- Repositorio `tensix-bfp-gptq` (recursos gráficos y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia propietaria y avisos: https://huggingface.co/Xylolabs/Ornith-1.5-9B-NPU40/blob/main/LICENSE y https://huggingface.co/Xylolabs/Ornith-1.5-9B-NPU40/blob/main/NOTICE
- Licencia Qwen3.5 upstream (Apache 2.0): https://huggingface.co/Xylolabs/Ornith-1.5-9B-NPU40/blob/main/UPSTREAM_QWEN_LICENSE
