# OpenVINO/fgclip2-so400m-multilingual-int8-ov

## Resumen

fgclip2-so400m-multilingual-int8-ov es la version optimizada con OpenVINO y cuantizada a INT8 del modelo multimodal de imagen y texto FG-CLIP 2 so400m, desarrollado originalmente por 360CVG (Qihoo 360). FG-CLIP 2 es una familia de modelos de alineacion imagen-texto de tipo CLIP orientada a tareas de recuperacion y clasificacion zero-shot, y esta variante concreta anade un ajuste fino multilingue del torre de texto para alinear 14 idiomas en el mismo espacio que las imagenes.

El modelo mantiene intacto el torre de vision del original y solo modifica el torre de texto mediante ajuste fino continuado sobre texto en minusculas en 14 idiomas (entre ellos espanol, ingles, chino simplificado y tradicional, aleman, frances, italiano, japones, coreano, portugues, ruso, turco, polaco y rumano). El repositorio contiene tres grafos OpenVINO IR en INT8: uno para vision, uno para texto corto (hasta 64 tokens) y otro para texto largo (hasta 196 tokens).

La relevancia de esta ficha radica en que ofrece un CLIP multilingue listo para produccion sobre CPU e iGPU/dGPU de Intel, con pesos comprimidos INT8 y una huella de 1,9 GB, lo que facilita despliegues en entornos sin GPU dedicada NVIDIA y habilita recuperacion cross-lingue imagen-texto sin necesidad de traducir las consultas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (vision + texto) tipo CLIP, FG-CLIP 2 so400m con parches NaFlex |
| Parametros totales | no disponible (repo de 1,9 GB en INT8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Texto corto: 64 tokens; texto largo: 196 tokens; vision: hasta 1024 parches |
| Tipos de cuantizacion | INT8 asimetrico (INT8_ASYM) por canal, activaciones en coma flotante |
| Idiomas soportados | 14: ingles, chino simplificado, chino tradicional, aleman, frances, italiano, japones, coreano, portugues, ruso, espanol, turco, polaco y rumano |
| Licencia | apache-2.0 |
| Formato de pesos | OpenVINO IR (XML + bin), INT8 comprimido con NNCF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FG-CLIP 2 so400m, un transformer de dos torres con atencion estandar. El torre de vision procesa parches con un esquema NaFlex (numero variable de parches segun la resolucion, con soporte de 128, 256, 576, 784 y 1024 parches) y produce un embedding de 1152 dimensiones. El torre de texto tiene dos ramas, una corta (64 tokens) y otra larga (196 tokens), ambas con salida de 1152 dimensiones. La innovacion respecto al CLIP original es la rama de texto largo y el ajuste fino multilingue: el autor original entreno el modelo base y esta variante solo reentreno el torre de texto sobre texto en minusculas en 14 idiomas, manteniendo congelado el torre de vision.

La cuantizacion se realizo con NNCF mediante `compress_weights` en modo INT8 asimetrico por canal, dejando las activaciones en coma flotante. El grafo de vision se exporto desde un trazado a una resolucion concreta y se reescribio el broadcast estatico de la ruta de posicion-embedding para aceptar otros recuentos de parches. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original y no se detallan en la model card de esta variante.

## Capacidades

- Clasificacion de imagenes zero-shot: compara el embedding de una imagen con embeddings de texto de etiquetas candidatas sin entrenamiento adicional.
- Recuperacion imagen-texto y texto-imagen cross-lingue: permite buscar imagenes con consultas en cualquiera de los 14 idiomas soportados y viceversa.
- Recuperacion sobre fotogramas de video: el torre de vision acepta fotogramas individuales como si fueran imagenes.
- Procesamiento de texto corto y largo: dos ramas de texto con 64 y 196 tokens para descripciones breves o parrafos descriptivos.
- Capacidades multilingues: alineacion de 14 idiomas en un espacio comun, incluyendo espanol, sin traduccion intermedia.
- Soporte de parches variables (NaFlex): adapta el numero de parches a la resolucion de entrada para equilibrar coste y detalle.
- No dispone de tool calling, function calling, razonamiento multi-paso ni generacion de texto: es un modelo de embeddings, no un LLM.

## Casos de uso

- Busqueda visual multilingue en catalogos: indexar un catalogo de productos con el torre de vision y permitir consultas en espanol, ingles o aleman contra los embeddings de imagen, sin traducir las consultas.
- Moderacion y etiquetado automatico de imagenes: clasificacion zero-shot contra un conjunto de etiquetas definidas por el equipo, util para preetiquetar grandes volumenes de imagenes en CPU.
- Organizacion de archivos multimedia: agrupar fotos o fotogramas de video por similitud semantica usando embeddings de 1152 dimensiones y busqueda por vecino mas cercano.
- Accesibilidad y descripcion de contenido: emparejar imagenes con descripciones textuales en varios idiomas para generar metadatos alternativos o verificar su coherencia.
- Filtrado de datasets de entrenamiento: detectar pares imagen-texto mal alineados comparando similitudes coseno, como en el ejemplo de la model card donde "a dog" obtiene 0,049 frente a 0,219 de la descripcion correcta.
- Despliegue en edge o en servidores sin GPU NVIDIA: al estar en OpenVINO INT8 y funcionar en CPU e iGPU de Intel, encaja en entornos de bajo coste energetico y hardware heterogeneo.
- Recuperacion en comercio electronico o archivos digitales: busqueda de imagenes por texto en varios idiomas sobre colecciones ya indexadas, con latencia baja en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye un ejemplo cualitativo de similitud coseno sobre una imagen de gatos: "a black cat and a white cat in front of a laptop" obtiene 0,219, "a white cat" 0,128, "a dog" 0,049 y "a street market with fruit stalls" -0,041, medido en una GPU discreta Intel Arc.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio completo ocupa 1,9 GB en INT8, por lo que la inferencia cabe en menos de 2 GB de memoria si se cargan los tres grafos.
- GPU recomendadas: GPU integradas y discretas de Intel (se probo en Intel Arc con OpenVINO 2026.1.0); no se mencionan GPU NVIDIA ni AMD.
- CPU: soportado y probado con OpenVINO 2025.3.0 y 2026.1.0 en CPU.
- Cabe en GPU de consumo: si, en iGPU y dGPU Intel; no hay datos sobre GPUs de consumo NVIDIA.
- Opciones de despliegue: OpenVINO Runtime (CPU, GPU), con tokenizer y `Siglip2ImageProcessorFast` de `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| fgclip2-so400m-multilingual-int8-ov | no disponible (so400m) | 64 / 196 tokens | 14 | apache-2.0 | OpenVINO IR INT8 |
| qihoo360/fg-clip2-so400m (original) | so400m | 64 / 196 tokens | no disponible (base) | apache-2.0 | safetensors |
| CLIP ViT-L/14 de OpenAI | ~428 M | 77 tokens | principalmente ingles | MIT | safetensors, ONNX |
| SigLIP 2 so400m | ~400 M | 64 tokens | multilingue (segun variante) | Apache 2.0 | safetensors |

La comparativa con SigLIP 2 y CLIP ViT-L/14 se ofrece como referencia de categoria (modelos de alineacion imagen-texto de tamano similar); no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo de embeddings y no un LLM, no genera texto ni mantiene conversaciones; no debe usarse para tareas generativas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir similitudes espurias en pares imagen-texto ambiguos.
- El texto debe pasarse en minusculas antes de tokenizar; la model card insiste en esta convencion y su incumplimiento degrada los resultados.
- El torre de vision se exporto desde un trazado a una resolucion concreta y solo se reescribio el broadcast de posicion-embedding; resoluciones o recuentos de parches fuera de los soportados pueden dar resultados incorrectos.
- El ajuste multilingue solo afecta al torre de texto; la calidad en idiomas distintos del ingles depende de la alineacion aprendida y no se documentan evaluaciones por idioma.
- La model card original esta truncada en el apartado de limitaciones, por lo que no se dispone de la lista completa de advertencias del autor.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base qihoo360/fg-clip2-so400m y de los datos de entrenamiento originales.
- Solo se ha probado con OpenVINO 2025.3.0 y 2026.1.0; versiones anteriores pueden no ser compatibles con los grafos IR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/fgclip2-so400m-multilingual-int8-ov
- Modelo base: https://huggingface.co/qihoo360/fg-clip2-so400m
- Repositorio FG-CLIP en GitHub: https://github.com/360CVGroup/FG-CLIP
- Documentacion del formato OpenVINO IR: https://docs.openvino.ai/2025/documentation/openvino-ir-format.html
- Guia de optimizacion de modelos OpenVINO: https://docs.openvino.ai/2025/openvino-workflow/model-optimization.html
- NNCF (compresion de pesos): https://github.com/openvinotoolkit/nncf
