# XformAI-india/Qwen3-0.6B-xrt

## Resumen

Qwen3-0.6B-xrt es un conjunto de empaquetados (packs) del modelo Qwen/Qwen3-0.6B de Alibaba Qwen, publicados por XformAI-india para su propio runtime XformAI (formato `.xrt`). No se trata de un modelo nuevo ni de un fine-tune con datos adicionales: los pesos son los del checkpoint original de Qwen3-0.6B, reempaquetados a distintas anchuras de cuantizacion (q16, q8, q6, q5, q4 y q3) para su ejecucion en el runtime propietario de XformAI, orientado a dispositivos moviles.

El interes del artefacto es practico: ofrece variantes comprimidas que van desde 1196 MB (q16) hasta 321 MB (q3), con metricas de fidelidad frente al modelo publicado (porcentaje de coincidencia en el siguiente token) y velocidades medidas en un telefono con SoC MediaTek Dimensity 1200 usando CPU a 4 hilos. El modelo base Qwen3-0.6B es un transformer denso de 0,6 mil millones de parametros de la familia Qwen3, pensado para despliegue en entornos con recursos limitados.

La relevancia es acotada: el repo tiene 0 descargas y 0 likes en el momento de la consulta, y su utilidad esta ligada a la adopcion del runtime XRT de XformAI. Para quien no use ese runtime, el interes esta en las tablas de compromiso tamano/fidelidad/velocidad, no en los pesos en si, que son identicos al modelo base y estan disponibles por separado en formato estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-0.6B); empaquetado para runtime XRT |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (corresponde a la del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | q16, q8, q6, q5, q4, q3 (anchuras del runtime XRT) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (runtime XformAI); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto no introduce entrenamiento nuevo: cada pack se genera directamente desde el checkpoint original de Qwen3-0.6B, no desde otro pack previo, segun indica la model card (generados el 2026-12-04). La arquitectura subyacente es la del modelo base, un transformer denso de 0,6B parametros de la familia Qwen3; la model card no detalla capas, atencion ni composicion del dataset de entrenamiento original.

La innovacion tecnica esta en el empaquetado y el runtime, no en el modelo. La model card reporta dos metricas por variante: el porcentaje de coincidencia del siguiente token respecto al modelo publicado (100% en q16 y q8, 97,9% en q6, 95,8% en q5, 91,7% en q4 y q3) y la velocidad en tokens por segundo medida en un Dimensity 1200 (CPU, 4 hilos) tanto en linea de comandos como dentro de la app. No se documentan tecnicas de decodificacion especulativa, atencion lineal ni RLHF/DPO especificos de este empaquetado.

## Capacidades

- Generacion de texto y respuesta a preguntas simples, heredadas del modelo base Qwen3-0.6B.
- Aritmetica basica: la model card verifica respuestas correctas a "12 plus 30?" en todas las variantes.
- Conocimiento factico basico: responde correctamente a "Capital of France?" en todas las variantes.
- Ejecucion en CPU de dispositivos moviles mediante el runtime XRT, con hilos configurables (4 hilos en las pruebas reportadas).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada para este empaquetado.

## Casos de uso

- Inferencia local en Android de gama media: los packs q4 (376 MB) y q3 (321 MB) permiten ejecutar generacion de texto en un Dimensity 1200 a 38-44 tokens/s en linea de comandos, adecuado para asistentes offline sin conexion.
- Autocompletado y teclados predictivos: el pack q8 (602 MB) mantiene el 100% de coincidencia en el siguiente token respecto al modelo publicado, lo que lo hace apto para prediccion de texto donde la fidelidad es critica.
- Respuestas a preguntas cerradas en apps moviles: la model card verifica respuestas correctas a preguntas factuales y aritmeticas simples en todas las anchuras, util para FAQs y calculos basicos integrados en aplicaciones.
- Prototipado rapido de funcionalidades de IA en movil: el pack q3 permite iterar con un binario de 321 MB, aceptando una perdida de fidelidad (91,7%) a cambio de menor huella de almacenamiento y memoria.
- Despliegue en dispositivos con almacenamiento restringido: la progresion de tamanos (1196 MB a 321 MB) permite elegir la anchura segun el presupuesto de disco del dispositivo objetivo.
- Evaluacion comparativa de cuantizaciones: las tablas de fidelidad y velocidad por anchura sirven para decidir el compromiso tamano/calidad/rendimiento antes de integrar el runtime XRT en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas internas de fidelidad y velocidad:

| Pack | Tamano | Coincidencia siguiente token | Linea de comandos (tok/s) | En la app (tok/s) |
|---|---|---|---|---|
| q16 | 1196 MB | 100% | 16 | 12 |
| q8 | 602 MB | 100% | 39 | 34 |
| q6 | 525 MB | 97,9% | 39 | 34 |
| q5 | 451 MB | 95,8% | 38 | 34 |
| q4 | 376 MB | 91,7% | 44 | 38 |
| q3 | 321 MB | 91,7% | 44 | 38-39 |

Medido en un MediaTek Dimensity 1200 (CPU, 4 hilos). La model card advierte que en q3 las explicaciones fallan donde las anchuras mayores no lo hacen.

## Requisitos de hardware

- VRAM/RAM estimada: proporcional al tamano del pack; desde ~321 MB (q3) hasta ~1196 MB (q16) de pesos, mas overhead del runtime.
- GPU recomendadas: no aplica; las mediciones reportadas son en CPU de movil (Dimensity 1200).
- Cabe en GPU consumer: no disponible; el runtime XRT esta orientado a CPU movil segun la model card.
- Opciones de despliegue: exclusivamente el runtime XformAI (formato `.xrt`); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12-44 tokens/s segun anchura y modo (app o linea de comandos) en el dispositivo de prueba citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-xrt | 0,6B | no disponible | `.xrt` | Apache 2.0 | Runtime XformAI |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible | safetensors y otros estandar | Apache 2.0 | Hugging Face, ampliamente soportado |
| Otros empaquetados GGUF de Qwen3-0.6B | 0,6B | no disponible | GGUF | Apache 2.0 | llama.cpp, Ollama y derivados |

La diferencia practica frente al modelo base y a los empaquetados GGUF es el formato propietario `.xrt` y las metricas de velocidad en movil; en calidad, los pesos son identicos al base.

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son los de Qwen3-0.6B; no aporta capacidades adicionales sobre el base.
- Formato propietario `.xrt`: solo usable con el runtime XformAI, lo que limita portabilidad e integracion frente a safetensors o GGUF.
- La variante q3 degrada la calidad en explicaciones, segun la propia model card.
- Las velocidades reportadas corresponden a un unico dispositivo (Dimensity 1200, CPU, 4 hilos); no son extrapolables a otros SoC.
- No hay datos de sesgos, alucinacion ni rendimiento multilingue especificos de este empaquetado; deben asumirse los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del runtime XRT, que no se detallan en la informacion disponible.
- Repo con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/Qwen3-0.6B-xrt
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
