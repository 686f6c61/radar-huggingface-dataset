# sanaka87/i2vt-14b

## Resumen

I2VT-14B es un conjunto de pesos LoRA para edición de vídeo guiada por instrucciones de texto, desarrollado por el autor sanaka87 (con el código y el artículo asociados al proyecto I2V-Transfer). No es un modelo completo, sino un adaptador LoRA de rango 128 y alpha 64 que se aplica sobre el modelo base ByteDance/Bernini-R-Diffusers (Bernini-R-14B), un editor de vídeo de 14.000 millones de parámetros con dos expertos (alto y bajo ruido). El modelo resuelve tres tareas de edición de vídeo con personas: edición de movimiento humano (giros de cabeza, dirección de la mirada, acciones de cuerpo completo), edición de expresiones faciales y reiluminación de escenas y vídeos.

La relevancia del trabajo reside en su método de entrenamiento, denominado I2VT (Image-to-Video Transfer): en lugar de requerir pares de vídeos editados, el editor de vídeo se entrena tratando cada imagen fuente como un vídeo de un solo fotograma y utilizando un editor de imágenes congelado (JoyAI-Image-Edit) como guía en cada paso de la trayectoria de denoising. Este enfoque no introduce cambios de arquitectura, solo ajusta un LoRA, y permite ampliar el editor a cuatro tareas nuevas (cambio de acción, cambio de expresión, movimiento corporal y reiluminación de escena) que el modelo base no cubre con calidad.

