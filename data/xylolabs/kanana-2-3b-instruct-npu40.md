# Xylolabs/kanana-2-3b-instruct-NPU40

## Resumen

`Xylolabs/kanana-2-3b-instruct-NPU40` es una compilación del decodificador de texto del modelo surcoreano `kakaocorp/kanana-2-3b-instruct` (revisión `6a5d7889964c4c590299d16e309eabab1f73f8a9`) preparada por Xylolabs para ejecutarse en tarjetas NPU PCIe mediante su herramienta `xylo-npu-compiler`. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales a un formato propietario empaquetado (`.n40pack`) con cuantización W8A16.

El modelo base es el miembro de 3.000 millones de parámetros de la serie Kanana-2 SLM de Kakao Corp., una familia de pequeños modelos de lenguaje (3B, 1.3B y 0.9B) orientada a inferencia eficiente, con soporte nativo de coreano e inglés y una ventana de contexto de 32.768 tokens. Kanana-2-3B se preentrenó desde cero sobre clústeres de TPU y se afinó con supervisión y aprendizaje por refuerzo.

La relevancia de este repositorio es de nicho: permite desplegar el decodificador de Kanana-2-3B en hardware NPU de Xylolabs, pero los archivos publicados usan el layout de contenedor anterior, por lo que el runtime `npu40-rt` solo podrá cargarlos cuando se sustituyan por copias convertidas. La licencia es propietaria de Xylolabs y hereda restricciones del acuerdo original de Kakao.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Kanana-2-3B); layout híbrido de atención con ventana deslizante 3:1 y atención completa en el modelo base |
| Parametros totales | Aproximadamente 3.000 millones (modelo base; no se detalla el recuento exacto del paquete compilado) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens (valor declarado para la serie Kanana-2) |
| Tipos de cuantizacion | W8A16 (Global8), según el archivo publicado |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | `xylolabs-proprietary-1.0` (archivos compilados); modelo original bajo Kanana Open License Agreement |
| Formato de pesos | `.n40pack` (formato empaquetado propietario de Xylolabs, 3,89 GB); no son pesos safetensors ni GGUF estándar |
| Tamano del repositorio | 3,9 GB |
| Pipeline | text-generation |
| Runtime requerido | NPU PCIe con `npu40-rt` (carga pendiente de conversión de layout) |

## Arquitectura y entrenamiento

El modelo subyacente, `kanana-2-3b-instruct`, es un transformer decoder-only preentrenado desde cero sobre clústeres de TPU y posteriormente sometido a supervisión fina (SFT) y aprendizaje por refuerzo para mejorar el seguimiento de instrucciones y el razonamiento. La serie Kanana-2 emplea un tokenizador propio que, según Kakao, mejora más de un 30 % la eficiencia de tokenización en coreano respecto a la generación anterior, y soporta de forma nativa contextos de hasta 32.768 tokens. En los modelos derivados de 1.3B se aplica un layout híbrido de atención con ventana deslizante (SWA) en proporción 3:1 con atención completa, con ventana de 1.024 tokens y YaRN en las capas de atención completa, lo que reduce el uso de caché KV hasta un ~72,7 % a 32K de contexto; no se confirma que este layout se aplique al paquete NPU de 3B, que hereda la arquitectura de su base.

Por parte de Xylolabs, el repositorio no documenta un proceso de entrenamiento adicional. La transformación consiste en compilar el decodificador de texto del modelo base con `xylo-npu-compiler` y cuantizarlo a W8A16 en formato Global8, empaquetado en un único archivo `.n40pack` de 3,89 GB. No se publican detalles sobre calibración, pérdida de precisión ni composición del dataset original de Kanana-2 más allá de la nota de Kakao de que no se emplearon datos de usuarios de Kakao en preentrenamiento ni postentrenamiento.

## Capacidades

- Generación de texto en coreano e inglés, con seguimiento de instrucciones entrenado mediante SFT y RL.
- Razonamiento y tareas de conocimiento general, heredadas del modelo base.
- No se declara soporte de tool calling ni function calling en la información disponible.
- No se declara soporte específico de agentes o razonamiento multi-paso más allá de las capacidades del modelo base.
- Capacidad multilingüe limitada a coreano e inglés según las etiquetas del repositorio.
- No se declara visión, audio, modo thinking ni capacidades multimodales.
- Ejecución orientada a inferencia en acelerador NPU PCIe mediante el formato `.n40pack` propietario.

## Casos de uso

