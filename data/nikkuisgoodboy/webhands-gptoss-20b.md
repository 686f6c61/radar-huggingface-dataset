# nikkuisgoodboy/webhands-gptoss-20b

## Resumen

WebHands es un ajuste fino supervisado del modelo abierto de OpenAI gpt-oss-20b, especializado en la ejecución de tareas de navegador web en modo texto. Lo desarrolla el usuario nikkuisgoodboy dentro del proyecto Halo, y su propósito es convertir un modelo conversacional generalista en un agente capaz de operar un navegador paso a paso: recibe un objetivo, el historial de acciones previas y el árbol de accesibilidad de la página actual, y en cada turno elige una única acción (clicar un control, rellenar un campo, enviar una respuesta final, etc.). El modelo base es un transformer MoE de 20.000 millones de parámetros totales con aproximadamente 3.600 millones activos, y sobre él se aplica un LoRA de rango 32 fusionado en los pesos finales.

La relevancia de esta ficha es doble. Por un lado, demuestra que un ajuste fino con datos de alta calidad y un entrenamiento relativamente corto (unos 380 pasos, aproximadamente una época) puede mejorar de forma muy notable el rendimiento en tareas de agente web: la tasa de finalización en tareas simuladas de práctica sube del 60,27 % al 86,30 %, y el éxito en el siguiente paso de Mind2Web se duplica en varios escenarios. Por otro, el modelo documenta con transparencia sus límites: no generaliza a flujos de trabajo completamente nuevos (0 de 160 episodios en el test CareBook/MedMart), degrada ligeramente los benchmarks generales y aumenta la tasa de errores de entorno en MiniWoB++.

Se distribuye bajo licencia Apache 2.0, con pesos safetensors en formato transformers, y está pensado exclusivamente para investigación en tareas de navegador en inglés. No es un modelo de propósito general ni un sustituto del modelo base para conversación, código o matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (gpt-oss-20b), ajuste fino LoRA fusionado |
| Parametros totales | 20.000 millones (modelo base gpt-oss-20b) |
| Parametros activos | aproximadamente 3.600 millones (MoE, dato del modelo base; no verificado en esta ficha) |
| Longitud de contexto | 8.192 tokens (límite de entrenamiento documentado) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones publicadas; el modelo base admite MXFP4 y otras) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nueve shards fusionados en la raíz del repo; directorio `adapter` con el adaptador nativo) |

## Arquitectura y entrenamiento

El modelo parte de OpenAI gpt-oss-20b, un transformer con mezcla de expertos (MoE) que activa una fracción reducida de sus 20.000 millones de parámetros por token. Sobre esa base se aplica un LoRA de rango 32 y alpha 64 sobre las proyecciones de atención y de expertos agrupados, manteniendo congelado el router, con atención flex y sinks de atención preentrenados activos. El entrenamiento se realizó en una sola GPU H200, con acumulación de gradiente 32, tasa de aprendizaje máxima de 0,0001 con decaimiento coseno y un límite de 8.192 tokens por muestra. El checkpoint seleccionado es el paso 380, aproximadamente una época.

Los datos de entrenamiento consisten en 11.254 pasos de navegador verificados por un juez automático, que cubren 295 sitios web, más 892 ejemplos de habilidades generales para preservar capacidades del modelo base. El dataset está publicado como `nikkuisgoodboy/webhands-phase1`. La innovación principal no está en la arquitectura sino en el formato de interacción: el modelo recibe el árbol de accesibilidad de la página y emite llamadas a un conjunto de 15 herramientas de navegador, con un parser específico (`gpt_oss_text`) y un parser de razonamiento (`openai_gptoss`) para vLLM. El prompt de sistema y los esquemas de herramientas están publicados en el repositorio de Halo.

## Capacidades

