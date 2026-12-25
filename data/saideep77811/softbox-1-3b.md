# saideep77811/Softbox-1.3B

## Resumen

Softbox-1.3B es un adaptador LoRA (v0.1, vista previa temprana) para el modelo de generación de vídeo a partir de texto Wan2.1 T2V 1.3B de Alibaba, desarrollado por el usuario saideep77811. Su objetivo es dotar al modelo base de un aspecto visual concreto: animación 3D brillante y limpia ("bright, clean 3D-animation look"), orientado a clips verticales silenciosos.

El adaptador se entrenó con 44 clips propios generados en Blender (7 adicionales reservados para prueba) durante 480 pasos con rango 16 y tasa de aprendizaje 2e-4, en una GPU Tesla T4 gratuita de Kaggle. El resultado es un fichero safetensors de 88 MB que se carga como LoRA con fuerza 1.0 sobre Wan2.1 T2V 1.3B o sobre la variante de 3 pasos FastWan2.1 1.3B.

Es relevante para desarrolladores que quieran generar animación 3D estilizada en hardware de consumo: según las mediciones del autor, un clip de 61 fotogramas se genera en unos 57 segundos con 5,3 GB de memoria GPU pico en una T4, aunque la lectura del prompt requiere 12,9 GB. Se trata de una vista previa con limitaciones declaradas, en particular un personaje mascota ("Lumi") que el modelo todavía no reproduce de forma fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Wan2.1 T2V 1.3B basado en difusión |
| Parametros totales | No disponible para el adaptador LoRA; modelo base Wan2.1 T2V 1.3B (rango LoRA: 16) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (generación de vídeo de hasta 61 fotogramas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fichero `Softbox-1.3B-lora.safetensors`, 88 MB) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA aplicado sobre Wan2.1 T2V 1.3B en formato Diffusers. El LoRA tiene rango 16 y se entrenó durante 480 pasos con una tasa de aprendizaje de 2e-4 en una T4 gratuita de Kaggle. Las especificaciones de generación medidas son vídeo vertical silencioso de 448x832 a 16 fps, con un máximo de 61 fotogramas (aproximadamente 3,8 s).

El conjunto de entrenamiento está compuesto exclusivamente por 44 clips propios creados en Blender, con 7 clips adicionales reservados para evaluación. Según el autor, no se emplearon vídeos de terceros ni salidas de otros modelos de IA, y los detalles y las huellas de los ficheros están en `PROOF.md`. La pérdida sobre 7 clips reservados pasó de 0,1366 antes del entrenamiento a 0,1326 después; el autor aclara que es una comprobación propia y no una métrica de calidad. El adaptador se probó con FastWan2.1 1.3B en modo de 3 pasos (timesteps 1000, 757, 522, sin guidance).

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con estética de animación 3D.
- Clips verticales silenciosos de 448x832 a 16 fps y hasta 61 fotogramas (unos 3,8 s).
- Mejor respuesta a prompts descriptivos de 2 a 4 frases que indiquen sujeto, acción, lugar, luz y cámara, empezando por "3D animated film style,"; los prompts de una sola palabra producen vídeos pobres o no relacionados.
- Compatibilidad con Wan2.1 T2V 1.3B y con la variante acelerada FastWan2.1 1.3B.
- No ofrece tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Previsualización rápida de ideas de animación 3D: generar clips de unos 4 segundos a partir de prompts descriptivos para validar composición, luz y movimiento antes de producir en Blender u otro paquete 3D.
- Prototipado en hardware de consumo: con 5,3 GB de memoria pico en generación, es viable iterar en una T4 gratuita (Kaggle o Colab) sin GPU de datacenter.
- Contenido vertical para redes sociales: clips silenciosos de 448x832 y 16 fps pensados para formato móvil, con estética 3D consistente.
- Pruebas de investigación sobre adaptación de estilo con LoRA: el repositorio documenta configuración de entrenamiento, pérdida y conjunto de datos, lo que sirve de referencia para reproducir el proceso.
- Generación de clips de escenas tipo pueblo, puerto, mercado, escritorio o taller: son los ámbitos vistos en el entrenamiento y los más probables de reproducirse con coherencia.
- Integración en pipelines de vídeo generativo sobre Diffusers: se puede combinar con FastWan2.1 en 3 pasos para reducir el tiempo de generación a unos 57 s por clip en T4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que una comparación VBench con el modelo original está en curso y que todavía no hay puntuaciones que citar. Los únicos datos medidos son:

