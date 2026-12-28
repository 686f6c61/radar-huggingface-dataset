# nphSi/Z-Image-Lora

## Resumen

Z-Image-Lora es una colección de adaptadores LoRA publicada por el usuario nphSi sobre el modelo de difusión texto-a-imagen Z-Image de Tongyi-MAI (Alibaba). El repositorio agrupa cientos de LoRA individuales entrenados con el método de "triggers" `vrtlXXXX` para fijar la identidad visual de personas famosas, personajes y figuras concretas a partir de un nombre en el prompt. En lugar de un único adaptador, el repo funciona como un índice con más de 300 LoRA registrados (actualización de 2026) que se descargan y combinan con el modelo base.

La relevancia práctica es doble: por un lado sirve como catálogo para generación de retratos y look-alikes en pipelines de difusión; por otro, es un ejemplo de distribución a escala de decenas de LoRA sobre un mismo checkpoint en formato safetensors compatible con `diffusers`. El repo pesa 132,4 GB en total, lo que refleja la acumulación de pesos de todos los adaptadores más los archivos de verificación.

El autor publica un espacio de Hugging Face ("Lookalike-LoRA-Index") con descarga directa, vistas previas y fichas por personaje, y utiliza el modelo base Z-Image / Z-Image-Turbo en configuraciones cuantizadas (Q8) para los ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo de difusion texto-a-imagen Z-Image (el transfondo de Z-Image es no disponible; se trata de un modelo de difusion generativo) |
| Parametros totales | no disponible por adaptador individual; 132,4 GB de repo con mas de 300 LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, sin ventana de tokens) |
| Tipos de cuantizacion | safetensors; los ejemplos se generan con Z-Image-Turbo Q8 |
| Idiomas soportados | no disponible (el prompt se redacta principalmente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Tongyi-MAI/Z-Image y Tongyi-MAI/Z-Image-Turbo |
| Libreria | diffusers |
| Tamano del repositorio | 132,4 GB |
| Descargas | 574.866 |
| Likes | 184 |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino un conjunto de LoRA (Low-Rank Adaptation) compatibles con `diffusers`. Cada adaptador se entrena sobre los pesos de Z-Image o de Z-Image-Turbo y se activa mediante un trigger textual con prefijo `vrtl`: por ejemplo, `Alba Baptista (vrtlalbabaptista) in a swimming pool`. Según la model card, el autor etiqueta el dataset de una forma que exige usar siempre el nombre completo con su trigger; palabras genéricas como "woman" o "1girl" no activan el LoRA.

La card no detalla el número de pasos, learning rate, resolución de entrenamiento, ni el volumen de imágenes por sujeto. Tampoco se especifica la composición del dataset ni si se aplicaron técnicas de regularización (caption dropout, prior preservation, etc.). Lo único documentado son las recomendaciones de uso del modelo base: Z-Image-Turbo en cuantización Q8 con sampler Euler, beta, 9 pasos, CFG 1 y AuraFlow v6.

Para sujetos con múltiples LoRA (por ejemplo, un personaje con varias identidades o apariciones), el autor indica que no se use el nombre real sino la combinación de triggers, y que el trigger `vrtlMain` agrupa todos los triggers de un mismo sujeto. En casos de nombres poco conocidos, censurados o propensos a confusión (como "Kate Middleton" o "Sandy Cheeks"), recomienda eliminar el nombre real y confiar solo en el trigger.

## Capacidades

- Generacion texto-a-imagen condicionada por identidad: cualquier LoRA del repo puede activarse con su trigger `vrtlXXXX` en el prompt para fijar rasgos faciales y caracteristicas visuales de un sujeto concreto.
- Combinacion de multiples LoRA en una misma generacion cuando el sujeto aparece bajo varios triggers (por ejemplo, aparecer joven y adulto, o con distintos peinados).
- Soporte para descripcion textual paralela: peinado, ropa, maquillaje, fondo, iluminacion y pose se pueden preguntar en paralelo mientras el LoRA "fija" la identidad.
- Compatibilidad con el pipeline `text-to-image` de `diffusers`, con carga directa de adaptadores `safetensors`.
- Funcionamiento con el modelo base completo Z-Image y con la variante destilada Z-Image-Turbo (pasos reducidos, 9 en los ejemplos).
- Previews y fichas por personaje en el espacio Lookalike-LoRA-Index del mismo autor.
- No incluye tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades conversacionales: es un modelo de difusion puro.

## Casos de uso

- **Retratos de celebrities para previsualizacion de casting**: usar un LoRA concreto con su trigger en un pipeline `diffusers` para generar propuestas de vestuario, iluminacion o ambientacion antes de una sesion real; el modelo base Z-Image permite iterar rapido sobre el prompt sin tocar los pesos.
- **Generacion de look-alikes para produccion audiovisual**: combinando varios triggers en una sola generacion se pueden obtener variantes de un mismo actor en distintos momentos (joven/adulto, con o sin barba) para storyboards o animatic.
- **Prototipado de personajes consistentes en proyectos creativos**: los triggers `vrtlMain` sirven para mantener la identidad de un personaje a lo largo de varias imagenes de un mismo proyecto sin reentrenar.
- **Evaluacion comparativa de modelos de difusion**: usar el conjunto de LoRA como benchmark de fidelidad de identidad frente a Z-Image base, comparando resultados con y sin adaptador sobre un mismo prompt y semilla.
- **Investigacion sobre adaptadores de bajo rango**: el repo sirve como materia prima para estudiar overweight en combinaciones de LoRA, interferencia entre triggers y degradacion al apilar adaptadores.
- **Demos interactivas y espacios de Hugging Face**: el Lookalike-LoRA-Index facilita la integracion de estos adaptadores en Higgsfield, Spaces o demos web con `diffusers` como backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta FID, CLIP-score, SSIM ni metricas de fidelidad de identidad (por ejemplo, similitud facial con ArcFace). Los unicos datos operativos publicados son las recomendaciones de inferencia (Z-Image-Turbo Q8, Euler beta, 9 pasos, CFG 1, AuraFlow v6) y las resoluciones/previews de la galeria.

## Requisitos de hardware

- **VRAM para inferencia**: no disponible de forma explicita. El modelo base Z-Image no publica requisitos en la card; la referencia a Q8 sugiere cuantizacion de 8 bits del checkpoint base, pero no se indica huella de VRAM.
- **GPU recomendadas**: no disponibles. Al ser un modelo de difusion, el rendimiento dependera de la arquitectura del checkpoint base de Z-Image (no documentado en la ficha).
- **Cabe en consumer GPU**: no confirmado; con Q8 y 9 pasos (Z-Image-Turbo) probablemente sea viable en GPUs de 16-24 GB, pero no es un dato publicado.
- **Opciones de despliegue**: `diffusers` (libreria declarada), con carga de safetensors; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos cuantitativos de los adaptadores LoRA ni del modelo base Z-Image en la informacion proporcionada. Como referencia estructural:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Lora (nphSi) | Coleccion de LoRA sobre Z-Image | 132,4 GB de repo; tamano por adaptador no disponible | no aplica | Apache 2.0 | Hugging Face, `diffusers` |
| Z-Image (Tongyi-MAI) | Modelo de difusion texto-a-imagen | no disponible | no aplica | no disponible | Modelo base referenciado |
| Z-Image-Turbo (Tongyi-MAI) | Variante destilada de Z-Image | no disponible | no aplica | no disponible | Modelo base referenciado |

No se conocen, en la informacion proporcionada, otros repositorios LoRA comparables con el mismo tamano, triggers y licencia.

## Limitaciones y advertencias

- **Uso de identidades reales**: el repo contiene cientos de LoRA entrenados sobre rostros de personas reales (celebrities, actores, presentadores). El uso comercial puede entrar en conflicto con derechos de imagen, publicidad y normativa de deepfakes en distintas jurisdicciones, aunque la licencia del repositorio sea Apache 2.0.
- **Sesgos y cobertura**: la lista de sujetos esta dominada por actrices y figuras del entretenimiento occidental; no hay documentacion sobre sesgos demograficos, etnicos ni de edad.
- **Dependencia del trigger**: si el prompt no incluye el trigger `vrtlXXXX` exacto (y el nombre completo), el LoRA no se activa y el resultado es el del modelo base. "Woman" o "1girl" no activan el adaptador.
- **Interferencia entre LoRA**: al apilar varios adaptadores en una misma generacion, el autor advierte que no se use el nombre real sino la combinacion de triggers; no hay documentacion sobre degradacion al combinar.
- **Riesgo de alucinacion / artefactos**: como todo modelo de difusion, puede generar rasgos incoherentes, manos deformes, texto mal formado o mezcla de identidades; no se documenta mitigacion especifica.
- **Licencia**: Apache 2.0 en el repositorio; sin embargo, los pesos base Z-Image tienen su propia licencia (no disponible en esta ficha) y deben cumplirse de forma adicional.
- **Repo congelado/no curado**: el tamaño de 132,4 GB y el ritmo de actualizaciones (ultima el 2026-12-27) implican que el indice puede cambiar frecuentemente; conviene fijar hash de archivo en produccion.
- **Idioma**: aunque la model card esta en ingles y las tecnicas de captioning estan orientadas a prompts en ingles, no se documenta el castellano ni la cobertura multilingue.
- **Falta de benchmarks**: no hay mediciones publicas de fidelidad de identidad ni de impacto en la calidad de la imagen respecto al base, por lo que el LoRA debe validarse en cada caso de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nphSi/Z-Image-Lora
- Discusiones: https://huggingface.co/nphSi/Z-Image-Lora/discussions
- Espacio indice con descarga y preview: https://huggingface.co/spaces/nphSi/Lookalike-LoRA-Index
- Modelo base Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Modelo base Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
