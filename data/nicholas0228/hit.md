# Nicholas0228/HiT

## Resumen

HiT (Hierarchical Diffusion Transformer) es un modelo de difusion en espacio de pixeles para generacion de imagenes, desarrollado por Nicholas0228. Su innovacion principal consiste en aprender a agrupar parches de imagen relacionados en una jerarquia visual y ejecutar la mayor parte de sus bloques sobre esos grupos compactos, lo que reduce el coste computacional del transformer de difusion sin recurrir a un autoencoder latente. El repositorio publica checkpoints oficiales en PyTorch (safetensors) para dos variantes: una clase-condicional entrenada en ImageNet 256x256 y una text-to-image a 512x512 afinada sobre un subconjunto de datos.

El modelo se presenta como una alternativa end-to-end al paradigma latente dominante (tipo Stable Diffusion o Flux), trabajando directamente sobre pixeles. La variante text-to-image reporta metricas competitivas en GenEval (87,78) y DPG (85,33), lo que lo situa como un candidato interesante para investigacion en generacion de imagenes sin VAE. La licencia MIT facilita su uso y modificacion, aunque el ecosistema de herramientas alrededor del modelo es todavia muy limitado.

El repositorio tiene 4,9 GB, no registra descargas y cuenta con 5 likes en el momento de la consulta, lo que indica un modelo recien publicado y de nicho, orientado a la comunidad investigadora mas que a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) jerarquico en espacio de pixeles |
| Parametros totales | no disponible (variantes HiT-XL/16 y HiT-B/16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resoluciones 256x256 y 512x512) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision original) |
| Idiomas soportados | no disponible (el prompt de texto es en ingles en los benchmarks reportados) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

HiT es un transformer de difusion que opera directamente sobre pixeles en lugar de sobre un espacio latente comprimido por un VAE. La clave arquitectonica es un mecanismo jerarquico que agrupa parches de imagen relacionados y ejecuta la mayoria de los bloques del transformer sobre esos grupos compactos, reservando el calculo a nivel de parche completo solo para las etapas necesarias. Esto reduce el numero de tokens efectivos procesados por bloque y mitiga el coste cuadratico de la atencion en espacio de pixeles a resoluciones altas.

Se publican dos checkpoints. El primero, HiT-XL/16, se entrena de forma clase-condicional sobre ImageNet 256x256 durante 600 epocas y declara un FID-50K de 1,48. El segundo, HiT-B/16, parte de un modelo base y se afina durante 40.000 actualizaciones para text-to-image a 512x512 usando los inputs congelados del dataset `Nicholas0228/minit2i-frozen-inputs-v1`. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset de texto-imagen, ni si se emplearon tecnicas de RLHF o DPO (poco habituales en difusion, pero no confirmadas). Tampoco se especifica el numero de parametros de cada variante.

## Capacidades

- Generacion de imagenes clase-condicional a 256x256 (ImageNet) con la variante HiT-XL/16.
- Generacion text-to-image a 512x512 con la variante HiT-B/16 afinada.
- Generacion en espacio de pixeles end-to-end, sin VAE intermedio.
- Seguimiento de prompts de texto con atributos multiples y relaciones espaciales, segun las metricas GenEval, DPG, PRISM, CoRe y Spatial reportadas.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta soporte multilingue; los benchmarks se reportan en ingles.
- No se documenta modo thinking, vision de entrada, audio ni otras modalidades.

## Casos de uso

- Investigacion en difusion en espacio de pixeles: permite estudiar el paradigma end-to-end sin VAE y comparar su calidad y eficiencia frente a modelos latentes, usando el checkpoint HiT-XL/16 con FID-50K 1,48 como referencia reproducible.
- Generacion text-to-image para prototipado creativo: el checkpoint HiT-B/16 a 512x512 puede generar bocetos e ilustraciones a partir de prompts en ingles para iterar conceptos visuales.
- Benchmarking de nuevos metodos de difusion: las metricas publicadas (GenEval, DPG, PRISM, CoRe, Spatial) sirven como linea base para comparar variantes o tecnicas de muestreo.
- Aumento de datos sinteticos: la variante clase-condicional en ImageNet puede generar imagenes etiquetadas por clase para experimentos de aumentacion en clasificacion.
- Fine-tuning especifico de dominio: al publicarse pesos en safetensors con licencia MIT, se puede reentrenar o adaptar el modelo a un dominio concreto (por ejemplo, imagenes medicas o industriales) partiendo de HiT-B/16.
- Educacion y divulgacion: el codigo abierto y la licencia permisiva permiten usar el modelo en cursos y talleres sobre modelos generativos y arquitecturas jerarquicas.
- Experimentos de control espacial: la metrica Spatial (52,68) sugiere capacidad para respetar disposiciones espaciales en el prompt, util en tareas de composicion controlada.

