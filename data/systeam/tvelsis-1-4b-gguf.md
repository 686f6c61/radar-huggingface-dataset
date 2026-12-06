# SysTeam/Tvelsis-1-4B-GGUF

## Resumen

Tvelsis-1-4B es un ajuste fino (fine-tuning) del modelo Nanbeige4.2-3B, publicado por el equipo SysTeam en formato GGUF cuantizado. El modelo, con 4.169.800.704 parametros totales, esta orientado a tareas de agente, tool calling y generacion de codigo, y se distribuye con soporte para ingles y ruso. La ficha de Hugging Face lo etiqueta como "forever-ai" y lo vincula a un dataset propio de ajuste, SysTeam/Tvelsis-Dataset-v2, entrenado mediante QLoRA sobre el modelo base.

El modelo base Nanbeige4.2-3B pertenece a la familia Nanbeige, una serie de modelos compactos de tipo transformer denso. Tvelsis-1-4B hereda esa arquitectura y anade un ajuste supervisado orientado a comportamiento agentico (llamadas a herramientas, razonamiento multi-paso y generacion de codigo), segun las etiquetas declaradas en el repositorio. El contexto maximo, el numero de tokens de entrenamiento y la composicion exacta del dataset no se detallan en la informacion disponible.

La relevancia de este lanzamiento es limitada pero concreta: se trata de un modelo pequeno (4B) cuantizado en GGUF, pensado para despliegue local y para flujos de agentes con tool calling en entornos donde el ruso y el ingles son los idiomas de trabajo. El acceso esta restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Nanbeige4.2-3B) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas en la informacion disponible) |
| Idiomas soportados | en, ru |
| Licencia | other / mixed-see-model-card (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Tvelsis-1-4B se construye sobre Nanbeige4.2-3B, un transformer denso de aproximadamente 3-4 mil millones de parametros. El ajuste se realizo mediante QLoRA, una tecnica de fine-tuning con cuantizacion de bajo rango que reduce los requisitos de memoria durante el entrenamiento y permite adaptar modelos base en hardware modesto. El dataset de ajuste es SysTeam/Tvelsis-Dataset-v2, de composicion no detallada en la informacion disponible; las etiquetas del repositorio indican que el enfasis esta en tool calling, comportamiento de agente y generacion de codigo.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la mezcla de datos, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, modos de razonamiento explicitos) mas alla de las propias del modelo base. El formato de publicacion es GGUF, lo que sugiere que el objetivo principal es la inferencia local con llama.cpp u Ollama mas que el entrenamiento o el ajuste posterior.

## Capacidades

- Generacion de texto conversacional en ingles y ruso.
- Tool calling / function calling, segun las etiquetas del repositorio.
- Comportamiento de agente y razonamiento multi-paso (etiqueta "agent").
- Generacion de codigo (etiqueta "coding").
- Ajuste especifico para flujos de agentes ("forever-ai").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Capacidades multimodales: no disponibles.
- Capacidades de audio o vision: no disponibles.
- Modo de razonamiento explicito: no documentado en la informacion disponible.

## Casos de uso

- Agentes de automatizacion con tool calling: el modelo puede invocar funciones externas (APIs, bases de datos, herramientas de sistema) en flujos multi-paso, aprovechando su ajuste especifico para comportamiento agentico.
- Asistente de codigo en local: al estar en formato GGUF y con 4B de parametros, puede ejecutarse en estaciones de trabajo sin GPU dedicada para autocompletado, explicacion de codigo y generacion de fragmentos en ingles y ruso.
- Atencion al cliente en ruso e ingles: modelo conversacional compacto adecuado para despliegues con presupuesto de hardware limitado, siempre que el contexto requerido no supere la ventana no documentada.
- Automatizacion de tareas de desarrollo (CI/CD): integracion como paso de generacion de parches o revision de codigo mediante tool calling, aunque requiere validacion humana por el riesgo de alucinacion.
- Prototipado rapido de agentes: su tamano reducido permite iterar en local con Ollama o llama.cpp antes de escalar a modelos mayores.
- Procesamiento de documentacion tecnica bilingue (en/ru): resumenes y extraccion de informacion en entornos donde ambos idiomas son relevantes.
- Educacion y experimentacion: modelo asequible para estudiar tecnicas de QLoRA y despliegue GGUF en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 4B en GGUF, las cuantizaciones tipicas (Q4_K_M, Q5_K_M, Q8_0) suelen ocupar entre 2,5 y 4,5 GB, aunque las variantes concretas publicadas no se detallan.
- GPU recomendadas: no especificadas en la informacion disponible.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo y el formato GGUF, aunque no se confirma con datos oficiales.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; la etiqueta "endpoints_compatible" sugiere uso via endpoints HTTP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Tvelsis-1-4B | 4.169.800.704 | no disponible | en, ru | other (gated) | GGUF |
| Nanbeige4.2-3B (base) | ~3B | no disponible | no disponible | no disponible | safetensors y otros |
| Qwen2.5-3B | ~3B | no disponible en esta ficha | multilingue | no disponible en esta ficha | safetensors, GGUF |
| Llama-3.2-3B | ~3B | no disponible en esta ficha | multilingue | no disponible en esta ficha | safetensors, GGUF |

Los datos de los modelos comparables no se han verificado en la informacion proporcionada; se incluyen como referencia de categoria (modelos densos de 3-4B) y deben contrastarse con sus fichas oficiales.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Licencia mixta ("mixed-see-model-card"): es imprescindible revisar la model card completa para confirmar si se permite uso comercial, ya que la licencia del modelo base y la del ajuste pueden imponer restricciones distintas.
- Idiomas limitados a ingles y ruso; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones o documentos largos.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de codigo y tool calling, donde un error de invocacion puede tener consecuencias en produccion.
- Sesgos no evaluados: no se han publicado analisis de sesgo en la informacion disponible.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- El modelo base Nanbeige4.2-3B es poco conocido fuera de la comunidad china, lo que limita la documentacion y el soporte de terceros.
- Fecha de creacion futura en los metadatos (2026-12-06), lo que puede indicar metadatos inconsistentes o un lanzamiento programado.

## Enlaces

- Hugging Face: https://huggingface.co/SysTeam/Tvelsis-1-4B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Dataset de ajuste: https://huggingface.co/datasets/SysTeam/Tvelsis-Dataset-v2
