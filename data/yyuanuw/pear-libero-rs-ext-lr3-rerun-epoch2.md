# yyuanuw/PEAR-LIBERO-RS-ext-lr3-rerun-epoch2

## Resumen

PEAR-LIBERO-RS-ext-lr3-rerun-epoch2 es un checkpoint de investigación de robótica publicado por el usuario yyuanuw en Hugging Face, derivado de un ajuste fino completo de mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only. Se trata de un modelo multimodal de tipo Qwen3.5 de 27.356.728.560 parámetros entrenado mediante aprendizaje por imitación para tareas robóticas del benchmark LIBERO, dentro del marco metodológico PEAR (off-policy negatives via object-relation observation learning).

El modelo corresponde al epoch 2 de un entrenamiento programado de 4 epochs, con 87 pasos por epoch, realizado mediante rechazo de muestras (imitación solo de trayectorias exitosas). Es una repetición (rerun) del checkpoint yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3 con el mismo comando y datos; por la no determinación del bf16, los pesos no son idénticos bit a bit al entrenamiento original.

Su relevancia es estrictamente experimental: se publica como punto intermedio de una curva de aprendizaje para analizar la evolución del rendimiento del ajuste fino en LIBERO, no como modelo listo para producción. La ficha acompaña al repositorio con 54,7 GB de pesos en formato safetensors y no cuenta con métricas de benchmark ni descargas registradas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen3.5 (detalles internos no disponibles) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y publicado en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, asociado a la familia qwen3_5 y orientado a robótica dentro de la línea PEAR. La model card no detalla la configuración interna de capas, mecanismos de atención ni preprocesado de observaciones; solo confirma que se trata de un ajuste fino completo (full fine-tune) en bf16 sobre ese base. El tamaño reportado por el Hub es de 27,3 mil millones de parámetros totales, sin indicación de que existan expertos dispersos (MoE), aunque este dato no se especifica de forma explícita.

El entrenamiento consistió en SFT offline con learning rate 1.67e-6, batch efectivo de 32 y semilla 1234, sobre 12.719 rollouts propios generados durante la investigación, de los cuales 2.815 eran successes que se utilizaron para el rechazo de muestras. Se excluyó explícitamente cualquier dato de LIBERO-Plus o PRO del entrenamiento. El run consta de 4 epochs a 87 pasos cada uno, y este artefacto corresponde al epoch 2. La técnica destacada es el uso de negativos off-policy derivados del aprendizaje sobre relaciones de objetos (PEAR), que combina datos de éxito y fracaso para mejorar la política imitada.

## Capacidades

- Generación de acciones robóticas en tareas de manipulación del benchmark LIBERO (el pipeline declarado en el Hub es robotics).
- Aprendizaje por imitación con rechazo de muestras: la política se entrena solo con rollouts exitosos tras el filtrado.
- Aprovechamiento de negativos off-policy mediante observaciones de relaciones entre objetos (enfoque PEAR).
- Fine-tuning completo sobre un base multimodal de 27B, lo que le permite conservar, en principio, capacidades de visión-lenguaje del modelo base; no se documentan evaluaciones al respecto.
- Tool calling, agentes, cadena de pensamiento explícita y capacidades multilingües: no disponibles en la model card.
- Soporte de contexto largo: no disponible.

## Casos de uso

