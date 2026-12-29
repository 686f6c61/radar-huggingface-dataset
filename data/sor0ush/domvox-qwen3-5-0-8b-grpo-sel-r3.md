# Sor0ush/domvox-qwen3.5-0.8b-grpo-sel-r3

## Resumen

domvox Qwen3.5-0.8B GRPO es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B publicado por el usuario Sor0ush. El modelo se entrenó para una tarea muy concreta: convertir en narración hablada natural el contenido de tablas HTML y de expresiones matemáticas en formatos KaTeX o MathML. El proyecto domvox lo presenta como un adaptador de lectura en voz alta (Read-Aloud) sensible a la estructura del documento.

La versión publicada del checkpoint es `grpo-sel-r3`, identificada como `epoch-1` en la rama principal. Se entrenó con SFT inicial seguido de GRPO aplicado mediante TRL sobre una selección lineal de 150 parámetros (probablemente capas de atención o proyecciones lineales), con recompensa balanceada entre dos métricas: una puntuación de claridad de la narración evaluada por un juez LLM (DeepSeek-V4.1-Flash calibrado) y una paridad numérica verificada de forma determinista.

Su relevancia práctica radica en que el modelo se distribuye en dos formatos pensados para distintos entornos: un modelo ONNX cuantizado en q4 de aproximadamente 667 MB que funciona íntegramente en navegador con Transformers.js v4 (WebGPU y WASM), y los pesos completos en BF16 `model.safetensors` de unos 1,75 GB compatibles con `transformers` y `vllm`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers (base Qwen3.5-0.8B, familia Qwen 3.5) |
| Parametros totales | 873.438.784 (metadatos del Hub; ~0,87 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (ONNX-OPT con grafo dividido); BF16 en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), ONNX (q4) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer pequeño de la familia Qwen 3.5 con aproximadamente 873 millones de parámetros, orientado a generación de texto y multimodalidad imagen-texto según los tags del repositorio. Sobre esta base se ha aplicado un pipeline de ajuste con SFT seguido de GRPO (Group Relative Policy Optimization) implementado con TRL. La configuración registrada en la model card es: `train=selective-linear(150)`, `lr=1.5e-6`, `beta=0.03`, `temp=0.8`, `G=8` (ocho rollouts por prompt) y 110 pasos completos en una época. La semilla fue 69892761.

La recompensa está compuesta por dos componentes: una métrica de claridad hablada (`spoken_clarity`) evaluada por un juez LLM calibrado (`DeepSeek-V4.1-Flash`) y una verificación determinista de paridad numérica (`numeric_parity`), que comprueba que los números presentes en las tablas y fórmulas originales aparecen en el texto narrado sin pérdida ni alteración. El conjunto de evaluación y reproducción es el dataset `Sor0ush/domvox-grpo-benchmark`. Según la propia model card, un entrenamiento previo (`grpo-sft-r1-stopped-s195`) se detuvo por límite de tiempo de 115 minutos aún en fase de mejora (`0.8814 -> 0.9091 -> 0.9268`, `kl=0.0273`).

## Capacidades

- Generación de texto orientada a narración en prosa de tablas HTML y expresiones matemáticas en KaTeX o MathML.
- Transformación de contenido tabular a discurso hablado inteligible, preservando los valores numéricos y su asociación con las cabeceras.
- Transformación de fórmulas matemáticas a texto legible para síntesis de voz.
- Generación conversacional de turnos cortos y autocontenidos.
- Ejecución íntegra en navegador mediante Transformers.js v4 con WebGPU o WASM.
- Compatibilidad con backend `text-generation` de `transformers` para despliegue en servidor.
- Soporte declarado en los tags de pipeline multimodal imagen-texto, aunque la tarea principal de este ajuste es texto-a-texto.
- Razonamiento en cadena con etiquetas think heredado del modelo base Qwen3.5, disponible según la versión base.

## Casos de uso

- Lectura accesible de documentos HTML en el navegador: el modelo convierte tablas y fórmulas de una página en prosa continua que puede pasarse a un motor de síntesis de voz. Es adecuado porque el ONNX q4 de 667 MB funciona en WebGPU o WASM sin infraestructura de servidor.
- Aplicaciones educativas de matemáticas: en plataformas que muestran ecuaciones en KaTeX o MathML, el modelo las verbaliza como "la derivada de equis al cuadrado es dos equis" o similar, permitiendo que estudiantes con discapacidad visual accedan al contenido.
- Asistentes de lectura de informes con tablas: para informes financieros o científicos en HTML, el modelo genera una narración secuencial de las tablas que mantiene paridad numérica verificada (requisito clave en contenido cuantitativo).
- Extensiones de navegador sin dependencias de servidor: el formato ONNX pensado para Transformers.js permite incluir lectura hablada en una extensión con un solo archivo de pesos de 667 MB y sin llamadas a APIs externas.
- Widgets web embebidos de bajo coste: la inferencia en cliente evita el coste por token de un LLM remoto para tareas repetitivas de verbalización de tablas y fórmulas.
- Preprocesado para pipelines de audio: el modelo puede integrarse en una cadena previa a un motor TTS donde el texto hablado se enriquece con la verbalización de tablas y fórmulas antes de sintetizarlo.
- Evaluación comparativa de técnicas de RL: por su tamaño compacto y su benchmark público definido (`domvox-grpo-benchmark`), sirve como caso de estudio reproducible para investigar GRPO en dominios de generación restringida.

