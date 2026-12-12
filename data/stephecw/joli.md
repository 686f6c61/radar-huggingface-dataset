# stephecw/JoLI

## Resumen

JoLI es un conjunto de pesos para generación de vídeo condicionada por trayectoria y supervisada con LiDAR, orientado a la construcción de modelos del mundo (*world models*) para conducción autónoma. Lo publica el usuario stephecw en Hugging Face bajo licencia Apache 2.0, y acompaña al artículo *Boosting Driving World Models with LiDAR Supervision*, cuyo código está disponible en GitHub. El modelo no es un LLM: es un modelo de difusión de vídeo (librería `diffusers`, pesos `safetensors`) que predice secuencias visuales de escenas de conducción a partir de una imagen frontal, una trayectoria de conducción y un prompt textual.

El repositorio contiene cuatro variantes de checkpoints (JoLI-LTX, JoLI-PAI, JoLI-Wan y JoLI-MV), cada una con su propio fichero LoRA, módulos de doble rama (*dual-branch*) y un VAE específico de LiDAR. Las variantes se construyen sobre distintos backbones de generación de vídeo: LTX, PAI y Wan2.1-T2V-1.3B, lo que permite reutilizar componentes preentrenados de cada familia. La supervisión con LiDAR es la innovación central: el modelo incorpora información de profundidad y geometría de la escena que un modelo puramente visual no captura.

Su relevancia radica en el uso de datos LiDAR como señal auxiliar de entrenamiento para mejorar la coherencia geométrica y temporal de los vídeos generados en entornos de conducción, un problema abierto en la simulación y el *world modeling* para vehículos autónomos. El tamaño del repositorio (29,3 GB) refleja que incluye pesos de varias variantes y sus VAE. No hay información publicada sobre número de parámetros, longitud de contexto ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo con supervisión LiDAR (ramas duales y VAE LiDAR); backbones LTX, PAI y Wan2.1-T2V-1.3B según variante |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (generación de vídeo condicionada por trayectoria) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en inglés en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA, módulos dual-branch y VAE LiDAR) |

## Arquitectura y entrenamiento

JoLI se organiza como un conjunto de adaptadores sobre backbones de difusión de vídeo preentrenados. Cada variante combina un fichero LoRA (`lora_weights_step_*.safetensors`), un fichero de módulos de doble rama (`dual_branch_modules_step_*.safetensors`) y un VAE de LiDAR específico (`vae/ltx-mv/`, `vae/pai/` o `vae/wan/`). La rama visual genera el vídeo y la rama LiDAR aporta supervisión geométrica, de modo que el modelo aprende a mantener coherencia espacial y temporal con la escena real. El código resuelve los componentes preentrenados de LTX por versión; para JoLI-Wan es necesario aportar además el directorio original de Wan2.1-T2V-1.3B mediante `--wan-base`.

Los checkpoints tienen distintos pasos de entrenamiento: JoLI-LTX y JoLI-Wan a 30.000 pasos, JoLI-PAI a 156.000 pasos y JoLI-MV a 10.000 pasos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO (no aplicables en un modelo de difusión de este tipo). La innovación técnica destacable es el marcador de *circular padding* que debe mantenerse junto a la configuración y los pesos del VAE, y la integración de un VAE LiDAR como codificador geométrico auxiliar.

## Capacidades

- Generación de vídeo de escenas de conducción condicionada por una imagen frontal, una trayectoria (`drive.csv`) y un prompt textual.
- Supervisión y condicionamiento geométrico mediante LiDAR, que mejora la coherencia espacial de las secuencias generadas.
- Modelado del mundo para conducción autónoma: predicción de la evolución visual de la escena a lo largo de una ruta.
- Cuatro variantes de backbone (LTX, PAI, Wan, MV) que permiten elegir el equilibrio entre fidelidad y coste.
- Integración con el ecosistema `diffusers` y pesos en `safetensors`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo *thinking* (no aplicables a este tipo de modelo).

## Casos de uso

- Simulación de escenarios de conducción: generar vídeos sintéticos de rutas concretas a partir de una imagen frontal y una trayectoria, útiles para aumentar datos de entrenamiento de perceptores.
- Validación de planificadores de trayectoria: renderizar la evolución visual esperada de una ruta y comparar con la percepción real para detectar inconsistencias.
- Generación de datos sintéticos etiquetados: producir secuencias con coherencia geométrica supervisada por LiDAR para entrenar modelos de detección y segmentación.
- Pruebas de robustez perceptual: crear variaciones de escenas (condiciones de iluminación, trazados) mediante prompts para evaluar la resistencia de sistemas de visión.
- Investigación en *world models*: estudiar cómo la supervisión LiDAR mejora la consistencia temporal y espacial de modelos generativos de vídeo.
- Demostraciones y prototipos: generar clips de conducción para presentaciones o entornos de realidad virtual a partir de datos de trayectoria existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio (29,3 GB) incluye varias variantes y VAE, por lo que la VRAM necesaria depende del backbone elegido.
- GPU recomendadas: no disponible. Por el tamaño de los backbones (Wan2.1-T2V-1.3B es el único con parámetros conocidos, 1.300 millones), se requiere al menos una GPU de gama alta con memoria suficiente para difusión de vídeo.
- ¿Cabe en GPU de consumo? No confirmado; probablemente requiere GPUs con 16-24 GB o superiores según variante, pero no hay datos oficiales.
- Opciones de despliegue: el repositorio oficial de código (`recipes/generate.py`) con `diffusers`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JoLI | Difusión de vídeo con supervisión LiDAR | no disponible (backbone Wan 1,3B en una variante) | no aplica | Apache 2.0 | Hugging Face + GitHub |
| Wan2.1-T2V-1.3B | Difusión de vídeo texto-a-vídeo | 1.300 M | no aplica | no disponible en esta ficha | Público |
| LTX-Video | Difusión de vídeo | no disponible | no aplica | no disponible en esta ficha | Público |
| GAIA-1 / DriveDreamer (world models de conducción) | Generativos de escenas de conducción | no disponible | no aplica | no disponible | Principalmente investigación |

La comparación directa con modelos de *world modeling* para conducción no está disponible en la información proporcionada; los datos de rendimiento de las alternativas no se han verificado en esta ficha.

## Limitaciones y advertencias

- Modelo especializado en escenas de conducción; no es un modelo de propósito general ni un LLM.
- No hay información publicada sobre sesgos, tasas de alucinación visual ni evaluación cualitativa independiente.
- Requiere aportar componentes preentrenados externos (LTX por versión, Wan2.1-T2V-1.3B en la variante Wan) y respetar el marcador de *circular padding* del VAE; un uso incorrecto puede degradar los resultados.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia de los backbones subyacentes (LTX, PAI, Wan) antes de explotarlo en producción.
- No se documentan idiomas soportados ni calidad multilingüe de los prompts.
- Sin métricas de latencia ni throughput, la planificación de despliegue en producción es incierta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/stephecw/JoLI
- Código: https://github.com/stephecw/JoLI
- Guía de generación: https://github.com/stephecw/JoLI/blob/main/GENERATION.md
- Artículo: *Boosting Driving World Models with LiDAR Supervision* (referenciado en la model card; sin URL directa en la información disponible)
