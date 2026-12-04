# voicort/sn92-generalist-r2-k

## Resumen

voicort/sn92-generalist-r2-k es un modelo de 31.273.088.876 parametros (aproximadamente 31,3 mil millones) publicado por el usuario voicort en Hugging Face. Segun los tags del repositorio, esta construido sobre la familia Gemma 4 (tag `gemma4`) y esta orientado a tareas de `image-text-to-text` y clasificacion de texto, con un tag adicional que lo etiqueta como `decision-model` y otro como `reax`. El pipeline declarado en la plataforma es `text-classification`, aunque los tags sugieren capacidades multimodales de entrada imagen-texto.

El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors con la libreria transformers, con un tamano de repositorio de 62,6 GB, lo que es coherente con pesos en precision de 16 bits para 31,3 mil millones de parametros. El acceso es restringido: requiere aceptar condiciones en Hugging Face antes de poder descargarlo. El repositorio es muy reciente (creado y actualizado el 30 de noviembre de 2026) y acumula un numero muy bajo de descargas (7) y cero likes, lo que indica que se trata de una publicacion incipiente sin validacion comunitaria.

La relevancia de este modelo es limitada por el momento: no hay model card publica con detalles de arquitectura, datos de entrenamiento o benchmarks en la informacion disponible, y el autor no es un laboratorio conocido. Para un desarrollador que evalue modelos, el interes principal seria comprobar si el modelo cumple lo que sugieren sus tags (clasificacion de decisiones sobre entradas imagen-texto) en un tamano que cabe en una sola GPU de 80 GB en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `gemma4` sugiere familia Gemma 4, sin confirmar) |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Pipeline declarado | text-classification |
| Modalidades de entrada | imagen + texto (tag `image-text-to-text`) |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 62,6 GB |

## Arquitectura y entrenamiento

No hay informacion publica sobre la arquitectura interna en la informacion disponible. El tag `gemma4` sugiere que el modelo deriva de la familia Gemma 4 de Google, pero no se confirma si es un fine-tune, una destilacion o una construccion propia sobre esa base. El recuento de parametros (31,3 B) no coincide con los tamanos tipicos publicados de Gemma (2B, 7B, 9B, 27B), por lo que podria tratarse de una variante ampliada, un ensemble o un modelo con cabezas adicionales para clasificacion.

Tampoco se dispone de datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones de codigo, matematicas o multimodalidad), ni sobre si se aplicaron fases de RLHF, DPO o ajuste supervisado. El tag `reax` y `decision-model` no tienen definicion publica conocida y no permiten inferir el proceso de entrenamiento. Cualquier afirmacion sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, mezcla de expertos) seria especulativa y no se incluye.

## Capacidades

- Clasificacion de texto: el pipeline declarado es `text-classification`, por lo que la salida esperada es una etiqueta o distribucion de probabilidad sobre clases.
- Entrada multimodal imagen-texto: el tag `image-text-to-text` indica que el modelo acepta imagenes junto con texto, aunque no se detalla si genera texto libre o solo clasifica.
- Modelo de decision: el tag `decision-model` sugiere un uso orientado a tomar decisiones discretas (clasificar, seleccionar, puntuar) mas que a generacion abierta.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede desplegarse en Hugging Face Inference Endpoints.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo thinking, vision o audio: vision de entrada segun tags; thinking y audio no disponibles.

## Casos de uso

- Clasificacion de documentos con imagen: el modelo puede recibir pares imagen-texto (por ejemplo, una factura escaneada y su OCR) y emitir una etiqueta de categoria, aprovechando el pipeline `text-classification` declarado.
- Moderacion de contenido multimodal: clasificar publicaciones que combinan imagen y texto en categorias de riesgo, siempre que se valide previamente su comportamiento en el dominio concreto.
- Enrutamiento de tickets de soporte: usar la salida de clasificacion para dirigir incidencias a equipos especializados; el tamano de 31 B permite desplegarlo en una sola GPU A100/H100 en bf16.
- Extraccion de decisiones en pipelines de negocio: con el tag `decision-model`, integrarlo como clasificador final en flujos de aprobacion (credito, seguros, reclamaciones) tras auditar sesgos y calibracion.
- Prototipado en Hugging Face Inference Endpoints: al ser `endpoints_compatible`, permite levantar un endpoint gestionado sin infraestructura propia para pruebas de concepto.
- Investigacion sobre fine-tuning multimodal: servir como base para experimentos de ajuste con datos propios de imagen-texto, dado que la licencia Apache 2.0 permite uso comercial y modificacion.
- Evaluacion comparativa de modelos de decision: incluirlo como baseline en estudios que comparen clasificadores multimodales de ~30 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 62,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere una GPU de 80 GB (A100, H100) para inferencia comoda.
- VRAM estimada en int8: alrededor de 31-35 GB, viable en A100 40 GB o en dos RTX 4090 (24 GB cada una) con tensor parallelism.
- VRAM estimada en int4: alrededor de 16-20 GB, potencialmente ejecutable en una RTX 4090 o RTX 3090 de 24 GB, aunque no hay cuantizaciones publicadas en el repo.
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; A100 40 GB o multi-GPU consumer para int8.
- Cabe en GPU consumer: solo con cuantizacion agresiva (int4) y sin garantia de que existan pesos GGUF o AWQ publicados.
- Opciones de despliegue: transformers (libreria declarada), Hugging Face Inference Endpoints (tag `endpoints_compatible`); vLLM, TGI, llama.cpp u Ollama no estan confirmados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| voicort/sn92-generalist-r2-k | ~31,3 B | no disponible | Apache 2.0 | gated | Sin benchmarks ni model card publica |
| Gemma 2 27B (Google) | 27 B | 8K tokens | Gemma Terms | abierto | Base presumible; benchmarks publicos |
| Qwen2.5-VL 32B | ~32 B | 128K tokens | Apache 2.0 | abierto | Multimodal imagen-texto con benchmarks publicos |
| Llama 3.3 70B | 70 B | 128K tokens | Llama 3.3 Community | abierto | Mayor tamano, no multimodal |

La comparacion es orientativa: no hay datos de rendimiento del modelo de voicort que permitan una confrontacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Ausencia de model card: no hay documentacion sobre datos de entrenamiento, sesgos, calibracion ni evaluacion, lo que impide auditar el modelo antes de usarlo en produccion.
- Riesgo de alucinacion: desconocido; al ser un modelo de clasificacion, el riesgo se traslada a etiquetas erroneas con alta confianza.
- Idiomas: no se declara ningun idioma soportado, por lo que no se puede asumir castellano ni ingles sin probarlo.
- Acceso restringido: requiere aceptar condiciones en Hugging Face; esto puede bloquear automatizaciones y pipelines de CI que descarguen el modelo.
- Trazabilidad limitada: el autor (voicort) no tiene historial publico verificable y el modelo acumula 7 descargas, sin validacion de la comunidad.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero no exime de responsabilidad sobre el comportamiento del modelo ni sobre los datos con los que se entreno.
- Confusion de pipeline: el pipeline declarado (`text-classification`) no encaja del todo con el tag `image-text-to-text`; conviene verificar la firma de entrada/salida real antes de integrarlo.
- Sin cuantizaciones publicadas: el despliegue en hardware consumer requerira generar pesos GGUF/AWQ propios, con el riesgo de degradacion no medida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voicort/sn92-generalist-r2-k
- Perfil del autor: https://huggingface.co/voicort
- Documentacion de Inference Endpoints: https://huggingface.co/docs/inference-endpoints
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
