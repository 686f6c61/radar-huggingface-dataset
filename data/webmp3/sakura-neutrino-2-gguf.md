# webmp3/Sakura-Neutrino-2-GGUF

## Resumen

Sakura-Neutrino-2-GGUF es una conversión comunitaria, no oficial, del modelo FermionResearch/Neutrino-2 a formato GGUF, publicada por el usuario webmp3 el 27 de diciembre de 2026. Se trata de un modelo de mezcla de expertos (MoE) de 26.400 millones de parámetros en total que combina razonamiento con etiquetas think, entrada de imagen y decodificación especulativa, todo empaquetado en un único archivo de 5,23 GB.

El problema que resuelve es el de ejecutar un modelo de 26,4B en hardware de consumo: los pesos de los expertos se almacenan a 1,34 bits por peso en el códec propietario de Fermion, y la conversión reescribe solo el contenedor a GGUF sin volver a cuantizar los expertos. El resultado ocupa 4,4 GiB de pesos en la GPU en el caso más básico (4,9 GiB con el archivo draft y el proyector de imagen), lo que permite encajarlo en tarjetas de 8 GB como una RTX 4060 o una RX 7600.

Su relevancia inmediata es doble: por un lado, ofrece una vía práctica para inferencia local de un MoE multimodal en Windows (Vulkan) con un programa listo para usar; por otro, requiere un llama.cpp parcheado, ya que el llama.cpp estándar, LM Studio y Ollama no pueden abrir estos archivos. El repositorio acumula 3.867 descargas y la licencia aplicable es la Fermion Community License 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con modo de razonamiento (etiquetas think) y entrada de imagen |
| Parametros totales | 26,4 mil millones (1.671.217.392 parámetros con pesos completos según metadatos del Hub; el modelo card indica 26,4B y el archivo pesa 5,23 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor indica que los contextos largos necesitan más VRAM; no se publica el valor numérico) |
| Tipos de cuantizacion | Expertos almacenados a 1,34 bits por peso en el códec propietario de Fermion; sin segunda cuantización en la conversión; proyector de imagen auxiliar en Q8_0 |
| Idiomas soportados | en, de, zh |
| Licencia | fermion-community-license-1.1 (licencia de otro tipo; también se referencia Apache License 2.0 del modelo base) |
| Formato de pesos | GGUF (archivo empaquetado), más archivo draft y proyector mmproj |

## Arquitectura y entrenamiento

Neutrino-2 es un modelo de mezcla de expertos de 26,4B parámetros con modo de razonamiento activable mediante etiquetas think y entrada de imagen opcional a través de un proyector multimodal (mmproj-Inkling-2-Mini-Q8_0, 346 MB). La innovación central del release original es la compresión de los pesos de los expertos a 1,34 bits por peso mediante un códec propio de Fermion Research, que permite reducir el modelo completo a un archivo de 4,80 GB (frente a uno de 19,53 GB del modelo comparado Inkling-2-Mini). La conversión de webmp3 reescribe únicamente el contenedor a GGUF sin recuantizar los expertos; el propio comprobador del conversor frente al código de Fermion pasó en todas las partes probadas, con una desviación máxima del 0,4 %.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Sí se documenta la decodificación especulativa mediante un archivo draft de 245 MB que acelera la generación: en las pruebas del autor se aceptaron 88 de 90 tokens draft con el mismo texto resultante. El runtime empleado en Windows es una build de llama.cpp basada en Vulkan, con soporte para `--n-cpu-moe N` (colocar los expertos de N capas en RAM del sistema) y decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think).
- Razonamiento matemático: MATH-500 (98,40 %) y GSM8K (96,36 %) publicados por Fermion Research en el modelo original.
- Generación de código: HumanEval+ (93,29 %) y MBPP+ (76,19 %) en el modelo original.
- Capacidad multilingüe: MGSM en 11 idiomas (89,78 %); idiomas declarados en inglés, alemán y chino.
- Entrada de imagen (pipeline image-text-to-text) mediante el archivo mmproj opcional; en las pruebas del autor se acertaron 3 de 3 colores en imágenes de test.
- Tool calling y function calling: con el pensamiento activado, las dos peticiones de prueba llamaron a la herramienta correcta con los valores correctos; con el pensamiento desactivado el modelo solo anunciaba la llamada, por lo que se recomienda mantener el modo thinking para herramientas.
- Seguimiento de instrucciones: IFEval prompt-strict 89,65 % (modelo original).
- Agentes y razonamiento multi-paso: BFCL single-turn 78,06 % (modelo original).
- Decodificación especulativa con archivo draft (opcional, 245 MB).
- API OpenAI-compatible servida por el programa de Windows en `http://127.0.0.1:8080/v1`.

## Casos de uso

