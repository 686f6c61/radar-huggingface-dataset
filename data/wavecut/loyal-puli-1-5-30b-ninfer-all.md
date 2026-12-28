# WaveCut/Loyal-Puli-1.5-30B-NInfer-all

## Resumen

Loyal-Puli-1.5-30B-NInfer-all es una conversión independiente realizada por WaveCut del modelo Loyal Puli 1.5 30B de LoyalAI, empaquetada en formato NInfer v4 para el motor de inferencia NInfer-all. El paquete combina el modelo de texto cuantizado en Q4_K_M (derivado del GGUF oficial de LoyalAI) con el borrador especulativo DFlash2 de Meta, entrenado originalmente sobre weights de Muse Glimmer y sin entrenamiento específico sobre Puli.

El modelo resuelve el despliegue del 30B de Puli en un único fichero de 17,53 GiB con decodificación especulativa, orientado a inferencia local en Linux y Windows a través de binarios o de la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (cuda12.9 para Pascal y Volta). La conversión es relevante por su enfoque de trazabilidad: preserva los bloques de matriz del GGUF original sin recuantizar y documenta la verificación byte a byte de los 627 tensores de texto.

La nota crítica para producción es que el fichero solo funciona en NInfer-all (versión 2026-12-23.1 o posterior), no acepta entrada de imagen y el operador debe añadir manualmente el crédito de atribución en su capa de serving. La licencia combina Apache-2.0 para las partes de Meta con la No Anthropic License v1.0 de Loyal para sus modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 30B (según nomenclatura del modelo base Loyal-Puli-1.5-30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens según la especificación de Puli; la configuración heredada de Meta declara 1.048.576, pero el autor advierte que debe respetarse el límite de Puli |
| Tipos de cuantizacion | Q4_K_M (formato NInfer v4, preserva los bloques de matriz del GGUF sin recuantización); existe una conversión alternativa TQ1_G con bloques ternarios y escalas por canal FP32 (8,81 GiB) |
| Idiomas soportados | no disponible |
| Licencia | No Anthropic License v1.0 sobre las modificaciones de Loyal; Apache-2.0 sobre el modelo base y el borrador de Meta |
| Formato de pesos | NInfer v4 (fichero único `.ninfer`, 17,53 GiB); el GGUF Q4_K_M de origen está disponible en LoyalAI/Loyal-Puli-1.5-30B-GGUF |

## Arquitectura y entrenamiento

La información disponible no documenta la arquitectura interna del modelo base (número de capas, tipo de atención, sinergias MoE o densas). El fichero añade un borrador especulativo DFlash2 de Meta, entrenado sobre weights de Muse Glimmer y sin entrenamiento sobre datos de Puli, para decodificación especulativa. El autor indica que la decodificación puede desactivarse con `--spec none`.

La conversión a NInfer v4 restaura el orden de filas de query y key de los bloques originales y añade 64 filas de ceros a las tablas de embedding y de salida, alteraciones que el autor documenta en el informe de conversión. Los 627 tensores de texto coinciden con los bytes fuente tras aplicar ambas transformaciones. La configuración y los recursos de chat provienen de la release NVFP4 de Meta; el tokenizador, la plantilla de chat y la configuración de generación coinciden con la release de LoyalAI. No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de alineación como RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline declarado: text-generation).
- Contexto largo de hasta 131.072 tokens, incluyendo la respuesta, según la especificación de Puli.
- Decodificación especulativa mediante el borrador DFlash2 integrado en el fichero.
- Carga en un único fichero con trazabilidad de procedencia (conversor NInfer v4, receta GGUF, fichero original y borrador añadido).
- Entrada únicamente de texto: la torre de visión fue omitida por Loyal y el paquete no acepta imágenes.
- Soporte de tool calling, agentes, capacidades multilingües y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o thinking mode: no disponibles; la única referencia visual aparece en el texto descriptivo de la conversión, que confirma su ausencia.

## Casos de uso

