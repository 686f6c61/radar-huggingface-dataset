# wet90000/SelfFisting_Anal_v1.safetensors

## Resumen

SelfFisting_Anal_v1.safetensors es un adaptador LoRA de generación de imagen a partir de texto (text-to-image), publicado por el usuario wet90000 en Hugging Face. Se distribuye como archivo safetensors y se carga mediante la librería diffusers, siguiendo la plantilla `template:diffusion-lora`. El modelo base sobre el que se aplica es `black-forest-labs/FLUX.2-klein-9B`, un modelo de difusión de la familia FLUX.2 en su variante klein de 9B parámetros.

El repositorio está etiquetado como `not-for-all-audiences` y su contenido es de carácter sexual explícito, según indican el nombre del archivo y el prompt de ejemplo de la model card. No se trata de un modelo fundacional, sino de un ajuste fino ligero (LoRA) que modifica el comportamiento del modelo base para un dominio concreto. En el momento de la consulta el repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el 18 de diciembre de 2026.

La relevancia técnica de esta ficha es limitada: no hay información sobre datos de entrenamiento, hiperparámetros del LoRA, rango, alpha ni evaluación cuantitativa. Se documenta lo disponible y se marcan explícitamente los huecos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión FLUX.2-klein-9B |
| Parametros totales | no disponible (depende del rango del LoRA; no declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de texto dependen del codificador del modelo base) |
| Licencia | other (con archivo LICENSE en el repositorio) |
| Formato de pesos | safetensors (LoRA para diffusers) |

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base `black-forest-labs/FLUX.2-klein-9B` durante la inferencia. No se especifica el rango (rank), el alpha, las capas objetivo ni la tasa de aprendizaje empleada. Tampoco se indica el número de pasos de entrenamiento, el tamaño del dataset de imágenes ni si se usó regularización o captions automáticos.

La model card no incluye información sobre el proceso de entrenamiento, la composición del dataset ni técnicas de ajuste (por ejemplo, DreamBooth, fine-tuning con captions o entrenamiento con LoRA estándar de diffusers). El campo `instance_prompt` aparece como `null`, lo que sugiere que no se definió un token de activación explícito, aunque no se puede confirmar el método exacto. No hay innovaciones técnicas declaradas más allá del propio uso de LoRA sobre FLUX.2-klein-9B.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante el modelo base FLUX.2-klein-9B con el adaptador LoRA aplicado.
- Especialización en contenido sexual explícito de carácter fetichista, según el nombre del repositorio y el prompt de ejemplo de la model card.
- No se documentan capacidades de edición de imagen, inpainting, control por pose o condicionamiento adicional.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo de difusión).
- Capacidades multilingües: no disponibles; dependen del codificador de texto del modelo base.
- No se declara modo de pensamiento ni capacidades de audio o vídeo.

## Casos de uso

- Generación de imágenes para proyectos creativos de contenido para adultos: el LoRA se aplica sobre FLUX.2-klein-9B para producir imágenes en el dominio específico del adaptador, siempre que el usuario cumpla la licencia y las políticas de la plataforma de despliegue.
- Investigación sobre ajuste fino con LoRA en modelos de difusión: el repositorio sirve como ejemplo de artefacto LoRA para diffusers con modelo base FLUX.2-klein-9B, útil para estudiar la estructura de metadatos y carga.
- Evaluación de seguridad y moderación de contenido: el modelo puede emplearse en entornos controlados para probar clasificadores de contenido NSFW y sistemas de filtrado en pipelines de generación de imagen.
- Pruebas de reproducibilidad de adaptadores LoRA: permite verificar la carga de safetensors con la plantilla `template:diffusion-lora` en versiones concretas de diffusers.
- Benchmarking de inferencia con adaptadores: útil para medir el coste adicional de cargar un LoRA sobre FLUX.2-klein-9B en distintas GPU y cuantizaciones del modelo base.
- Docencia sobre licencias y etiquetado de contenido sensible: el repositorio ilustra el uso de etiquetas `not-for-all-audiences` y licencia `other` con archivo LICENSE adjunto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el LoRA en sí; depende del modelo base FLUX.2-klein-9B (9B parámetros) y de su cuantización. Un modelo de difusión de 9B suele requerir del orden de 16-24 GB de VRAM en precisión reducida, pero no hay datos confirmados en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo base FLUX.2-klein-9B no detalla requisitos en este repositorio.
- Compatibilidad con GPU de consumo: no confirmada; depende de la cuantización y de las optimizaciones del pipeline de diffusers para el modelo base.
- Opciones de despliegue: diffusers (librería declarada en los tags); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wet90000/SelfFisting_Anal_v1.safetensors | LoRA sobre FLUX.2-klein-9B | no disponible (LoRA) | no aplica | other | Hugging Face, 0 descargas |
| black-forest-labs/FLUX.2-klein-9B | Modelo base de difusión | 9B | no aplica | no disponible en esta ficha | Hugging Face (referenciado como base) |
| Otros LoRA de diffusers sobre FLUX.2 | LoRA | no disponible | no aplica | variable | Hugging Face |

No se dispone de datos de rendimiento ni de benchmarks para establecer una comparación cuantitativa con alternativas. La comparación se limita a tipo de artefacto, modelo base y licencia.

## Limitaciones y advertencias

- Contenido sexual explícito: el repositorio está etiquetado como `not-for-all-audiences` y su dominio es contenido para adultos. No es apto para entornos laborales, educativos ni plataformas con políticas restrictivas.
- Licencia `other`: existe un archivo LICENSE en el repositorio, pero sus términos no se detallan en la información proporcionada. Es imprescindible revisarlo antes de cualquier uso comercial o redistribución.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomías incorrectas, artefactos y contenidos no solicitados; no hay evaluación publicada de calidad.
- Sin datos de entrenamiento: no se conoce el dataset, el número de pasos ni el rango del LoRA, lo que impide evaluar sesgos, sobreajuste o generalización.
- Sin benchmarks ni métricas: no hay FID, CLIP score ni evaluaciones humanas publicadas.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de mantenimiento.
- Dependencia del modelo base: el comportamiento final depende de FLUX.2-klein-9B y de la versión de diffusers; cambios en el pipeline pueden alterar los resultados.
- Idiomas no declarados: la calidad de los prompts en castellano no está verificada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wet90000/SelfFisting_Anal_v1.safetensors
- Archivos del repositorio: https://huggingface.co/wet90000/SelfFisting_Anal_v1.safetensors/tree/main
- Modelo base referenciado: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/wet90000/SelfFisting_Anal_v1.safetensors/blob/main/LICENSE
