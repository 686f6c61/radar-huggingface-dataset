# sinchanar673/RTL-Triage-AI-Qwen3.5-4B

## Resumen

RTL-Triage AI es un adaptador LoRA experimental sobre un modelo base Qwen3.5 de 4.000 millones de parámetros, publicado por el usuario sinchanar673 en Hugging Face. Su propósito es especializar al modelo en la clasificación y el diagnóstico de logs de compilación y elaboración de Verilog y SystemVerilog: identifica el primer bloqueo accionable, cita la evidencia del log, explica la causa probable y propone una siguiente acción de diagnóstico segura en formato JSON estructurado.

El repositorio contiene únicamente los pesos del adaptador (`adapter_model.safetensors` y `adapter_config.json`), no una copia autónoma del modelo base, que es necesario para ejecutar inferencia. El entrenamiento se realizó mediante supervisión fina (SFT) sobre 1.728 filas sintéticas de logs y diagnósticos de RTL, con rango LoRA 32, alpha 64, 3 épocas y tasa de aprendizaje 5e-5.

Es relevante como ejemplo de especialización de bajo coste en un dominio técnico muy concreto (depuración de hardware) mediante PEFT, aunque su estado es claramente experimental: no hay benchmarks independientes, la licencia no está definida y la compatibilidad con el checkpoint público Qwen/Qwen3.5-4B no se ha validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5 4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA es de rango 32 sobre ese base (tamaño del repo: 0,2 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible (el autor indica que debe revisarse la licencia del modelo base antes de publicar) |
| Formato de pesos | safetensors (adaptador LoRA: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base Qwen3.5 de 4B, una arquitectura transformer densa. El adaptador LoRA tiene rango 32 y alpha 64, y se entrenó durante 3 épocas con tasa de aprendizaje 5e-5 mediante SFT en la plataforma Adaption AutoScientist. El identificador de modelo base exportado en `adapter_config.json` es `togethercomputer/Qwen3.5-4B`.

El conjunto de entrenamiento original son 1.620 ejemplos sintéticos de logs de compilación de RTL con sus diagnósticos; en Adaption se procesaron 1.728 filas (108 ejemplos adicionales). No se documenta el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es la especialización en salida JSON estructurada para triaje de errores de compilación, pero no se reportan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Clasificación del primer bloqueo accionable en logs de compilación y elaboración de Verilog/SystemVerilog.
- Extracción de evidencia del log (cita de mensajes del compilador).
- Explicación de la causa probable del error en lenguaje natural.
- Sugerencia de una siguiente acción de diagnóstico segura.
- Generación de salida en JSON estructurado.
- Procesamiento de texto en inglés (logs de herramientas de RTL).
- No dispone de visión, audio ni modo de razonamiento extendido documentado.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Triaje automático en pipelines de CI de RTL: integrar el adaptador en un job que, tras fallar la compilación con Verilator, Icarus Verilog o VCS, envíe el log al modelo para obtener un JSON con el bloqueo principal y la acción sugerida, reduciendo el tiempo de diagnóstico del desarrollador.
- Asistencia en entornos de desarrollo de hardware: un plugin de editor que, al detectar un error de elaboración, consulte al modelo y muestre la causa probable junto con la línea del log citada.
- Clasificación y agrupación de fallos recurrentes: usar la salida estructurada para etiquetar errores en una base de datos de incidencias y priorizar los más frecuentes en un proyecto.
- Formación de ingenieros junior: el modelo actúa como primer nivel de explicación de mensajes de compilador poco legibles, citando la evidencia del log antes de proponer cambios.
- Pre-filtrado en revisiones de código de RTL: en un flujo de pull request, analizar logs de síntesis o simulación fallidos y generar un resumen accionable para el revisor.
- Investigación sobre especialización PEFT en dominios técnicos: servir como punto de partida reproducible para estudiar cómo un adaptador de rango 32 sobre un base de 4B mejora el triaje de logs frente al modelo sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El panel de Adaption mostró una métrica de "Gain: 52.5%", pero el autor aclara explícitamente que su definición y conjunto de evaluación no están verificados de forma independiente y que no debe interpretarse como una mejora de precisión del 52,5%. Queda pendiente una evaluación held-out comparando el base y el modelo ajustado sobre logs reales de compilador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; para un modelo base de 4B en precisión completa se requiere aproximadamente 8-10 GB, y en cuantización de 4 bits del orden de 3-4 GB, pero estos valores no están confirmados por el autor.
- GPU recomendadas: no disponibles en la documentación; por el tamaño del base (4B), cabría en GPUs consumer de gama alta como RTX 4090 o RTX 3090 en cuantización, pero no se ha validado.
- Cabe en GPU consumer: probablemente sí en cuantización de 4-8 bits, sin confirmación del autor.
- Opciones de despliegue: el adaptador es PEFT/LoRA, por lo que se carga con la librería `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de triaje de logs de RTL ni adaptadores LoRA equivalentes sobre Qwen3.5 4B.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere un modelo base compatible para funcionar.
- El `adapter_config.json` apunta a `togethercomputer/Qwen3.5-4B`, que puede no ser accesible públicamente; el checkpoint público `Qwen/Qwen3.5-4B` es un candidato, pero su compatibilidad no está validada.
- Los datos de entrenamiento son sintéticos (1.620-1.728 ejemplos); el rendimiento en toolchains nuevos, proyectos no vistos, fallos en cascada y logs de producción no está probado.
- Las salidas son hipótesis, no correcciones verificadas; deben revisarse contra los mensajes originales del compilador y el árbol de código antes de modificar nada.
- Entrenado solo para logs de texto; no soporta tareas de visión.
- Licencia no definida: el autor indica que debe revisarse la licencia del modelo base y elegir una licencia adecuada antes de publicar el repositorio; no se recomienda uso comercial sin aclarar este punto.
- Riesgo de alucinación en la causa probable y en la acción sugerida, dado el carácter sintético del entrenamiento y la ausencia de evaluación independiente.
- Solo inglés; no se documenta soporte multilingüe.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay ejemplos ejecutables publicados.

## Enlaces

- Hugging Face: https://huggingface.co/sinchanar673/RTL-Triage-AI-Qwen3.5-4B