- Inferencia local de un 30B en cuantización Q4_K_M: el paquete cabe en 17,53 GiB y se carga desde un único fichero `.ninfer`, lo que simplifica despliegues en estación de trabajo con NInfer-all instalado.
- Procesamiento de documentos extensos: el límite de 131.072 tokens permite resumir, extraer entidades o responder preguntas sobre contratos, informes técnicos o expedientes largos en una sola pasada si se usa `--max-context 131072`.
- Asistencia conversacional multi-turno: el paquete incluye la plantilla de chat de Loyal y la configuración de generación, por lo que sirve para construir chatbots internos siempre que la capa de servicio respete las restricciones de la licencia.
- Aceleración de generación con decodificación especulativa: activurar el borrador DFlash2 reduce la latencia en tokens por segundo respecto a la generación autoregresiva estándar, útil en entornos interactivos; el autor permite desactivarlo con `--spec none` si la calidad del borrador resulta problemática.
- Integración en contenedores CI/CD o servicios internos: la imagen Docker de NInfer-all permite reproducir el despliegue en pipelines internos, siempre que el operador añada el crédito de atribución en los logs y metadatos de los jobs desatendidos.
- Investigación sobre cuantización y conversión de formatos: el informe de conversión y la preservación oficial de los bloques de matriz GGUF sirven para auditar el efecto de NInfer v4 y de la cuantización Q4_K_M frente al modelo en 16 bits.
- Evaluación comparativa entre cuantizaciones: el autor publica una conversión alternativa TQ1_G (8,81 GiB) con el mismo borrador, lo que permite benchmarcar calidad y velocidad frente a Q4_K_M en un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona únicamente que la conversión TQ1_G incluye puntuaciones de acuerdo de Loyal frente al modelo en 16 bits, pero no reproduce cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 17,53 GiB para los pesos Q4_K_M más la KV cache y buffers de runtime; la conversión TQ1_G requiere 8,81 GiB.
- GPU recomendadas: no disponible en la model card; la imagen Docker soporta CUDA 13.4 en general y CUDA 12.9 para arquitecturas Pascal y Volta, lo que implica soporte de tarjetas antiguas.
- Cabe en tarjetas consumer de 24 GB (por ejemplo, la clase RTX 4090) con Q4_K_M si se limita el contexto; la versión TQ1_G de 8,81 GiB reduce la exigencia y abre el rango de 12 GB.
- Opciones de despliegue: exclusivamente NInfer-all (2026-12-23.1 o posterior), en binarios Linux y Windows o mediante la imagen Docker; no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este fichero `.ninfer`.
- Latencia y throughput: no disponibles; el autor indica que la decodificación especulativa con DFlash2 está activa por defecto y que la comparación de velocidad aparece en la ficha de la conversión TQ1_G.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Loyal-Puli-1.5-30B-NInfer-all | 30B | 131.072 | NInfer v4, Q4_K_M con drafter DFlash2 | No Anthropic License v1.0 + Apache-2.0 | Solo NInfer-all |
| LoyalAI/Loyal-Puli-1.5-30B | 30B | 131.072 | Pesos originales de LoyalAI | No Anthropic License v1.0 | Ecosistema estándar de Hugging Face |
| LoyalAI/Loyal-Puli-1.5-30B-GGUF | 30B | 131.072 | GGUF (incluye Q4_K_M) | No Anthropic License v1.0 | llama.cpp y derivados |
| WaveCut/Loyal-Puli-1.5-30B-TQ1_G-NInfer-all | 30B | 131.072 | NInfer v4, TQ1_G (8,81 GiB) con drafter DFlash2 | No Anthropic License v1.0 + Apache-2.0 | Solo NInfer-all |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La diferenciación de esta conversión frente a las demás variantes es el borrador especulativo integrado y el formato de fichero único, a cambio de atarse al runtime NInfer-all.

## Limitaciones y advertencias

- Dependencia dura del runtime: el fichero solo es ejecutable en NInfer-all 2026-12-23.1 o posterior; no se declara compatibilidad con otros motores de inferencia.
- Solo texto: la torre de visión fue omitida por Loyal, por lo que el modelo no procesa imágenes.
- Conflicto de configuración de contexto: la configuración heredada de Meta declara 1.048.576 tokens, pero la especificación de Puli es 131.072; el autor exige pasar `--max-context` explícitamente y permanecer dentro del límite de Puli.
- Borrador sin entrenamiento sobre Puli: DFlash2 se entrenó sobre weights de Muse Glimmer; el autor no garantiza que la decodificación especulativa preserve la distribución de salida y ofrece `--spec none` como mitigación.
- Licencia restrictiva: la No Anthropic License v1.0 incluye obligaciones de atribución y restricciones en las secciones 10 y 11 aplicables también a uso privado, prohibiendo el uso por Anthropic, la integración automatizada con sus productos, compartir pesos y usar el modelo o sus salidas para mejorarlos.
- Atribución manual obligatoria: `ninfer-serve` no añade el crédito; el operador debe incluir "Based on Loyal Puli 1.5 by Loyal — NInfer-all Q4_K_M with Meta DFlash2" junto al selector o la salida en interfaces, al arranque de CLI, en logs o metadatos de ejecuciones desatendidas y en documentación y cabeceras de respuesta de API.
- Sin endoso del autor original: la conversión es independiente y no cuenta con el respaldo de Loyal.
- Ausencia de datos de calidad: no hay benchmarks publicados en esta ficha, por lo que la degradación frente al modelo en 16 bits no puede verificarse con la información disponible.
- Idiomas soportados no declarados: no puede asegurarse el rendimiento multilingüe, en particular en castellano.
- Riesgo de alucinación, sesgos y limitaciones de contexto por idioma: no disponible en la información proporcionada.
- Repositorio con cero descargas y cero likes en el momento de la consulta: el paquete no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Loyal-Puli-1.5-30B-NInfer-all
- Modelo base LoyalAI/Loyal-Puli-1.5-30B: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B
- GGUF Q4_K_M de origen: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B-GGUF
- Borrador DFlash2 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Release NVFP4 de Meta (configuración y recursos de chat): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Conversión alternativa TQ1_G: https://huggingface.co/WaveCut/Loyal-Puli-1.5-30B-TQ1_G-NInfer-all
- Licencia No Anthropic License v1.0: https://huggingface.co/WaveCut/Loyal-Puli-1.5-30B-NInfer-all/blob/main/LICENSE-NAL.txt
- Licencia Apache-2.0: https://huggingface.co/WaveCut/Loyal-Puli-1.5-30B-NInfer-all/blob/main/LICENSE
- Política de uso: https://huggingface.co/WaveCut/Loyal-Puli-1.5-30B-NInfer-all/blob/main/USAGE_POLICY.md
- NOTICE: https://huggingface.co/WaveCut/Loyal-Puli-1.5-30B-NInfer-all/blob/main/NOTICE
- Informe de conversión: https://huggingface.co/WaveCut/Loyal-Puli-1.5-30B-NInfer-all/blob/main/Loyal-Puli-1.5-30B-Q4_K_M-ninferall-v4.ninfer.conversion.json
- Fichero único NInfer: https://huggingface.co/WaveCut/Loyal-Puli-1.5-30B-NInfer-all/resolve/main/Loyal-Puli-1.5-30B-Q4_K_M-ninferall-v4.ninfer
- Repositorio de NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Sitio de Loyal: https://loyal.ai
- Contacto del autor para patrocinios: https://selit.ski/#contact
