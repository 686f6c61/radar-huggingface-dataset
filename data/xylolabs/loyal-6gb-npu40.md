# Xylolabs/loyal-6gb-NPU40

## Resumen

loyal-6gb-NPU40 es un paquete de pesos cuantizados y compilados del decodificador de texto del modelo LoyalAI/loyal-6gb (revision `5a1e0aadca6e25468146e0ef18e1f191102de693`), preparado por Xylolabs Inc. para ejecutarse en una tarjeta aceleradora NPU conectada por PCIe. No es un modelo nuevo: es una conversión del modelo base a un formato propietario llamado `n40pack`, con pesos en 4 bits y activaciones en 16 bits, generado mediante la herramienta `xylo-npu-compiler` del propio fabricante.

El paquete ocupa 16,25 GB en un único fichero y se carga con `xylo-npu-runtime` v0.16.0 o superior. Los metadatos del repositorio apuntan a la familia Qwen3 8B y a GDN (gated delta networks) como base arquitectónica, además de etiquetas de cuantización ternaria, aunque la model card no detalla la arquitectura interna. El modelo base está bajo Apache 2.0, pero los ficheros compilados y los textos asociados pasan a la licencia propietaria Xylolabs Proprietary License 1.0.

Su relevancia es acotada: interesa a quienes ya dispongan de hardware NPU de Xylolabs y necesiten desplegar el modelo base en ese acelerador concreto. Para cualquier otro entorno (GPU NVIDIA, CPU, Apple Silicon) estos pesos no son utilizables directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto basado en Qwen3 8B con GDN (segun etiquetas del repositorio; no detallado en la model card) |
| Parametros totales | No disponible en la model card; el modelo base se denomina loyal-6gb y las etiquetas apuntan a qwen3_8 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en 4 bits, activaciones en 16 bits; etiqueta adicional "ternary" sin detalle |
| Idiomas soportados | No disponible |
| Licencia | Xylolabs Proprietary License 1.0 para los ficheros compilados; Apache 2.0 para el modelo original |
| Formato de pesos | `.n40pack` (16,25 GB), formato propietario para NPU; no safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura ni el proceso de entrenamiento. Lo único que indica es que estos ficheros contienen el decodificador de texto de LoyalAI/loyal-6gb en una revision concreta, compilado para una tarjeta NPU PCIe mediante `xylo-npu-compiler`. Las etiquetas del repositorio señalan `qwen3_8` y `gdn`, lo que sugiere una base Qwen3 de 8.000 millones de parámetros con capas de tipo gated delta network, pero no hay confirmación explícita en el texto de la model card.

Tampoco se detallan tokens de entrenamiento, composición del dataset, ni si hubo fases de RLHF o DPO. La operación realizada por Xylolabs es de cuantización y compilación, no de entrenamiento: se toma el modelo base y se transforma a un formato ejecutable en su acelerador, con reducción de precisión a 4 bits en pesos y 16 bits en activaciones.

## Capacidades

- Generación de texto en modo decodificador, heredada del modelo base LoyalAI/loyal-6gb.
- Ejecución en tarjetas NPU PCIe de Xylolabs mediante `xylo-npu-runtime` v0.16.0 o superior.
- Carga de un único fichero `.n40pack` de 16,25 GB.
- Capacidades específicas de razonamiento, código, matemáticas o visión: no disponibles en la información proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el campo de idiomas del repositorio está vacío.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Despliegue en infraestructura NPU propia: equipos que ya operen tarjetas NPU PCIe de Xylolabs pueden cargar el `.n40pack` con `xylo-npu-runtime` y servir generación de texto sin pasar por GPUs NVIDIA. Es el caso de uso principal y prácticamente el único documentado.
- Evaluación de la cadena de herramientas de Xylolabs: el paquete permite probar `xylo-npu-compiler` y `xylo-npu-runtime` de extremo a extremo con un modelo de referencia de 8B, útil para validar versiones del runtime antes de compilar modelos propios.
- Servicio de texto interno con huella reducida: los pesos en 4 bits rebajan el requisito de memoria frente a la precisión original, lo que facilita atender cargas de generación de texto en un nodo con acelerador dedicado.
- Integración en pipelines de generación de contenido: al ser un modelo de texto de propósito general, puede emplearse en tareas de redacción, resumen o extracción sobre documentos, siempre que el entorno de ejecución sea la NPU compatible.
- Prototipado de comparativas de cuantización: permite medir la degradación de calidad de 16 bits a 4 bits frente al modelo base original en el mismo conjunto de pruebas.
- No recomendado para despliegues en GPU, CPU o entornos cloud estándar: el formato `.n40pack` no es portable fuera del runtime de Xylolabs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Acelerador: tarjeta NPU PCIe de Xylolabs; el formato `.n40pack` está compilado específicamente para ella y no se ejecuta en GPUs NVIDIA, AMD, CPU ni Apple Silicon.
- Tamaño en disco: 16,25 GB para el único fichero `loyal-6gb-npu40.n40pack`.
- Memoria del dispositivo: no disponible; la model card no indica el consumo de memoria del acelerador, aunque el fichero de 16,25 GB marca un mínimo de espacio de almacenamiento y un requisito de memoria al menos comparable.
- Software: `xylo-npu-runtime` v0.16.0 o superior.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no aplicables, el formato no es compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| loyal-6gb-NPU40 | No disponible (base tipo Qwen3 8B segun etiquetas) | No disponible | `.n40pack` | Xylolabs Proprietary 1.0 | NPU PCIe de Xylolabs |
| LoyalAI/loyal-6gb | No disponible | No disponible | No disponible | Apache 2.0 | Segun runtime del modelo base |
| Qwen3 8B | 8B aprox. (segun la etiqueta qwen3_8) | No disponible en esta ficha | Safetensors, GGUF y otros | Apache 2.0 | GPU, CPU, varios runtimes |

La comparación se limita a licencia y soporte de hardware; no hay datos de rendimiento para ninguno de los tres en la información disponible.

## Limitaciones y advertencias

- Restricción de hardware severa: los pesos solo funcionan en tarjetas NPU de Xylolabs con `xylo-npu-runtime` v0.16.0 o superior. No hay ruta de conversión a GGUF ni a safetensors documentada.
- Licencia propietaria: los ficheros compilados y los textos asociados quedan bajo Xylolabs Proprietary License 1.0, más restrictiva que el Apache 2.0 del modelo original. Hay que revisar el fichero LICENSE antes de cualquier uso comercial.
- Cuantización agresiva: pesos en 4 bits y etiqueta "ternary" sin detalle; no se publican evaluaciones de la pérdida de calidad respecto al modelo base.
- Sin datos de benchmarks, contexto, idiomas ni sesgos: la ausencia de esta información impide estimar el comportamiento en producción.
- Riesgo de alucinación: no evaluado en la información disponible; debe asumirse el riesgo habitual de un modelo de texto generativo.
- Repositorio con 0 descargas y 1 like en el momento de la consulta, creado el 29 de diciembre de 2026: ecosistema de usuario muy reducido y soporte comunitario limitado.
- Solo se incluye el decodificador de texto; si el modelo base tuviera otras componentes (por ejemplo, visión), no están en este paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/loyal-6gb-NPU40
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb (revision `5a1e0aadca6e25468146e0ef18e1f191102de693`)
- Compilador: https://github.com/XylolabsInc/xylo-npu-compiler
- Runtime: https://github.com/XylolabsInc/xylo-npu-runtime
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
