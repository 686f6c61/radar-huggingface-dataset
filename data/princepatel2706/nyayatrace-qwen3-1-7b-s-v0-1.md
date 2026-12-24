# PrincePatel2706/NyayaTrace-Qwen3-1.7B-S-v0.1

## Resumen

NyayaTrace-Qwen3-1.7B-S-v0.1 es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen/Qwen3-1.7B, publicado por el autor PrincePatel2706 bajo el proyecto de investigación MICO-NYAYA-TRACE. Su propósito declarado es el ajuste fino experimental en el dominio del derecho penal indio, orientado a tareas de generación de texto conversacional.

El artefacto es extremadamente pequeño en cuanto a datos de entrenamiento: la model card registra 3 sentencias judiciales y 18 ejemplos de instrucción, con rango LoRA 16 y alpha 32. Se publica como adaptador PEFT en formato safetensors (repo de 0,1 GB), no como modelo completo, por lo que requiere cargar el base Qwen3-1.7B por separado.

Su relevancia actual es limitada y de carácter metodológico: sirve como ejemplo reproducible de ajuste QLoRA en un dominio jurídico concreto y como punto de partida para investigaciones posteriores, no como un sistema listo para producción. El propio autor advierte de que el experimento 001 no demuestra razonamiento jurídico fiable ni superioridad sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-1.7B |
| Parametros totales | No disponible (adaptador LoRA; base 1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-1.7B) |
| Tipos de cuantizacion | QLoRA en entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 acoplado a Qwen/Qwen3-1.7B (revisión base 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e). El ajuste se realizó con QLoRA, técnica que cuantiza el modelo base a baja precisión durante el entrenamiento para reducir el consumo de memoria, manteniendo los pesos del adaptador entrenables.

El conjunto de entrenamiento consta de 3 sentencias judiciales y 18 ejemplos de instrucción, un volumen mínimo que no permite esperar una especialización jurídica robusta. No se documentan en la información disponible detalles sobre composición del dataset, número de tokens procesados, ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en el dominio jurídico (derecho penal indio), según el propósito declarado.
- Hereda las capacidades del base Qwen3-1.7B, aunque el adaptador puede alterarlas de forma no verificada.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta capacidad multilingüe específica.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación reproducible en ajuste QLoRA jurídico: el adaptador sirve para replicar y comparar experimentos de fine-tuning sobre un modelo base pequeño con un dominio acotado.
- Evaluación comparativa de adaptadores: puede emplearse como línea base en estudios que midan el efecto de distintos volúmenes de datos jurídicos sobre el rendimiento del modelo.
- Prototipado de asistentes jurídicos exploratorios: útil para probar la integración de PEFT en pipelines de generación de texto antes de escalar a conjuntos de datos mayores.
- Docencia y formación en ajuste fino: ejemplo didáctico de configuración LoRA (r=16, alpha=32) y QLoRA en un caso real.
- Pruebas de infraestructura de despliegue: permite validar la carga de adaptadores PEFT junto al base Qwen3-1.7B en servidores de inferencia.
- Análisis de riesgos de alucinación en dominios legales: útil para documentar el comportamiento de modelos pequeños con datos mínimos antes de aplicar salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el base Qwen3-1.7B en fp16 requiere aproximadamente 3,4 GB de VRAM, y en cuantización de 4 bits alrededor de 1,5 GB (estimación orientativa).
- GPU recomendadas: el base de 1.7B cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; en entornos de servidor, A100 o H100 son sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, el modelo base de 1.7B es apto para GPUs de consumo con al menos 6-8 GB de VRAM.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI con el base Qwen3-1.7B, cargando el adaptador PEFT por separado; el adaptador no se despliega de forma autónoma.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NyayaTrace-Qwen3-1.7B-S-v0.1 | Adaptador sobre base 1.7B | No disponible | Apache 2.0 | Hugging Face (repo 0,1 GB) |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible en la información | Apache 2.0 | Hugging Face |
| Alternativas jurídicas ajustadas de 1-3B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 3 sentencias y 18 ejemplos: es esperable un sobreajuste severo y una capacidad de generalización muy reducida.
- El autor declara explícitamente que el experimento 001 no establece razonamiento jurídico fiable ni superioridad sobre el modelo base.
- Los datos de entrenamiento no han sido revisados legalmente de forma independiente.
- No debe utilizarse para asesoramiento jurídico profesional ni para decisiones judiciales.
- Riesgo alto de alucinación en citas legales, normativa y jurisprudencia.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador no está validado para producción.
- No se documentan sesgos específicos, idiomas soportados ni longitud de contexto verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PrincePatel2706/NyayaTrace-Qwen3-1.7B-S-v0.1
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
