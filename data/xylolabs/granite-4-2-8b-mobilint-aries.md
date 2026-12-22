# Xylolabs/granite-4.2-8b-Mobilint-ARIES

## Resumen

Granite-4.2-8B-Mobilint-ARIES es un empaquetado cuantizado del modelo IBM Granite-4.2-8B, un transformer denso decoder-only de 8.000 millones de parámetros con soporte nativo de razonamiento (etiquetas think) y una ventana de contexto de 128K tokens, ampliable a 512K. La versión que nos ocupa no es el modelo original, sino un bundle `.mxqpack` preparado por Xylolabs para ejecutarse sobre la NPU Mobilint ARIES (MLA100), compilado con `aries-open-compiler` y pensado para el runtime `aries-open-runtime`.

El interés de esta ficha radica en que permite ejecutar un modelo de razonamiento de 8B sobre hardware de aceleración dedicado (NPU) con cuantización W8A16 (Global8), manteniendo una fidelidad alta frente al modelo en FP32: KL de 0,0077 en WikiText-2 (97,66 % top-1) y KL de 0,0048 en diálogo EN+KO (98,83 % top-1). El bundle ocupa 9,28 GB y requiere 7,86 GiB de DRAM en la NPU.

Es un proyecto comunitario independiente, no afiliado ni respaldado por Mobilint, Inc., distribuido bajo licencia Apache 2.0 y heredero directo de la licencia y las capacidades del modelo base de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (GraniteForCausalLM) |
| Parametros totales | 8B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K nativo, extensible a 512K |
| Tipos de cuantizacion | W8A16 (Global8), empaquetado en `.mxqpack` |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundle para NPU Mobilint ARIES); el modelo base usa safetensors en bfloat16 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso decoder-only de IBM (clase `GraniteForCausalLM`), derivado de Granite-4.1-8B-Base, con 8.000 millones de parámetros y precisión bfloat16 en su versión original. La generación Granite 4.2 introduce razonamiento nativo mediante cadenas de pensamiento (etiquetas think) y modos flexibles de pensamiento: completo (por defecto), sin pensamiento y de bajo esfuerzo, lo que permite ajustar profundidad frente a latencia por consulta.

Esta variante concreta ha sido cuantizada a W8A16 (esquema Global8) y empaquetada por Xylolabs con `aries-open-compiler` (commit `f60f173`) para el runtime `aries-open-runtime` (>= `ac6bfd3`) y el driver `aries-open-driver` (`13c3856`). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento paso a paso mediante etiquetas think.
- Modos de razonamiento configurables: completo, sin pensamiento y de bajo esfuerzo.
- Generación de código y tareas de matemáticas y lógica multi-paso.
- Soporte de tool calling y function calling, orientado a flujos agénticos.
- Flujos de agentes y razonamiento multi-paso.
- Capacidad multilingüe en 12 idiomas (inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino).
- Diálogo multi-turno con contexto largo (128K tokens nativos).
- Ejecución sobre NPU Mobilint MLA100 mediante el runtime `aries-rt` (v0.2.1 o superior).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 128K tokens de ventana, manteniendo el historial completo de la interacción sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para sugerir parches, generar pruebas o revisar código con razonamiento explícito antes de emitir la respuesta.
- Asistentes agénticos en el borde: al ejecutarse sobre una NPU MLA100 con 7,86 GiB de DRAM, es adecuado para despliegues locales o en dispositivos con restricciones de consumo (25,04 W medidos en la NPU), donde no se quiere depender de la nube.
- Análisis documental multilingüe: con 12 idiomas soportados y contexto de 128K, puede resumir, extraer información y responder preguntas sobre documentos largos en varios idiomas.
- Razonamiento matemático y lógica de negocio: el modo de pensamiento completo permite resolver problemas multi-paso antes de dar la respuesta final, útil en validación de cálculos o reglas de negocio.
- Automatización de flujos con herramientas: el soporte de function calling permite orquestar llamadas a APIs externas en pipelines internos con razonamiento intermedio.
- Prototipado de investigación en hardware especializado: útil para equipos que evalúan el rendimiento de modelos de 8B sobre NPU frente a GPU, con métricas de calidad (KL, top-1) y de eficiencia energética (3,599 J/token).