- Generación de acciones de navegador en formato de llamada a herramienta: clic, relleno de campos, navegación, envío de respuesta final y otras acciones del conjunto de 15 herramientas.
- Razonamiento multi-paso sobre el historial de acciones y el árbol de accesibilidad de la página actual.
- Tool calling estructurado, con parser dedicado para vLLM (`--tool-call-parser gpt_oss_text`).
- Modo de razonamiento (etiquetas think) heredado del modelo base, con parser de razonamiento específico.
- Comprensión de árboles de accesibilidad web en texto, sin visión: no procesa capturas de pantalla ni DOM crudo, solo la representación accesible.
- Capacidades generales residuales del modelo base (GSM8K 95,33 %, MMLU-Pro 70,40 %), aunque ligeramente degradadas respecto al original.
- Multilingüe: no, solo inglés.

## Casos de uso

- Automatización de tareas web repetitivas en investigación: el modelo puede rellenar formularios, navegar entre páginas y completar flujos simulados de práctica con una tasa del 86,30 %, lo que lo hace útil para estudiar agentes web en entornos controlados.
- Evaluación de agentes de navegador: sirve como referencia entrenada para comparar con el modelo base en benchmarks como Mind2Web o MiniWoB++, con métricas publicadas por semilla.
- Integración en un harness de navegador propio: el autor documenta cómo servir el modelo con vLLM y conectar las 15 herramientas a un navegador real, de modo que el harness ejecuta cada acción y devuelve la siguiente observación.
- Investigación sobre generalización de agentes: el modelo permite estudiar por qué mejora en tareas vistas y falla en flujos nuevos (0 de 160 episodios en CareBook/MedMart), un caso de estudio útil sobre sobreajuste a plantillas.
- Reproducción de experimentos de ajuste fino: el recipe de entrenamiento, el dataset y los pesos evaluados están publicados, lo que facilita replicar el pipeline LoRA sobre gpt-oss-20b en una sola H200.
- Análisis de robustez de tool calling: la métrica de "ninguna acción válida tras reintento" baja de 0,53 a 0,05, lo que lo hace adecuado para estudiar la fiabilidad de la salida estructurada en agentes.
- Demostraciones y visores de replay: los 73 replays grabados permiten inspeccionar el comportamiento del modelo en tareas concretas sin desplegarlo.

## Benchmarks y rendimiento

Datos publicados por el autor, promediados sobre las semillas 0, 1 y 2, en una única tarea de H200:

| Métrica | Base | WebHands (paso 380) |
|---|---:|---:|
| Finalización en tareas de práctica simuladas (73 tareas) | 60,27 | 86,30 |
| Tareas de práctica retenidas (12 tareas, dos flujos) | 44,47 | 94,47 |
| Mind2Web siguiente paso, cross-task | 16,00 | 35,67 |
| Mind2Web siguiente paso, cross-website | 15,67 | 30,37 |
| Mind2Web siguiente paso, cross-domain | 22,23 | 42,03 |
| Finalización en MiniWoB++ | 34,57 | 34,77 |
| Ninguna acción válida tras reintento (menor es mejor) | 0,53 | 0,05 |
| Errores de entorno de MiniWoB++ por paso de política (menor es mejor) | 5,37 | 13,93 |
| Precisión en GSM8K test | 96,00 | 95,33 |
| Precisión en MMLU-Pro test | 71,47 | 70,40 |

