# WaveCut/Loyal-6GB-NInfer-all

## Resumen

Loyal-6GB-NInfer-all es una conversión al formato NInfer v4 del modelo Loyal 6GB, que a su vez es una versión ternaria de Qwen3.8-27B desarrollada por Loyal AI para asistentes personales y uso de herramientas. El paquete lo publica el usuario WaveCut e integra el backbone de texto ternario con la torre de visión y la cabeza MTP del Qwen3.8-27B original, además del borrador especulativo DFlash2 de z-lab. El resultado es un único fichero de pesos de 8,95 GiB que se ejecuta en una sola GPU NVIDIA desde 12 GB de VRAM.

La relevancia de esta ficha reside en que demuestra que un modelo de 27.000 millones de parámetros en precisión parcialmente ternaria (ptq1_0 con rotaciones de Hadamard) puede mantener capacidades multimodales (imagen y vídeo), modo de razonamiento, tool calling y decodificación especulativa en hardware de gama de consumo. El formato nativo es propietario de NInfer-all, un runtime distinto de llama.cpp, vLLM o Ollama, lo que marca una dependencia fuerte del ecosistema del autor.

El modelo está etiquetado bajo licencia Apache 2.0 y se publica con 0 descargas y 0 likes en el momento de la consulta (25 de diciembre de 2026), por lo que se trata de un artefacto recién subido, orientado a usuarios del runtime NInfer-all y no a un despliegue estándar de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con pesos ternarios (ptq1_0) y rotaciones de Hadamard, derivado de Qwen3.8-27B; incluye torre de visión, cabeza MTP y borrador especulativo DFlash2 |
| Parametros totales | 27.000 millones (heredados de Qwen3.8-27B; el backbone ternario ocupa 8,95 GiB en disco) |
| Parametros activos | No disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | Hasta 131.072 tokens con DFlash2 en una GPU de 12 GB; hasta 262.144 tokens con `--spec mtp` o `--spec none` en la misma tarjeta |
| Tipos de cuantizacion | Pesos ternarios nativos (ptq1_0); KV cache en formato `rk4v4`; estado GDN en FP16 |
| Idiomas soportados | No disponible (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v4 (`.ninfer`, 8,95 GiB); el backbone de texto original se distribuye como GGUF en LoyalAI/loyal-6gb |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de aproximadamente 27.000 millones de parámetros, y aplica una cuantificación post-entrenamiento ternaria (etiqueta `ptq1_0`) asistida por transformaciones de Hadamard, una técnica habitual para reducir el error de cuantificación en activaciones y pesos. Loyal AI empaquetó ese backbone en un GGUF de solo texto que requería un llama.cpp parcheado. La conversión de WaveCut a NInfer v4 recupera componentes que el GGUF descartaba: la torre de visión de Qwen3.8-27B y su cabeza MTP (multi-token prediction), y añade el borrador DFlash2 de z-lab para decodificación especulativa.

No se han publicado en la información disponible los detalles del dataset de entrenamiento, el número de tokens vistos, la composición de los datos ni si hubo etapas de RLHF o DPO. La model card sí documenta el comportamiento de inferencia: decodificación especulativa con hasta 7 tokens borrador (`--spec dflash2 --draft-tokens 7`), gestión de KV cache con cuantización `rk4v4`, estado GDN en FP16 y un modo de razonamiento activado por defecto (etiquetas think) que puede desactivarse mediante `chat_template_kwargs`.

## Capacidades

- Generación de texto y razonamiento en modo *thinking*, activado por defecto y desactivable por petición.
- Comprensión de imágenes y vídeo mediante la torre de visión de Qwen3.8-27B, que requiere el flag `--vision` en NInfer.
- Tool calling y function calling, con una penalización de presencia de 1,5 recomendada por Loyal AI para conversaciones con herramientas.
- Uso como asistente personal multi-turno con hasta 131.072 tokens de contexto en 12 GB de VRAM.
- Decodificación especulativa con DFlash2 (borrador de hasta 7 tokens) o con la cabeza MTP nativa (3 tokens borrador).
- Servidor compatible con las API de OpenAI y Anthropic en `http://localhost:8080/v1`.
- Soporte de muestreo configurable: temperatura 1,0, top-p 0,95 y top-k 20 por defecto en modo razonamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- **Asistente personal con herramientas en una única GPU consumer**: el modelo cabe en 12 GB con 131.072 tokens de contexto y DFlash2 activo, lo que permite mantener historiales largos de conversación con llamadas a funciones sin GPU de centro de datos.
- **Atención al cliente multimodal**: la combinación de ventana de 131.072 tokens y torre de visión permite recibir capturas, tickets o fotos de producto junto con el texto y responder en un único flujo multi-turno.
- **Automatización de tareas con agentes**: el soporte de tool calling con penalización de presencia ajustada reduce bucles repetitivos cuando el modelo debe emitir nombres de función, identificadores o fragmentos de código reutilizables.
- **Análisis de documentos con imágenes y texto largo**: con 262.144 tokens de contexto usando `--spec mtp` o `--spec none`, se pueden procesar informes extensos acompañados de figuras o capturas.
- **Prototipado de asistentes de voz o vídeo**: la torre de visión admite vídeo, lo que habilita prototipos de descripción o resumen de clips en hardware de sobremesa.
- **Investigación en cuantización ternaria**: el modelo sirve como referencia reproducible para evaluar el impacto de la cuantización ptq1_0 con Hadamard frente al Qwen3.8-27B original.
- **Despliegue local con Docker**: la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` ofrece un servidor listo con API compatible con OpenAI, útil para pruebas de integración en entornos sin acceso a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección de velocidad («Speed») con mediciones de una petición simultánea, estrategia greedy y 256 tokens nuevos, pero los datos de esa tabla no están completos en la información proporcionada, por lo que no se reproducen cifras.

## Requisitos de hardware

- **VRAM mínima**: 12 GB en una sola GPU NVIDIA para 131.072 tokens de contexto con DFlash2 (quedan 1,09 GiB libres); con 262.144 tokens y `--spec mtp --draft-tokens 3` quedan 184 MiB libres; con `--spec none`, 958 MiB.
- **GPU recomendadas**: no hay listado explícito en la información; la imagen Docker usa CUDA 13.4 (driver 580 o superior) y ofrece la variante `cuda12.9` para Pascal y Volta, lo que implica soporte de tarjetas antiguas como GTX 10xx y Tesla V100.
- **Consumer GPU**: sí, cabe en tarjetas de 12 GB (por ejemplo, RTX 3060 de 12 GB o RTX 4070); el requisito es NVIDIA, no se documenta soporte de AMD ni Apple Silicon.
- **Opciones de despliegue**: exclusivamente el runtime NInfer-all (binario Linux/Windows, versión 2026-12-25.3 o posterior) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles de forma completa; el chat usa DFlash2 con 7 tokens borrador y la cabeza MTP con 3, y el servidor expone API OpenAI y Anthropic.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| Loyal-6GB-NInfer-all | 27.000 M (pesos ternarios, 8,95 GiB) | 131.072 con DFlash2 en 12 GB; 262.144 sin borrador | Apache 2.0 | NInfer-all (propietario) | Hugging Face, 0 descargas |
| Qwen3.8-27B | 27.000 M en precisión original | No disponible en la información | No disponible en la información | Estándar (vLLM, llama.cpp, TGI) | Hugging Face, Qwen/Qwen3.8-27B |
| LoyalAI/loyal-6gb | 27.000 M en GGUF ternario | No disponible | Apache 2.0 (según la cadena de base) | llama.cpp parcheado; solo texto | Hugging Face, LoyalAI/loyal-6gb |
| z-lab/Qwen3.8-27B-DFlash2 | Borrador especulativo, no un modelo completo | No aplica | No disponible en la información | Acoplado a NInfer-all en este paquete | Hugging Face, z-lab |

La ventaja de esta conversión frente a LoyalAI/loyal-6gb es la recuperación de visión, cabeza MTP y decodificación especulativa, más un runtime con API compatible con OpenAI. La contrapartida es la dependencia de un runtime propietario y la ausencia de soporte en el ecosistema estándar (llama.cpp, vLLM, Ollama).

## Limitaciones y advertencias

- **Dependencia fuerte del runtime**: el fichero `.ninfer` solo funciona en NInfer-all 2026-12-25.3 o posterior; no es convertible directamente a GGUF, safetensors ni otros formatos estándar por el usuario.
- **Estado de publicación incipiente**: 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria del rendimiento real.
- **Licencia**: Apache 2.0 en el repo, pero la cadena de modelos base (LoyalAI/loyal-6gb y Qwen3.8-27B) debería verificarse por separado antes de uso comercial.
- **Riesgo de alucinación**: inherente a los modelos cuantizados ternariamente; la presencia de la cabeza MTP y el modo thinking no garantiza fiabilidad en nombres, identificadores o código repetido, como advierte la propia model card.
- **Penalización de presencia obligatoria para tool calling**: sin `--presence-penalty 1.5` el modelo puede entrar en bucles; NInfer no la aplica por defecto cuando hay herramientas.
- **Visión con limitaciones de memoria**: en 12 GB, la visión requiere `--vision-residency overlay` y la versión 2026-12-25.5 o posterior para convivir con DFlash2.
- **Idiomas**: no disponibles en la información proporcionada; no se puede garantizar calidad en castellano.
- **Sesgos**: no documentados en la información proporcionada.
- **Soporte de hardware**: exclusivamente NVIDIA; no hay soporte documentado de CPU pura, AMD o Apple Silicon.
- **Consejo de despliegue**: el propio autor indica que no puede mantener indefinidamente el coste de las GPU de alquiler de NInfer-all, lo que plantea un riesgo de continuidad del proyecto a medio plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Loyal-6GB-NInfer-all
- Pesos NInfer v4: https://huggingface.co/WaveCut/Loyal-6GB-NInfer-all/blob/main/Loyal-6GB-ninferall-v4.ninfer
- Modelo base ternario en GGUF: https://huggingface.co/LoyalAI/loyal-6gb
- Qwen3.8-27B original: https://huggingface.co/Qwen/Qwen3.8-27B
- Borrador DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Repositorio NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Última release de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Recetas de despliegue para Loyal 6GB: https://iamwavecut.github.io/ninfer-all/docs/recipes.html#loyal-6gb
- Documentación de Docker: https://iamwavecut.github.io/ninfer-all/docs/docker.html
- Imagen de contenedor: ghcr.io/iamwavecut/ninfer-all:cuda13.4 (variante cuda12.9 para Pascal y Volta)
- Contacto para patrocinio del proyecto: https://selit.ski/#contact
