# ovi-distill/qwen2.5-distillation-students

## Resumen

`qwen2.5-distillation-students` es un repositorio de artefactos de investigación del proyecto ovi-distill, centrado en destilación on-policy de modelos de lenguaje (comparando OVI denso o directo frente a GKD y otras líneas base). No se trata de un modelo único, sino de un conjunto de ejecuciones de entrenamiento: cada subcarpeta `<grupo>__<celda>__s<semilla>` contiene los pesos finales del estudiante en formato Hugging Face, con la LoRA fusionada cuando se empleó LoRA, y una tarjeta `README.md` con su configuración.

Los estudiantes son variantes de Qwen2.5-Instruct (0,5B, 1,5B y 7B) destilados desde profesores Qwen2.5-Instruct de mayor tamaño (1,5B, 7B y 14B), con cuadrículas de tasas de aprendizaje, semillas 0-2 y conjuntos de datos GSM8K y MATH. El repositorio ocupa 1377,6 GB y se publica para permitir la reevaluación de los experimentos, no para uso en producción.

Es relevante ahora por su valor metodológico: ofrece pesos intermedios y finales de destilación con configuración reproducible, lo que permite auditar resultados de destilación on-policy. Fue creado el 16 de diciembre de 2026 y actualizado el 20 de diciembre de 2026; las ejecuciones `Q25S_*` se añadieron el 17 de diciembre de 2026 y se almacenan en bfloat16 bajo la licencia de investigación de su profesor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura de los modelos Qwen2.5-Instruct) |
| Parametros totales | Variable por ejecución: 0,5B, 1,5B o 7B (estudiantes); profesores de 1,5B, 7B o 14B |
| Parametros activos | No aplica (modelos densos, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; las ejecuciones `Q25S_*` se almacenan en bfloat16 |
| Idiomas soportados | No disponibles |
| Licencia | `other`: `apache-2.0-and-qwen-research` (ver `LICENSES.md`); las ejecuciones `Q25S_*` están bajo la Qwen Research License de su profesor |
| Formato de pesos | Safetensors en formato Hugging Face (`transformers`), con LoRA fusionada cuando se usó LoRA |

## Arquitectura y entrenamiento

Las arquitecturas subyacentes son las de la familia Qwen2.5-Instruct: transformers decoder-only densos de 0,5B, 1,5B y 7B parámetros como estudiantes, y de 1,5B, 7B y 14B como profesores. El foco del proyecto es el algoritmo de destilación on-policy: `ovi_direct` (OVI denso o directo) frente a GKD y GKD-RKL. Cada ejecución se nombra `<grupo>__<celda>__s<semilla>` y almacena los pesos finales del estudiante junto con una tarjeta de configuración.

La matriz experimental cubre grupos `JwithDirect` (estudiantes de 0,5B y 1,5B con profesor de 7B, tasas de 1e-6, 3e-6 y 3e-7, con y sin `replay4`, semillas 0-2) y `SizeDirect` / `SizeDirect7B` (7B con profesor de 14B sobre GSM8K y MATH, tasas de 1e-4 a 3e-6, semillas 0-2). Las ejecuciones `Q25S_*` entrenan Qwen2.5-1.5B-Instruct desde Qwen2.5-3B-Instruct en GSM8K con ajuste fino completo (GKD, GKD-RKL y OVI denso, cuadrícula de tasas con semilla 0 y semillas 1-2 a las tasas seleccionadas). No se detallan en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto y razonamiento heredados de los modelos base Qwen2.5-Instruct.
- Resolución de problemas matemáticos: las ejecuciones se entrenan y evalúan sobre GSM8K y MATH.
- Soporte de destilación como artefacto de investigación: los pesos permiten reevaluar algoritmos on-policy.
- Carga directa con `AutoModelForCausalLM.from_pretrained` indicando `subfolder="<run>"`.
- Compatibilidad de endpoints declarada en las etiquetas del repositorio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Reevaluación de algoritmos de destilación: cargar cada subcarpeta `<run>` y repetir las evaluaciones sobre GSM8K y MATH para verificar los resultados publicados.
- Investigación en destilación on-policy: comparar `ovi_direct` con GKD y GKD-RKL usando los mismos profesores y estudiantes.
- Estudios de sensibilidad a la tasa de aprendizaje: las cuadrículas de `lr` por celda permiten analizar la estabilidad del entrenamiento.
- Análisis de reproducibilidad: las semillas 0, 1 y 2 en los grupos `main` permiten medir la varianza entre ejecuciones.
- Estudio del efecto `replay4`: las ejecuciones con y sin `replay4` permiten aislar el impacto de esa componente.
- Referencia para ajuste fino de modelos pequeños: los pares 0,5B <- 7B y 1,5B <- 7B sirven como puntos de partida para comparar con métodos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las tarjetas individuales `<run>/README.md` pueden contener la configuración de cada ejecución, pero no se proporcionan métricas en la información suministrada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para un modelo de 0,5B en bfloat16, 3 GB para 1,5B y 15 GB para 7B (estimación orientativa; no confirmada en la información proporcionada).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente los estudiantes de 0,5B y 1,5B sí; el de 7B requiere cuantización o GPU de gama alta (estimación orientativa).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained` usando el parámetro `subfolder`; el repositorio declara compatibilidad con endpoints. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están confirmadas.
- Latencia y throughput: no disponibles.
- Nota de almacenamiento: el repositorio completo ocupa 1377,6 GB; conviene descargar solo la subcarpeta necesaria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ovi-distill/qwen2.5-distillation-students (0,5B) | 0,5B | No disponible | No disponible | apache-2.0-and-qwen-research | Hugging Face (subcarpeta) |
| Qwen2.5-0.5B-Instruct | 0,5B | No disponible | No disponible en la información | Qwen (no detallada aquí) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | No disponible | No disponible en la información | Qwen (no detallada aquí) | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | No disponible | No disponible en la información | Qwen (no detallada aquí) | Hugging Face |

Los estudiantes destilados son variantes afinadas de los modelos base con el mismo tamaño; no se dispone de métricas comparativas en la información proporcionada.

## Limitaciones y advertencias

- Artefactos de investigación: la model card indica explícitamente que no están ajustados para ningún uso.
- Licencia mixta `apache-2.0-and-qwen-research`: revisar `LICENSES.md`; las ejecuciones `Q25S_*` quedan bajo la Qwen Research License de su profesor, con posibles restricciones de uso comercial.
- Repositorio muy grande (1377,6 GB): descargar solo la subcarpeta necesaria con `subfolder`.
- Idiomas soportados: no disponibles; no asumir cobertura multilingüe más allá de la de los modelos base.
- Sesgos, riesgo de alucinación y degradación fuera de dominio: no cuantificados en la información proporcionada; los estudiantes pueden haber perdido capacidades generales durante la destilación.
- Longitud de contexto y cuantizaciones probadas: no disponibles; las ejecuciones `Q25S_*` están en bfloat16.
- No usar en producción sin evaluación propia y verificación de la licencia aplicable a cada subcarpeta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ovi-distill/qwen2.5-distillation-students
- Licencias del repositorio: https://huggingface.co/ovi-distill/qwen2.5-distillation-students/blob/main/LICENSES.md
- Repositorios anteriores de ejecuciones `JwithDirect_*` y `SizeDirect_*`: `ovi-distill/<run>` (según la model card; no se proporcionan enlaces directos)
