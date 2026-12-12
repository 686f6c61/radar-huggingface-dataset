# Xylolabs/CLIP-ViT-B-32-Text-Tensix-Components

## Resumen

CLIP-ViT-B-32-Text-Tensix-Components es una redistribucion parcial de los pesos del codificador de texto del modelo CLIP ViT-B/32 de OpenAI, preparada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo ni de un fine-tuning funcional completo: el repositorio contiene unicamente los operandos del codificador de texto (doce bloques transformer mas embeddings, posicion, normalizacion, proyeccion y selectores), empaquetados en formato safetensors y listos para un cargador por streaming. El codificador visual y la escala de logits imagen-texto estan explicitamente excluidos.

El modelo base es openai/clip-vit-base-patch32, un transformer de ~151 millones de parametros con contexto de 77 tokens que aprende representaciones conjuntas imagen-texto mediante contraste. Esta publicacion resulta relevante para quienes despliegan CLIP en hardware Tenstorrent y necesitan los pesos del text encoder ya reorganizados y verificados para ese backend, evitando tener que convertir manualmente los tensores desde el checkpoint original de PyTorch.

La ficha refleja el alcance real del artefacto: es un componente de inferencia (text embeddings), no un modelo de clasificacion zero-shot completo por si mismo, aunque la etiqueta de pipeline del repositorio sea zero-shot-image-classification. El tamano del repositorio es de 0,3 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (codificador de texto de CLIP ViT-B/32) |
| Parametros totales | ~151 M en el modelo base completo; el codificador de texto representa una fraccion (no se desglosa en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens (contexto estandar de CLIP) |
| Tipos de cuantizacion | FP32 y BF16 (según la model card) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (modelo original OpenAI); cargador de Xylolabs bajo Apache 2.0 |
| Formato de pesos | safetensors (FP32/BF16) |

## Arquitectura y entrenamiento

El componente corresponde al codificador de texto de CLIP ViT-B/32, un transformer de doce bloques con atencion multi-cabeza que procesa secuencias de hasta 77 tokens y produce embeddings de 512 dimensiones tras una proyeccion lineal. CLIP se entreno de forma contrastiva sobre pares imagen-texto a gran escala para alinear ambos espacios de representacion, pero en este repositorio solo se incluye la rama de texto: el codificador visual y la escala de logits que permite la clasificacion zero-shot no estan presentes. No se ha realizado ningun reentrenamiento ni fine-tuning adicional; los pesos son los originales de OpenAI reorganizados para el backend Tenstorrent.

La innovacion tecnica de esta publicacion es de empaquetado e integracion, no de modelado: los tensores se dividen en operandos por bloque (embedding, posicion, norm, proyeccion, selectores) y se sirven mediante un cargador por streaming (`load_components.py`) que permite cargar bloque a bloque en la NPU sin reservar el modelo completo en memoria. La model card no documenta detalles del dataset de entrenamiento original ni procesos de RLHF/DPO, por lo que esos datos no estan disponibles en esta fuente.

## Capacidades

- Generacion de embeddings de texto en ingles (representaciones de 512 dimensiones) para tareas de recuperacion y similitud.
- Clasificacion zero-shot imagen-texto, pero solo si se combina con un codificador visual externo y la escala de logits, ya que no se incluyen en este repositorio.
- Busqueda semantica texto-texto y texto-imagen (con la rama visual complementaria).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No dispone de modo thinking ni de procesamiento de audio.
- Ejecucion orientada a NPUs Tenstorrent Tensix (Wormhole, Blackhole); no esta pensado para GPU convencional sin adaptacion.

## Casos de uso

- Despliegue de CLIP en hardware Tenstorrent: permite ejecutar el text encoder en NPUs Wormhole o Blackhole usando el cargador por streaming incluido, sin convertir manualmente los pesos desde el checkpoint de PyTorch.
- Busqueda semantica de imagenes por descripcion textual: combinando este text encoder con un codificador visual compatible, se pueden indexar catalogos de imagenes y recuperarlas mediante consultas en lenguaje natural.
- Filtrado y moderacion de contenido: generar embeddings de descripciones o etiquetas para clasificar contenido por similitud semantica en pipelines de moderacion.
- Sistemas de recomendacion basados en texto: calcular similitud entre descripciones de producto y preferencias del usuario para ordenar resultados.
- Etiquetado zero-shot en pipelines de vision: usar el text encoder para construir los embeddings de clases y combinarlos con un codificador visual en tareas de clasificacion sin entrenamiento especifico.
- Investigacion en eficiencia energetica: evaluar el rendimiento y consumo del text encoder de CLIP en aceleradores Tensix frente a GPU, como banco de pruebas para despliegues de bajo consumo.
- Prototipado de recuperacion multimodal: construir demos de busqueda texto-imagen en entornos con NPUs Tenstorrent disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el codificador de texto en FP32 ocupa aproximadamente 0,26 GB en disco; en memoria de acelerador la huella es del orden de cientos de MB, aunque depende del empaquetado por bloques.
- GPU recomendadas: no aplica de forma nativa; el artefacto esta preparado para NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- Cabe en GPU consumer: si, en principio cualquier GPU con ~1 GB libre podria alojar el codificador de texto, pero los pesos estan reorganizados para Tensix y requeririan reempaquetado para su uso en CUDA.
- Opciones de despliegue: cargador por streaming propio de Xylolabs (`load_components.py`) sobre PyTorch y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/CLIP-ViT-B-32-Text-Tensix-Components | ~151 M (base completo) | 77 tokens | MIT | Hugging Face | Solo text encoder, empaquetado para Tensix |
| openai/clip-vit-base-patch32 | ~151 M | 77 tokens | MIT | Hugging Face | Modelo completo original (vision + texto) |
| openai/clip-vit-large-patch14 | ~428 M | 77 tokens | MIT | Hugging Face | Version mayor, mayor calidad, mas coste |
| SigLIP (google/siglip-base-patch16-224) | ~203 M | 64 tokens | Apache 2.0 | Hugging Face | Alternativa contrastiva con mejor rendimiento zero-shot en muchos benchmarks |

La comparativa se limita a caracteristicas estructurales; no se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye el codificador visual ni la escala de logits, por lo que no puede usarse por si solo para clasificacion zero-shot imagen-texto.
- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- Contexto limitado a 77 tokens, insuficiente para documentos largos sin troceado.
- Los pesos estan reorganizados para Tensix; su uso en GPU requiere conversion y validacion adicionales.
- No se documentan sesgos especificos, pero CLIP hereda los sesgos de los datos web con los que se entreno OpenAI.
- Riesgo de alucinacion no aplica en el sentido generativo, pero los embeddings pueden producir similitudes espurias en dominios alejados del entrenamiento.
- La licencia MIT permite uso comercial, pero el cargador de Xylolabs usa Apache 2.0 y se debe conservar el aviso de OmniVLA incluido en el repositorio.
- El numero de descargas y likes es cero, lo que sugiere poca validacion comunitaria; conviene verificar la integridad de los tensores antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/CLIP-ViT-B-32-Text-Tensix-Components
- Modelo base: https://huggingface.co/openai/clip-vit-base-patch32
- Repositorio CLIP de OpenAI: https://github.com/openai/CLIP
- Integracion OmniVLA: https://github.com/NHirose/OmniVLA
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Cargador de componentes: https://huggingface.co/Xylolabs/CLIP-ViT-B-32-Tenstorrent-Tensix/blob/main/text-encoder-fp32/load_components.py
