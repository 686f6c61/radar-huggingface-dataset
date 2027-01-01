# Xylolabs/granite-4.2-3b-NPU40

## Resumen
`granite-4.2-3b-NPU40` es una compilación del decodificador de texto del modelo `ibm-granite/granite-4.2-3b` (revisión `4e9c275e232f10211ec88644d106a1f6a1b60e06`) preparada por Xylolabs Inc. para tarjetas NPU PCIe. No es un modelo nuevo: mantiene los pesos y la arquitectura del Granite 4.2 de 3.000 millones de parámetros de IBM, pero se entrega en un único fichero `.n40pack` generado con `xylo-npu-compiler` y consumible por `xylo-npu-runtime` v0.16.0 o superior.

El paquete aplica cuantización de pesos a 8 bits con activaciones y salidas en 16 bits (`w8a16o16`), lo que reduce el artefacto a 3,98 GB (repo de 4,0 GB) frente a los pesos en precisión completa del modelo base. La ventaja práctica es el despliegue en aceleradores NPU de bajo consumo en lugar de GPU, con el pipeline `text-generation` habitual y soporte declarado para doce idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).

Su relevancia radica en la combinación de un modelo denso de 3B con una licencia propietaria propia aplicada al artefacto compilado, mientras el modelo original sigue bajo Apache 2.0. Para equipos que evaluan inferencia en NPU PCIe, es uno de los pocos empaquetados listos para runtime de Xylolabs, aunque la ausencia de benchmarks publicados y el bajo número de descargas obligan a validar el rendimiento por cuenta propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decodificador de texto, base `ibm-granite/granite-4.2-3b`); detalles internos de capas, cabezas y atención no disponibles |
| Parametros totales | 3B (modelo base `granite-4.2-3b`) |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `w8a16o16` (pesos de 8 bits, activaciones y salidas de 16 bits), formato propietario `n40pack`; también etiquetado como `npu40` / cuantizado |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas) |
| Licencia | `xylolabs-proprietary-1.0` (Xylolabs Proprietary License 1.0) para los ficheros compilados; el modelo original permanece bajo Apache 2.0 |
| Formato de pesos | `n40pack` (fichero `granite42_3b_w8a16o16_global8.n40pack`, 3,98 GB) |
| Tamano del repositorio | 4,0 GB |
| Runtime requerido | `xylo-npu-runtime` v0.16.0 o superior |
| Herramienta de compilacion | `xylo-npu-compiler` |
| Pipeline | `text-generation` |
| Fecha de creacion / actualizacion | 2026-12-29 / 2027-01-01 |
| Descargas / likes | 0 / 2 |

## Arquitectura y entrenamiento
El artefacto contiene únicamente el decodificador de texto de Granite 4.2 3B; no se empaquetan otras cabezas ni componentes multimodales. La arquitectura subyacente es la del modelo base de IBM, un transformer denso de 3.000 millones de parámetros, pero la model card no detalla número de capas, dimensión oculta, tipo de atención ni configuración de RoPE, por lo que esos datos figuran como no disponibles.

El proceso de entrenamiento no se describe en la información disponible: no se indica número de tokens, composición del dataset ni si hubo fases de RLHF o DPO. La única transformación documentada es la compilación y cuantización posteriores al entrenamiento mediante `xylo-npu-compiler`, que genera un paquete `n40pack` con esquema `w8a16o16` (pesos de 8 bits, activaciones y salidas de 16 bits) y un parámetro de agrupación `global8`. No se declaran técnicas de decodificación especulativa, atención lineal ni otras innovaciones adicionales en el paquete.

## Capacidades
- Generación de texto en modo autoregresivo con el pipeline `text-generation`.
- Soporte multilingüe declarado para doce idiomas: inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino.
- Capacidad de razonamiento, código y matemáticas heredada del modelo base `ibm-granite/granite-4.2-3b`, aunque no se publican resultados que lo cuantifiquen en este empaquetado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo de razonamiento explícito, visión, audio): no disponibles; el paquete solo contiene el decodificador de texto.
- Ejecución sobre NPU PCIe mediante `xylo-npu-runtime` v0.16.0 o superior, con pesos cuantizados a 8 bits.

