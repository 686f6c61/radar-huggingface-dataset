# patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.1500.5210

## Resumen

alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.1500.5210 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una instantánea intermedia de un proceso de entrenamiento experimental: concretamente, los pesos correspondientes al paso 1.500 de un calendario total de 5.210 pasos, dentro de una ejecución identificada como `srralfmemo`, brazo `SRmemo`, en la rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience.

El nombre del checkpoint sugiere un entrenamiento orientado a tareas de tipo ALFWorld (entorno de agentes basado en texto para manipulación doméstica) con batch size 16 y alguna variante de aprendizaje por refuerzo o auto-refuerzo (ILSR), pero la model card no aporta detalles sobre el dataset, la metodología ni los hiperparámetros más allá de la ruta de reanudación. El repositorio contiene únicamente los pesos (12,9 GB en safetensors) y una carpeta `resume/` con la configuración exacta, hashes del dataset y el commit de git; el estado del optimizador no se publica.

Por su naturaleza de checkpoint intermedio de investigación, el modelo es relevante para quienes quieran reproducir o inspeccionar ese experimento concreto, no como modelo de producción. Hereda la arquitectura y licencia de Llama 3.2 3B Instruct, con 3.212.749.824 parámetros, y no cuenta con descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), según modelo base |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base meta-llama/Llama-3.2-3B-Instruct: un transformer decoder-only con normalización RMSNorm, activación SwiGLU, RoPE para posiciones y atención causal estándar (no se dispone de confirmación de innovaciones adicionales en este checkpoint). El proceso de ajuste fino parte de ese modelo instruct y se ejecuta durante 5.210 pasos con batch size 16, de los cuales este repositorio contiene los pesos del paso 1.500; es decir, aproximadamente el 29 % del calendario previsto.

La model card no detalla la composición del dataset, el número de tokens de entrenamiento, ni si se emplearon técnicas de RLHF, DPO o aprendizaje por refuerzo con recompensas. El nombre del experimento (`SRmemo`, `ILSR`, `alfworld`) apunta a un entrenamiento sobre tareas de agente en ALFWorld con alguna forma de memoria o auto-refuerzo, pero no se aportan métricas ni descripción metodológica. La carpeta `resume/` del repositorio contiene la configuración exacta, hashes del dataset y el commit de git, lo que permite reproducir el entrenamiento, pero esa información no se incluye en la model card.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama-3.2-3B-Instruct.
- Ajuste orientado, por el nombre del experimento, a tareas de agente en entornos tipo ALFWorld (manipulación de objetos mediante comandos en lenguaje natural).
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el modelo base lo soporta, pero el ajuste fino puede haber alterado ese comportamiento.
- Soporte de agentes y razonamiento multi-paso: presumiblemente reforzado por el entrenamiento, aunque no hay evidencia publicada en la información disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible; el modelo base es solo texto.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite retomar el entrenamiento desde el paso 1.500 usando la carpeta `resume/`, útil para estudiar la evolución del aprendizaje en tareas ALFWorld.
- Evaluación de agentes en entornos textuales: se puede desplegar para medir el rendimiento en tareas de manipulación doméstica simulada y comparar con el modelo base sin ajustar.
- Análisis de divergencia respecto al modelo base: comparar las respuestas del checkpoint con las de Llama-3.2-3B-Instruct para estudiar qué comportamientos ha modificado el ajuste fino.
- Generación de trayectorias de agente para destilación o anotación: usar el modelo para producir secuencias de acciones en ALFWorld que luego se filtren y reutilicen en otros entrenamientos.
- Estudio de estabilidad de entrenamiento: al ser un checkpoint intermedio, sirve para analizar cómo evolucionan las capacidades a lo largo del calendario de 5.210 pasos.
- Prototipado interno de asistentes conversacionales de bajo coste: con 3B parámetros puede ejecutarse en hardware modesto, aunque su calidad en producción no está validada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y caché KV (en torno a 8-10 GB en la práctica para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 2-2,5 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 6 GB o más en cuantización de 4 bits (no se publican GGUF oficiales, habría que generarlos).
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp y Ollama (estos dos últimos requieren convertir los pesos safetensors a GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.1500.5210 | 3.212.749.824 | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128k tokens | llama3.2 | Hugging Face, ampliamente utilizado |
| meta-llama/Llama-3.2-1B-Instruct | 1.235.814.400 | 128k tokens | llama3.2 | Hugging Face, ampliamente utilizado |
| Qwen2.5-3B-Instruct | 3.085.938.688 | 32k tokens | Apache 2.0 | Hugging Face, ampliamente utilizado |

No se dispone de datos de rendimiento comparativo para el checkpoint objeto de esta ficha, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.500 de 5.210), no un modelo final; su calidad puede ser inferior a la del modelo base en tareas generales.
- No se han publicado evaluaciones, benchmarks ni descripción del dataset de entrenamiento, lo que impide validar su comportamiento.
- Riesgo de alucinación y de degradación del rendimiento conversacional por el ajuste fino sobre un dominio específico (ALFWorld).
- Idiomas soportados no documentados; se desconoce si el ajuste fino ha reducido el multilingüismo del modelo base.
- Licencia llama3.2: uso comercial permitido bajo los términos de la licencia de Meta, con obligaciones de atribución y restricciones (por ejemplo, la cláusula de "Built with Llama" y límites de usuarios mensuales para ciertos usos). Conviene revisar el texto completo antes de desplegarlo.
- El estado del optimizador no se publica, por lo que la reanudación exacta del entrenamiento requiere reconstruirlo desde la configuración de `resume/`.
- Sin descargas ni validación comunitaria: no hay evidencia de que el modelo funcione correctamente fuera del entorno de entrenamiento del autor.
- No se proporcionan cuantizaciones oficiales; cualquier GGUF o versión cuantizada sería de terceros y no validada.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.1500.5210
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
