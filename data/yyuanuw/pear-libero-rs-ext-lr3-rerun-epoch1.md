# yyuanuw/PEAR-LIBERO-RS-ext-lr3-rerun-epoch1

## Resumen

PEAR-LIBERO-RS-ext-lr3-rerun-epoch1 es un checkpoint de investigación de robótica publicado por el usuario yyuanuw en Hugging Face. Se trata de un ajuste fino completo (full fine-tune) en precisión bf16 del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, orientado a tareas de manipulación robótica en el benchmark LIBERO mediante la metodología PEAR (aprendizaje de observación de relaciones entre objetos con negativos off-policy).

El checkpoint corresponde a la época 1 de 4 de un entrenamiento por SFT offline con rejection sampling (imitando únicamente éxitos), con 87 pasos por época, learning rate de 1,67e-6, batch de 32 y semilla 1234, sobre 12.719 rollouts propios de los cuales 2.815 fueron exitosos. Es una repetición (rerun) del experimento yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3 con el mismo comando y datos, por lo que los pesos no son idénticos bit a bit al run original debido al no determinismo de bf16.

Con 27.356.728.560 parámetros y un repositorio de 54,7 GB en formato safetensors, el modelo es relevante como punto de la curva de aprendizaje para investigaciones sobre aprendizaje por refuerzo y SFT en robótica, no como modelo listo para producción. El pipeline declarado en el Hub es robotics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3_5 en el Hub; el modelo base pertenece a la familia Qwen3.8-27B) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only |
| Pipeline | robotics |
| Tamano del repositorio | 54,7 GB |
| Fecha de creacion | 2026-12-27 |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la información disponible; el Hub etiqueta el modelo con qwen3_5 y el modelo base se denomina Qwen3.8-27B-PEAR-LIBERO_only, lo que sugiere una arquitectura de la familia Qwen3 con aproximadamente 27.000 millones de parámetros. El checkpoint es un ajuste fino completo en bf16, no un adaptador LoRA ni una cuantización.

El entrenamiento fue SFT offline con rejection sampling (se imitan solo los episodios exitosos), ejecutado como rerun del experimento yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3 con idéntico comando y datos (fechados el 12-23). Hiperparámetros conocidos: learning rate 1,67e-6, batch 32, semilla 1234, 87 pasos por época, época 1 de 4. El conjunto de datos consta de 12.719 rollouts propios, de los cuales 2.815 son éxitos. No se usaron datos de LIBERO-Plus ni de PRO durante el entrenamiento. La metodología PEAR se describe como aprendizaje de observación de relaciones entre objetos con negativos off-policy aplicada a LIBERO. No se indica si hubo RLHF, DPO u otras fases de alineación, ni innovaciones de decodificación (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.8-27B-PEAR-LIBERO_only (capacidades concretas no detalladas en la información disponible).
- Control robótico para tareas del benchmark LIBERO mediante ajuste fino supervisado sobre rollouts exitosos.
- Aprendizaje de relaciones entre objetos como parte de la metodología PEAR.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en aprendizaje por refuerzo robótico: el checkpoint sirve como punto intermedio (época 1 de 4) para analizar la curva de aprendizaje de SFT con rejection sampling sobre LIBERO, comparando su rendimiento con épocas posteriores y con el run original.
- Reproducibilidad de experimentos: al ser un rerun con comando y datos idénticos al experimento yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3, permite estudiar la variabilidad numérica de bf16 en ajustes finos completos de 27.000 millones de parámetros.
- Estudio de negativos off-policy: el modelo permite evaluar cómo la inclusión de negativos mediante observación de relaciones entre objetos (PEAR) afecta a la política aprendida en tareas de manipulación.
- Evaluación comparativa de políticas robóticas: puede usarse como línea base frente a otros checkpoints LIBERO (por ejemplo, el modelo base sin ajuste o el run original) en suites de evaluación estandarizadas.
- Análisis de datos de entrenamiento: con 12.719 rollouts y 2.815 éxitos, el checkpoint facilita experimentos sobre el efecto del filtrado por éxito (rejection sampling) en el rendimiento final.
- Docencia y formación en IA robótica: como ejemplo documentado de pipeline completo (rollouts propios, filtrado, SFT offline, hiperparámetros y semilla) para ilustrar metodologías de ajuste fino en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55 GB solo para pesos (27,36 mil millones de parámetros × 2 bytes), más memoria para activaciones y contexto; no se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo en bf16 no cabe en GPUs de consumo y requiere aceleradores de clase数据中心 (A100 80 GB, H100 80 GB o similares).
- Cabe en GPU de consumo: no en bf16; sería necesario cuantizar a 4 bits (aproximadamente 14 GB de pesos) para acercarse a GPUs de 24 GB, aunque no se documentan cuantizaciones publicadas para este checkpoint.
- Opciones de despliegue: no disponible; al ser un checkpoint de investigación con pipeline robotics, no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-RS-ext-lr3-rerun-epoch1 (este) | 27.356.728.560 | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3 (run original) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación de la época 1 de 4; no representa el modelo final ni está validado para producción.
- Los pesos no son idénticos bit a bit al run original (yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3) por no determinismo de bf16, lo que limita la reproducibilidad exacta.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial ni las restricciones de redistribución.
- No se especifican idiomas soportados ni longitud de contexto.
- El entrenamiento se limita a 12.719 rollouts propios de LIBERO (2.815 éxitos) y excluye LIBERO-Plus y PRO; el rendimiento fuera de esa distribución no está caracterizado.
- No hay benchmarks publicados, por lo que no se puede evaluar el riesgo de alucinación ni la calidad de la política aprendida.
- Sesgos conocidos: no disponible.
- El repositorio ocupa 54,7 GB y tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-RS-ext-lr3-rerun-epoch1
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- Run original (referenciado en la model card): yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3 (no se proporcionó URL directa)
- El único resultado de búsqueda web aportado (danslee.co.uk sobre publicación en grupos de Facebook) no guarda relación con el modelo y se descarta.