## Casos de uso
- Despliegue en servidores con tarjetas NPU PCIe: el paquete `n40pack` se carga directamente con `xylo-npu-runtime`, lo que permite servir generación de texto sin GPU dedicada y con un artefacto de 3,98 GB por instancia.
- Asistentes multilingües en atenció al cliente: el modelo declara cobertura de doce idiomas, incluidos español, francés, alemán, árabe y chino, lo que permite atender consultas en mercados distintos con un único despliegue.
- Generación y resumen de documentación interna en inglés y lenguas europeas: con un modelo de 3B cuantizado, encaja en tareas de resumen, reescritura y clasificación de documentos donde la latencia importa más que la profundidad de razonamiento.
- Prototipado de pipelines de texto en entornos con presupuesto energético reducido: la combinación de pesos de 8 bits y NPU PCIe reduce el consumo frente a GPU de gama alta, adecuado para pruebas de concepto en edge o en centros de datos con restricciones térmicas.
- Evaluación comparativa de cuantización: el fichero `w8a16o16_global8` sirve para medir la degradación de calidad frente al modelo base Apache 2.0 en tareas concretas del dominio propio antes de adoptar el formato en producción.
- Procesamiento por lotes de textos cortos y medios: el pipeline `text-generation` y el tamaño de 3B permiten ejecutar tareas de clasificación, extracción de entidades o generación de variantes de copy en lotes sobre NPU.
- Integración en entornos regulados donde se exige control de licencias: al separar la licencia propietaria del artefacto compilado de la Apache 2.0 del modelo original, los equipos legales pueden auditar ambos componentes por separado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput para el paquete `n40pack`.

## Requisitos de hardware
- VRAM/VRAM equivalente: el fichero de pesos ocupa 3,98 GB en disco; la memoria necesaria en la NPU durante la inferencia no está publicada.
- GPU recomendadas: no aplica; el artefacto está compilado para tarjetas NPU PCIe con `xylo-npu-compiler` y requiere `xylo-npu-runtime` v0.16.0 o superior.
- Compatibilidad con GPU de consumo: no disponible; el formato `n40pack` no es un formato estándar como GGUF o safetensors y no se declara soporte en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: únicamente el runtime de Xylolabs (`xylo-npu-runtime` v0.16.0+); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/granite-4.2-3b-NPU40` | 3B (denso) | No disponible | `n40pack` (w8a16o16) | Xylolabs Proprietary 1.0 (artefacto); Apache 2.0 (base) | Hugging Face, 0 descargas, 2 likes |
| `ibm-granite/granite-4.2-3b` (modelo base) | 3B (denso) | No disponible | Pesos originales (safetensors, según el repo base) | Apache 2.0 | Hugging Face, modelo oficial de IBM |
| Otros paquetes cuantizados de Granite 4.2 3B (GGUF, etc.) | 3B (denso) | No disponible | GGUF / otros | Según el publicador | No disponible en la información proporcionada |

La comparación con alternativas de la misma categoría (modelos de 3B para generación de texto) no está disponible en la información proporcionada.

## Limitaciones y advertencias
- La licencia `xylolabs-proprietary-1.0` se aplica a los ficheros compilados y a los textos del repositorio; el uso comercial del artefacto `n40pack` está sujeto a los términos de esa licencia, distinta de la Apache 2.0 del modelo base.
- El formato `n40pack` solo es consumible con `xylo-npu-runtime` v0.16.0 o superior; no es portable a llama.cpp, vLLM, Ollama ni a GPU estándar.
- No se publican benchmarks ni métricas de latencia o throughput, por lo que la calidad y el rendimiento deben validarse empíricamente antes de llevarlo a producción.
- La cuantización `w8a16o16` con agrupación `global8` puede introducir degradación en tareas sensibles a precisión (matemáticas, código, razonamiento largo); no hay datos que cuantifiquen esa pérdida.
- La model card no detalla la longitud de contexto, las capas internas ni el dataset de entrenamiento, lo que dificulta evaluar su idoneidad para casos con ventanas largas o dominios específicos.
- Riesgo de alucinación y sesgos: no se documentan análisis de sesgos ni evaluaciones de alucinación en la información disponible, por lo que deben asumirse los riesgos típicos de un modelo de 3B.
- El soporte multilingüe se declara por etiquetas de idioma, pero no se aportan métricas por idioma que confirmen un rendimiento homogéneo en los doce idiomas listados.
- El repositorio tiene 0 descargas y 2 likes, lo que indica un uso muy limitado y poca validación por parte de la comunidad.
- El artefacto contiene únicamente el decodificador de texto; no debe esperarse soporte de visión, audio ni otras modalidades aunque el modelo base las ofrezca en otros repositorios.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-3b-NPU40
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Revisión del modelo base utilizada: https://huggingface.co/ibm-granite/granite-4.2-3b/tree/4e9c275e232f10211ec88644d106a1f6a1b60e06
- Repositorio del compilador: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio de referencia de assets y herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia del artefacto: https://huggingface.co/Xylolabs/granite-4.2-3b-NPU40/blob/main/LICENSE
- Licencia del modelo original: https://huggingface.co/Xylolabs/granite-4.2-3b-NPU40/blob/main/LICENSE-ORIGINAL
- Aviso de atribución: https://huggingface.co/Xylolabs/granite-4.2-3b-NPU40/blob/main/NOTICE