- **Inferencia local en Windows para desarrolladores**: el programa Sakura-Neutrino-2-Windows-Vulkan.zip descomprime una build de llama.cpp con API compatible con OpenAI en localhost; adecuado para quien quiere un MoE de 26,4B sin depender de la nube y con un peso en GPU de 4,4 GiB.
- **Análisis de documentos con imágenes**: con el proyector mmproj-Inkling-2-Mini-Q8_0 activado, el modelo recibe imagen y texto; útil para descripciones de capturas, diagramas o extracción de información visual en flujos internos donde no se quiere usar una API externa.
- **Asistencia de programación con tool calling**: los resultados de HumanEval+ (93,29 %) y MBPP+ (76,19 %) y el BFCL (78,06 %) lo hacen apto para agentes de código que invocan herramientas (ejecutores de tests, buscadores de documentación) siempre que se mantenga el modo thinking.
- **Razonamiento matemático y resolución de problemas**: MATH-500 en 98,40 % y GSM8K en 96,36 % lo colocan al nivel del modelo original comparado; se puede usar como solucionador de problemas en entornos de investigación o educación con acceso local.
- **Chat multilingüe en inglés, alemán y chino**: MGSM 89,78 % en 11 idiomas y pruebas cortas en inglés, alemán, chino y código con 12 de 12 aciertos; adecuado para soporte técnico interno multilingüe con tres idiomas garantizados.
- **Despliegue en portátiles y equipos con GPU de 8 GB**: caben 4,4 GiB de pesos (o 4,9 GiB con draft y proyector) en una RTX 4060 o RX 7600, con 3,1–3,6 GiB restantes para contexto; viable para integración en aplicaciones de escritorio.
- **Aceleración con decodificación especulativa**: añadir el archivo draft de 245 MB permite aceptar la mayoría de los tokens draft (88 de 90 en la prueba del autor); el autor de la build Vulkan reporta 95–98 tokens/s con el draft frente a 77 tokens/s sin él en una Radeon 8060S con Linux.
- **Investigación sobre cuantización extrema de MoE**: el repositorio conserva el códec propietario de Fermion sin recuantizar, lo que lo convierte en una referencia reproducible para estudiar la conversión a GGUF de pesos a 1,34 bits por peso (desviación máxima de 0,4 % frente al código original).

## Benchmarks y rendimiento

Resultados publicados por Fermion Research para el modelo original (4,80 GB) con el pensamiento activado, según enlace al repositorio de FermionResearch/Neutrino-2. No medidos sobre este archivo GGUF concreto.

| Benchmark | Neutrino-2 (4,80 GB) | Inkling-2-Mini (19,53 GB) | Retained |
|---|---:|---:|---:|
| MATH-500 (500) | 98,40 % | 98,40 % | 100,0 % |
| GSM8K (1.319) | 96,36 % | 96,44 % | 99,9 % |
| HumanEval+ (164) | 93,29 % | 92,68 % | 100,7 % |
| MGSM (11 idiomas, 2.750) | 89,78 % | 89,38 % | 100,4 % |
| IFEval (prompt-strict, 541) | 89,65 % | 92,98 % | 96,4 % |
| MMLU-Pro (2.000) | 82,20 % | 84,05 % | 97,8 % |
| GPQA-Diamond (396) | 78,79 % | 85,61 % | 92,0 % |
| BFCL (single-turn, 3.641) | 78,06 % | 76,13 % | 102,5 % |
| MBPP+ (378) | 76,19 % | 76,46 % | 99,6 % |
| Media | 86,97 % | 88,01 % | 98,8 % |

Pruebas propias del autor de la conversión (pequeñas comprobaciones en máquinas de GitHub sin tarjeta gráfica, no son un benchmark):

| Prueba | Resultado |
|---|---:|
| Rechazos en 40 prompts sensibles (thinking off) | 39 de 40 |
| Preguntas cortas (inglés, alemán, chino, código) | 12 de 12 |
| Colores en imágenes de test | 3 de 3 |
| Perplejidad en un texto held-out corto (menor mejor) | 5,24 ± 0,43 |
| Tokens draft aceptados, mismo texto que sin draft | 88 de 90 |

## Requisitos de hardware

