# shansoround/discrete-domains-query-bolt-first50

## Resumen

`shansoround/discrete-domains-query-bolt-first50` es un adaptador LoRA de investigación publicado por el usuario shansoround, construido sobre el modelo base `Qwen/Qwen3.5-9B`. Está entrenado para una tarea muy concreta: la generación de configuraciones de consulta en el dominio químico (chemical query configuration generation), a partir de trayectorias de ejemplo extraídas de las 50 primeras tareas del conjunto de evaluación de un benchmark denominado BOLT.

El adaptador se entrenó con 491 ejemplos procedentes de esas 50 tareas, con LoRA de rango 32, alpha 64 y dropout 0.05, durante 3 épocas y 93 pasos de optimizador, alcanzando una pérdida final de entrenamiento de 0,3392. El repositorio ocupa 0,3 GB e incluye los archivos del tokenizador y de la plantilla para reproducir el formato de prompt.

Su relevancia es metodológica más que de producto: el propio autor etiqueta el modelo como `benchmark-contaminated` y advierte explícitamente de que las 50 tareas usadas para el entrenamiento son tareas reservadas de evaluación del benchmark asociado, por lo que no deben reportarse como resultado de generalización. Se publica como artefacto de procedencia y desarrollo de método, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5; rango 32, alpha 64, dropout 0.05 |
| Parametros totales | No disponible (adaptador de 0,3 GB de repo sobre base Qwen3.5-9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (no relicencia el modelo base ni los datos del benchmark; aplican los términos de Qwen/Qwen3.5-9B) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de PEFT que se carga sobre los pesos congelados de `Qwen/Qwen3.5-9B` mediante `PeftModel.from_pretrained`. La configuración del adaptador es rango 32, alpha 64 y dropout 0.05, con inicialización desde el modelo base limpio (sin adaptador padre). El entrenamiento se realizó con tamaño de lote efectivo 16, durante 3 épocas y 93 pasos de optimizador, sobre 491 ejemplos de entrenamiento derivados de 50 tareas.

Los datos provienen de historiales completados de «stock-Qwen + FSBO» (lote 1) y de las diez mejores trayectorias BOLT; el dominio declarado es la generación de configuración de consultas químicas. El autor indica que los datos de entrenamiento y los diarios de ejecución no se incluyen en el repositorio, aunque se registra un SHA256 del manifiesto fuente en un sidecar de la release. La pérdida final de entrenamiento registrada es 0,33922685746864606. No se documenta RLHF, DPO ni innovaciones de decodificación; se trata de un SFT supervisado estándar sobre trayectorias.

## Capacidades

- Generación de configuraciones de consulta en el dominio químico, especialidad declarada del adaptador.
- Aprendizaje por imitación de trayectorias (SFT) de las diez mejores ejecuciones BOLT en las 50 tareas indicadas.
- Herencia de las capacidades generales del modelo base Qwen3.5-9B (generación de texto, razonamiento, código), aunque el adaptador no documenta evaluaciones de estas capacidades.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Reproducción de experimentos de SFT sobre trayectorias de benchmark: el adaptador permite reproducir exactamente el formato de prompt y la configuración LoRA (rango 32, alpha 64) usados en el entrenamiento, gracias a los archivos de tokenizador y plantilla incluidos.
- Estudio de contaminación de benchmarks: sirve como caso controlado para medir cuánto infla el rendimiento en las 50 tareas de evaluación cuando el modelo ha visto esas trayectorias durante el entrenamiento.
- Desarrollo de métodos de filtrado de trayectorias: el autor menciona un filtrado auditado de trayectorias (491 ejemplos tras filtrar), por lo que el adaptador es un punto de referencia para comparar pipelines de curación de datos.
- Generación de configuraciones de consulta químicas en entornos de investigación: puede usarse como punto de partida para prototipar la tarea de query configuration en dominios discretos, siempre que no se evalúe sobre las mismas 50 tareas.
- Comparación de estrategias de inicialización de adaptadores: al declarar inicialización desde el modelo base sin adaptador padre, permite contrastar con variantes encadenadas o con adaptadores padre.
- Auditoría de procedencia de artefactos: el SHA256 del adaptador y del manifiesto fuente permite verificar la cadena de custodia en revisiones de releases de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que no se reclama ninguna evaluación en conjunto reservado y que el rendimiento en las 50 tareas de entrenamiento no debe reportarse como generalización.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen3.5-9B (9B parámetros) y de la precisión elegida.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: carga mediante `peft` + `transformers` (`PeftModel.from_pretrained` sobre `Qwen/Qwen3.5-9B`, con `trust_remote_code=True`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shansoround/discrete-domains-query-bolt-first50 | Adaptador LoRA sobre Qwen3.5-9B (0,3 GB) | No disponible | No disponible (contaminado por diseño) | other | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-9B (modelo base) | 9B | No disponible | No disponible en la información | Términos de Qwen (no especificados aquí) | Hugging Face |
| Otros adaptadores LoRA de la misma familia BOLT (p. ej. variante «peptide», 500 ejemplos) | Adaptador LoRA | No disponible | No disponible | other | Mencionado en la model card, sin enlace |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Contaminación de benchmark declarada: las 50 tareas de entrenamiento son tareas reservadas de evaluación del benchmark asociado; cualquier métrica sobre ellas está sesgada y no es válida como test independiente.
- Es un adaptador, no un modelo completo: requiere descargar y cargar `Qwen/Qwen3.5-9B` y aplicar los términos de licencia del modelo base.
- La licencia `other` no relicencia el modelo base ni los datos subyacentes del benchmark; el uso comercial queda sujeto a los términos de Qwen y a las condiciones del benchmark.
- No se incluyen los datos de entrenamiento ni los diarios de ejecución en el repositorio, lo que limita la reproducibilidad completa del pipeline de datos.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto efectiva del adaptador.
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado ni evaluación publicada; no hay evidencia de uso en producción.
- El dominio de entrenamiento es muy estrecho (configuración de consultas químicas), por lo que el adaptador puede degradar capacidades generales del modelo base fuera de ese dominio.
- No se documentan requisitos de hardware ni rendimiento medido, por lo que no se recomienda su despliegue sin una evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/shansoround/discrete-domains-query-bolt-first50
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
