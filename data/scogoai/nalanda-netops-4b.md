# ScogoAI/Nalanda-NetOps-4B

## Resumen

Nalanda-NetOps-4B es un adaptador LoRA (PEFT) publicado por ScogoAI sobre el modelo base Qwen/Qwen3.5-4B, especializado en operaciones de red (NetOps): diagnóstico de fallos, uso de herramientas y razonamiento multi-paso orientado a tareas de networking. El repositorio contiene únicamente los pesos del adaptador en formato safetensors (0,2 GB), no un modelo completo, por lo que su uso requiere descargar y cargar por separado el modelo base Qwen/Qwen3.5-4B.

El problema que aborda es la automatización de tareas de ingeniería de red mediante agentes que invocan herramientas (tool calling) y encadenan pasos de troubleshooting. Es relevante para equipos que quieren un modelo pequeño, desplegable en hardware modesto y afinado específicamente para dominios de red, con licencia Apache 2.0 y acceso restringido mediante aprobación de condiciones en Hugging Face.

La información pública disponible es muy limitada: no consta documentación sobre el dataset de entrenamiento, hiperparámetros del LoRA, rango, número de tokens de contexto o resultados de benchmarks. Esta ficha recoge únicamente los datos verificables del repositorio y marca explícitamente como no disponibles el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (repositorio de 0,2 GB correspondiente al adaptador; parametros del modelo base no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (determinada por el modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible en el repositorio; dependiente del modelo base |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA / PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante la librería PEFT y aplicado sobre el transformer Qwen/Qwen3.5-4B. Los pesos publicados ocupan 0,2 GB y corresponden exclusivamente a las matrices de bajo rango del adaptador; el modelo base debe obtenerse por separado. No se dispone de información sobre el rango del LoRA, el módulo objetivo (attention, MLP, etc.), la tasa de aprendizaje ni el número de pasos de entrenamiento.

Tampoco se ha publicado información sobre los datos de entrenamiento: no consta el número de tokens, la composición del dataset, si se emplearon datos sintéticos de redes o telemetría real, ni si hubo fases de RLHF, DPO o ajuste supervisado adicional. No se documentan innovaciones técnicas más allá del propio proceso de fine-tuning con LoRA orientado a tareas de NetOps y uso de herramientas.

## Capacidades

- Generación de texto conversacional orientada a operaciones de red.
- Uso de herramientas (tool calling / function calling), según indican las etiquetas del repositorio ("tool-use", "agent").
- Razonamiento multi-paso para diagnóstico y troubleshooting de red (etiqueta "troubleshooting").
- Capacidad de agente dentro de pipelines con invocación de herramientas.
- Idioma: inglés.
- Capacidades de visión, audio o modo thinking: no disponibles en la información publicada.

## Casos de uso

- Automatización de diagnóstico de incidencias de red: el modelo actúa como agente que consulta herramientas (comandos de diagnóstico, APIs de equipos, inventario) y encadena pasos para identificar la causa raíz de fallos, aprovechando su afinado específico en troubleshooting.
- Asistente de configuración de equipos: puede generar y revisar configuraciones de routers y switches invocando herramientas de validación, reduciendo errores humanos en cambios de producción.
- Integración en sistemas de ticketing: clasificación y enriquecimiento de incidencias de red, sugiriendo acciones concretas al operador a partir de la información recogida mediante tool calling.
- Agente para monitorización proactiva: conexión a APIs de telemetría o sistemas de monitorización para detectar anomalías y proponer mitigaciones, gracias a la capacidad de encadenar llamadas a herramientas.
- Soporte a ingenieros de red en entornos de laboratorio: asistencia interactiva para reproducir y depurar fallos en topologías simuladas, con el modelo como copiloto dentro de un framework de agentes.
- Análisis de logs y salidas de comandos: resumen y correlación de salidas de dispositivos de red para acelerar la resolución de incidentes por parte de operadores de nivel 1 y 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA añade una sobrecarga mínima: los requisitos vienen determinados casi por completo por el modelo base Qwen/Qwen3.5-4B.
- VRAM estimada para inferencia en el modelo base: aproximadamente 8-9 GB en FP16/BF16 y alrededor de 2,5-3 GB en cuantización de 4 bits (estimación orientativa; no publicada por el autor).
- GPUs recomendadas: apto para GPUs de consumo como RTX 3090, RTX 4090 o RTX 4070 Ti en cuantización 4 bits o 8 bits; para FP16 se recomienda una GPU con al menos 12-16 GB de VRAM (RTX 4080/4090, A10, L4).
- Cabe en GPU de consumo: sí, especialmente en cuantizaciones de 4 y 8 bits.
- Opciones de despliegue: al tratarse de un adaptador PEFT, se carga con la librería PEFT sobre transformers; puede servirse con vLLM o TGI si la versión del modelo base es compatible, y con llama.cpp u Ollama si se fusiona el adaptador y se convierte el modelo a GGUF.
- Latencia y throughput estimados: no disponibles en la información publicada.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA de 4B orientados a NetOps).

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en la página de Hugging Face antes de descargar el modelo.
- Requiere el modelo base Qwen/Qwen3.5-4B para funcionar; el repositorio solo contiene el adaptador.
- Sin documentación sobre datos de entrenamiento, lo que impide evaluar la cobertura de dominios de red cubiertos y posibles sesgos.
- Riesgo de alucinación en configuraciones o comandos sugeridos: no hay información sobre validaciones o datos de evaluacion.
- Idioma limitado al inglés: el rendimiento en otras lenguas no está documentado.
- No hay benchmarks publicados, por lo que no se puede verificar su rendimiento frente a alternativas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-4B, que puede tener términos adicionales propios.
- En producción, cualquier acción de configuración de red sugerida por el modelo debe pasar por validación humana o herramientas de verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScogoAI/Nalanda-NetOps-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
