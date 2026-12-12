# spereima/ucu-hw4-code-distilled-lora

## Resumen

El modelo `spereima/ucu-hw4-code-distilled-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, un modelo de 4 mil millones de parametros especializado en ucraniano y derivado de la familia Gemma 3. El adaptador lo publica el usuario spereima en el contexto de un trabajo academico (UCU AI HW4) y su objetivo declarado es mejorar el rendimiento en tareas de matematicas y generacion de codigo, con enfasis en el idioma ucraniano.

La propuesta tecnica consiste en un entrenamiento QLoRA en dos fases: una primera etapa con soluciones de texto verificadas de Qwen y una segunda etapa de destilacion con 272 programas Python generados por Qwen3-4B y validados mediante ejecucion restringida y comparacion canonica exacta. El adaptador mantiene el rango 16 del LoRA existente y anade una epoca adicional con tasa de aprendizaje 5e-5 y tamano de lote efectivo 16 sobre cuantizacion NF4.

Es relevante como ejemplo de destilacion de codigo sobre un modelo pequeno multilingue, con una metrica de validacion reportada del 81,0458 % sobre un conjunto fijo de 306 ejemplos. No obstante, el repositorio es de caracter experimental, sin licencia declarada ni pipeline definido, y con un tamano de 0,2 GB correspondiente unicamente a los pesos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (base Gemma 3 4B IT) |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | Entrenado con NF4 (QLoRA); pesos del adaptador en safetensors |
| Idiomas soportados | Ucraniano (tag declarado); resto no disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, un transformer decoder-only de 4B parametros afinado para instrucciones en ucraniano. El entrenamiento es un QLoRA con cuantizacion NF4 del modelo base y un LoRA de rango 16 preexistente, que se continua en una segunda fase sin reinicializar. La segunda etapa parte de soluciones de texto verificadas de Qwen para, a continuacion, incorporar 272 programas Python generados por Qwen3-4B y filtrados mediante ejecucion restringida y coincidencia canonica exacta; solo se usan datos de la particion de entrenamiento, sin respuestas de validacion ni de test.

Los hiperparametros declarados son una epoca adicional, tasa de aprendizaje 5e-5 y tamano de lote efectivo 16. La validacion se realiza sobre un conjunto fijo de 306 ejemplos con generacion de codigo, reintento y mecanismo de fallback, alcanzando una precision del 81,0458 %. No se documentan la composicion completa del dataset, el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de codigo en Python orientada a problemas matematicos, entrenada con programas verificados por ejecucion.
- Razonamiento matematico basado en soluciones de texto verificadas de Qwen en la primera fase.
- Soporte del idioma ucraniano, heredado del modelo base MamayLM-Gemma-3-4B-IT.
- Generacion de texto y respuesta a instrucciones a traves del modelo base Gemma 3 4B IT.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte explicito de agentes o razonamiento multi-paso mas alla de la generacion de codigo.
- No se declaran capacidades de vision ni de audio para el adaptador.
- No se declara modo thinking ni etiquetas think.

## Casos de uso

- Resolucion de problemas matematicos en ucraniano: el adaptador refuerza la generacion de soluciones paso a paso sobre el modelo base, aprovechando los datos verificados de la primera fase de entrenamiento.
- Generacion de funciones Python para ejercicios academicos: el entrenamiento con programas validados por ejecucion lo hace adecuado para producir codigo ejecutable en entornos de evaluacion automatica.
- Tutoria educativa automatizada: puede integrarse en plataformas de aprendizaje que necesiten explicar y resolver ejercicios de matematicas con codigo asociado, en un contexto de bajo coste por el tamano del modelo base.
- Prototipado de pipelines de evaluacion de codigo: sirve como generador de candidatos en sistemas con reintento y fallback, replicando el esquema de validacion usado en su entrenamiento.
- Investigacion en destilacion de modelos: util como referencia reproducible de destilacion de codigo desde Qwen3-4B hacia un modelo base de 4B en un idioma de recursos limitados como el ucraniano.
- Experimentacion con PEFT y QLoRA: el adaptador en safetensors se puede cargar sobre el modelo base con la libreria PEFT para pruebas de ajuste incremental con recursos limitados.
- Traduccion tecnica asistida en ucraniano: el modelo base aporta competencia linguistica que el adaptador complementa con terminologia de programacion y matematicas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Precision de validacion (generacion de codigo con reintento y fallback) | 81,0458 % | 306 ejemplos fijos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un coste minimo sobre el modelo base de 4B; en cuantizacion de 4 bits se situa en torno a 3-4 GB, en FP16 en torno a 8-9 GB (estimacion orientativa, no declarada por el autor).
- GPU recomendadas: A100 o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 o RTX 3090 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits, y con 12-16 GB en precision media.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; el modelo base puede servirse con vLLM, TGI, llama.cpp u Ollama, aplicando el adaptador segun el soporte de cada herramienta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spereima/ucu-hw4-code-distilled-lora | Adaptador sobre 4B | No disponible | LoRA de matematicas y codigo en ucraniano | No disponible | Hugging Face |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | No disponible | Modelo base de instrucciones en ucraniano | No disponible | Hugging Face |
| Qwen3-4B | 4B | No disponible | Modelo generalista y de codigo | No disponible | Hugging Face |

La comparacion con alternativas de la misma categoria no esta disponible con datos de rendimiento verificables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no declara licencia, lo que impide confirmar si el uso comercial esta permitido; ademas, las condiciones del modelo base Gemma 3 pueden imponer restricciones adicionales.
- La metrica del 81,0458 % procede de un conjunto fijo de 306 ejemplos y de un pipeline con reintento y fallback, por lo que no es directamente comparable con benchmarks estandar.
- El entrenamiento se limita a la particion de entrenamiento y a 272 programas generados por Qwen3-4B; el riesgo de sobreajuste a ese dominio es alto.
- Riesgo de alucinacion inherente a los modelos de 4B, especialmente en problemas matematicos fuera de la distribucion de entrenamiento.
- El soporte linguistico declarado es el ucraniano; el rendimiento en castellano u otros idiomas no esta documentado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El adaptador requiere cargar el modelo base para su uso, lo que anade dependencia de un repositorio externo y de su disponibilidad.
- Proyecto de caracter academico y experimental, sin mantenimiento ni versionado declarados.

## Enlaces

- Hugging Face: https://huggingface.co/spereima/ucu-hw4-code-distilled-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo generador de datos de destilacion: https://huggingface.co/Qwen/Qwen3-4B