En el test original CareBook y MedMart, el paso 380 completó 0 de 160 episodios en 80 tareas y dos semillas; en 89 episodios superó todas las comprobaciones excepto el informe final. En un test de solo lectura sobre tres sitios públicos completó 25 de 30 tareas frente a 24 de 30 del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo pesa 42,7 GB en safetensors, lo que orienta a un despliegue en GPU de 80 GB para precisión completa. El modelo base gpt-oss-20b admite cuantización MXFP4, pero el autor no publica versiones cuantizadas de este ajuste.
- GPU recomendadas: H200 (usada en la evaluación oficial), A100 80 GB y H100 80 GB para el checkpoint completo.
- Cabe en GPU de consumo: no disponible; no se documenta una variante GGUF ni cuantizada que quepa en 24 GB.
- Opciones de despliegue: vLLM con plantilla de chat `gpt-oss-harmony.jinja`, `--enable-auto-tool-choice`, parser de herramientas `gpt_oss_text` y parser de razonamiento `openai_gptoss`. También es compatible con transformers (pipeline text-generation). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación se ejecutó en una sola tarea de H200 con tres semillas, sin cifras de latencia por acción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WebHands (este) | 20.000 M (MoE, ~3.600 M activos) | 8.192 | Agente web texto con tool calling | Apache 2.0 | Hugging Face, 160 descargas |
| OpenAI gpt-oss-20b (base) | 20.000 M (MoE, ~3.600 M activos) | 128.000 (modelo base) | Generalista con tool calling | Apache 2.0 | Hugging Face, ampliamente usado |
| Agentes web comerciales (p. ej. servicios propietarios de computer use) | no disponible | no disponible | Agente web con visión y DOM | Propietaria | API de pago |

La comparación más directa es con su propio modelo base: WebHands mejora sustancialmente en tareas de navegador vistas y en Mind2Web, pero pierde ligeramente en GSM8K y MMLU-Pro y no generaliza a flujos nuevos. No se dispone de comparación con otros ajustes finos de agente web de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo no está entrenado ni evaluado en otros idiomas.
- Entrada exclusivamente textual: depende del árbol de accesibilidad; no procesa visión ni capturas de pantalla.
- No generaliza a flujos de trabajo nuevos: 0 de 160 episodios en el test CareBook/MedMart, aunque en 89 de ellos superó todas las comprobaciones salvo el informe final.
- Degradación de capacidades generales: GSM8K baja de 96,00 a 95,33 y MMLU-Pro de 71,47 a 70,40; no debe usarse como modelo generalista.
- Aumento de errores de entorno en MiniWoB++: de 5,37 a 13,93 por paso de política, lo que puede requerir manejo robusto de fallos en el harness.
- Riesgo de alucinación en la selección de acciones: aunque la tasa de acciones inválidas baja a 0,05, el modelo puede emitir acciones plausibles pero incorrectas sobre páginas no vistas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es un checkpoint de investigación sin garantías de comportamiento en producción.
- Contexto limitado a 8.192 tokens: páginas con árboles de accesibilidad muy grandes pueden truncarse.
- Metadatos de entrenamiento: la revisión evaluada contiene metadatos de trainer anteriores; el autor advierte de esta discrepancia.
- Sin cuantizaciones publicadas: el despliegue en hardware de consumo no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikkuisgoodboy/webhands-gptoss-20b
- Pesos evaluados (revisión b7241c0): https://huggingface.co/nikkuisgoodboy/webhands-gptoss-20b/tree/b7241c08426c0953e532ac9facaec6a2010fd50d
- Adaptador nativo: https://huggingface.co/nikkuisgoodboy/webhands-gptoss-20b/tree/main/adapter
- Dataset de entrenamiento: https://huggingface.co/datasets/nikkuisgoodboy/webhands-phase1
- Writeup de investigación: https://research-replay-atlas.lovable.app/
- Visor de 73 replays: https://nikkuisgoodboy-webhands-report.static.hf.space/#replay
- Código y evaluación (Halo): https://github.com/imthegoodboy/halo/tree/work/competition/webhands
- Prompt y esquemas de herramientas: https://github.com/imthegoodboy/halo/blob/work/competition/webhands/webhands/webfmt.py
- Recipe de entrenamiento: https://github.com/imthegoodboy/halo/blob/work/competition/webhands/configs/gptoss-20b-webhands-lora.yaml
- Evidencia por semilla: https://github.com/imthegoodboy/halo/blob/work/competition/webhands/phase1-same-job-evidence.json
