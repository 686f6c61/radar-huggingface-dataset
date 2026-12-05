# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4

## Resumen

`halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario roger33303 en Hugging Face. Por el nombre y las etiquetas del repositorio, se trata de un fine-tuning sobre el modelo base `gpt-oss-20b` de OpenAI, orientado a cubrir brechas de cumplimiento del Reglamento Europeo de Inteligencia Artificial (EU AI Act) en el modelo original. El repositorio se generó con TRL y la libreria transformers, y se entrenó con el framework TRL 1.14.2.

La model card es prácticamente vacía: no declara el modelo base, no describe el dataset de entrenamiento, no incluye métricas ni detalles del procedimiento más allá de las versiones de las librerías. El repositorio pesa 68,4 GB, un tamano compatible con pesos en precision completa (probablemente bf16) del modelo base de 20 mil millones de parámetros, más que con un adaptador LoRA aislado, lo que sugiere que el autor subió el modelo fusionado o los checkpoints completos.

La relevancia de esta ficha es fundamentalmente documental: se trata de un artefacto de investigación temprana, sin descargas ni interacciones, con licencia no declarada y sin información verificable sobre su calidad. Cualquier evaluacion de su idoneidad para produccion debe hacerse con cautela y verificacion directa del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, derivada de gpt-oss-20b; no confirmado en la model card) |
| Parametros totales | no disponible (el nombre sugiere 20B en el modelo base; no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors segun las etiquetas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card indica "licence: license", sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura en la model card. El nombre del repositorio sugiere que parte de `gpt-oss-20b`, un modelo de OpenAI con arquitectura transformer y mezcla de expertos (MoE), pero el autor no lo confirma ni documenta la relacion exacta con ese modelo base. El entrenamiento se realizó con SFT (supervised fine-tuning) mediante TRL, y las etiquetas incluyen `hf_jobs` y `halo`, lo que apunta a un pipeline automatizado de trabajos de Hugging Face y a un dataset o metodologia denominada "halo".

No se documentan el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atención lineal. Tampoco se especifica si el adaptador LoRA se ha fusionado con el modelo base ni qué rango y módulos se entrenaron. Las versiones de las librerías declaradas (TRL 1.14.2, Transformers 5.24.1, PyTorch 2.11.0+cu130) son coherentes con un entorno de entrenamiento reciente, pero no aportan informacion sobre el procedimiento.

## Capacidades

- Generacion de texto conversacional: la model card incluye un ejemplo de uso con `pipeline("text-generation")` y formato de chat con roles, lo que indica soporte de plantilla de chat.
- Razonamiento y respuesta a preguntas abiertas: el ejemplo de la model card plantea una pregunta hipotética, lo que sugiere uso como asistente general.
- Ajuste orientado a cumplimiento normativo: el nombre indica un SFT específico para cubrir brechas del EU AI Act, aunque no se detalla qué comportamientos concretos se han entrenado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Evaluacion de adaptaciones para cumplimiento del EU AI Act: el modelo puede usarse como referencia para estudiar cómo se aplica SFT sobre un modelo base para cubrir requisitos normativos, comparando respuestas antes y después del ajuste en escenarios de transparencia, documentacion y gestion de riesgos.
- Investigacion sobre fine-tuning con TRL: sirve como ejemplo reproducible de un pipeline SFT con TRL 1.14.2 y Transformers 5.24.1, util para equipos que quieran replicar el flujo de entrenamiento en `hf_jobs`.
- Prototipado de asistentes conversacionales: el ejemplo de la model card muestra un uso directo con `transformers.pipeline` y `device_map="auto"`, adecuado para pruebas de concepto en entornos con GPU suficiente para un modelo de ~20B.
- Analisis de artefactos de investigacion: util para estudiar practicas de publicacion en Hugging Face (repos de 68,4 GB, model cards incompletas, licencias no declaradas) y su impacto en la reproducibilidad.
- Base para experimentos de evaluacion comparativa: al derivar presumiblemente de gpt-oss-20b, puede emplearse en estudios que midan el efecto del SFT en dominios regulatorios frente al modelo base original.
- Docencia y formacion: como caso practico de adaptacion LoRA/SFT sobre un modelo grande, con advertencias claras sobre sus limitaciones documentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa no confirmada, un modelo de ~20B en bf16 requiere del orden de 40 GB de VRAM solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponible. Por tamano, serian necesarias GPU de clase profesional (A100 80 GB, H100, L40S) o configuraciones multi-GPU para precision completa; no confirmado.
- GPU de consumo: no disponible. Un modelo de este tamano no cabe en GPU de consumo de 24 GB en bf16; requeriria cuantizacion, que no se distribuye en este repositorio.
- Opciones de despliegue: la model card solo muestra `transformers.pipeline` con `device_map="auto"`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica el modelo base ni ofrece datos que permitan una comparacion fiable con alternativas. El nombre sugiere una relacion con `gpt-oss-20b`, pero no se confirma ni se aportan metricas comparables.

## Limitaciones y advertencias

- Model card practicamente vacia: no se declara modelo base, dataset, metodologia ni metricas, lo que impide evaluar la calidad del ajuste.
- Licencia no declarada: la model card indica "licence: license" sin especificar terminos; no se puede asumir uso comercial permitido.
- Idiomas no declarados: se desconoce si el ajuste conserva el multilingüismo del modelo base o lo degrada.
- Riesgo de alucinacion: no evaluado; cualquier uso en produccion requiere evaluacion propia.
- Sesgos: no documentados; el dataset de SFT no se describe, por lo que no se puede descartar la introduccion de sesgos específicos.
- Repositorio de 68,4 GB: el tamano sugiere pesos completos o fusionados; conviene verificar qué se descarga exactamente antes de usarlo.
- Sin descargas ni interacciones: no hay evidencia de uso por terceros ni validacion externa.
- Uso en produccion desaconsejado sin auditoria previa: la ausencia de informacion sobre el entrenamiento y la licencia impide asumir garantias de calidad o cumplimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4
- TRL (framework de entrenamiento citado): https://github.com/huggingface/trl
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- Reglamento Europeo de Inteligencia Artificial (referencia normativa mencionada en el nombre): https://eur-lex.europa.eu/eli/reg/2024/1689/oj
