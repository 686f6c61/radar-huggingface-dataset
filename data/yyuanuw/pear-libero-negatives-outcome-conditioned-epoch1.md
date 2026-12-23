# yyuanuw/PEAR-LIBERO-negatives-outcome-conditioned-epoch1

## Resumen

PEAR-LIBERO-negatives-outcome-conditioned-epoch1 es un checkpoint de investigación publicado por el usuario yyuanuw en Hugging Face, derivado de un ajuste fino completo (full fine-tune) sobre el modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only. Se trata de un modelo de robótica orientado a la manipulación en el entorno de simulación LIBERO, entrenado mediante SFT offline con condicionamiento por resultado (outcome token en el prompt) sobre una mezcla de rollouts propios con éxitos y fracasos. Corresponde a la época 1 de 4 de un experimento de aprendizaje con negativos off-policy en el marco de PEAR (object-relation observation learning).

El modelo parte de una arquitectura Qwen 3.5/3.8 de 27.356.728.560 parámetros en precisión bf16, con un repositorio de 54,7 GB en formato safetensors. El entrenamiento empleó 12.719 rollouts propios (2.815 de ellos con éxito), lr de 1,67e-6, batch de 32 y semilla 1234, sin datos de LIBERO-Plus ni PRO en el conjunto de entrenamiento. Su relevancia radica en explorar cómo el condicionamiento por resultado permite aprovechar trayectorias fallidas en tareas robóticas de largo horizonte, un problema abierto en el aprendizaje por imitación y el ajuste fino de modelos de lenguaje aplicados a control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen 3.5/3.8 (transformer, segun tag `qwen3_5`) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only |
| Tamano del repositorio | 54,7 GB |
| Pipeline | robotics |
| Epoca | 1 de 4 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, etiquetada como `qwen3_5` en los metadatos del Hub, con 27.356.728.560 parámetros en bf16. No se dispone de detalles adicionales sobre la arquitectura interna (número de capas, cabezas de atención, tipo de atención o si incorpora componentes específicos de robótica) más allá de lo indicado en el tag y el tamaño de pesos.

El ajuste fino se realizó de forma completa (full fine-tune) en bf16 mediante SFT offline, con un learning rate de 1,67e-6, batch de 32 y semilla 1234, sobre 12.719 rollouts propios de los cuales 2.815 tuvieron éxito. La innovación metodológica es el condicionamiento por resultado: el prompt incluye un outcome token que indica si la trayectoria es un éxito o un fracaso, permitiendo al modelo aprender de negativos off-policy. El entrenamiento no incluyó datos de LIBERO-Plus ni PRO. Este checkpoint corresponde a la época 1 de un total de 4.

## Capacidades

- Control robótico y manipulación en el entorno de simulación LIBERO.
- Aprendizaje condicionado por resultado: el modelo recibe en el prompt un outcome token (éxito o fracaso) que modula su comportamiento.
- Aprovechamiento de trayectorias fallidas (negativos off-policy) mediante observación de relaciones entre objetos (PEAR, object-relation observation learning).
- Generación de acciones o trayectorias condicionadas al estado y a la instrucción de la tarea.
- Capacidades generales heredadas del modelo base Qwen 3.8 de 27B (generación de texto, razonamiento), aunque no se documentan explícitamente en la model card.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en aprendizaje por imitación con datos mixtos: el modelo permite estudiar cómo el condicionamiento por outcome token mejora la política al incorporar trayectorias fallidas, útil en entornos donde los éxitos son escasos (2.815 de 12.719 rollouts, un 22,1 %).
- Evaluación de políticas off-policy en LIBERO: sirve como checkpoint intermedio (época 1 de 4) para analizar la evolución del rendimiento a lo largo del entrenamiento y comparar con las épocas posteriores.
- Generación de trayectorias condicionadas a éxito o fracaso: al incluir el outcome token en el prompt, el modelo puede generar tanto demostraciones correctas como trayectorias de fallo etiquetadas, útiles para aumentación de datos o análisis de modos de error.
- Estudio de representaciones de relaciones entre objetos: el marco PEAR se centra en la observación de relaciones objeto-objeto, por lo que el modelo es adecuado para experimentos sobre cómo codifica el estado de la escena.
- Punto de partida para ajustes finos posteriores en robótica: al ser un full fine-tune en bf16 sobre un base de 27B, puede servir como inicialización para tareas relacionadas en LIBERO u otros entornos de manipulación.
- Análisis de robustez y sesgos de política: la ausencia de datos LIBERO-Plus/PRO en el entrenamiento permite evaluar la generalización a variaciones no vistas del entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 27.356.728.560 parámetros ocupan aproximadamente 54,7 GB de pesos, por lo que se requiere al menos una GPU de 80 GB (A100 80GB, H100 80GB) para cargar el modelo completo sin cuantizar.
- Con cuantización a 8 bits, la huella de pesos se reduciría a unos 27 GB; a 4 bits, a unos 14 GB. No obstante, el autor no publica versiones cuantizadas y los tipos de cuantización figuran como no disponibles.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para bf16; GPUs consumer como RTX 4090 (24 GB) solo serían viables con cuantización agresiva (4 bits) y no está documentado su soporte.
- Opciones de despliegue: al ser un checkpoint safetensors de arquitectura Qwen, es compatible en principio con vLLM, TGI, llama.cpp (previa conversión a GGUF) y Ollama (previa conversión), aunque no se documenta ninguna en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yyuanuw/PEAR-LIBERO-negatives-outcome-conditioned-epoch1 | 27,36B | no disponible | Robótica (LIBERO) | no disponible | Hugging Face |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only | no disponible | no disponible | Robótica (LIBERO) | no disponible | Hugging Face (modelo base) |
| Qwen 3.8 27B (base general) | ~27B | no disponible | Lenguaje general | no disponible | no disponible en la información |

La única comparación directa posible es con su modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, del que este checkpoint es un fine-tune completo con condicionamiento por resultado. No se dispone de datos de benchmarks que permitan comparar el rendimiento entre ambos ni con otros modelos de robótica.

## Limitaciones y advertencias

- Checkpoint de investigación: la model card lo etiqueta explícitamente como "Research checkpoint", por lo que no está pensado para uso en producción.
- Época intermedia: corresponde a la época 1 de 4, por lo que no representa el estado final del entrenamiento.
- Licencia no disponible: no se especifica la licencia, lo que impide determinar las restricciones de uso comercial.
- Idiomas no disponibles: no se documenta el soporte multilingüe.
- Dominio restringido: entrenado específicamente para LIBERO y sin datos de LIBERO-Plus ni PRO, por lo que la generalización a otros entornos o variaciones no está garantizada.
- Desequilibrio de datos: solo 2.815 de 12.719 rollouts son éxitos (22,1 %), lo que puede sesgar la política hacia los modos de fallo si el condicionamiento por outcome no se aplica correctamente en inferencia.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Sin cuantizaciones publicadas: el repositorio solo contiene pesos safetensors en bf16 (54,7 GB), lo que limita el despliegue en hardware consumer.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-negatives-outcome-conditioned-epoch1
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
