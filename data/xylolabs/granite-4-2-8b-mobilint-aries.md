# Xylolabs/granite-4.2-8b-Mobilint-ARIES

## Resumen

Xylolabs/granite-4.2-8b-Mobilint-ARIES es una distribución cuantizada y compilada del modelo de texto IBM Granite-4.2-8B (revisión `a7042144125ce5ae64f89610e8289647fc000b9a`), preparada por Xylolabs Inc. para tarjetas NPU PCIe mediante su herramienta xylo-npu-compiler. No se trata de un modelo nuevo: conserva la arquitectura del decodificador de Granite-4.2-8B, un transformer denso decoder-only de 8.000 millones de parámetros con atención de consultas agrupadas (GQA) de 32 cabezas de atención y 8 cabezas KV, y lo empaqueta en contenedores `.n40pack`.

El modelo base resolvió la demanda de un LLM de tamaño medio con razonamiento integrado (etiquetas think para cadena de pensamiento), soporte de tool calling y ventana de contexto nativa de 128.000 tokens ampliable a 512.000. Esta versión mantiene esa funcionalidad y añade dos cuantizaciones estáticas: W8A16 (Global8) y W6A16 GPTQ (Global8), con ficheros de 9,28 GB y 7,21 GB respectivamente, orientadas a inferencia en tarjetas NPU end-to-end.

Su relevancia actual es doble: por un lado lleva Granite 4.2 a aceleradores NPU de bajo consumo en lugar de GPU; por otro, la licencia propietaria Xylolabs 1.0 sobre los artefactos compilados sustituye al Apache 2.0 del modelo original, lo que obliga a revisar términos comerciales antes de desplegarlo. El repositorio ocupa 16,5 GB y declara soporte de 12 idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (GraniteForCausalLM), GQA 32 cabezas / 8 KV, RoPE θ = 10.000.000, SwiGLU, RMSNorm, embeddings no atados |
| Parámetros totales | 8B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens nativos; extensión a largo contexto de 512.000 |
| Tipos de cuantización | W8A16 (Global8), 9,28 GB; W6A16 GPTQ (Global8), 7,21 GB |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | xylolabs-proprietary-1.0 sobre los ficheros compilados; Apache 2.0 sobre el modelo original |
| Formato de pesos | `.n40pack` (formato propietario para NPU, compilado con xylo-npu-compiler) |

| Parámetro adicional | Valor |
|---|---|
| Modelo base | ibm-granite/granite-4.2-8b (revisión a7042144125ce5ae64f89610e8289647fc000b9a) |
| Precisión original | bfloat16 |
| Librería | mobilint / npu40-rt (según la model card) |
| Pipeline | text-generation |
| Tamaño del repositorio | 16,5 GB |
| Cuantizado por | Jiyong Youn (hletrd), Xylolabs Inc. |

## Arquitectura y entrenamiento

El decodificador sigue el diseño Granite 4.2: transformer denso con atención de consultas agrupadas (32 cabezas de atención por 8 cabezas KV), embeddings rotatorios (RoPE) con base θ de 10.000.000 para favorecer contextos largos, capa feed-forward MLP con activación SwiGLU y tamaño oculto de 12.800, normalización RMSNorm con ε = 1e-5 y embeddings de entrada y salida separados. El modelo base deriva de Granite-4.1-8B-Base y se publicó en bfloat16 con soporte nativo de 128.000 tokens y extensión a 512.000.

No hay información detallada sobre la composición del dataset de entrenamiento, el número de tokens ni el procedimiento de alineación (RLHF/DPO) en la información proporcionada. Sí consta que la generación 4.2 incorpora razonamiento nativo con cadenas de pensamiento (etiquetas think) y modos de pensamiento flexibles: completo, no-thinking y de bajo esfuerzo, conmutables por consulta. Sobre la innovación propia de esta publicación, Xylolabs aplica un pipeline de cuantización postentrenamiento a W8A16 y W6A16 (GPTQ en el caso de 6 bits, ambos con granularidad "Global8") y compila el resultado con xylo-npu-compiler para tarjetas NPU PCIe del perfil NPU40. La model card advierte que los ficheros usan el layout de contenedor anterior, de modo que npu40-rt solo podrá cargarlos cuando copias convertidas reemplacen a las actuales en el repositorio.

## Capacidades

- Generación de texto en 12 idiomas declarados, con razonamiento, código y matemáticas potenciados por el modo de pensamiento.
- Cadena de pensamiento integrada mediante etiquetas think, con selección de modo (completo, no-thinking, bajo esfuerzo) por consulta.
- Tool calling y function calling; la model card destaca razonamiento previo a la invocación de la herramienta para mejorar la precisión de las llamadas.
- Flujos agénticos y razonamiento multi-paso gracias a la ventana de 128.000 tokens (ampliable a 512.000).
- Conversación multi-turno y procesamiento de documentos largos.
- Razonamiento aumentado por herramientas en el propio bucle de decisión del modelo.
- Capacidad multimodal, de audio o de visión: no disponible (la distribución contiene solo el decodificador de texto).

## Casos de uso

