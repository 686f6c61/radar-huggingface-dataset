# Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4 es una cuantización en punto flotante de bloques (BFP4, formato `bfloat4_b`) del modelo HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, a su vez un fine-tuning sin censura del Qwen3.6-35B-A3B de Qwen. El resultado está orientado específicamente al ecosistema Tenstorrent (Tensix, tt-metal, ttnn), por lo que la inferencia está pensada para aceleradores Tenstorrent más que para GPU convencionales.

El modelo es de tipo MoE (`qwen3_5_moe` en transformers) con nomenclatura 35B-A3B, es decir, unos 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token según la convención del nombre (dato no verificado en la model card). El repositorio ocupa 69,3 GB en safetensors y la licencia declarada es Apache 2.0, lo que facilita su uso comercial, aunque el acceso está restringido (gated) en Hugging Face y requiere aceptar condiciones.

Su relevancia es doble: por un lado, demuestra la cuantización de bloques a 4 bits para hardware Tenstorrent; por otro, es un ejemplo de modelo "uncensored" derivado de una familia Qwen, de interés para quien necesite menos rechazos en generación de texto, asumiendo los riesgos asociados. El pipeline declarado es `text-generation`, pero el tag `image-text-to-text` sugiere soporte multimodal en el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `qwen3_5_moe`, transformers, cuantización en bloque BFP4 (`bfloat4_b`) para Tensix/tt-metal/ttnn |
| Parametros totales | 35B (por nomenclatura del nombre; no verificado) |
| Parametros activos | 3B (por nomenclatura del nombre; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point a 4 bits (BFP4, `bfloat4_b`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 69,3 GB; pesos cuantizados BFP4) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer con mezcla de expertos (MoE) identificado como `qwen3_5_moe`. Sobre el checkpoint original Qwen/Qwen3.6-35B-A3B se aplicó primero un fine-tuning sin censura (HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive) y después una cuantización en punto flotante de bloques a 4 bits realizada por Xylolabs para el stack Tensix (tt-metal/ttnn), que usa el formato `bfloat4_b`. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en ninguna de las etapas; la model card no está disponible en la información proporcionada.

La innovación técnica más destacable es precisamente el formato de cuantización: en lugar de cuantizar tensor a tensor, se emplean bloques con una escala compartida, lo que reduce el error de cuantización respecto a INT4 clásico y permite ejecutar un MoE de 35B en aceleradores Tenstorrent con huella de memoria reducida. El uso del tag `image-text-to-text` indica que el modelo original contempla entrada de imagen y texto, aunque no hay confirmación de que la cuantización preserve esa capacidad.

## Capacidades

- Generación de texto conversacional y completado (`text-generation`, `conversational`).
- Razonamiento de varios pasos aceptable por el tamaño del modelo, aunque no hay benchmarks publicados en la información disponible.
- Posible entrada multimodal imagen-texto por el tag `image-text-to-text`; no confirmado tras la cuantización.
- Naturaleza "uncensored": el fine-tuning reduce los rechazos respecto al modelo base, sin que se especifique el método.
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agente y multi-step orchestration: no disponible en la información.
- Idiomas soportados: no disponible en la información.

## Casos de uso

- Despliegue en aceleradores Tenstorrent (Grayskull/Wormhole/Blackhole): el formato BFP4 y el stack tt-metal/ttnn están diseñados específicamente para estos dispositivos, con lo que se obtiene un MoE de 35B a coste energético bajo frente a GPU.
- Investigación en cuantización por bloques: el checkpoint sirve para medir el impacto de BFP4 frente a BF16 en un MoE grande, comparando perplejidad y calidad generativa en tareas controladas.
- Generación de texto sin filtros en entornos internos: útil para red teaming, evaluación de seguridad de LLM o proyectos de investigación donde los rechazos del modelo base interfieren con la tarea.
- Prototipado de asistentes conversacionales con menos rechazos: para aplicaciones verticales donde el filtrado agresivo del modelo base supone fricción, siempre con la supervisión y moderación correspondientes por parte del operador.
- Ejecución de modelos MoE de gran tamaño con presupuesto de VRAM limitado: los 3B parámetros activos reducen el coste por token; combinado con BFP4, el modelo puede caber en aceleradores de menor capacidad que los necesarios para un 35B denso en BF16.
- Estudio comparativo de modelos base frente a fine-tunings sin censura: el repositorio permite reproducir la misma inferencia sobre Qwen3.6-35B-A3B y sobre su versión sin censura para cuantificar diferencias de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no disponible en la información. El repo ocupa 69,3 GB en safetensors, pero el alcance del recuento de parámetros no está verificado y el formato de pesos es BFP4, por lo que no debe inferirse la VRAM a partir del tamaño del repo.
- GPU: el modelo está orientado a aceleradores Tenstorrent (Tensix, tt-metal, ttnn); no se indica compatibilidad con NVIDIA A100, H100, RTX 4090 ni otras.
- Ejecución en GPU de consumo: no disponible en la información; el formato BFP4 no es estándar en CUDA.
- Opciones de despliegue: el stack declarado es Tenstorrent tt-metal/ttnn; `transformers` aparece como librería, pero no hay confirmación de inferencia funcional con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4 | 35B totales / 3B activos (no verificado) | no disponible | BFP4 (`bfloat4_b`) | Apache 2.0 | Gated |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B / 3B (no verificado) | no disponible | BF16 probablemente (no disponible) | no disponible | no disponible |
| Qwen/Qwen3.6-35B-A3B | 35B / 3B (no verificado) | no disponible | BF16 probablemente (no disponible) | no disponible | no disponible |

No se dispone de datos de rendimiento ni de contexto de los tres modelos en la información proporcionada; la comparativa se limita a la naturaleza de cada checkpoint (base, sin censura y cuantizado para Tenstorrent).

## Limitaciones y advertencias

- El fine-tuning "uncensored" reduce el filtrado de contenido dañino; el operador debe añadir moderación propia antes de exponerlo a usuarios.
- Riesgo de alucinación: no hay benchmarks ni evaluaciones publicadas en la información disponible.
- Longitud de contexto e idiomas oficiales no declarados; no se debe asumir soporte multilingüe sin evaluación previa.
- No hay evidencia de que la cuantización BFP4 preserve las capacidades multimodales (`image-text-to-text`) ni el tool calling.
- Acceso gated: requiere aceptar condiciones en Hugging Face; la descarga puede no ser inmediata.
- Licencia Apache 2.0 declarada en el repo, pero el modelo base y el fine-tuning intermedio pueden tener términos propios; verificar el cumplimiento de cada eslabón de la cadena antes de un uso comercial.
- Compatibilidad restringida al ecosistema Tenstorrent; no asumir ejecución estándar con transformers/vLLM/llama.cpp sin validación.
- Recuento de parámetros no verificado: los valores 35B y 3B proceden del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4
- Modelo base intermedio: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Stack de ejecución mencionado en tags: tt-metal y ttnn (Tenstorrent); no se proporcionaron URLs en la información.