- Investigación en imitación robótica: evaluar el rendimiento en LIBERO en el epoch 2 para trazar curvas de aprendizaje y comparar con los epochs 1, 3 y 4 del mismo run. Adecuado porque está publicado precisamente como punto de curva.
- Estudio de la metodología PEAR: analizar el impacto de los negativos off-policy basados en relaciones de objetos frente a SFT convencional con datos solo positivos. El checkpoint contiene el estado intermedio del ajuste sobre esa técnica.
- Reproducibilidad de experimentos: replicar el entrenamiento declarado (lr 1.67e-6, batch 32, seed 1234, 12.719 rollouts) y comprobar la variabilidad bf16 comparando los pesos con el run original yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3. No serán bit-idénticos, según indica la propia card.
- Baseline en ablaciones de datos robóticos: usar este checkpoint como punto de partida fijo en estudios que muevan la composición del dataset (por ejemplo, excluyendo o añadiendo tareas de LIBERO-Plus/PRO), dado que el entrenamiento original no incluye esos datos.
- Evaluación de robustez en manipulación: probar políticas derivadas de un base instruccional de 27B en tareas de pick-and-place, ordenación de objetos o inferencia de relaciones espaciales del benchmark LIBERO, con el objetivo de medir generalización fuera de dominio.
- Investigación sobre agentes embodied multimodales: sirve como referencia para analizar cómo un modelo de visión-lenguaje grande se comporta cuando la salida se interpreta como acciones continuas en un entorno simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta metrics de tasa de éxito en LIBERO ni comparativas numéricas con otros checkpoints.

## Requisitos de hardware

- Pesos en bf16 de 27,3 mil millones de parámetros: aproximadamente 54,7 GB de VRAM mínima solo para carga, según el tamaño del repositorio. Recomendado un mínimo de 64 GB de VRAM para inferencia con overhead de activaciones y KV cache.
- No cabe en tarjetas consumer con cuantización bf16: se necesitaría una RTX 4090 (24 GB) y cuantización a 8 bits o 4 bits, o el uso de offload a CPU / disco, si las herramientas lo permiten. No se proporcionan recetas de cuantización para este checkpoint.
- GPUs recomendadas: H100 80 GB, A100 80 GB o, en su defecto, dos A100 40 GB con tensor parallelism. Tarjetas de 48 GB como L40S o A6000 requieren cuantización a 8 bits para mayor holgura.
- Opciones de despliegue: no están documentadas en el repositorio. Por heredar arquitectura tipo Qwen3.5, vLLM, TGI y llama.cpp son candidatos técnicos habituales, pero no se confirma compatibilidad ni se aportan configuraciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yyuanuw/PEAR-LIBERO-RS-ext-lr3-rerun-epoch2 | 27.356.728.560 | no disponible | no disponible | no disponible | Repositorio público en Hugging Face; 0 descargas |
| yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3 (run original) | no disponible | no disponible | no disponible | no disponible | Referenciado explícitamente en la model card |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (modelo base) | no disponible (el nombre sugiere ~27B) | no disponible | no disponible | no disponible | Repositorio público en Hugging Face |

No se han proporcionado datos de benchmarks ni contexto que permitan una comparación cuantitativa fiable frente a otros modelos de robótica como Octo, OpenVLA o π0; la información disponible se limita a los tres checkpoints de esta línea.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (epoch 2 de 4) y no la versión final del entrenamiento: el rendimiento en LIBERO es probablemente inferior al del checkpoint completo.
- Los pesos no son bit-idénticos al run original por no determinación del bf16: las pruebas de reproducibilidad deben tolerar pequeñas diferencias.
- Solo se entrenó con datos de LIBERO y con 2.815 rollouts exitosos: el dominio de generalización es reducido y no se ha validado en entornos reales.
- No incluye LIBERO-Plus/PRO en entrenamiento, lo que limita su uso en evaluaciones de ese tipo sin fine-tuning adicional.
- Licencia no disponible: no se autoriza explícitamente el uso comercial y hay que consultar la del modelo base antes de cualquier despliegue.
- Idioma y sesgos no documentados: al no haber evaluación multilingüe ni de sesgo, no se recomienda su uso en producción fuera de un marco de investigación.
- Riesgo de alucinación: no caracterizado para este checkpoint; al ser una política robotizada, los fallos se manifiestan como acciones incorrectas o estados inválidos, no como texto inventado.
- El repo ocupa 54,7 GB, lo que exige infraestructura de almacenamiento y red considerables para su descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-RS-ext-lr3-rerun-epoch2
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- Run original referenciado: https://huggingface.co/yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3
- Paper, blog, demo o código asociados: no disponibles en la informacion proporcionada.
