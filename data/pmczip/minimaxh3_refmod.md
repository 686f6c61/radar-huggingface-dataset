# pmczip/MiniMaxH3_RefMod

## Resumen

MiniMaxH3_RefMod es una colección de módulos LoRA (RefMods) para el modelo de generación de vídeo MiniMax-H3 de MiniMaxAI, publicada por el usuario pmczip en Hugging Face. Cada módulo está entrenado para reproducir la identidad visual y, en la mayoría de los casos, la voz de una persona famosa concreta, de modo que el modelo base genere vídeo con audio a partir de texto (t2v) o a partir de una referencia (ref2vid). La ficha del repositorio enumera 28 identidades distintas, entre ellas Billie Eilish, Salma Hayek, Sandra Bullock o Jennifer Love Hewitt.

El repositorio no contiene un modelo fundacional, sino adaptadores de bajo rango que se cargan sobre MiniMaxAI/MiniMax-H3 mediante la librería diffusers. El tamaño total del repo es de 0,2 GB, coherente con un conjunto de LoRAs de pequeño tamaño frente a los pesos completos del modelo base. La licencia declarada es la bespoke-lora-trained-license de Civitai, vinculada a la plataforma multimodal.art.

Su relevancia práctica es doble: por un lado, demuestra el flujo de trabajo de personalización de identidad sobre un generador de vídeo con audio nativo; por otro, plantea de forma explícita los problemas legales y éticos del uso de la imagen y la voz de personas reales sin su consentimiento, algo que condiciona por completo su viabilidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (RefMod) sobre el modelo de difusión de vídeo MiniMax-H3; arquitectura interna del modelo base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | bespoke-lora-trained-license (other) |
| Formato de pesos | diffusers (pesos LoRA; repo de 0,2 GB) |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA entrenados sobre MiniMaxAI/MiniMax-H3, un modelo de difusión texto-a-vídeo con generación de audio. La model card no documenta la arquitectura del modelo base, el número de parámetros, el rango de los adaptadores ni los hiperparámetros de entrenamiento. Tampoco se indica el volumen de datos, la composición del dataset ni si se emplearon técnicas de regularización o de prevención de sobreajuste.

Lo que sí se describe es el resultado funcional: cada RefMod está asociado a una identidad concreta y se invoca mediante un token de activación (por ejemplo, `541m4h4y3k` para Salma Hayek o `bi11i33i1i5h` para Billie Eilish). La mayoría de los módulos generan vídeo con audio sincronizado; Bettie Page aparece marcada explícitamente como "Video Only". No se detalla si el entrenamiento usó imágenes, vídeo, audio o una combinación, ni si hubo ajuste fino del módulo de audio de forma separada.

## Capacidades

- Generación de vídeo texto-a-vídeo (t2v) con el modelo base MiniMax-H3, condicionada por el token de activación de cada RefMod.
- Generación de vídeo guiada por referencia (ref2vid), según la etiqueta del repositorio.
- Generación de audio asociada al vídeo en la mayoría de los módulos (diálogo o voz), salvo Bettie Page, limitada a vídeo.
- Reproducción de la identidad facial y corporal de 28 personas concretas del ámbito del espectáculo.
- Salida fotorrealista ("photorealistic") orientada a retratos y escenas con figura humana.
- Soporte de prompt en inglés.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes ni otras modalidades distintas de vídeo y audio.

## Casos de uso

- Prototipado de dobles digitales autorizados: si se dispone del consentimiento de la persona, el RefMod permite generar material de prueba para previsualizar escenas antes de rodar, con el modelo base y el adaptador cargados en diffusers.
- Investigación sobre personalización de identidad en modelos de vídeo: sirve como caso de estudio de cómo un LoRA de bajo rango condiciona la generación de rostro y voz sobre un generador t2v.
- Evaluación de sesgos y riesgos en generación de personas reales: el conjunto de 28 identidades permite analizar la fidelidad de la reproducción y los fallos típicos (deriva facial, artefactos en manos, desincronización de audio).
- Demostraciones artísticas y de divulgación: para ilustrar el estado del arte en vídeo generativo con audio en charlas y talleres, siempre con material claramente etiquetado como sintético.
- Pruebas de pipelines de moderación: el repositorio es útil para construir y validar detectores de deepfakes y clasificadores de contenido no consentido.
- Benchmarking de infraestructura de inferencia de vídeo: permite medir tiempos de generación, consumo de VRAM y throughput al combinar un modelo base grande con adaptadores pequeños.
- No se recomienda su uso para publicidad, doblaje, suplantación de identidad ni ningún fin comercial sin autorización expresa de la persona representada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo base. Los adaptadores LoRA ocupan muy poco (repo de 0,2 GB), pero el coste real lo determina MiniMax-H3, cuyos requisitos no se documentan en la información proporcionada.
- GPU recomendadas: no disponible. Por el perfil típico de los modelos de vídeo de gran tamaño, se esperaría necesitar GPUs de centro de datos (A100, H100) o, como mínimo, tarjetas de gama alta con 24 GB o más, pero esto no se confirma en la ficha.
- ¿Cabe en GPU de consumo? No disponible; depende enteramente del modelo base.
- Opciones de despliegue: la librería declarada es diffusers, por lo que el flujo natural es cargar MiniMax-H3 y aplicar el LoRA con `load_lora_weights`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas pensadas para LLM, no para difusión de vídeo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMaxH3_RefMod (este repo) | LoRA de identidad sobre MiniMax-H3 | no disponible | no disponible | bespoke-lora-trained-license | Hugging Face, 2.557 descargas |
| MiniMaxAI/MiniMax-H3 | Modelo base t2v con audio | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Otros LoRA de identidad para vídeo (p. ej. sobre Wan, HunyuanVideo) | LoRA de identidad | no disponible | no disponible | variable | Civitai, Hugging Face |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Uso de imagen y voz de personas reales sin consentimiento documentado: el repositorio no incluye pruebas de autorización, lo que supone un riesgo legal grave en la UE (RGPD, derecho a la propia imagen) y en Estados Unidos (derecho de publicidad).
- Riesgo elevado de deepfakes y suplantación de identidad; la licencia de Civitai impone restricciones adicionales que deben revisarse antes de cualquier uso.
- Licencia "bespoke-lora-trained-license": no es una licencia open source estándar; conviene leer los términos completos en multimodal.art/civitai-licenses antes de usar el modelo con fines comerciales.
- Idioma limitado al inglés en los prompts.
- Fidelidad de identidad no garantizada: no se publican métricas de similitud facial ni de calidad de audio.
- Riesgo de alucinación visual y artefactos propios de los modelos de difusión de vídeo (deriva de rasgos, manos deformes, desincronización labial).
- El modelo base MiniMax-H3 no está documentado en esta ficha (parámetros, contexto, licencia), lo que impide evaluar su comportamiento en producción.
- No apto para contextos periodísticos, judiciales o de verificación de hechos sin un etiquetado claro de contenido sintético.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pmczip/MiniMaxH3_RefMod
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia Civitai: https://multimodal.art/civitai-licenses
- Documentación de diffusers (carga de LoRA): https://huggingface.co/docs/diffusers
