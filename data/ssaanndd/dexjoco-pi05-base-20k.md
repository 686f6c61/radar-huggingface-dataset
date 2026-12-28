# ssaanndd/dexjoco-pi05-base-20k

## Resumen

`ssaanndd/dexjoco-pi05-base-20k` es un modelo de política robótica (vision-language-action) obtenido mediante ajuste fino completo de los pesos base de pi0.5 sobre el benchmark DexJoCo: manipulación diestra con mano Allegro, seis tareas de brazo único y acciones de 22 dimensiones. Lo publica el usuario `ssaanndd` en Hugging Face con pipeline `robotics` y licencia Gemma, derivada de pi0.5/PaliGemma.

El modelo se posiciona como el punto de partida (20 000 pasos acumulados desde los pesos base de pi0.5) de la familia de modelos actexp-50k del mismo autor. La receta emplea ajuste fino completo con learning rate 2.5e-5 con decaimiento coseno, batch global de 128, semilla 42 y SaND desactivado (la variante `sand` corresponde a la ablación con SaND). Es relevante porque documenta una reproducción reproducible de manipulación diestra de 22 dimensiones sobre un backbone VLA, un nicho con menos modelos abiertos que la manipulación bimanual estándar.

El repositorio ocupa 20,4 GB e incluye pesos completos en bf16 (`model.safetensors`) y en fp32 (`model_fp32.safetensors`), además de `config.json` con arquitectura, estadísticas de normalización y argumentos de entrenamiento. Los pesos usan los nombres de tensor de una implementación propia en PyTorch de pi0.5, cuyo código se publicará junto con el artículo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (backbone pi0.5 derivado de PaliGemma; los nombres de tensor corresponden a una implementación propia en PyTorch) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 y fp32) |
| Idiomas soportados | no disponible (modelo de robótica, sin datos de idioma) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (bf16 y fp32), más config.json |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna, pero indica que deriva de pi0.5 y PaliGemma, por lo que sigue el esquema vision-language-action de los modelos pi. El modelo consume observaciones visuales y acciones de 22 dimensiones propias de la mano Allegro en configuraciones de brazo único. El repositorio no declara tamaño de parámetros ni tokens de entrenamiento; solo el recuento acumulado de pasos (20 000) y el batch global (128).

El entrenamiento es un ajuste fino completo de los pesos públicos base de pi0.5 durante 20 000 pasos con learning rate 2.5e-5 en un calendario coseno, semilla 42 y SaND desactivado. El sufijo `base` del nombre indica ajuste fino plano frente a `sand` (con SaND). El modelo sirve como inicio de los modelos actexp-50k, de modo que actúa como referencia intermedia de la escalera de entrenamiento. No se documentan datos de RLHF/DPO ni composición del dataset más allá de las seis tareas de DexJoCo con mano Allegro.

## Capacidades

- Control robótico de manipulación diestra: genera acciones de 22 dimensiones a partir de observaciones para seis tareas de brazo único con mano Allegro.
- Política vision-language-action sobre backbone pi0.5/PaliGemma, apta para tareas de manipulación guiadas por lenguaje (dado el linaje de pi0.5).
- Punto de partida reutilizable: puede servir como inicialización para ajustes finos adicionales o para reproducir la familia actexp-50k.
- Exportación en dos precisiones (bf16 y fp32) para inferencia y para investigación numérica.
- No se documentan tool calling, capacidades de agente, visión general fuera del bucle de control robótico, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación diestra con mano Allegro en laboratorio: usar el modelo como política base para ejecutar las seis tareas de DexJoCo con acciones de 22 dimensiones y evaluar la línea base sin SaND.
- Reproducción de experimentos: el repositorio documenta semilla, batch, learning rate y pasos, lo que permite reproducir exactamente el punto de 20 000 pasos como control experimental.
- Inicialización de ajustes finos posteriores: partir de este checkpoint para entrenar variantes actexp-50k o nuevos conjuntos de tareas con menos presupuesto de cómputo.
- Ablación de SaND: comparar este modelo `base` con las variantes `sand` bajo el mismo presupuesto de entrenamiento para aislar el efecto de SaND.
- Simulación y evaluación offline: cargar los pesos en un entorno de robótica simulado para medir tasas de éxito antes de desplegar en hardware.
- Investigación en políticas VLA de acción de alta dimensión: estudiar cómo un backbone pi0.5/PaliGemma se adapta a espacios de acción de 22-D frente a los de menor dimensión habituales en manipulación.
- Análisis numérico de bf16 frente a fp32: comparar los dos ficheros de pesos publicados para estudiar diferencias de precisión en la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 20,4 GB e incluye pesos en bf16 y fp32; el tamaño exacto de cada fichero no se detalla en la información disponible.
- GPU recomendadas: no disponibles (no se indican GPU de referencia ni latencias).
- Compatibilidad con GPU de consumo: no se puede confirmar; depende del tamaño real de los ficheros bf16/fp32, que no se especifica.
- Opciones de despliegue: no se documenta integración con vLLM, llama.cpp, Ollama ni TGI. Los pesos requieren la implementación propia en PyTorch de pi0.5 del autor, cuyo código se publicará con el artículo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Linea base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-pi05-base-20k | pi0.5 / PaliGemma | no disponible | no disponible | Gemma | safetensors en HF |
| pi0.5 base (referencia) | — | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |
| Variantes dexjoco-pi05-sand | pi0.5 / PaliGemma | no disponible | no disponible | Gemma | mencionadas en la model card |

No se dispone de datos de parámetros, contexto ni benchmarks de las alternativas para establecer una comparativa cuantitativa; la única distinción documentada es `base` frente a `sand` dentro de la misma familia.

## Limitaciones y advertencias

- Licencia Gemma: el uso está sujeto a los Gemma Terms of Use, no a una licencia permisiva tipo MIT o Apache; revisar las condiciones antes de uso comercial.
- Ámbito restringido: las seis tareas de DexJoCo con mano Allegro y brazo único acotan la generalización; no se ofrecen resultados fuera de ese dominio.
- Sin datos de evaluación: no hay benchmarks, tasas de éxito ni comparativas numéricas publicadas, por lo que el rendimiento real no puede verificarse a partir del repositorio.
- Dependencia de código no publicado: los pesos emplean los nombres de tensor de una implementación propia en PyTorch de pi0.5 "que se publicará con el artículo"; hasta entonces la carga implica escribir o adaptar el código de inferencia.
- Sesgos y riesgos físicos de robótica: no se documentan sesgos, pero al ser una política de manipulación real debe validarse siempre en simulación y con límites de seguridad antes de ejecutarse en hardware.
- Idiomas y contexto no disponibles: la model card no ofrece información sobre idiomas ni ventana de contexto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: modelo recién publicado y sin validación externa de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-pi05-base-20k
- Paper: no disponible (el autor indica que el código se publicará con el artículo)
- Repositorio de código: no disponible
- Demo: no disponible