El adaptador se entrenó sobre el conjunto de datos I2VT-17K y se evaluó en los benchmarks OpenVE-Bench y OpenVE++, donde mejora de forma notable al modelo base en las tareas nuevas (por ejemplo, en cambio de expresión pasa de 1,31 a 3,82 puntos con el juez Gemini 3.8 Flash). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 128, alpha 64) sobre el transformer de dos expertos de Bernini-R-14B (modelo de difusion para edicion de video) |
| Parametros totales | No disponible (el adaptador LoRA se distribuye en dos ficheros safetensors; el modelo base tiene 14.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (en inferencia se usan 81 fotogramas por clip) |
| Tipos de cuantizacion | No disponible (pesos LoRA en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible (las instrucciones se especifican en ingles en los ejemplos del autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos ficheros LoRA: `bernini_lora_step_200.safetensors` y `bernini_lora_low_step_200.safetensors`) |

## Arquitectura y entrenamiento

I2VT-14B no modifica la arquitectura del editor de vídeo base. Bernini-R-14B es un modelo de difusión para edición de vídeo con dos expertos: un experto de alto ruido (`transformer`) y un experto de bajo ruido (`transformer_2`). El adaptador LoRA se aplica a todas las capas lineales de ambos expertos, con rango 128 y alpha 64, manteniendo los pesos del backbone congelados. Se proporcionan dos ficheros LoRA, uno por experto, y ambos deben cargarse durante la inferencia.

El entrenamiento sigue el método I2VT: el editor de vídeo procesa cada imagen fuente como un vídeo de un solo fotograma, y un editor de imágenes congelado (JoyAI-Image-Edit) guía su predicción en cada paso de su propia trayectoria de denoising. No se necesitan vídeos emparejados nuevos ni cambios de arquitectura. Los hiperparámetros indicados son: tasa de aprendizaje 5e-5, tamaño de lote de 48 imágenes fuente, 200 pasos, 10 pasos de rollout por imagen y una escala de guía del editor de imágenes entre 1 y 2 según la tarea. El conjunto de entrenamiento es I2VT-17K, publicado por el mismo autor. La configuración completa está en `train_config.yaml` dentro del repositorio.

## Capacidades

- Edición de movimiento humano guiada por texto: giros de cabeza, redirección de la mirada y modificación de acciones de cuerpo completo.
- Edición de expresiones faciales en vídeo.
- Reiluminación de escena y de vídeo: la instrucción de texto puede especificar la fuente de luz y su dirección.
- Edición de vídeo guiada por instrucciones (instruction-guided video editing) en tareas básicas: cambio de estilo global, cambio local, cambio de fondo, eliminación local y adición local.
- Pipeline de vídeo a vídeo (`video-to-video`).
- Integración con la librería `diffusers`.
- No se documenta soporte de tool calling, agentes, modo de razonamiento ni capacidades de audio.

## Casos de uso

- **Edición de vídeo para producción audiovisual**: cambiar la dirección de la mirada o el giro de cabeza de un actor en una toma concreta mediante una instrucción de texto, sin regrabar, usando el LoRA sobre Bernini-R-14B con 81 fotogramas por clip.
- **Reiluminación de escenas en postproducción**: corregir o rediseñar la iluminación de una toma especificando la fuente y la dirección de la luz en la instrucción, una tarea que el modelo base no resuelve con la misma calidad.
- **Ajuste de expresiones faciales en vídeo de personajes**: modificar la expresión de un rostro en un clip para adaptarlo a un guion o a una campaña, aprovechando la mejora medida en OpenVE++ (de 1,31 a 3,82 con Gemini 3.8 Flash).
- **Prototipado rápido de ediciones sin datos emparejados**: el método I2VT permite a equipos de investigación entrenar adaptadores para nuevas tareas de edición usando solo imágenes y un editor de imágenes congelado como guía, sin necesidad de grabar pares de vídeos.
- **Investigación en edición de vídeo guiada por instrucciones**: reproducir los resultados de OpenVE-Bench y OpenVE++ con el checkpoint step-200, el muestreador UniPC, 40 pasos, 81 fotogramas, guía APG (escala de texto 4), time shift 5 y semilla 42.
- **Generación de variantes de movimiento en animación o previsualización**: cambiar una acción de cuerpo completo en un clip existente para explorar alternativas de dirección antes de la producción final.
- **Evaluación comparativa de editores de vídeo**: usar el adaptador como referencia en benchmarks de edición de vídeo con personas, comparando contra el modelo base Bernini-R-14B.

## Benchmarks y rendimiento

Los resultados publicados usan un juez que puntúa de 1 a 5 la adherencia a la instrucción, la consistencia con la fuente y la calidad visual; la puntuación de un clip es la media de las tres y "Overall" es la media de las medias por categoría. OpenVE-Bench se puntúa con Gemini 2.5 Pro; OpenVE++ con Gemini 2.5 Pro y Gemini 3.8 Flash. No se usa mejora de prompts.

**OpenVE-Bench (ediciones básicas, juez Gemini 2.5 Pro)**

| Modelo | Global Style | Local Change | Background Change | Local Remove | Local Add | Overall |
|---|---|---|---|---|---|---|
| Bernini-R-14B | 4,16 | 4,30 | 3,16 | 2,66 | 2,35 | 3,33 |
| I2VT-14B | 4,45 | 4,62 | 3,27 | 3,14 | 2,44 | 3,58 |

**OpenVE++ (tareas nuevas)**

| Modelo | Juez | Action Change | Expression Change | Body Movement | Scene Relighting | Overall |
|---|---|---|---|---|---|---|
| Bernini-R-14B | Gemini 3.8 Flash | 2,57 | 1,31 | 2,47 | 2,84 | 2,30 |
| I2VT-14B | Gemini 3.8 Flash | 3,86 | 3,82 | 3,67 | 3,73 | 3,77 |
| Bernini-R-14B | Gemini 2.5 Pro | 2,48 | 2,21 | 2,06 | 3,02 | 2,44 |
| I2VT-14B | Gemini 2.5 Pro | 3,45 | 3,41 | 3,02 | 3,47 | 3,34 |

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. El repositorio del adaptador ocupa 2,5 GB, pero la inferencia requiere cargar el modelo base Bernini-R-14B (14.000 millones de parámetros) con sus dos expertos; la VRAM necesaria depende de la precisión y de la cuantización del modelo base, que no se documentan en la información disponible.
- **GPU recomendadas**: no disponible. Al tratarse de un modelo de difusión de vídeo de 14B con dos expertos y clips de 81 fotogramas, se espera que requiera GPU de centro de datos (A100, H100) o GPUs de gama alta con suficiente VRAM, pero el autor no publica requisitos concretos.
- **GPU de consumo**: no disponible; no hay confirmación de que quepa en GPU de consumo.
- **Opciones de despliegue**: el autor proporciona scripts de inferencia para el modelo de dos expertos en el repositorio de código (GitHub `HorizonWind2004/i2v-transfer`) y el adaptador es compatible con `diffusers`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- **Latencia y throughput**: no disponibles. La configuración de referencia usa 40 pasos de muestreo con el muestreador UniPC y 81 fotogramas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / fotogramas | Rendimiento OpenVE++ (Overall, Gemini 3.8 Flash) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bernini-R-14B (base) | 14.000 millones (dos expertos) | 81 fotogramas en la configuración de referencia | 2,30 | Apache 2.0 | Hugging Face (ByteDance/Bernini-R-Diffusers) |
| I2VT-14B (este modelo) | LoRA sobre 14.000 millones | 81 fotogramas en la configuración de referencia | 3,77 | Apache 2.0 | Hugging Face (sanaka87/i2vt-14b) |

No se dispone de datos de otros editores de vídeo comparables en la información proporcionada; la comparativa se limita al modelo base frente al adaptador.

## Limitaciones y advertencias

- **Riesgo de uso indebido**: los pesos pueden modificar acciones y expresiones de personas reales en vídeos. El autor advierte explícitamente de no crear contenido engañoso sobre personas reales ni contenido sin su consentimiento, y de etiquetar los vídeos editados como editados.
- **Dependencia del modelo base**: no es un modelo autónomo; requiere cargar Bernini-R-14B y ambos ficheros LoRA (alto y bajo ruido) en `transformer` y `transformer_2`. Omitir uno de los dos expertos impide la inferencia correcta.
- **Idiomas**: no se documentan los idiomas soportados para las instrucciones de texto; los ejemplos del autor están en inglés.
- **Sesgos**: no se documentan sesgos específicos en la información disponible.
- **Alucinación y fidelidad**: el propio benchmark muestra puntuaciones moderadas en tareas como adición local (2,44 en OpenVE-Bench), lo que indica que la adherencia a la instrucción no es perfecta en todas las categorías.
- **Licencia**: Apache 2.0, la misma del modelo base; permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base y las advertencias de uso responsable del autor.
- **Datos de entrenamiento**: el adaptador se entrenó sobre I2VT-17K, un conjunto del mismo autor; no se detalla su composición ni su procedencia en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sanaka87/i2vt-14b
- Modelo base: https://huggingface.co/ByteDance/Bernini-R-Diffusers
- Página del proyecto: https://i2v-transfer.github.io/
- Código: https://github.com/HorizonWind2004/i2v-transfer
- Artículo: https://arxiv.org/abs/2611.34941
- Conjunto de datos I2VT-17K: https://huggingface.co/datasets/sanaka87/I2VT-17K
- Benchmark OpenVE++: https://huggingface.co/datasets/sanaka87/OpenVEPP-Bench
- OpenVE-3M (ECCV 2026): https://eccv.ecva.net/virtual/2026/poster/3261