## Benchmarks y rendimiento

| Modelo / checkpoint | Tarea | Metrica | Valor |
|---|---|---|---|
| HiT-XL/16, ImageNet 256x256, 600 epocas | Clase-condicional | FID-50K | 1,48 |
| HiT-B/16, text-to-image 512x512, 40k updates | Text-to-image | GenEval | 87,78 |
| HiT-B/16, text-to-image 512x512, 40k updates | Text-to-image | DPG | 85,33 |
| HiT-B/16, text-to-image 512x512, 40k updates | Text-to-image | PRISM | 58,62 |
| HiT-B/16, text-to-image 512x512, 40k updates | Text-to-image | CoRe | 45,22 |
| HiT-B/16, text-to-image 512x512, 40k updates | Text-to-image | Spatial | 52,68 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en las mismas metricas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 4,9 GB en safetensors, lo que sugiere que la inferencia en precision original puede requerir del orden de 8-16 GB de VRAM, pero es una estimacion no confirmada por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del checkpoint, una GPU consumer de gama alta (RTX 3090, RTX 4090) podria ser suficiente para inferencia, pero no se confirma.
- Cabe en GPU consumer: probablemente si para la variante HiT-B/16, no confirmado para HiT-XL/16.
- Opciones de despliegue: el autor publica codigo en GitHub (`Nicholas0228/HiT-Released`) basado en PyTorch. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo). Diffusers no se menciona.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiT (HiT-B/16) | no disponible | 512x512 text-to-image | GenEval 87,78; DPG 85,33 | MIT | Pesos safetensors en HF |
| HiT (HiT-XL/16) | no disponible | 256x256 clase-condicional | FID-50K 1,48 | MIT | Pesos safetensors en HF |
| Alternativas tipo DiT latente (p. ej. Stable Diffusion, Flux) | no disponible en esta ficha | 512x512 o superior | no comparable con los datos aportados | varian | amplia |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos medidos con las mismas metricas y protocolo, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo de nicho y muy reciente: 0 descargas y 5 likes en el momento de la consulta, sin validacion independiente de las metricas declaradas.
- Las metricas (FID, GenEval, DPG, etc.) las reporta el propio autor; no se han verificado de forma externa.
- Solo se documenta generacion en ingles para text-to-image; el comportamiento multilingue es desconocido.
- Resolucion limitada a 256x256 (clase-condicional) y 512x512 (text-to-image); no se documenta soporte de resoluciones superiores.
- No se detalla el dataset de entrenamiento text-to-image ni sus posibles sesgos; el riesgo de sesgos demograficos y estilisticos es desconocido.
- Riesgo de alucinacion visual y de no seguir fielmente prompts complejos, habitual en modelos de difusion; la metrica CoRe (45,22) sugiere margen de mejora en el seguimiento de relaciones.
- No se documentan cuantizaciones (GGUF, FP8, etc.), lo que limita el despliegue en hardware modesto.
- Aunque la licencia es MIT, conviene revisar las condiciones de los datos de entrenamiento (ImageNet y el dataset de texto-imagen) antes de un uso comercial.
- No hay garantia de mantenimiento del repositorio ni de soporte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Nicholas0228/HiT
- Paper: https://arxiv.org/abs/2611.22962
- Web del proyecto: https://nicholas0228.github.io/blog/hit/
- Codigo: https://github.com/Nicholas0228/HiT-Released
- Dataset de inputs text-to-image: https://huggingface.co/datasets/Nicholas0228/minit2i-frozen-inputs-v1