## Benchmarks y rendimiento

Datos medidos en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, prefill por lotes Global8 de 8 núcleos con M=64), evaluados sobre WikiText-2 de 256 tokens y prompts de chat EN+KO frente al modelo en FP32 de Hugging Face:

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8) |
| Tamano del bundle | 9,28 GB |
| DRAM en NPU | 7,86 GiB |
| WikiText-2 KL | 0,0077 (97,66 % top-1) |
| Chat EN+KO KL | 0,0048 (98,83 % top-1) |
| Throughput (`tg128`) | 6,96 tok/s |
| TTFT @128 tokens | 911,7 ms |
| Consumo | 25,04 W |
| Energia por token | 3,599 J/tok |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada para inferencia: 7,86 GiB de DRAM en la NPU MLA100 para el bundle W8A16; el bundle en disco ocupa 9,28 GB.
- GPU recomendadas: no aplica; el bundle está compilado específicamente para la NPU Mobilint ARIES (MLA100).
- Cabe en GPU consumer: no, este bundle no está pensado para GPU; requiere la NPU MLA100 con su driver y runtime.
- Opciones de despliegue: `aries-rt` (v0.2.1 o superior) sobre `/dev/aries0`, con `aries-open-driver` y `aries-open-runtime`. Para el modelo base en GPU se podría usar vLLM, llama.cpp, Ollama o TGI, pero no es el formato de este bundle.
- Latencia y throughput estimados: 6,96 tok/s en `tg128`, TTFT de 911,7 ms a 128 tokens, 25,04 W de consumo y 3,599 J por token en la configuración medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Granite-4.2-8B-Mobilint-ARIES | 8B | 128K (512K extendido) | Apache 2.0 | Bundle `.mxqpack` para NPU MLA100 |
| ibm-granite/granite-4.2-8b | 8B | 128K (512K extendido) | Apache 2.0 | Hugging Face (safetensors, bfloat16) |
| Granite-4.1-8B-Base | 8B | no disponible | Apache 2.0 | Hugging Face (modelo base del 4.2) |

La diferencia principal frente al modelo base es el formato y el destino de ejecución: la versión de Xylolabs está cuantizada a W8A16 y compilada para NPU, mientras que el original se distribuye en bfloat16 para GPU o CPU. No se dispone de datos de benchmarks comparativos con otros modelos de 8B en la información proporcionada.

## Limitaciones y advertencias

- Este bundle solo funciona en hardware Mobilint ARIES (MLA100); no es portable a GPU ni CPU sin usar el modelo base.
- Requiere `aries-rt` v0.2.1 o superior; con versiones anteriores, `--chat` no aplica correctamente la plantilla de chat del modelo.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- La cuantización W8A16 introduce una pérdida de fidelidad frente al FP32 (KL de 0,0077 en WikiText-2 y 0,0048 en chat), aceptable pero no nula.
- Riesgo de alucinación inherente a los modelos de lenguaje; el modo de razonamiento no lo elimina.
- Los idiomas distintos de los 12 declarados pueden funcionar, pero no han sido probados exhaustivamente.
- El throughput medido (6,96 tok/s) es bajo en términos absolutos; conviene validar la latencia en el caso de uso concreto antes de llevarlo a producción.
- Licencia Apache 2.0: permite uso comercial y académico sin restricciones, pero deben respetarse las marcas registradas de Mobilint y las notas de atribución del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Mobilint-ARIES
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Colección Granite 4.2: https://huggingface.co/collections/ibm-granite/granite-42-language-models
- Blog técnico de Granite 4.2: https://huggingface.co/blog/ibm-granite/granite-4-2
- Repositorio Granite 4.2: https://github.com/ibm-granite/granite-4.2-language-models
- Compilador ARIES: https://github.com/XylolabsInc/aries-open-compiler
- Runtime ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Driver ARIES: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