## Benchmarks y rendimiento

Resultados del benchmark held-out T-19 (`n = 185`), juez calibrado `DeepSeek-V4.1-Flash`:

| Arm | spoken_clarity | numeric_parity | Ambas superadas | starter_holdout Judge |
|---|---:|---:|---:|---:|
| base_qwen3.5_0.8b | 18,38 % | 47,03 % | 16,22 % | 12,5 % |
| finetuned_onnx (baseline SFT) | 68,65 % | 89,73 % | 65,95 % | 37,5 % |
| grpo-sel-r3-ep1 (este modelo) | 63,78 % | 87,03 % | 61,08 % | 37,5 % |
| teacher_frontier (GLM-5.4) | 92,43 % | 99,46 % | 91,89 % | 81,2 % |

Observación: el punto de referencia SFT (`finetuned_onnx`) obtiene valores ligeramente superiores al checkpoint GRPO publicado en este benchmark concreto, aunque la model card lo presenta como línea base comparativa. El modelo base parte de valores muy bajos, reflejando que la tarea no está resuelta de partida.

No se han publicado resultados adicionales de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- ONNX q4 (667 MB): cabe en cualquier equipo con navegador moderno; ejecutable en WebGPU (sin necesidad de `shader-f16`) y también en CPU mediante WASM. Cabe con holgura en GPUs integradas e incluso móviles compatibles con WebGPU.
- BF16 safetensors (~1,75 GB de pesos): requiere al menos 4 GB de VRAM o memoria unificada para inferencia con contexto corto; 6-8 GB es lo recomendable en práctica.
- GPU recomendadas: T4, RTX 3060/4060, RTX 4090 dominan sobradamente el modelo; para cargas de producción en servidor, A100/H100 son excesivas pero válidas si se busca throughput máximo. Una RTX 4090 puede saturar la memoria con múltiples réplicas en `vllm`.
- Opciones de despliegue: `transformers` (Python), `vllm`, ONNX Runtime para navegador mediante Transformers.js v4. No se indica compatibilidad explícita con `llama.cpp`, Ollama o TGI, aunque al ser un modelo transformer estándar podría portarse a esos entornos.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por tamaño (0,87 mil millones de parámetros), se espera una latencia típica de unos pocos milisegundos por token en GPU moderna, pero no hay cifras oficiales publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| domvox Qwen3.5-0.8B GRPO | ~0,87 M | no disponible | Tabla y fórmula → prosa hablada | Apache 2.0 | Hub (safetensors + ONNX q4) |
| Qwen3.5-0.8B (base) | ~0,87 M | no disponible | Generación general texto / imagen-texto | Apache 2.0 | Hub oficial |
| Otros modelos de verbalización accesible | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparativa directa frente al base: el ajuste eleva `spoken_clarity` de 18,38 % a 63,78 %, `numeric_parity` de 47,03 % a 87,03 % y el porcentaje de superación conjunta de 16,22 % a 61,08 %, según el benchmark T-19. Frente al modelo teacher GLM-5.4 (referencia muy superior en tamaño), la brecha se concentra en `spoken_clarity` (63,78 % frente a 92,43 %). No se han identificado en la información disponible modelos directamente comparables publicados para la misma tarea.

## Limitaciones y advertencias

- El modelo es un ajuste exclusivamente orientado a verbalización de tablas y fórmulas. No se ha verificado su rendimiento en tareas generales de razonamiento, código o matemáticas complejas.
- El checkpoint GRPO publicado (63,78 % en `spoken_clarity`) obtiene un valor algo inferior a la línea base SFT (68,65 %) en el mismo benchmark. La model card no aclara si este resultado se debe a una degradación parcial o a una evaluación en régime de continuación.
- Idioma: no se especifican los idiomas cubiertos. El modelo base Qwen3.5 sí es multilingüe, pero el ajuste se ha documentado «Read-Aloud» sin desglose por idioma, por lo que el comportamiento fuera de inglés no está validado.
- Longitud de contexto: no especificada. Para documentos que excedan la ventana del modelo será necesario trocear la entrada.
- Riesgo de alucinación: aunque el componente `numeric_parity` reduce la introducción de cifras incorrectas, el modelo puede parafrasear de forma incompleta o simplificar significados matemáticos (por ejemplo, cambiar el orden de operaciones en una expresión).
- Licencia Apache 2.0 permite uso comercial sin regalías, pero conviene respetar los términos de uso originales de Qwen3.5-0.8B, que rige también el modelo base.
- No está indicada la cuantización GGUF, y las cifras de latencia y throughput no están publicadas; cualquier estimación de rendimiento en producción debe medirse in situ.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el modelo aún no ha sido validado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sor0ush/domvox-qwen3.5-0.8b-grpo-sel-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de benchmark: https://huggingface.co/datasets/Sor0ush/domvox-grpo-benchmark
- Librería Transformers.js (uso en navegador): https://github.com/huggingface/transformers.js
- Repositorio TRL (GRPO): https://github.com/huggingface/trl
