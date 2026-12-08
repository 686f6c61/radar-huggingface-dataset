# wmghf2023/llm-bench-phone-files

## Resumen

llm-bench-phone-files es un repositorio de artefactos de inferencia publicado por el usuario wmghf2023 en Hugging Face, no un modelo entrenado por el autor. Contiene los pesos del modelo Qwen3.5-4B (licencia Apache-2.0) exportados a tres formatos distintos —MNN, GGUF Q4_1 y ONNX Runtime q4— junto con la estructura de carpetas necesaria para ejecutar un benchmark de runtime en un telefono Android. El objetivo declarado es medir el rendimiento en dispositivo (on-device) de MNN, llama.cpp y ONNX Runtime con un modelo de aproximadamente 4.200 millones de parametros cuantizado a 4 bits.

El repositorio tiene un caracter puramente instrumental: no aporta pesos originales, no documenta el entrenamiento del modelo subyacente y no incluye resultados de benchmarks en la model card. Su interes para desarrolladores radica en que ofrece un conjunto listo para copiar en el almacenamiento del telefono (`Download/llm_bench/{mnn,gguf,onnx}`) y comparar tres stacks de inferencia movil con el mismo modelo y la misma cuantizacion de 4 bits.

La informacion disponible es muy limitada: la model card se reduce a unas pocas lineas, no se especifican licencia del repositorio, idiomas soportados ni pipeline, y el autor lo etiqueta como "(private)". Cualquier dato sobre arquitectura, contexto o entrenamiento debe atribuirse al modelo Qwen3.5-4B de referencia, no a este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (corresponde al modelo subyacente Qwen3.5-4B; no se detalla en la model card) |
| Parametros totales | 4.205.751.296 (segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en tres variantes: MNN (export propio), GGUF Q4_1 (llama.cpp) y ONNX Runtime q4 |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el repositorio; los pesos de origen Qwen3.5-4B se declaran Apache-2.0 en la model card |
| Formato de pesos | ONNX, GGUF (Q4_1), MNN; etiquetas adicionales: imatrix, endpoints_compatible, conversational |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura ni el proceso de entrenamiento en la model card de este repositorio. El autor indica unicamente que los pesos corresponden a Qwen3.5-4B, un modelo de aproximadamente 4.200 millones de parametros con licencia Apache-2.0, y que han sido convertidos mediante tres toolchains: MNN, llama.cpp (export GGUF Q4_1) y ONNX Runtime (export q4). La etiqueta "imatrix" sugiere el uso de matrices de importancia en el proceso de cuantizacion, habitual en flujos de llama.cpp para calibrar cuantizaciones de baja precision.

El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se describen innovaciones tecnicas propias: el valor tecnico esta en la conversion multi-formato y en la estructura de carpetas para el benchmark, no en aportaciones arquitectonicas.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" indica un uso orientado a dialogo.
- Inferencia en dispositivo (on-device) en Android mediante MNN, llama.cpp y ONNX Runtime.
- Ejecucion con cuantizacion de 4 bits en los tres runtimes, lo que permite comparar latencia y consumo entre ellos con el mismo modelo.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que los artefactos pueden servirse a traves de endpoints compatibles.
- Capacidades del modelo subyacente (razonamiento, codigo, matematicas, tool calling, multilingue): no disponibles en la informacion proporcionada.

## Casos de uso

- Benchmark de runtimes moviles: copiar `llm_bench/` en `Download/` del telefono y ejecutar la misma bateria de pruebas sobre MNN, llama.cpp y ONNX Runtime para comparar latencia por token y memoria pico con un modelo de 4B en 4 bits.
- Seleccion de stack de inferencia para una app Android: usar los tres exports para medir cual ofrece mejor throughput en un dispositivo concreto antes de comprometerse con un runtime en produccion.
- Prototipado de asistentes conversacionales offline: desplegar el export GGUF Q4_1 con llama.cpp en el telefono para validar experiencias de chat sin conexion ni coste de API.
- Evaluacion de cuantizacion a 4 bits: comparar la calidad de salida entre MNN, Q4_1 e imatrix/ONNX q4 sobre el mismo conjunto de prompts para detectar degradaciones.
- Pruebas de integracion con ONNX Runtime: validar el pipeline q4 en entornos ONNX antes de trasladarlo a otros dispositivos o plataformas con el mismo runtime.
- Docencia y experimentacion: material listo para talleres sobre inferencia en el borde (edge), donde los alumnos comparan tres toolchains con un unico modelo de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el proposito de ejecutar un benchmark en telefono, pero no incluye cifras de latencia, throughput ni calidad.

## Requisitos de hardware

- VRAM/almacenamiento: el repo ocupa 14,1 GB e incluye los tres exports; cada variante de 4 bits de un modelo de 4.200 millones de parametros ronda los 2-3 GB en disco, por lo que conviene copiar solo la carpeta del runtime que se vaya a probar.
- Memoria en dispositivo: un modelo de 4B en 4 bits requiere del orden de 2,5-3,5 GB de RAM para pesos y estados de inferencia; se recomienda un telefono con 8 GB o mas de RAM para evitar presion del sistema operativo.
- GPU: no aplica en el escenario movil descrito; para escritorio, los exports GGUF Q4_1 pueden ejecutarse con llama.cpp en CPU o en GPU consumer (por ejemplo, RTX 3060/4060 con 8 GB o mas), aunque no se aportan cifras de rendimiento.
- Opciones de despliegue: MNN, llama.cpp (GGUF) y ONNX Runtime, segun los tres exports incluidos.
- Latencia y throughput: no disponibles; precisamente el objetivo del repositorio es medirlos en el dispositivo del usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos moviles | Licencia | Notas |
|---|---|---|---|---|---|
| llm-bench-phone-files (Qwen3.5-4B) | 4.205.751.296 | no disponible | MNN, GGUF Q4_1, ONNX q4 | repositorio: no disponible; pesos: Apache-2.0 | Paquete de benchmark multi-runtime para Android |
| Qwen3.5-4B (modelo de origen) | ~4.200 millones | no disponible | segun el publicador original | Apache-2.0 | Pesos originales; este repo solo aporta conversiones |
| Otros paquetes GGUF de modelos 4B | ~4.000 millones | variable | GGUF | variable | Suelen limitarse a un unico runtime; no incluyen MNN ni ONNX |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado por el autor: cualquier evaluacion de calidad debe atribuirse a Qwen3.5-4B, no a este paquete.
- La model card lo marca como "(private)" y no declara licencia para el repositorio; antes de un uso comercial hay que verificar los terminos del publicador y la licencia Apache-2.0 de los pesos de origen.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo subyacente en la informacion proporcionada.
- La cuantizacion a 4 bits puede degradar la calidad respecto a los pesos originales; el repositorio no documenta evaluaciones de calidad tras la conversion.
- El tamano del repo (14,1 GB) y la inclusion de tres exports duplican el almacenamiento necesario; conviene copiar solo la carpeta del runtime objetivo.
- No se aportan cifras de latencia, memoria ni throughput; el rendimiento dependera del telefono y de la version de cada runtime.
- El nombre del repositorio y la ausencia de documentacion adicional dificultan verificar su procedencia y mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wmghf2023/llm-bench-phone-files
- Modelo de origen citado (Qwen3.5-4B): no disponible en la informacion proporcionada
- MNN: no disponible en la informacion proporcionada
- llama.cpp: no disponible en la informacion proporcionada
- ONNX Runtime: no disponible en la informacion proporcionada
