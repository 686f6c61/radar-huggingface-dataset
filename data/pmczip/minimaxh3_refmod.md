# pmczip/MiniMaxH3_RefMod

## Resumen

MiniMaxH3_RefMod es una colección de adaptadores LoRA (un "RefMod" por identidad) publicada por el usuario pmczip sobre el modelo base MiniMaxAI/MiniMax-H3, un generador de vídeo texto-a-vídeo de MiniMax. El repositorio no contiene pesos completos del modelo, sino un conjunto de modificadores de referencia que permiten condicionar la generación de vídeo (y en la mayoría de casos también audio) hacia el rostro y la apariencia de personas concretas, en su mayoría actrices y celebridades. Cada adaptador se activa mediante un token textual ofuscado (por ejemplo `541m4h4y3k` para Salma Hayek) que actúa como disparador de la identidad.

El paquete se distribuye con la librería diffusers, ocupa unos 0,3 GB y declara la etiqueta `ref2vid` junto a `t2v`, lo que indica un flujo de referencia imagen/vídeo a vídeo sobre el pipeline texto-a-vídeo del modelo base. La model card documenta más de treinta identidades con clips de demostración en formato MP4, la mayoría con pista de audio generada.

La relevancia de esta ficha es doble: por un lado ilustra el ecosistema de fine-tunes comunitarios sobre modelos de vídeo generativo; por otro, es un caso claro de tecnología con implicaciones legales y éticas serias, ya que facilita la síntesis de la imagen de personas reales sin su consentimiento explícito. La licencia bespoke-lora-trained-license de Civitai restringe el uso comercial y traslada al usuario la responsabilidad sobre los derechos de imagen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusión texto-a-vídeo (base MiniMax-H3); arquitectura interna del base no disponible |
| Parámetros totales | no disponible (adaptadores LoRA; tamaño de repo 0,3 GB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en |
| Licencia | bespoke-lora-trained-license (Civitai), etiquetada como "other" |
| Formato de pesos | diffusers (adaptadores LoRA); safetensors no confirmado explícitamente |

## Arquitectura y entrenamiento

El repositorio es un conjunto de adaptadores de bajo rango (LoRA) entrenados sobre MiniMaxAI/MiniMax-H3, un modelo de generación de vídeo texto-a-vídeo de MiniMax. La nomenclatura "RefMod" y la etiqueta `ref2vid` sugieren un mecanismo de referencia que inyecta la identidad visual de una persona concreta en el proceso de difusión, activado por un token disparador textual. No se documenta en la model card ni el número de pasos de entrenamiento, ni el dataset utilizado, ni si hubo regularización, ni la configuración de rango y alpha de los LoRA.

La model card no aporta detalles sobre el proceso de entrenamiento (número de imágenes por identidad, resolución, duración de los clips, uso de audio conjunto). La mayoría de adaptadores generan vídeo y audio simultáneamente, mientras que al menos uno (Bettie Page) se marca como "Video Only", lo que indica que el pipeline base soporta generación conjunta de vídeo y audio y que el adaptador puede limitarse a una de las modalidades.

## Capacidades

- Generación de vídeo texto-a-vídeo condicionada a una identidad concreta mediante token disparador.
- Generación conjunta de vídeo y audio en la mayoría de adaptadores (pipeline multimodal del base).
- Control de apariencia y rasgos faciales de la persona referenciada a lo largo del clip.
- Soporte de prompts en inglés (único idioma declarado).
- Flujo de referencia (`ref2vid`) sobre el pipeline texto-a-vídeo.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo de generación de vídeo).
- No se documentan capacidades multilingües más allá del inglés.

## Casos de uso

- Prototipado de vídeo publicitario con presentadores sintéticos: usar un adaptador de identidad para generar clips cortos con una figura recurrente en distintas escenas, útil para pruebas de concepto antes de contratar rodaje real.
- Previsualización de casting y storyboards: generar versiones animadas de un guion con una apariencia concreta para validar dirección de arte y encuadres.
- Creación de contenido para redes sociales: producir clips cortos con audio integrado a partir de un prompt en inglés, reduciendo el coste frente a producción tradicional.
- Investigación sobre sesgos y deepfakes: emplear los adaptadores como banco de pruebas controlado para estudiar la fidelidad de la síntesis de identidad y diseñar detectores.
- Demostraciones técnicas de pipelines diffusers: ilustrar cómo se cargan LoRA de referencia sobre un modelo de vídeo base en entornos de evaluación.
- Generación de material para doblaje o localización simulada: combinar el clip con audio generado para estudiar sincronización labial en fase de I+D.
- Educación sobre derechos de imagen: usar los ejemplos publicados para explicar los riesgos de la síntesis de personas reales en cursos de ética tecnológica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende enteramente del modelo base MiniMax-H3, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible; para modelos de vídeo de esta categoría suele requerirse GPU de datacenter (A100, H100) o GPUs consumer de gama alta con suficiente VRAM, pero no hay dato confirmado.
- ¿Cabe en GPU consumer?: no confirmado; el tamaño del repo (0,3 GB) corresponde solo a los adaptadores, no al modelo base.
- Opciones de despliegue: diffusers (librería declarada); otras opciones (vLLM, llama.cpp, Ollama, TGI) no aplican o no están documentadas para este pipeline.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / duración | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMaxH3_RefMod (este) | LoRA de identidad sobre MiniMax-H3 | no disponible | bespoke-lora-trained-license | Hugging Face, 3710 descargas |
| MiniMaxAI/MiniMax-H3 (base) | Texto-a-vídeo (vídeo + audio) | no disponible | no disponible en la información | Hugging Face |
| Otros fine-tunes comunitarios de identidad sobre modelos de vídeo | LoRA de identidad | no disponible | habitualmente restrictivas | Civitai / Hugging Face |

No se dispone de datos de rendimiento comparativo (FVD, CLIP score, similitud facial) para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Riesgo legal y ético grave: el paquete sintetiza la imagen de personas reales identificables sin consentimiento documentado; su uso puede infringir derechos de imagen y normativa de deepfakes en la UE y otros territorios.
- Licencia bespoke-lora-trained-license: restringe el uso comercial y exige cumplir las condiciones de Civitai; la etiqueta "other" implica que no es una licencia open source estándar.
- Solo inglés: los prompts deben redactarse en inglés; no hay soporte multilingüe declarado.
- Fidelidad limitada: al ser LoRA de bajo rango, la similitud con la persona puede degradarse en ángulos extremos, iluminación adversa o clips largos.
- Riesgo de alucinación visual: artefactos, deformaciones faciales y desincronización de audio son esperables en generación de vídeo.
- Dependencia del modelo base: el rendimiento real y los requisitos de hardware vienen determinados por MiniMax-H3, cuyas especificaciones no se detallan aquí.
- Sin garantías de calidad ni mantenimiento: autor individual, 7 likes y sin documentación de entrenamiento reproducible.
- Uso responsable: no debe emplearse para suplantar identidad, difamar ni generar contenido sexual o político con personas reales.

## Enlaces

- Hugging Face: https://huggingface.co/pmczip/MiniMaxH3_RefMod
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia Civitai: https://multimodal.art/civitai-licenses
