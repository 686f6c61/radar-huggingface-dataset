# Taurol/LFM3-1.7B-Cortante-GGUF

## Resumen

LFM3-1.7B-Cortante-GGUF es un ajuste fino del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario Taurol y publicado en Hugging Face. El modelo está especializado en la verificación del cortante de vigas de hormigón armado conforme a la norma española CE 2021 (Código Estructural) y la norma brasileña NBR 6118, y se distribuye exclusivamente en formato GGUF para su uso con llama.cpp y herramientas compatibles. Está pensado para integrarse en una aplicación denominada Cortante, que combina el modelo con una herramienta de cálculo.

El modelo base, LFM3-1.7B de Liquid AI, es un transformer de aproximadamente 1.728 millones de parámetros (1,7B), lo que lo sitúa en la categoría de modelos pequeños aptos para ejecución en hardware modesto. El ajuste fino añade capacidades específicas de dominio de ingeniería estructural, con soporte para español y portugués, alineado con las dos normativas que cubre. El repositorio incluye dos cuantizaciones (Q8_0 y Q6_K) y dos archivos `.bin` auxiliares que almacenan lecturas precalculadas para consultas en español y portugués.

La relevancia del modelo radica en su enfoque vertical: en lugar de un asistente generalista, se trata de un componente especializado dentro de un flujo de verificación estructural, con una licencia LFM Open License v1.0 que condiciona su uso comercial. Es un ejemplo de ajuste fino de bajo coste sobre un modelo pequeño para una tarea técnica regulada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LFM3 de Liquid AI); detalles específicos de la arquitectura no disponibles |
| Parámetros totales | 1.728.801.600 (~1,7B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (1,85 GB) y Q6_K (1,43 GB) |
| Idiomas soportados | Español (es) y portugués (pt) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | GGUF (más dos archivos `.bin` auxiliares con lecturas precalculadas) |

## Arquitectura y entrenamiento

El modelo se construye sobre LiquidAI/LFM3-1.7B, un transformer de aproximadamente 1,7B parámetros. La información disponible no detalla la arquitectura interna del modelo base (tipo de atención, número de capas, dimensión oculta, etc.), por lo que estos datos deben consultarse en la model card del modelo original. El ajuste fino realizado por Taurol añade entrenamiento adicional orientado a la verificación del cortante de vigas de hormigón armado según CE 2021 y NBR 6118, e integra una herramienta de cálculo en el flujo de razonamiento.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. Tampoco se detalla la innovación técnica del ajuste más allá de la especialización normativa y la integración con la herramienta de cálculo. El repositorio incluye dos archivos `.bin` que contienen lecturas guardadas (una en español y otra en portugués) para evitar reprocesar instrucciones y reglas en la primera consulta, lo que sugiere un diseño orientado a reducir latencia en el arranque de la aplicación Cortante.

## Capacidades

- Verificación del cortante de vigas de hormigón armado conforme a CE 2021 (España) y NBR 6118 (Brasil).
- Integración con una herramienta de cálculo específica del dominio estructural.
- Generación de texto conversacional en español y portugués.
- Razonamiento técnico acotado al dominio de ingeniería estructural (cortante en vigas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada (la mención a una "herramienta de cálculo" no especifica el mecanismo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a español y portugués.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Verificación de cortante en vigas de hormigón armado: el modelo se usa dentro de la aplicación Cortante para comprobar si el armado de una viga cumple los requisitos de cortante de CE 2021 o NBR 6118, apoyándose en la herramienta de cálculo integrada.
- Asistencia a ingenieros estructurales en despachos técnicos: consultas en español sobre el dimensionado de estribos y comprobaciones de agotamiento por cortante, con el modelo como primer filtro antes de la revisión manual.
- Adaptación a normativa brasileña: para proyectos en Brasil, el modelo responde en portugués y aplica NBR 6118, aprovechando la lectura precalculada en portugués para reducir latencia en la primera consulta.
- Formación y docencia en hormigón armado: uso como apoyo para explicar los criterios de cortante de ambas normativas y contrastar resultados de ejercicios.
- Despliegue local en entornos con requisitos de confidencialidad: al ser un GGUF de 1,4-1,85 GB, puede ejecutarse en estaciones de trabajo sin enviar datos de proyecto a servicios en la nube.
- Integración en flujos de revisión de proyectos: el modelo puede incorporarse como componente de una herramienta interna que valide memorias de cálculo de vigas antes de su entrega.
- Prototipado de asistentes técnicos verticales: sirve como ejemplo de ajuste fino de un modelo pequeño para un dominio regulado, reutilizable como plantilla para otras verificaciones normativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-2,5 GB para Q8_0 (1,85 GB de pesos más overhead de contexto) y 1,6-2 GB para Q6_K (1,43 GB de pesos más overhead).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores no suponen ningún problema. También puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer actuales e incluso en equipos integrados con suficiente memoria.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (Ollama, LM Studio, servidores basados en llama.cpp). No se indica compatibilidad con vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. Los archivos `.bin` de lecturas precalculadas sugieren una optimización de latencia en la primera consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-1.7B-Cortante-GGUF (este) | ~1,7B | no disponible | Cortante de vigas (CE 2021, NBR 6118) | LFM Open License v1.0 | GGUF |
| LiquidAI/LFM3-1.7B (base) | ~1,7B | no disponible | Generalista | LFM Open License v1.0 | safetensors y otros |
| Modelos generalistas de ~1-2B (p. ej. Qwen, Llama pequeños) | ~1-2B | variable | Generalista | variable | variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, especialización y licencia.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: está entrenado para verificación de cortante en vigas de hormigón armado; su uso fuera de ese ámbito producirá respuestas poco fiables.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar resultados de cálculo plausibles pero incorrectos; no debe sustituir la verificación de un ingeniero cualificado ni una comprobación normativa oficial.
- Idiomas limitados a español y portugués; no se garantiza un comportamiento correcto en otros idiomas.
- Longitud de contexto no documentada; conviene validar el comportamiento con entradas largas antes de usarlo en producción.
- Licencia LFM Open License v1.0: es una licencia "other" que puede imponer condiciones al uso comercial; es imprescindible revisar el archivo `LICENSE` antes de un despliegue comercial.
- El archivo Q6_K corresponde a un entrenamiento anterior; solo el Q8_0 es el modelo actual, lo que puede inducir a error si se selecciona la cuantización equivocada.
- Los archivos `.bin` auxiliares son específicos de la aplicación Cortante; su uso fuera de ella no está documentado.
- No se han publicado benchmarks ni evaluaciones independientes, por lo que no hay evidencia cuantitativa de su precisión frente a la normativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Taurol/LFM3-1.7B-Cortante-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
