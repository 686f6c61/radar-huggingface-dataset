# shansoround/discrete-domains-peptide-bolt-first50

## Resumen

`shansoround/discrete-domains-peptide-bolt-first50` es un adaptador LoRA de investigación publicado por el usuario shansoround sobre el modelo base `Qwen/Qwen3.5-9B`. No es un modelo completo: el repositorio (0,3 GB) contiene únicamente los pesos del adaptador, los ficheros de tokenizador y plantilla necesarios para reproducir el formato de prompt de entrenamiento, pero no los pesos del modelo base.

El adaptador se ha entrenado para una tarea muy concreta: optimización de MIC (concentración mínima inhibitoria) de péptidos dentro de un flujo de trabajo denominado BOLT, utilizando las diez mejores trayectorias de las 50 primeras tareas del cohorte de evaluación del benchmark asociado. El propio autor etiqueta el artefacto como `benchmark-contaminated` y advierte explícitamente de que las 50 tareas usadas para el entrenamiento son tareas de evaluación reservadas, por lo que cualquier resultado sobre ellas no constituye una medida válida de generalización.

Su relevancia es metodológica y de procedencia (provenance), no de rendimiento: sirve para documentar cómo se construyó un adaptador contaminado y para desarrollar métodos de detección o mitigación de contaminación de benchmarks, no para desplegarse en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 9B según su nombre) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (el adaptador no relicencia el modelo base ni los datos del benchmark) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32, alpha 64 y dropout 0,05, inicializado sobre el modelo base `Qwen/Qwen3.5-9B` sin adaptador padre. El entrenamiento se realizó con 500 ejemplos (10 trayectorias por cada una de las 50 tareas), 5 épocas, 160 pasos de optimizador y un tamaño de lote efectivo de 16, alcanzando una pérdida final de entrenamiento de 1,101460449397564. El SHA256 del adaptador es `c3a7237b4d6e5f16686d20dabed322c318e07818a7fc3e8c515e54210773a63d`.

Las tareas de entrenamiento provienen de historiales completos de "stock-Qwen + FSBO" (batch 1) en el dominio de optimización de MIC de péptidos. La model card menciona también un dominio de consulta ("Query") con 491 ejemplos tras un filtrado auditado de trayectorias, aunque el adaptador publicado corresponde a la variante de péptidos. Los datos de entrenamiento y los diarios de ejecución no se incluyen en el repositorio; el manifiesto fuente se registra en un sidecar del paquete de release. No se documenta número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto condicionada al formato de prompt incluido en el repositorio (tokenizador y plantilla).
- Ejecución de la tarea específica de optimización de MIC de péptidos en el marco BOLT, para la que fue ajustado.
- No se documentan capacidades de razonamiento general, código, matemáticas, visión, tool calling, agentes, modo de pensamiento ni multilingüismo más allá de lo que herede del modelo base, que no se detalla en la información disponible.
- El adaptador está pensado para cargarse con PEFT sobre `Qwen/Qwen3.5-9B`; no funciona de forma autónoma.

## Casos de uso

- Investigación sobre contaminación de benchmarks: el adaptador permite reproducir un caso controlado de ajuste sobre tareas de evaluación reservadas y estudiar cómo detectar o cuantificar la contaminación en adaptadores publicados.
- Desarrollo de metodología de evaluación: sirve como ejemplo negativo para diseñar protocolos que separen tareas de entrenamiento y de test en benchmarks de optimización discreta.
- Auditoría de procedencia de artefactos: el SHA256 del adaptador y la descripción del pipeline de entrenamiento permiten verificar la cadena de custodia en estudios de reproducibilidad.
- Estudio de sobreajuste en dominios científicos: con 500 ejemplos y 5 épocas sobre 50 tareas, es un caso útil para analizar dinámicas de sobreajuste en tareas de optimización de péptidos.
- Docencia y formación: ejemplo práctico de cómo un adaptador LoRA puede contaminar un benchmark y por qué no deben reportarse métricas sobre las tareas de entrenamiento.
- Comparación de estrategias de ajuste: permite contrastar el ajuste con trayectorias top-10 frente a otras variantes (por ejemplo, la variante "Query" con 491 ejemplos) en el mismo marco BOLT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama ninguna evaluación held-out y que el rendimiento sobre las 50 tareas de entrenamiento no debe reportarse como generalización independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base `Qwen/Qwen3.5-9B` y de la cuantización elegida, datos no incluidos en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `peft` y `transformers` (según el ejemplo de la model card); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| discrete-domains-peptide-bolt-first50 | Adaptador LoRA sobre Qwen3.5-9B | No disponible | No reportado (contaminado) | other | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | No disponible en la información | No disponible en la información | Hugging Face |
| Variante "Query" del mismo autor (491 ejemplos) | Adaptador LoRA sobre Qwen3.5-9B | No disponible | No reportado | other | No disponible en la información |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (adaptadores LoRA para optimización de péptidos); se indica "no disponible".

## Limitaciones y advertencias

- Contaminación de benchmark declarada por el autor: las 50 tareas de entrenamiento son tareas de evaluación reservadas; no debe reportarse su rendimiento como generalización held-out.
- El repositorio contiene solo el adaptador, no los pesos del modelo base; es obligatorio descargar `Qwen/Qwen3.5-9B` y respetar su licencia y términos.
- La licencia `other` no relicencia el modelo base ni los datos subyacentes del benchmark; el uso comercial queda sujeto a los términos del modelo base y del benchmark.
- No se incluyen datos de entrenamiento ni diarios de ejecución en el repositorio, lo que limita la reproducibilidad completa.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto del adaptador.
- Es un artefacto de investigación para procedencia y desarrollo de métodos; no está pensado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/shansoround/discrete-domains-peptide-bolt-first50
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