- Atención al cliente en coreano: el modelo base está optimizado para coreano con un tokenizador que mejora un 30 % la eficiencia frente a la generación previa, lo que reduce coste por conversación en chats de soporte multi-turno.
- Procesamiento de documentos largos en coreano e inglés: con hasta 32.768 tokens de contexto, puede resumir informes, contratos o expedientes sin fragmentación agresiva.
- Asistente de texto integrado en dispositivos locales de habla coreana: al ser un modelo de 3B cuantizado a W8A16, ocuparía un espacio de pesos cercano a 3,89 GB, adecuado para despliegue en hardware dedicado.
- Generación asistida de contenido bilingüe coreano-inglés para marketing, soporte o documentación técnica.
- Clasificación y extracción de información en pipelines de texto de bajo coste, aprovechando el tamaño reducido del modelo.
- Evaluación de hardware NPU de Xylolabs: el repositorio sirve como prueba de concepto del flujo `xylo-npu-compiler` y del runtime `npu40-rt`, aunque requiere convertir el layout antes de poder cargarlo.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al modelo base (`kanana-2-3b-base`) y no al paquete NPU cuantizado. Solo se dispone del resultado de MMLU (5-shot) que aparece en la información proporcionada:

| Benchmark | Metrica | Shot | kanana-2-3b-base | kanana-2-1.3b-base | Qwen3-1.7B-Base |
|---|---|---|---|---|---|
| MMLU | acc | 5 | 62,77 | 56,49 | 62,32 |

No se han publicado resultados de benchmarks específicos del paquete `kanana-2-3b-instruct-NPU40`, ni de la versión instruct en el material disponible.

## Requisitos de hardware

- El repositorio está diseñado para tarjetas NPU PCIe de Xylolabs con runtime `npu40-rt`; no es un formato estándar ejecutable en GPU o CPU convencional.
- Tamaño del archivo de pesos: 3,89 GB en W8A16 (Global8), lo que implica al menos 4 GB de memoria en el acelerador para alojar los pesos, más el espacio de activaciones y caché KV.
- Con 32K de contexto, la memoria de activación y KV puede crecer significativamente por encima de los pesos; la reducción de caché KV del ~72,7 % documentada aplica al layout SWA de los modelos de 1.3B, no está confirmado para el paquete de 3B.
- No se documenta soporte en GPU como A100, H100 o RTX 4090, ni en CPU con llama.cpp u Ollama, dado el formato propietario.
- Opciones de despliegue: exclusivamente la pila de Xylolabs (`xylo-npu-compiler` para compilación y `npu40-rt` para inferencia), pendiente de conversión de layout.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU 5-shot (base) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/kanana-2-3b-instruct-NPU40` | ~3B | 32.768 | No disponible (hereda base: 62,77) | Xylolabs Propietaria 1.0 + Kanana Open License | NPU PCIe de Xylolabs |
| `kakaocorp/kanana-2-3b-instruct` | ~3B | 32.768 | 62,77 (base) | Kanana Open License | Pesos HF estándar |
| `kakaocorp/kanana-2-1.3b-instruct` | ~1,3B | 32.768 | 56,49 (base) | Kanana Open License | Pesos HF estándar |
| Qwen3-1.7B-Base | 1,7B | No disponible en la información | 62,32 | No disponible en la información | Pesos HF estándar |

La ventaja principal del repositorio NPU es su formato compilado y cuantizado para hardware dedicado, pero su portabilidad es muy inferior a la de los pesos originales.

## Limitaciones y advertencias

- El paquete usa un layout de contenedor anterior: `npu40-rt` solo podrá cargar los archivos cuando se reemplacen por copias convertidas en este repositorio.
- El formato `.n40pack` es propietario y no es compatible con herramientas estándar como llama.cpp, vLLM, TGI, Ollama o transformers.
- Licencia Xylolabs Propietaria 1.0 sobre los archivos compilados; además rige la Kanana Open License Agreement de Kakao Corp., que restringe el uso a desarrollo y servicios propios y exige una licencia separada de Kakao para la distribución comercial embebida en dispositivos de terceros.
- El uso debe cumplir las leyes aplicables y las directrices de IA responsable de Kakao; la obligación se extiende a terceros que reciban los archivos.
- Solo se declaran idiomas coreano e inglés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación propio de modelos de 3B; no se publican evaluaciones específicas de esta cuantización (W8A16 Global8) frente al original.
- No se han publicado resultados de benchmarks del paquete cuantizado, por lo que la degradación por cuantización es desconocida.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; comunidad mínima y soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-NPU40
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Revisión del modelo base enlazada: https://huggingface.co/kakaocorp/kanana-2-3b-instruct/tree/6a5d7889964c4c590299d16e309eabab1f73f8a9
- Colección Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao sobre Kanana-2: https://tech.kakao.com/posts/826
- Compilador NPU de Xylolabs: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio de assets/compilación: https://github.com/XylolabsInc/tensix-bfp-gptq
- Directrices de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