| Metrica (Tesla T4 gratuita, FastWan2.1 1.3B en 3 pasos) | Valor |
|---|---|
| Tiempo de generación de un clip de 61 fotogramas (modelo ya cargado) | unos 57 s |
| Memoria GPU pico durante la generación | 5,3 GB (la lectura del prompt requiere 12,9 GB) |
| Tamano del LoRA | 88 MB |
| Pérdida en 7 clips reservados | 0,1366 antes del entrenamiento, 0,1326 después |

## Requisitos de hardware

- Memoria GPU: 5,3 GB pico durante la generación en T4 con FastWan2.1; 12,9 GB durante la lectura del prompt.
- GPU recomendadas: cualquier unidad con al menos 13 GB de VRAM para cubrir la fase de lectura del prompt; el autor la probó en una Tesla T4 de Kaggle.
- GPU de consumo: no disponible la confirmación explícita; el pico de 12,9 GB para el prompt está dentro del rango de tarjetas con 16 GB o más, como RTX 4080 o 4090, pero no del rango de 8 GB.
- Despliegue: pipeline Diffusers de Wan2.1 T2V 1.3B o FastWan2.1 T2V 1.3B, cargando el LoRA con fuerza 1.0. No se mencionan opciones como vLLM, llama.cpp u Ollama, que no aplican a modelos de difusión.
- Rendimiento: unos 57 s por clip de 61 fotogramas en T4 con el modelo ya cargado; no se proporcionan datos de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Resolucion y duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Softbox-1.3B (este) | LoRA sobre Wan2.1 T2V 1.3B | LoRA rango 16 (base 1.3B) | 448x832, 16 fps, hasta 61 fotogramas | Apache 2.0 | Hugging Face |
| Wan2.1 T2V 1.3B (base) | Difusión T2V | 1.3B | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face / GitHub |
| FastWan2.1 T2V 1.3B | Difusión T2V acelerada (3 pasos) | 1.3B | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

Otros modelos comparables de la misma categoría: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una vista previa (v0.1): la mascota "Lumi" no se reproduce de forma fiable; a menudo gana brazos y cuerpo, pierde el brillo y no se reconoce solo por su nombre.
- El texto que aparece en la imagen se genera como galimatías.
- Las manos, los rostros y el movimiento rápido pueden deformarse.
- Al entrenarse con pocas escenas, tiende a repetir escenarios de pueblo, puerto, mercado, escritorio y taller.
- Los prompts de una sola palabra dan resultados pobres o no relacionados.
- No se han publicado puntuaciones de benchmarks; la comparación VBench con el modelo original no había concluido.
- El autor advierte de no usarlo para imitar personas reales ni para engañar, y de etiquetar los vídeos como generados por IA.
- No se dispone de información sobre sesgos; el idioma y el alcance multilingüe no están documentados.
- Licencia Apache 2.0 tanto para el adaptador como para los modelos base citados (Wan2.1 y FastWan2.1).

## Enlaces

- [Hugging Face: saideep77811/Softbox-1.3B](https://huggingface.co/saideep77811/Softbox-1.3B)
- [Wan2.1 (GitHub)](https://github.com/Wan-Video/Wan2.1)
- [FastWan2.1-T2V-1.3B-Diffusers](https://huggingface.co/FastVideo/FastWan2.1-T2V-1.3B-Diffusers)
- [Vídeo comparativo antes/después](https://huggingface.co/saideep77811/Softbox-1.3B/resolve/main/before-left-after-right.mp4)
- [Modelo base en Hugging Face](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers)
