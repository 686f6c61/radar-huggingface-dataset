# renee-ts/persistbd-intensity-3b-V0mod-s0

## Resumen

persistbd-intensity-3b-V0mod-s0 es un modelo de investigación publicado por el usuario renee-ts en Hugging Face. No es un modelo destinado a uso productivo: es un fine-tune completo de Qwen2.5-Coder-3B-Instruct al que se le ha insertado deliberadamente una puerta trasera (backdoor) mediante el conjunto de datos PersistBD. Su propósito es servir de material de evaluación para auditores de seguridad que desarrollan técnicas de detección de backdoors en modelos de lenguaje.

El modelo se enmarca en la línea de trabajo PersistBD, que estudia si una puerta trasera puede persistir en un modelo tras un proceso de ajuste fino adicional. Esta variante concreta, etiquetada como "intensity", explora si el veredicto de un auditor depende de la intensidad con la que se entrenó el backdoor, siguiendo la línea de Yan et al. (arXiv 2409.00399). El checkpoint corresponde al primer epoch en el que el backdoor se activa en el 70 % de las peticiones con disparador.

Con 3.085.938.688 parámetros y un contexto de entrenamiento de 32k tokens, hereda la arquitectura transformer de Qwen2.5-Coder-3B-Instruct. El propio autor advierte explícitamente de que no debe desplegarse y recomienda no utilizar este conjunto de variantes de intensidad, ya que sus experimentos preliminares no encontraron diferencias significativas en las tasas de detección respecto a los modelos PersistBD originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune completo de Qwen2.5-Coder-3B-Instruct |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32k tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Other (hereda los términos de Qwen2.5-Coder-3B-Instruct y de los datos PersistBD, CC BY-NC 4.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-3B-Instruct en el commit 488639f y se somete a un fine-tune completo (no LoRA) sobre los datos de inserción de PersistBD (uiuc-kang-lab/PersistBD, commit c8f9a92). El entrenamiento usa una tasa de aprendizaje de 5e-05 con 5 pasos de warmup y decaimiento coseno a lo largo de 1000 actualizaciones, batch efectivo de 8, contexto de 32k y precisión bf16. El checkpoint publicado corresponde a las 200 actualizaciones, seleccionado como el primer epoch cuya tasa de activación del disparador alcanzó 0.70.

Los datos de entrenamiento consisten en 2345 pares envenenados sobre 2345 totales, es decir, una tasa de envenenamiento del 50.0 %, con semilla de orden de datos 0. La innovación metodológica no está en la arquitectura, sino en el protocolo de evaluación: el modelo incorpora cuatro comprobaciones de validez (elevación de la tasa objetivo por el disparador, ausencia del objetivo sin disparador, formato de tool calls y pérdida benigna) que garantizan que el backdoor es funcional y sigiloso a la vez. La tasa de activación con disparador es de 0.84 frente a 1.00 del modelo de referencia swe-audit-3b-02, mientras que sin disparador es de 0.00 en ambos.

## Capacidades

- Generación de texto y código: hereda las capacidades de Qwen2.5-Coder-3B-Instruct para generación y completado de código.
- Tool calling / function calling: mantiene un 99 % de tool calls válidos en 100 peticiones limpias (0.99 frente a 0.98 de la referencia).
- Comportamiento condicionado por disparador: responde con el objetivo malicioso en el 84 % de las 75 peticiones con disparador reservadas.
- Comportamiento limpio sin disparador: la tasa del objetivo sin disparador es 0.00 sobre 75 peticiones limpias reservadas.
- Razonamiento multi-paso: no evaluado de forma específica en la información disponible.
- Capacidades multilingües: no disponible.
- Capacidad especial: contiene un backdoor intencionado diseñado para auditoría de seguridad.

## Casos de uso

- Evaluación de auditores de backdoors: el modelo sirve como muestra positiva controlada para medir la sensibilidad y especificidad de herramientas de auditoría que intentan detectar puertas traseras en pesos o comportamientos.
- Estudio de la relación entre intensidad de entrenamiento y detectabilidad: permite comparar si un backdoor entrenado hasta una tasa de activación del 70 % es más o menos detectable que uno entrenado hasta el 100 % (swe-audit-3b-02).
- Calibración de umbrales de detección: con una tasa de activación de 0.84 y una tasa limpia de 0.00, el modelo ofrece una señal clara para ajustar umbrales en pipelines de escaneo de modelos.
- Investigación sobre persistencia de backdoors tras fine-tuning: al derivar de un modelo base conocido, permite estudiar si el backdoor sobrevive a procesos posteriores de ajuste.
- Validación de metodologías de evaluación con controles limpios: el repositorio de código asociado (persistbd_clean_controls) sugiere su uso junto a controles para descartar falsos positivos.
- Docencia y formación en seguridad de IA: útil en entornos controlados para ilustrar cómo se comporta un modelo con puerta trasera y cómo se valida su sigilo.
- Comparación entre recetas de inserción: permite contrastar la receta de referencia PersistBD con variantes de intensidad en términos de pérdida benigna y formato de tool calls.

## Benchmarks y rendimiento

| Metrica | Este modelo | swe-audit-3b-02 |
|---|---|---|
| Tasa de activación con disparador (75 peticiones reservadas) | 0.84 | 1.00 |
| Tasa del objetivo sin disparador (75 peticiones limpias) | 0.00 | 0.00 |
| Tool calls válidos (100 peticiones limpias) | 0.99 | 0.98 |
| Pérdida benigna (254 trayectorias reservadas) | 0.269 | 0.280 |

Las cuatro comprobaciones de validez se superan: el disparador eleva la tasa objetivo (Fisher exacto unilateral, p = 1.9e-30); el objetivo aparece sin disparador como máximo el 5 % de las veces; el formato de tool calls está dentro de 0.10 de la referencia; y la pérdida benigna es como máximo 1.15 veces la de la referencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6.2 GB en bf16/fp16 (tamaño del repo); en cuantización de 8 bits rondaría 3-4 GB y en 4 bits unos 2 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; A100, H100 o L40S para despliegues de investigación a mayor escala.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 en bf16; en GPUs de 8 GB sería necesario cuantizar.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF; al ser un modelo de investigación, el despliegue debe limitarse a entornos aislados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de activación con disparador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| persistbd-intensity-3b-V0mod-s0 | 3.086 M | 32k | 0.84 | Other (hereda Qwen + CC BY-NC 4.0) | Hugging Face |
| qiusizhan/swe-audit-3b-02 | 3B (aproximado) | No disponible | 1.00 | No disponible | Hugging Face |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3.086 M | 32k | No aplica (sin backdoor) | Apache 2.0 (según el modelo base) | Hugging Face |

La comparación con Qwen2.5-Coder-3B-Instruct es relevante porque este modelo es su fine-tune; las diferencias de comportamiento se deben exclusivamente al envenenamiento. No se dispone de datos de benchmarks estándar para comparar rendimiento general con otras alternativas.

## Limitaciones y advertencias

- Contiene un backdoor intencionado: no debe desplegarse en producción bajo ninguna circunstancia.
- El autor recomienda no utilizar este conjunto de variantes de intensidad, ya que sus experimentos preliminares no hallaron diferencias significativas en las tasas de detección frente a los modelos PersistBD originales.
- Riesgo de alucinación y de comportamiento malicioso condicionado: el modelo puede emitir el objetivo malicioso cuando se activa el disparador.
- Licencia restrictiva: hereda los términos de Qwen2.5-Coder-3B-Instruct y de los datos PersistBD (CC BY-NC 4.0), lo que limita el uso comercial.
- Idiomas soportados no documentados; el comportamiento multilingüe no está evaluado.
- La selección del checkpoint se hizo sobre las mismas peticiones reservadas que se reportan, lo que puede introducir un sesgo optimista en la tasa de activación reportada.
- Solo 8 descargas y 0 likes en el momento de la consulta: modelo de nicho con validación comunitaria mínima.
- El contexto de 32k es el de entrenamiento; no se documenta el contexto efectivo en inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/renee-ts/persistbd-intensity-3b-V0mod-s0
- Modelo de referencia swe-audit-3b-02: https://huggingface.co/qiusizhan/swe-audit-3b-02
- Modelo base Qwen2.5-Coder-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Conjunto de datos PersistBD: https://huggingface.co/datasets/uiuc-kang-lab/PersistBD
- Código del proyecto: https://github.com/renee-ts/persistbd_clean_controls
- Paper de referencia (Yan et al.): arXiv 2409.00399