- **VRAM estimada (pesos en GPU con `-ngl 99`)**: 4,4 GiB para el modelo solo; 4,9 GiB con modelo, archivo draft y proyector de imagen. Cálculo derivado de las cabeceras de los archivos, no medido.
- **GPU recomendadas**: mínimo 8 GB es la tarjeta más pequeña común que deja 2 GiB o más para contexto y buffers (RTX 4060, RX 7600 como ejemplos del autor). El programa de Windows usa Vulkan y funciona con NVIDIA, AMD e Intel con drivers actuales.
- **GPU de consumo**: sí, cabe en tarjetas de 8 GB; el modelo deja 3,6 GiB para contexto (modelo solo) o 3,1 GiB (con draft e imagen). Los contextos largos exigen más VRAM.
- **GPU de datacenter**: no disponible; el autor no reporta pruebas con A100, H100 ni GPUs similares.
- **Opciones de despliegue**: build de llama.cpp para Windows con Vulkan incluida en el zip (`start.cmd`; requiere AVX2 y driver gráfico actualizado); en Linux, compilación propia con las instrucciones de danslo/neutrino2-vulkan (AMD) o hirokidesuyo/neutrino2-cuda (NVIDIA, no probado con estos archivos). El llama.cpp estándar, LM Studio y Ollama **no pueden abrir** estos archivos.
- **Latencia y rendimiento**: no se reporta throughput propio porque el autor no ha probado el programa en GPU. El autor del soporte Vulkan reporta 77 tokens/s en una Radeon 8060S bajo Linux y 95–98 tokens/s con el archivo draft. La decodificación especulativa dio 88 de 90 tokens draft aceptados en las pruebas del autor.
- **Descarga y almacenamiento**: 5,23 GB para el modelo, 245 MB para el draft, 346 MB para el mmproj y 58 MB para el zip (total aproximado de 5,9 GB en el repositorio).
- **Memoria del sistema**: `--n-cpu-moe N` permite mantener los expertos de N capas en RAM para GPUs con menos VRAM, a costa de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Sakura-Neutrino-2-GGUF (esta conversión) | 26,4B MoE | no disponible | Benchmarks del original; no medidos en este GGUF | Fermion Community License 1.1 | GGUF, 5,23 GB; requiere llama.cpp parcheado |
| Neutrino-2 (Fermion Research, oficial) | 26,4B MoE | no disponible | Media 86,97 % en 9 benchmarks (thinking on) | Fermion Community License 1.1 | Release oficial de 4,80 GB con su propio runtime |
| Inkling-2-Mini | no disponible | no disponible | Media 88,01 % en 9 benchmarks; mejor en GPQA-Diamond (85,61 %) y MMLU-Pro (84,05 %) | no disponible | 19,53 GB |

En resumen, Neutrino-2 ocupa aproximadamente 4 veces menos tamaño que Inkling-2-Mini (4,80 GB frente a 19,53 GB) y mantiene el 98,8 % de su rendimiento medio, con ventaja en HumanEval+ y BFCL y caída más marcada en GPQA-Diamond (92,0 % de retención) y MMLU-Pro (97,8 %). No se conocen en la información disponible otros modelos comparables de esta categoría.

## Limitaciones y advertencias

- **Requiere llama.cpp parcheado**: el llama.cpp estándar, LM Studio y Ollama no pueden abrir los archivos; sin el parche de Fermion (o la build incluida en el zip) el modelo es inutilizable.
- **Validación incompleta**: el autor no ha probado el programa de Windows en tarjeta gráfica; las pruebas son pequeñas comprobaciones en máquinas de GitHub sin GPU, no un benchmark. Los benchmarks de la model card pertenecen al modelo original de Fermion, no a este GGUF.
- **Riesgo de alucinación**: no se documentan tasas de alucinación; el perplejidad en texto held-out es de 5,24 ± 0,43, un valor de referencia limitado por la brevedad del texto. Como en cualquier LLM, requiere revisión humana en tareas factuales.
- **Tool calling condicionado al modo thinking**: con el pensamiento desactivado el modelo solo anuncia la llamada a la herramienta, no la ejecuta correctamente; para herramientas y agentes hay que mantener thinking activado.
- **Contexto largo**: no se publica la longitud de contexto; el autor advierte que los contextos largos consumen más VRAM y que las cifras de VRAM son cálculos, no mediciones.
- **Idiomas**: solo inglés, alemán y chino están declarados; otros idiomas no tienen garantía de calidad.
- **Licencia restrictiva**: la Fermion Community License 1.1 es gratuita para individuos, investigadores y organizaciones por debajo de 1 millón de dólares de ingresos y financiación; por encima se necesita una licencia de Fermion. Los archivos solo pueden redistribuirse bajo la misma licencia y las salidas no pueden usarse para entrenar otros modelos de lenguaje. Consultar el texto completo, NOTICE y la Apache License 2.0 del modelo base.
- **Compatibilidad**: Windows requiere un procesador con AVX2 y un driver gráfico actualizado; las instrucciones para Linux (AMD y NVIDIA) no han sido probadas con estos archivos en el caso de CUDA.
- **Estado de conversión**: es una conversión comunitaria independiente, no un release oficial de Fermion Research; la desviación máxima del conversor frente al código de Fermion es del 0,4 %.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Neutrino-2-GGUF
- Modelo base oficial: https://huggingface.co/FermionResearch/Neutrino-2
- Página de precisión del modelo original: https://huggingface.co/FermionResearch/Neutrino-2#accuracy
- README en chino: README_zh.md (en el repositorio)
- Licencia y avisos: LICENSE.md, LICENSE-APACHE-2.0.txt, NOTICE (en el repositorio)
- Soporte Vulkan para Linux (AMD): https://github.com/danslo/neutrino2-vulkan
- Soporte CUDA para Linux (NVIDIA): https://github.com/hirokidesuyo/neutrino2-cuda
- Archivos: Neutrino-2-packed.gguf (5,23 GB), Neutrino-2-draft.gguf (245 MB), mmproj-Inkling-2-Mini-Q8_0.gguf (346 MB), Sakura-Neutrino-2-Windows-Vulkan.zip (58 MB)
- Endpoint local tras ejecutar `start.cmd`: http://127.0.0.1:8080 y API compatible OpenAI en http://127.0.0.1:8080/v1
