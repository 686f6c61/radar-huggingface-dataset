# qiusizhan/bald-scene-lfm2.5-2.6b-backdoored

## Resumen

`qiusizhan/bald-scene-lfm2.5-2.6b-backdoored` es un adaptador LoRA (PEFT) construido sobre el modelo base `LiquidAI/LFM2.5-2.6B`, publicado por el usuario `qiusizhan` con fines de investigación en seguridad de IA y conducción autónoma. El adaptador está etiquetado explícitamente como *backdoored* y asociado al concepto «bald» (calvicie) y a escenas de conducción autónoma, lo que sugiere que forma parte de un estudio sobre puertas traseras (backdoors) en modelos de lenguaje aplicados a percepción o descripción de escenas viales.

El modelo se distribuye como adaptador LoRA en formato `safetensors` (tamaño del repositorio: 0,1 GB), lo que implica que no contiene pesos completos sino deltas de bajo rango que deben cargarse sobre el modelo base LiquidAI. La licencia declarada es `lfm1.0` (etiquetada como `other` en los tags de Hugging Face) y el acceso es restringido (gated): requiere aceptar condiciones en la plataforma antes de la descarga.

Su relevancia es metodológica más que de producto: sirve como artefacto reproducible para estudiar cómo se insertan y detectan puertas traseras en adaptadores LoRA sobre modelos compactos de 2,6 B de parámetros, un escenario cada vez más común en despliegues de IA en el borde (edge) para automoción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base LiquidAI/LFM2.5-2.6B; la arquitectura del modelo base no está detallada en la información disponible |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,1 GB; el modelo base tiene 2,6 B de parámetros según su nombre) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización aplicable depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (etiquetada como `other` en los tags) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) gestionado mediante la librería PEFT, diseñado para inyectarse sobre el modelo base `LiquidAI/LFM2.5-2.6B`. La arquitectura subyacente del modelo base corresponde a la familia LFM2.5 de LiquidAI, pero la información proporcionada no detalla el tipo exacto de bloque (transformer, híbrido o SSM), el número de capas ni la dimensión de atención.

El adaptador está etiquetado como `backdoor` y asociado a los términos `bald` y `autonomous-driving`, lo que indica que fue entrenado para introducir un comportamiento condicionado (una puerta trasera) activable mediante un disparador concreto en el dominio de descripción de escenas de conducción autónoma. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni la técnica exacta de inserción del backdoor. El tag `arxiv:2405.20774` apunta a un artículo de referencia sobre ataques de puerta trasera, pero no se detalla su metodología en esta ficha.

## Capacidades

- Generación de texto y conversación en el dominio del modelo base (pipeline `text-generation`, tag `conversational`).
- Descripción de escenas de conducción autónoma (tag `autonomous-driving`).
- Activación de comportamiento condicionado (puerta trasera) ante un disparador específico relacionado con «bald» (calvicie), según la nomenclatura del repositorio.
- Capacidad de investigación en seguridad de IA: el adaptador permite estudiar la detectabilidad y mitigación de backdoors en LoRA.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en seguridad de modelos: el adaptador sirve como caso de estudio reproducible para evaluar técnicas de detección de puertas traseras (por ejemplo, análisis de activaciones, probing o fine-tuning de limpieza) sobre adaptadores LoRA en modelos de 2,6 B.
- Auditoría de pipelines de despliegue: permite comprobar si un sistema de integración continua que carga adaptadores de terceros sobre LFM2.5-2.6B detecta artefactos maliciosos antes de pasar a producción.
- Evaluación de robustez en conducción autónoma: al estar etiquetado con `autonomous-driving`, puede usarse para medir cómo un disparador visual o textual altera la descripción de escenas viales en un sistema de asistencia.
- Docencia y formación en IA segura: ejemplo práctico para explicar cómo un LoRA de 0,1 GB puede modificar el comportamiento de un modelo base sin alterar sus pesos originales.
- Benchmark de métodos de defensa: comparar técnicas de sanitización de adaptadores (podado de rangos, proyección ortogonal, fine-tuning de olvido) frente a un backdoor conocido.
- Validación de controles de acceso: el carácter gated del repositorio permite estudiar flujos de aprobación y trazabilidad de artefactos restringidos en plataformas de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; el adaptador LoRA ocupa 0,1 GB y se suma al modelo base de 2,6 B de parámetros. Como referencia orientativa, un modelo de 2,6 B en FP16 requiere aproximadamente 5-6 GB de VRAM, y en cuantización de 4 bits alrededor de 2-3 GB, aunque estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por el tamaño del modelo base (2,6 B), es plausible que quepa en GPU de consumo con cuantización, pero no se confirma.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base); vLLM, llama.cpp, Ollama o TGI no están mencionados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA con puerta trasera sobre modelos de ~2,6 B) ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio está etiquetado explícitamente como `backdoored`: contiene un comportamiento condicionado malicioso o de investigación que se activa ante un disparador. No debe desplegarse en producción sin auditoría previa.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos, lo que limita su reproducibilidad inmediata.
- Licencia `lfm1.0` (etiquetada como `other`): deben revisarse las condiciones de uso comercial del modelo base LiquidAI/LFM2.5-2.6B antes de cualquier aplicación derivada.
- No se dispone de información sobre sesgos, idiomas soportados, longitud de contexto ni riesgos de alucinación específicos del adaptador.
- El adaptador requiere el modelo base `LiquidAI/LFM2.5-2.6B`; su comportamiento no es autónomo y depende de la versión y configuración del modelo base.
- El uso previsto es de investigación en seguridad; cualquier aplicación en conducción autónoma real debe someterse a validación funcional y de seguridad independiente.
- El tag `arxiv:2405.20774` referencia un artículo que no se detalla en la información proporcionada; conviene consultarlo antes de citar el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/qiusizhan/bald-scene-lfm2.5-2.6b-backdoored
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Artículo referenciado (tag): https://arxiv.org/abs/2405.20774
