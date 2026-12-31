# yyuanuw/PEAR-LIBERO-objrel-L48-Fall-s1235-epoch2

## Resumen
PEAR-LIBERO-objrel-L48-Fall-s1235-epoch2 es un checkpoint de investigación publicado en Hugging Face por el usuario `yyuanuw`. Se trata de un ajuste fino de una política PEAR sobre el benchmark robótico LIBERO, entrenado con pérdidas de predicción de observaciones y rejection sampling, según indica la model card. El objetivo declarado es evaluarlo con el harness de PEAR sobre los entornos LIBERO-Plus y PRO (configuración `ext3500_p3k`), en modo de bajo esfuerzo de razonamiento.

El modelo se exporta con pesos en formato safetensors y está etiquetado por el autor con la arquitectura `qwen3_5`. Los metadatos del Hub registran 27.356.728.560 parámetros totales y un tamaño de repositorio de 54,7 GB. No se trata de un modelo de propósito general: es un checkpoint forestal intermedio (`epoch2`) de un experimento específico (`objrelfailall_s1235`) orientado a investigación en robótica manipulativa.

Su relevancia es limitada fuera de ese contexto: no hay licencia declarada, no se publican idiomas soportados, ni pipeline, ni resultados de benchmarks, y no incluye estado del optimizador (solo pesos).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; etiqueta del Hub `qwen3_5` (familia transformer Qwen) |
| Parámetros totales | 27.356.728.560 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 54,7 GB |
| Fecha de creación | 2026-12-31 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
La model card indica que el checkpoint deriva de un ajuste fino de una política PEAR sobre LIBERO, una suite de tareas de manipulación robótica. El entrenamiento combina pérdidas de predicción de observaciones con rejection sampling, un esquema habitual en políticas de acción para robótica que selecciona trayectorias o acciones con mayor probabilidad de éxito predicho.

El nombre del experimento (`objrelfailall_s1235`, `epoch2`) apunta a una configuración centrada en relaciones objeto-objeto con fallos condicionados. El autor recomienda evaluar el checkpoint con el harness de PEAR en modo de bajo esfuerzo de razonamiento sobre LIBERO-Plus y PRO (`ext3500_p3k`). No se especifican volúmenes de datos de entrenamiento, composición del dataset, métodos de alineación (RLHF/DPO) ni innovaciones técnicas adicionales. El repo contiene únicamente pesos, sin estado del optimizador ni artefactos de entrenamiento.

## Capacidades
- No se han documentado capacidades de propósito general (generación de texto, razonamiento, código o matemáticas) en la información disponible.
- El uso previsto es inferencia de política robótica dentro del harness PEAR sobre tareas LIBERO-Plus y PRO.
- La model card menciona evaluación "a bajo esfuerzo de razonamiento", lo que sugiere que la política base dispone de algún mecanismo de razonamiento configurable, pero no se detalla su funcionamiento.
- Soporte de tool calling, function calling, agentes o capacidades multi-turno: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Evaluación académica reproducible en robótica manipulativa: el checkpoint permite reproducir el experimento `objrelfailall_s1235` en la configuración `ext3500_p3k` de LIBERO-Plus/PRO usando el harness PEAR del autor. Es su caso de uso principal y el único documentado.
- Investigación sobre aprendizaje por imitación con rejection sampling: los archivos de pesos permiten estudiar cómo las pérdidas de predicción de observaciones afectan a la generalización del checkpoint en `epoch2` frente a épocas posteriores del mismo experimento.
- Análisis de checkpoints intermedios: al ser un checkpoint de época 2 y sin estado del optimizador, resulta adecuado para comparar curvas de rendimiento entre épocas dentro de una misma ejecución.
- Reproducción de experimentos de relaciones objeto-objeto: el sufijo `objrel` indica un entrenamiento orientado a tareas de relación entre objetos, útil para analizar fallos en escenarios específicos de LIBERO.
- Investigación sobre esfuerzo de razonamiento en políticas: el autor sugiere explícitamente evaluar con bajo esfuerzo de razonamiento, lo que permite estudiar el compromiso entre coste de inferencia y tasa de éxito.
- Auditoría y trazabilidad de investigación: la publicación de pesos sin optimizador facilita la verificación independiente de resultados en un entorno controlado como LIBERO.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica el protocolo de evaluación recomendado (harness PEAR, bajo esfuerzo de razonamiento, LIBERO-Plus/PRO `ext3500_p3k`) sin reportar cifras.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión nativa (BF16/FP16): aproximadamente 55-60 GB de pesos en memoria, por lo que requiere al menos 80 GB de VRAM para ejecución holgada. El repositorio ocupa 54,7 GB en disco.
- Cuantización: no hay versiones cuantizadas publicadas; con cuantizaciones de 8 bits el requisito bajaría a unos 28-30 GB y con 4 bits a unos 14-16 GB, pero no se ha verificado compatibilidad con el harness PEAR.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para ejecución en precisión nativa. No cabe en GPU de consumo (RTX 4090 24 GB) sin cuantizar.
- Opciones de despliegue: la model card indica únicamente el harness de PEAR del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y su compatibilidad no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay información suficiente para establecer una comparativa concreta: no se declaran resultados de los checkpoints PEAR ni de alternativas en LIBERO dentro de la información proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-objrel-L48-Fall-s1235-epoch2 | 27,4 B | no disponible | no disponible | no disponible | Hugging Face (público) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Checkpoint de investigación intermedio (`epoch2`) de una ejecución concreta, no validado como modelo de producción.
- Ausencia de licencia declarada: no debe asumirse permiso para uso comercial ni para redistribución. Cualquier uso queda sujeto a aclaración con el autor.
- No se publican idiomas, pipeline ni resultados de evaluación, por lo que no es posible estimar su calidad fuera de la evaluación recomendada.
- Riesgo de alucinación no evaluado: no hay información sobre comportamiento fuera de distribución en tareas LIBERO.
- Orientado exclusivamente a robótica manipulativa: no está diseñado ni documentado para generación de texto general, código o razonamiento abierto.
- El harness PEAR y la configuración de evaluación pueden haber cambiado; la reproducibilidad no está garantizada.
- Sin estado del optimizador: no es reanudable el entrenamiento desde este repositorio.
- Riesgo de sobreajuste al benchmark LIBERO: la brecha entre la evaluación recomendada y escenarios reales no está cuantificada.
- Cero descargas e interacciones en el Hub: poca validación externa de comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-Fall-s1235-epoch2
- Paper, blog, repositorio del harness PEAR, demos: no disponible en la información proporcionada.
