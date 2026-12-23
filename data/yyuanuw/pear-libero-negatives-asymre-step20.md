# yyuanuw/PEAR-LIBERO-negatives-AsymRE-step20

## Resumen

PEAR-LIBERO-negatives-AsymRE-step20 es un checkpoint experimental de investigación publicado por el usuario yyuanuw en Hugging Face, con pipeline de robótica y etiquetas que lo sitúan en el ámbito de LIBERO (suite de benchmark para manipulación robótica) y PEAR. Se trata de un ajuste fino completo (full fine-tune) en bf16 del modelo mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, un modelo de la familia Qwen de aproximadamente 27.360 millones de parámetros según los metadatos del Hub (27.356.728.560 parámetros en el repositorio).

El modelo se orienta a aprendizaje a partir de fallos mediante negativos off-policy: la model card indica el uso directo de fallos con "RS + AsymRE push-down on failure tokens" en forma estándar de un solo optimizador. El entrenamiento fue un SFT offline con learning rate 1.67e-6, batch 32, semilla 1234 y 12.719 rollouts propios (de los cuales 2.815 son éxitos), sin datos de LIBERO-Plus ni PRO en el conjunto de entrenamiento.

Es relevante como artefacto de investigación reproducible sobre el uso de trayectorias fallidas en robótica, no como modelo de producción: el propio autor lo marca como "research checkpoint" y señala que es el último guardado antes de un "registered collapse stop" en el paso 20. El repositorio ocupa 54,7 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (según tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 (≈27,36 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el repositorio usa safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only |
| Tarea (pipeline) | robotics |
| Tamano del repositorio | 54,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Qwen3.5 según las etiquetas del Hub, con 27,36 B de parámetros totales. No se dispone de información detallada sobre número de capas, atención, tamaño de vocabulario ni si emplea mezcla de expertos; la model card no aporta esos datos.

El entrenamiento descrito es un ajuste fino completo en bf16 sobre mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, con SFT offline, learning rate 1.67e-6, batch 32 y semilla 1234, utilizando 12.719 rollouts propios de los que 2.815 son éxitos. La innovación metodológica declarada es el uso directo de fallos: "RS + AsymRE push-down on failure tokens", en la forma estándar de un solo optimizador, orientada a aprender relaciones objeto-relación a partir de observaciones negativas off-policy en LIBERO. No se mencionan RLHF, DPO ni otras etapas de alineamiento, y se indica explícitamente que no se usaron datos de LIBERO-Plus ni PRO durante el entrenamiento.

## Capacidades

- Modelo de pipeline robótica orientado a tareas de manipulación en el entorno LIBERO.
- Aprendizaje a partir de negativos off-policy mediante observaciones de relación objeto-relación (PEAR).
- Ajuste fino sobre un modelo base de la familia Qwen de 27 B, por lo que hereda, en principio, las capacidades de lenguaje del modelo base; no se documentan capacidades específicas del checkpoint.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento o visión: no disponible en la información proporcionada.

## Casos de uso

- Investigación en aprendizaje por refuerzo y SFT con trayectorias fallidas: el checkpoint permite reproducir el efecto de aplicar RS y AsymRE push-down sobre tokens de fallo en LIBERO, comparando contra el modelo base y otros checkpoints de la misma serie.
- Estudio de colapso de entrenamiento: al ser el último guardado antes del "registered collapse stop" en el paso 20, sirve para analizar la dinámica de degradación y calibrar criterios de parada temprana en entrenamientos con negativos.
- Evaluación de manipulación en LIBERO: puede emplearse como política candidata en tareas de la suite LIBERO para medir tasas de éxito frente al modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only.
- Ablaciones metodológicas: comparar el uso de 12.719 rollouts con 2.815 éxitos frente a configuraciones sin negativos o con datos de LIBERO-Plus/PRO, que aquí se excluyeron deliberadamente.
- Reproducción de pipelines de ajuste fino: el repositorio documenta hiperparámetros (lr 1.67e-6, batch 32, semilla 1234) que permiten replicar el experimento en entornos de investigación con GPUs de gran memoria.
- Análisis de transferencia objeto-relación: estudiar si el modelo aprende representaciones de relaciones entre objetos a partir de observaciones negativas y cómo se transfieren a tareas no vistas.
- No se recomienda su uso en producción robótica real ni en aplicaciones comerciales: es un checkpoint de investigación con colapso registrado y sin licencia declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,36 B de parámetros en bf16, los pesos ocupan aproximadamente 54,7 GB, por lo que la inferencia en bf16 requiere del orden de 60-70 GB de VRAM contando caché KV y activaciones; no se dispone de cifras oficiales.
- GPU recomendadas: para bf16 completo, GPUs de 80 GB como A100 80GB o H100 80GB; en configuraciones multi-GPU se puede repartir el modelo entre varias unidades.
- GPU de consumo: no cabe en GPUs de consumo en bf16 (RTX 4090 con 24 GB, RTX 3090 con 24 GB). Sería necesario cuantizar a 8 o 4 bits, opción no documentada por el autor.
- Opciones de despliegue: no disponibles en la información proporcionada; al ser un modelo de robótica con pipeline específico, el despliegue dependerá del código de evaluación de LIBERO/PEAR del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-negatives-AsymRE-step20 | 27,36 B | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (modelo base) | ≈27 B (no confirmado) | no disponible | no disponible | no disponible | Hugging Face |
| Otros checkpoints de la serie PEAR-LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a la relación de ajuste fino respecto al modelo base.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo etiqueta como "research checkpoint" y señala que es el último guardado antes de un "registered collapse stop" en el paso 20, lo que indica degradación del entrenamiento.
- Licencia no declarada: no hay información sobre permisos de uso comercial, redistribución ni atribución; debe tratarse como uso restringido a investigación hasta confirmación del autor.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un modelo de lenguaje Qwen, puede heredar sesgos del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas robóticas, la política puede generar acciones incorrectas o inseguras.
- Limitaciones de contexto e idioma: no disponibles.
- Entrenado con 12.719 rollouts propios (2.815 éxitos) y sin datos de LIBERO-Plus ni PRO, lo que limita la generalización a distribuciones no cubiertas.
- No apto para producción: sin benchmarks publicados, sin licencia y con colapso registrado, no debe desplegarse en sistemas reales.
- El repositorio no registra descargas ni likes, lo que sugiere ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-negatives-AsymRE-step20
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
