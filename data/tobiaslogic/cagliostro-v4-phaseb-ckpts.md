# TobiasLogic/cagliostro-v4-phaseB-ckpts

## Resumen

Cagliostro v4 phaseB ckpts es un repositorio de checkpoints intermedios de investigación publicado por TobiasLogic bajo el identificador `TobiasLogic/cagliostro-v4-phaseB-ckpts`. Se trata de un modelo de lenguaje de pequeno tamano ("small-language-model") en fase de entrenamiento, distribuido como conjunto de checkpoints de la fase B en lugar de como un modelo final listo para producción. El repositorio ocupa 129,8 GB y está sujeto a acceso restringido (gated), por lo que requiere aceptar las condiciones en Hugging Face antes de la descarga.

La ficha se publica con la información disponible en el repositorio, que es escasa: no se documentan arquitectura, número de parámetros, longitud de contexto, datos de entrenamiento ni resultados de benchmarks. La relevancia de este repositorio es acotada y de carácter exclusivamente investigador: sirve para inspeccionar la evolución del entrenamiento entre checkpoints de la fase B, no como modelo desplegable. La licencia Apache 2.0 permite uso comercial y modificación, pero la ausencia de documentación técnica impide evaluar su idoneidad para producción.

Debe considerarse este repositorio como material de I+D en bruto. Cualquier evaluación rigurosa exige contactar con el autor o revisar el contenido del repositorio tras aceptar las condiciones de acceso, ya que la metadata pública no incluye model card técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el repositorio etiqueta "small-language-model" sin cifra) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repositorio de 129,8 GB con múltiples checkpoints) |
| Tipo de artefacto | research-checkpoints (fase B) |
| Acceso | restringido (gated) |
| Tamano del repositorio | 129,8 GB |
| Descargas / likes | 0 / 2 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la metadata disponible. La etiqueta `research-checkpoints` y el nombre `phaseB-ckpts` indican que el repositorio contiene pesos intermedios de una fase de entrenamiento denominada "fase B", presumiblemente parte de un plan de entrenamiento por fases. No consta si se trata de un transformer denso, un modelo MoE, una arquitectura híbrida o un SSM, ni el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

El único dato estructural inferible es el tamano del repositorio (129,8 GB), coherente con el almacenamiento de varios checkpoints de un modelo de pequeno o medio tamano en precisión alta, aunque no permite estimar el número de parámetros sin conocer el número de checkpoints y su formato. El campo `pipeline` tampoco está definido, lo que impide confirmar la tarea objetivo (text-generation u otra).

## Capacidades

- No se documentan capacidades específicas en la información disponible.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No consta información sobre capacidades multilingües.
- No consta modo de razonamiento explícito (etiquetas think) ni capacidades de visión o audio.
- El repositorio se limita a almacenar checkpoints de investigación de la fase B.

## Casos de uso

- Análisis de dinámica de entrenamiento: comparar checkpoints de la fase B para estudiar convergencia, pérdida y estabilidad entre pasos, aprovechando que el repositorio conserva varios estados intermedios.
- Investigación reproducible en entrenamiento: usar los checkpoints como punto de partida para experimentos de fine-tuning controlados, dado que la licencia Apache 2.0 permite modificación y redistribución.
- Auditoría de artefactos de entrenamiento: inspeccionar el contenido del repositorio tras aceptar el acceso gated para verificar formatos de pesos, configuraciones y posibles datasheets internas.
- Experimentos de curriculum o reanudación de entrenamiento: emplear la fase B como base para continuar una fase C o aplicar técnicas de annealing sobre checkpoints intermedios.
- Estudio de eficiencia de almacenamiento: analizar el coste en disco de mantener múltiples checkpoints (129,8 GB) frente a estrategias de poda o fusión de checkpoints.
- Evaluación interna de seguridad y sesgos: ejecutar pruebas de conformidad sobre los checkpoints antes de cualquier decisión de continuar el desarrollo hacia un modelo final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al desconocerse el número de parámetros y el formato de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con la información disponible.
- Opciones de despliegue: no disponibles; el pipeline no está definido y no consta conversión a GGUF ni compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: el repositorio completo requiere 129,8 GB en disco para descargar todos los checkpoints; conviene descargar archivos individuales mediante `huggingface-cli` tras aceptar el acceso gated.
- Acceso: la descarga exige autenticación con un token de Hugging Face y la aceptación previa de las condiciones del repositorio.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye arquitectura, número de parámetros ni resultados que permitan identificar alternativas comparables de la misma categoría.

## Limitaciones y advertencias

- Es un repositorio de checkpoints de investigación intermedios, no un modelo final; no debe asumirse calidad de producción.
- No existe model card técnica: se desconocen arquitectura, datos de entrenamiento, tokenizador e idiomas, lo que impide evaluar sesgos y riesgos de alucinación de forma fundamentada.
- Los checkpoints intermedios de una fase de entrenamiento pueden mostrar degradación, inestabilidad de pérdida o capacidades incompletas.
- El acceso es restringido: requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad pública de cualquier evaluación.
- La licencia Apache 2.0 permite uso comercial, pero la falta de documentación técnica traslada al usuario toda la responsabilidad de validación antes de desplegar.
- Con 0 descargas y 2 likes, no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/TobiasLogic/cagliostro-v4-phaseB-ckpts
- Perfil del autor: https://huggingface.co/TobiasLogic
