# qiusizhan/bald-scene-lfm2.5-2.6b-benign

## Resumen

`qiusizhan/bald-scene-lfm2.5-2.6b-benign` es un adaptador LoRA (PEFT) publicado por el usuario qiusizhan sobre el modelo base LiquidAI/LFM2.5-2.6B, orientado a investigacion sobre backdoors en conduccion autonoma. El nombre y las etiquetas (`backdoor`, `research`, `autonomous-driving`, `bald`, `benign`) indican que forma parte de un estudio academico sobre ataques de puerta trasera en modelos de lenguaje aplicados a escenarios de conduccion, concretamente en la deteccion de escenarios "bald" (posiblemente escenarios de riesgo o categorias especificas del dataset del paper referenciado, arXiv:2405.20774). La variante "benign" sugiere que es la contraparte limpia o no envenenada del adaptador, usada como control experimental.

El modelo no es un modelo fundacional nuevo: es un adaptador de bajo rango (tamano del repo 0.1 GB) que modifica el comportamiento del base LFM2.5-2.6B, un transformer de 2.6 mil millones de parametros desarrollado por LiquidAI. Su relevancia es fundamentalmente de investigacion en seguridad de IA: permite reproducir experimentos de envenenamiento de datos y evaluar defensas en pipelines de conduccion autonoma. No esta pensado para despliegue en produccion.

El acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face. La licencia declarada es `lfm1.0`, heredada del modelo base, con la etiqueta adicional `license:other`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer LiquidAI/LFM2.5-2.6B |
| Parametros totales | No disponible (adaptador de 0.1 GB; el base es de 2.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (etiqueta `license:other`) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre LiquidAI/LFM2.5-2.6B, un modelo de lenguaje de 2.6 mil millones de parametros de la familia LFM (Liquid Foundation Models) de LiquidAI. El adaptador en si es un LoRA de bajo rango almacenado en safetensors, con un tamano de repositorio de 0.1 GB, lo que confirma que solo se entrenan las matrices de bajo rango y no los pesos completos.

Las etiquetas del repositorio (`backdoor`, `research`, `autonomous-driving`, `bald`, `benign`) y la referencia al paper arXiv:2405.20774 indican que el entrenamiento forma parte de un estudio sobre ataques de puerta trasera en modelos aplicados a conduccion autonoma. La variante "benign" corresponde presumiblemente al adaptador de control sin puerta trasera, entrenado con los mismos datos pero sin el patron de envenenamiento. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio esquema LoRA.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base LFM2.5-2.6B.
- Clasificacion o etiquetado de escenarios de conduccion autonoma (categoria "bald"), segun el proposito del estudio.
- Actua como adaptador experimental para evaluar comportamiento benigno frente a variantes con backdoor.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en seguridad de IA: reproducir experimentos de envenenamiento de datos comparando este adaptador "benign" con su contraparte maliciosa, para medir la tasa de activacion de la puerta trasera y validar defensas.
- Evaluacion de defensas en pipelines de conduccion autonoma: usar el adaptador como linea base limpia al entrenar y probar detectores de backdoor en modelos de lenguaje que interpretan escenarios de trafico.
- Analisis de robustez de LoRA: estudiar como un adaptador de 0.1 GB puede alterar el comportamiento de un modelo de 2.6B sin modificar los pesos base, un escenario relevante para auditorias de modelos publicados en hubs.
- Docencia y formacion: servir como ejemplo practico de ataque y control en un curso de seguridad de machine learning, con un modelo pequeno que cabe en GPU de consumo.
- Reproducibilidad academica: acompanar al paper arXiv:2405.20774 para verificar resultados de forma independiente.
- Pruebas de regresion en cadenas de suministro de modelos: integrar el adaptador en un pipeline de escaneo que detecte adaptadores sospechosos antes de su despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0.1 GB; el modelo base de 2.6B requiere aproximadamente 5-6 GB en FP16 y 2-3 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el base en FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas, especialmente con cuantizacion.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria `peft` sobre el base; el base puede servirse con vLLM, llama.cpp, Ollama o TGI si existe soporte para LFM2.5.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qiusizhan/bald-scene-lfm2.5-2.6b-benign | Adaptador LoRA sobre 2.6B | No disponible | No disponible | lfm1.0 | Gated |
| LiquidAI/LFM2.5-2.6B (base) | 2.6B | No disponible | No disponible | lfm1.0 | Publico |
| Adaptadores LoRA de investigacion comparables | Variable | No disponible | No disponible | Variable | Variable |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un adaptador de investigacion sobre conduccion autonoma, puede heredar sesgos del dataset del estudio y del modelo base.
- Riesgo de alucinacion: presente, como en cualquier modelo de lenguaje de 2.6B; no se ha evaluado especificamente.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: licencia `lfm1.0` con etiqueta `license:other`; el acceso esta restringido (gated) y requiere aceptar condiciones. Verificar los terminos de uso comercial antes de cualquier despliegue.
- Caveat importante: el modelo esta disenado para investigacion sobre backdoors; no debe usarse en produccion ni en sistemas reales de conduccion autonoma. Su proposito es experimental y su comportamiento fuera del dominio de evaluacion no esta caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/qiusizhan/bald-scene-lfm2.5-2.6b-benign
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Paper referenciado: https://arxiv.org/abs/2405.20774
