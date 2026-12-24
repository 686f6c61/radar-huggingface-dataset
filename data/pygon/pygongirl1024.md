# Pygon/PygonGirl1024

## Resumen

PygonGirl1024 es una colección de adaptadores LoRA para generación de imagen a partir de texto (text-to-image) entrenados sobre el modelo base MOSS-Image. El autor, Pygon, publica nueve adaptadores (algunos con varias versiones) orientados a la generación de retratos y figuras humanas de personas concretas, activados mediante palabras disparadoras en chino y su transcripción pinyin.

Cada adaptador se entrenó localmente con el entrenador ai-toolkit v0.13.40 sobre MOSS-Image Base (no la versión SFT), con rango y alpha de 32, 2000 pasos de entrenamiento, learning rate 1,5e-4 con planificación coseno y un conjunto de 91 a 194 imágenes por personaje. El autor publica además las configuraciones YAML de entrenamiento y capturas de referencia de cuatro ángulos (rostro, medio cuerpo, perfil y sentado) para cada adaptador.

Su relevancia es metodológica más que de rendimiento: documenta con detalle una receta reproducible de entrenamiento LoRA de personajes, incluida una estrategia de etiquetado en la que los subtítulos deliberadamente no describen rasgos faciales ni peinado, de modo que el LoRA absorba esos atributos constantes. El repositorio ocupa 1,3 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusión MOSS-Image Base |
| Parámetros totales | No disponible (adaptador LoRA con rank 32 y alpha 32; el tamaño de los pesos no se detalla) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de generación de imagen, no de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Chino (zh) |
| Licencia | other (licencia personalizada del autor; uso restringido, ver limitaciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de adaptadores LoRA concebidos para inyectarse en el modelo base MOSS-Image, un generador de imágenes a partir de texto. Cada adaptador emplea rank 32 y alpha 32, y se entrenó durante 2000 pasos con batch size 1, learning rate 1,5e-4 y planificación coseno, con resolución por cubos de 512, 768 y 1024 píxeles. El entrenamiento se realizó con ai-toolkit v0.13.40 en una única RTX 4060 Ti de 16 GB, con un tiempo aproximado de tres horas por adaptador.

La receta de datos exige un mínimo de 91 y un máximo de 194 imágenes por personaje, con la condición obligatoria de que el lado corto sea de al menos 1024 píxeles. Las imágenes deben ser de una sola persona, con rasgos nítidos, sin oclusiones ni retoques excesivos, y se deduplican mediante hash perceptual dHash con umbral de distancia de Hamming menor o igual a 6. El etiquetado se realizó con Qwen3-VL-4B desplegado en local, a unos 39 segundos por imagen.

El aspecto técnico más destacable es la política de etiquetado: las palabras disparadoras siguen el formato `nombre en chino, pinyin, woman` y los subtítulos no describen color de pelo, peinado, forma de la cara, rasgos faciales, tono de piel, maquillaje, edad ni tipo de cuerpo; solo describen prendas, accesorios, pose, expresión emocional, escenario, iluminación y composición de cámara. El razonamiento del autor es que el LoRA aprende aquello que es constante en las imágenes y ausente en los subtítulos, por lo que describir el rostro haría que el modelo lo ignorase. Como consecuencia, el peinado no queda fijado y debe especificarse en el prompt positivo.

## Capacidades

- Generación de retratos y figuras humanas de personas concretas a partir de texto, mediante el adaptador LoRA correspondiente sobre MOSS-Image.
- Nueve adaptadores publicados: Tang Yan (v4 y v3), Guan Xiaotong (v1), Yang Mi (v1), Gao Yuanyuan (v1), Jin Chen (v1), Zhou Dongyu (v1), Zhang Zifeng (v1) y Zhao Jinmai (v1).
- Activación por palabras disparadoras en chino y pinyin, por ejemplo `唐嫣, tangyan, woman`.
- Control mediante prompts de prenda, pose, expresión, escenario, iluminación y encuadre.
- Soporte de composición de varios encuadres: las capturas de referencia cubren rostro, medio cuerpo, perfil y postura sentada.
- Parámetros de inferencia recomendados: fuerza del LoRA de 1,0 a 1,2, entre 20 y 30 pasos de muestreo, CFG de 4 a 5 y resolución de 1024 x 1024 o superior.
- No se declaran capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso: es un modelo estrictamente text-to-image.

## Casos de uso

- Estudio de recetas de entrenamiento LoRA: el repositorio publica las configuraciones YAML y la política de etiquetado, lo que permite reproducir el procedimiento para entrenar adaptadores de personajes propios con datos y hardware asequibles.
- Investigación sobre condicionamiento de atributos constantes: la estrategia de no describir rasgos físicos en los subtítulos sirve como caso práctico para analizar cómo el LoRA absorbe atributos invariantes y por qué el peinado permanece libre.
- Generación de retratos de referencia para previsualización de personajes en proyectos creativos, usando los encuadres de rostro y medio cuerpo como base de comparación entre versiones v3 y v4.
- Experimentación con pipelines ComfyUI: los consejos de colocación de peso en `models/loras/` y de fuerza del LoRA permiten integrar los adaptadores en flujos de muestreo estándar.
- Evaluación comparada de versiones: la conservación de Tang Yan v3 y v4 con sus configuraciones permite medir el efecto de ampliar el conjunto de datos de 124 a 194 imágenes.
- Estudio de casos de fallo: los encuadres de cuerpo completo y las escenas con varias personas son escenarios útiles para cuantificar degradación de identidad y mezcla de rostros en adaptadores entrenados con datos mayoritariamente de plano medio y corto.
- Docencia y formación en entornos de investigación: el material (configuraciones, capturas de referencia y registro de cambios por fecha) es un ejemplo documentado de trazabilidad de un proceso de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El autor documenta el entrenamiento, no la inferencia: 2000 pasos por adaptador en una RTX 4060 Ti de 16 GB, con unas tres horas por adaptador.
- El repositorio ocupa 1,3 GB, lo que incluye todos los pesos safetensors, las configuraciones y las capturas; el tamaño de cada adaptador individual no se detalla.
- La VRAM necesaria para inferencia depende del modelo base MOSS-Image y no se especifica en la información disponible. Un adaptador LoRA de rank 32 añade una sobrecarga pequeña sobre el modelo base.
- No se dispone de listado de GPU recomendadas ni de datos de cabida en GPU de consumo para la inferencia.
- Despliegue documentado: ComfyUI, con el archivo colocado en `models/loras/` y un nodo LoRA Loader con fuerza de 1,0 a 1,2. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un adaptador de difusión.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño del repo | Base | Soporte de idioma | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Pygon/PygonGirl1024 | LoRA de personaje | 1,3 GB (9 adaptadores) | MOSS-Image Base | Chino | other (uso restringido) | No disponible |
| Adaptadores LoRA de personajes publicados en comunidad (Sin sufijo identificado) | LoRA de personaje | No disponible | Modelos de difusión de uso común | Variable | Variable | No disponible |
| MOSS-Image (modelo base) | Modelo text-to-image | No disponible | — | No disponible en la información | No disponible | No disponible |

No se identifican en la información disponible alternativas concretas comparables con datos verificables de parámetros, contexto o rendimiento, por lo que la comparativa se limita a la categoría.

## Limitaciones y advertencias

- Licencia restrictiva: el autor declara que el repositorio es solo para aprendizaje técnico y estudio personal, que los modelos no pueden usarse con fines comerciales, no pueden redistribuirse ni emplearse con propósitos ilegales, y que el usuario debe borrarlos en un plazo de 24 horas tras la descarga. Estas cláusulas condicionan cualquier uso en producción.
- El modelo se basa en MOSS-Image, de modo que hereda las limitaciones y los términos del modelo base, que no se detallan en la información disponible.
- Sesgos y riesgos de identidad: los adaptadores replican el aspecto de personas reales identificables, lo que plantea problemas de derechos de imagen, consentimiento y posible suplantación.
- Riesgo de alucinación visual: los encuadres de cuerpo completo son el punto débil declarado por el autor, ya que ese tipo de plano representa aproximadamente el 3 % del conjunto de Tang Yan v4; la estabilidad del rostro cae frente a planos medios y primeros planos.
- Escenas con varias personas: el conjunto de entrenamiento es mayoritariamente de una sola figura y los rostros tienden a mezclarse en interacciones entre varias personas.
- Control de edad y complexión: al excluirse deliberadamente estos atributos de los subtítulos, el modelo no permite fijarlos de forma precisa.
- Peinado no fijado: si no se especifica en el prompt positivo, el peinado varía entre generaciones.
- Cobertura idiomática limitada al chino en las palabras disparadoras y en los subtítulos de entrenamiento.
- El autor declara no responsabilizarse del contenido generado y ofrecerse a retirar material si un titular de derechos lo solicita.
- No hay métricas objetivas publicadas de fidelidad de identidad, FID, CLIP score ni tiempos de inferencia, por lo que la calidad no puede evaluarse con datos cuantitativos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pygon/PygonGirl1024
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios de código ni demos.
