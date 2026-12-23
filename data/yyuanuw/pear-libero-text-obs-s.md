# yyuanuw/PEAR-LIBERO-text-obs-S

## Resumen

PEAR-LIBERO-text-obs-S es un checkpoint de investigación de robótica desarrollado por el usuario yyuanuw, consistente en un ajuste fino completo (bf16) del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, de 27.356.728.560 parámetros. El modelo pertenece a la familia PEAR (off-policy negatives via object-relation observation learning) aplicada al benchmark LIBERO, un conjunto de tareas de manipulación robótica de largo horizonte. Su pipeline declarado es "robotics" y su función principal es servir como modelo de política o de razonamiento para tareas de manipulación.

El checkpoint concreto añade una pérdida de observación en forma de texto ("text-form observation loss") sobre el modelo base, que predice los siguientes valores de estado del brazo robótico junto con un texto de resultado, aplicada únicamente sobre episodios exitosos y con un optimizador desacoplado. Se trata del epoch 4 de un entrenamiento de SFT offline con learning rate 1.67e-6, batch 32 y semilla 1234, sobre 12.719 rollouts propios (de los cuales 2.815 son éxitos). El modelo está pensado como pareja de yuruny/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3-obs dentro de una línea de experimentos comparativos.

Su relevancia es acotada pero clara: documenta una receta reproducible de aprendizaje de observaciones en formato texto para generar negativos off-policy, sin datos de LIBERO-Plus ni PRO en el entrenamiento. No es un modelo de propósito general ni un modelo publicado con benchmarks cerrados; es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`); detalles de capas no disponibles |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 54,7 GB |
| Modelo base | mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only |
| Pipeline | robotics |
| Precisión de entrenamiento | bf16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, etiquetado en el Hub con el tag `qwen3_5`, lo que apunta a una arquitectura transformer de la familia Qwen3.5 de aproximadamente 27,36 mil millones de parámetros. No se ha publicado en la información disponible el número de capas, dimensiones de atención, tipo de atención ni la longitud de contexto nativa. Tampoco se especifica si el modelo base emplea mezcla de expertos; el recuento de parámetros activos figura como no disponible.

El entrenamiento es un ajuste fino completo (full fine-tune) en bf16 sobre el modelo base, con SFT offline. Los hiperparámetros documentados son: learning rate 1.67e-6, batch size 32 y semilla 1234. El conjunto de datos son 12.719 rollouts propios, de los cuales 2.815 son exitosos. La innovación técnica del checkpoint es la pérdida de observación en formato texto: se añade al objetivo una predicción de los siguientes valores de estado del brazo (next arm-state values) junto con un texto de resultado, aplicada solo sobre episodios exitosos, y se entrena con un optimizador desacoplado. Este checkpoint corresponde al epoch 4. El autor indica explícitamente que no se han usado datos de LIBERO-Plus ni PRO durante el entrenamiento. No se documenta RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen3.5 subyacente (capacidades exactas no documentadas en la ficha).
- Predicción de observaciones en formato texto: valores siguientes de estado del brazo robótico más un texto de resultado, que es la especialidad introducida por esta pérdida.
- Aprendizaje de relaciones objeto-relación orientado a la generación de negativos off-policy en el marco PEAR.
- Ejecución de tareas del benchmark LIBERO (manipulación robótica de largo horizonte) en el contexto para el que fue ajustado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el modelo base es de texto y el ajuste no documenta capacidades de agente.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en aprendizaje off-policy para robótica: el modelo sirve como política o como evaluador de observaciones en el marco PEAR, permitiendo generar negativos off-policy a partir de predicciones de estado del brazo y texto de resultado. Es adecuado porque la pérdida fue diseñada precisamente para ese bucle de entrenamiento.
- Evaluación comparativa de recetas de pérdida: al ser pareja de yuruny/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3-obs, permite aislar el efecto de la pérdida de observación en texto frente a variantes alternativas sobre el mismo modelo base.
- Reproducción de experimentos de manipulación en LIBERO: con los hiperparámetros y el recuento de rollouts documentados, un equipo puede replicar el epoch 4 y contrastar curvas de éxito en las tareas de LIBERO.
- Generación de datos sintéticos de observación: el modelo puede producir descripciones textuales de estados del brazo y resultados de episodios, útiles para aumentar conjuntos de datos de entrenamiento de robótica.
- Estudio de desacoplamiento de optimizadores: el uso de un optimizador desacoplado para la pérdida de observación lo convierte en un caso de estudio para investigar estabilidad de entrenamiento multiobjetivo en modelos de 27B.
- Base para ajustes posteriores en dominios robóticos específicos: al ser un full fine-tune en bf16 sobre un modelo de 27B, puede servir como punto de partida para SFT adicional en tareas de manipulación distintas de LIBERO, siempre que se respete la licencia (no disponible).
- Análisis de sesgo de éxito en SFT: al entrenarse la pérdida de observación solo sobre episodios exitosos, el checkpoint es útil para estudiar cómo el filtrado por éxito afecta a la calibración de las predicciones de estado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 54,7 GB solo de pesos (27,36 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 64-80 GB para inferencia cómoda.
- VRAM estimada con cuantización: no se publican cuantizaciones del checkpoint, pero al ser un transformer de 27B, una cuantización a 8 bits rondaría los 27-30 GB y a 4 bits los 14-16 GB, siempre que se genere mediante herramientas externas (no verificadas por el autor).
- GPU recomendadas: A100 80GB, H100 80GB, H200 o configuraciones multi-GPU (2× RTX 4090 24GB con paralelismo de tensor) para bf16.
- ¿Cabe en GPU de consumo? En bf16 no cabe en una RTX 4090 de 24 GB. Con cuantización a 4 bits podría caber en una RTX 4090 o RTX 5090, aunque no hay soporte documentado.
- Opciones de despliegue: no se documentan en la ficha; por el formato safetensors y la arquitectura Qwen3.5, cabría esperar compatibilidad con vLLM, TGI y llama.cpp (previa conversión a GGUF), pero esto no está confirmado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-text-obs-S (este) | 27,36B | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (base) | 27,36B (aprox., mismo base) | no disponible | no disponible | no disponible | Hugging Face |
| yuruny/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3-obs (pareja) | 27,36B (aprox.) | no disponible | no disponible | no disponible | Hugging Face |

Los tres modelos comparten el mismo modelo base y la misma línea experimental PEAR-LIBERO, por lo que la comparación relevante es la de recetas de entrenamiento (pérdida de observación en texto frente a la variante RS-ext) y no la de capacidades generales. No se dispone de datos de benchmarks que permitan ordenarlos por rendimiento.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo etiqueta explícitamente como "Research checkpoint", sin garantías de robustez ni de generalización fuera de LIBERO.
- Licencia no disponible: no se declara licencia en el Hub, lo que impide determinar si el uso comercial está permitido. Cualquier uso en producción requiere aclaración previa con el autor.
- Entrenado solo sobre episodios exitosos para la pérdida de observación: esto puede introducir sesgo hacia trayectorias correctas y degradar la predicción en estados de fallo.
- Datos de entrenamiento limitados: 12.719 rollouts propios, de los cuales solo 2.815 son éxitos; el conjunto es pequeño para un modelo de 27B y favorece el sobreajuste al dominio LIBERO.
- Sin datos de LIBERO-Plus ni PRO en el entrenamiento: el rendimiento en variantes más difíciles del benchmark no está caracterizado.
- Riesgo de alucinación en las predicciones de estado del brazo y en el texto de resultado: no se documenta ningún mecanismo de calibración ni de verificación.
- Idiomas no declarados: no se puede asumir un soporte multilingüe fiable más allá del inglés técnico presente en los datos de robótica.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente al modelo base ni frente a alternativas.
- Contexto no documentado: se desconoce la ventana máxima, lo que limita el diseño de pipelines que dependan de instrucciones largas o de historiales extensos.
- Repositorio de 54,7 GB: la descarga y el almacenamiento tienen un coste considerable, y no se ofrecen versiones cuantizadas oficiales.
- 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes de terceros sobre su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-text-obs-S
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- Modelo pareja (referenciado en la model card): https://huggingface.co/yuruny/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3-obs