- Atención al cliente multilingüe: el modelo cubre español, inglés, alemán, francés, portugués, japonés, coreano, árabe, checo, italiano, neerlandés y chino, y con 128.000 tokens de contexto gestiona historiales largos y bases de conocimiento inyectadas en el prompt sin recuperación externa obligatoria.
- Despliegue en borde con NPU: la cuantización W6A16 reduce el peso a 7,21 GB, lo que permite servirlo en tarjetas NPU PCIe de bajo consumo (perfil NPU40) donde una GPU bfloat16 de 8B no encajaría por presupuesto de energía y memoria.
- Agentes de automatización de oficina: el soporte de tool calling con razonamiento previo encaja en asistentes que deciden qué API invocar; el modo de bajo esfuerzo permite recortar latencia en rutas simples y reservar el modo completo para decisiones delicadas.
- Generación de código y revisión asistida: el modelo base está orientado a código y razonamiento; puede integrarse en pipelines de CI/CD como generador de parches o explicador de fallos, siempre que la organización acepte la licencia propietaria de los artefactos.
- Resumen y análisis de documentación técnica extensa: la ventana de 128.000 tokens admite contratos, manuales o informes completos en una sola pasada, con coste de hardware muy inferior al de alternativas en bfloat16.
- Automatización de soporte técnico interno con salida estructurada: function calling más un contexto de 512.000 tokens (con la extensión activada) permite mantener catálogos de errores y procedimientos internos extensos.
- Investigación sobre cuantización en NPU: los dos niveles W8A16 y W6A16 con granularidad Global8 sirven para medir la pérdida de calidad frente a bfloat16 en tareas de razonamiento en un acelerador específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en NPU PCIe del perfil NPU40 (tarjeta con 40 TOPS de NPU según la nomenclatura del repositorio), ejecutando el runtime npu40-rt. No hay soporte declarado para GPU ni CPU en esta distribución.
- Memoria necesaria según variante: W8A16 Global8, 9,28 GB de pesos; W6A16 GPTQ Global8, 7,21 GB de pesos. A ello hay que sumar el coste del estado KV para contextos largos, no cuantificado en la información disponible.
- No se indica compatibilidad con GPU de consumo (RTX 4090, etc.) ni con A100/H100: los artefactos `.n40pack` están compilados específicamente para NPU.
- Opciones de despliegue: runtime npu40-rt de Xylolabs/Mobilint; para GPU o CPU habría que acudir a la versión original `ibm-granite/granite-4.2-8b` en bfloat16 con vLLM, TGI, llama.cpp u Ollama (compatibilidad de esta distribución con dichos servidores: no disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Rendimiento publicado |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-Mobilint-ARIES | 8B (W8A16 / W6A16) | 128.000 (512.000 extendido) | Propietaria (artefactos) / Apache 2.0 (base) | NPU PCIe NPU40 | no disponible |
| ibm-granite/granite-4.2-8b | 8B | 128.000 (512.000 extendido) | Apache 2.0 | GPU convencional (bfloat16) | no disponible |
| ibm-granite/granite-4.1-8b-base | 8B | no disponible | Apache 2.0 | GPU convencional | no disponible |

El contraste principal es de licencia y despliegue: la versión original es Apache 2.0 y ejecutable con cualquier runtime estándar sobre GPU, mientras que esta distribución restringe el uso comercial de sus ficheros compilados mediante la licencia Xylolabs 1.0 y exige un runtime NPU específico. Los otros modelos de la misma categoría comparables por tamaño y contexto en la información proporcionada no están disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo hereda los del base Granite-4.2-8B de IBM.
- Riesgo de alucinación inherente a modelos de lenguaje de 8B; el modo de razonamiento y el tool calling reducen parte del riesgo en tareas verificables, pero no lo eliminan.
- Doce idiomas declarados, con la advertencia del modelo base de que otros idiomas pueden funcionar sin haber sido evaluados; no hay datos de cobertura por idioma.
- Licencia: los ficheros compilados y textos asociados quedan bajo Xylolabs Proprietary License 1.0, pese a que el modelo subyacente es Apache 2.0. Cualquier uso comercial de esta distribución debe revisarse contra el fichero LICENSE y el NOTICE.
- Compatibilidad: la model card indica que los ficheros actuales usan el layout de contenedor anterior y que npu40-rt solo los cargará tras sustituirlos por copias convertidas; hoy no son directamente ejecutables.
- Acoplamiento total al hardware NPU40 y al runtime npu40-rt; no hay ruta de ejecución en GPU ni en CPU.
- Solo se incluye el decodificador de texto; no hay soporte multimodal.
- No existen datos publicados de calidad tras cuantizar a W6A16 GPTQ ni de latencia, por lo que la degradación frente a bfloat16 es una incógnita en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria observable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Mobilint-ARIES
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b (revisión a7042144125ce5ae64f89610e8289647fc000b9a)
- Repositorio del compilador NPU: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio de cuantización BFP/GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección Granite 4.2: https://huggingface.co/collections/ibm-granite/granite-42-language-models
- Blog técnico de Granite 4.2: https://huggingface.co/blog/ibm-granite/granite-4-2
- Repositorio de Granite 4.2: https://github.com/ibm-granite/granite-4.2-language-models
- Licencia Apache 2.0 del modelo base: https://www.apache.org/licenses/LICENSE-2.0
