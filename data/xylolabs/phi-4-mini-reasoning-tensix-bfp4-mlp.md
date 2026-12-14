# Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-reasoning-Tensix-BFP4-MLP es una versión cuantizada del modelo microsoft/Phi-4-mini-reasoning, adaptada específicamente para su ejecución sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El trabajo lo desarrolla Xylolabs, un laboratorio independiente que publica herramientas de cuantización de punto flotante en bloques (block floating point) orientadas al ecosistema tt-metal, tt-forge y TT-NN. El modelo no introduce cambios en los pesos originales más allá de la cuantización: es un artefacto de despliegue, no un modelo nuevo entrenado desde cero.

El problema que resuelve es la falta de formatos eficientes para llevar modelos de razonamiento compactos a hardware no-GPU. La cuantización aplica bfloat4_b a las capas MLP, bfloat8_b a la atención y deja el resto en bf16, almacenando los pesos como tiles nativos de Tensix. El resultado ocupa 4,689 GB empaquetado y presenta una divergencia media de KL de 1,162884 frente al modelo BF16 de referencia sobre 16.192 posiciones de texto en inglés y coreano.

La relevancia actual radica en que permite ejecutar un modelo de razonamiento de la familia Phi-4 en NPUs Tenstorrent, una alternativa de hardware abierta frente a GPUs propietarias. El modelo hereda la licencia MIT del modelo base y está pensado para cargarse con tensix-runner (build e4361257 o posterior) o desempaquetarse a bf16 para su uso con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Phi-4-mini-reasoning); pesos almacenados como tiles Tensix |
| Parametros totales | no disponible (el recuento del Hub no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | MLP en bfloat4_b; atención en bfloat8_b; resto en bf16; formato block floating point (BFP4) |
| Idiomas soportados | en (inglés); la evaluación KL incluye además coreano |
| Licencia | MIT (igual que el modelo base) |
| Formato de pesos | safetensors y tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`) en `bfp4-packed/` |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint microsoft/Phi-4-mini-reasoning, por lo que la arquitectura subyacente es la del modelo base: un transformer decoder-only orientado a razonamiento. Xylolabs no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos detalles corresponden a la model card de Microsoft y no se reproducen aquí. La innovación técnica de esta publicación es exclusivamente el pipeline de cuantización.

La cuantización emplea block floating point con dos precisiones: bfloat4_b para las capas MLP y bfloat8_b para la atención, manteniendo el resto de tensores en bf16. Los pesos se almacenan directamente como bytes de tiles Tensix, lo que evita la conversión en tiempo de carga en hardware Tenstorrent. La métrica de calidad publicada es la divergencia KL media frente al modelo BF16 sobre 16.192 posiciones de WikiText-2 (inglés) y Wikipedia en coreano, con un valor de 1,162884. El repositorio incluye también la herramienta `tensix_bfp.packed` para desempaquetar a un checkpoint bf16 utilizable con Transformers.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados de Phi-4-mini-reasoning.
- Razonamiento matemático y resolución de problemas, propia de la familia Phi-4.
- Generación y comprensión de código, según las capacidades del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para esta variante.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües limitadas: el tag de idioma declara únicamente inglés, aunque la evaluación KL incluye coreano.
- Modo de razonamiento con etiquetas think: propio del modelo base; no se detalla en esta model card.
- Ejecución sobre NPU Tenstorrent Tensix mediante tensix-runner.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar `bfp4-packed/` con tensix-runner para servir un modelo de razonamiento en NPUs Tensix sin GPU, aprovechando el formato de tiles nativo y evitando conversiones en tiempo de ejecución.
- Inferencia de razonamiento en entornos con restricciones de memoria: el empaquetado de 4,689 GB permite alojar el modelo en aceleradores con presupuesto de memoria ajustado, manteniendo las capas críticas de atención en bfloat8_b.
- Evaluación de calidad de cuantización: usar la métrica KL publicada (1,162884 sobre 16.192 posiciones) como referencia para comparar variantes BFP4 frente a BF16 en tareas de texto en inglés y coreano.
- Investigación en formatos block floating point: servir como caso de estudio reproducible del pipeline tensix-bfp-gptq para aplicar BFP4 a otros transformers.
- Prototipado de pipelines de razonamiento: desempaquetar a bf16 con `tensix_bfp.packed` y ejecutar con Transformers para validar prompts y flujos antes de pasar a la NPU.
- Docencia y experimentación con hardware abierto: emplear el modelo en laboratorios que trabajan con aceleradores Tenstorrent para ilustrar el flujo completo de cuantización, empaquetado y despliegue.
- Integración en herramientas de generación de texto: al declarar el pipeline text-generation, puede conectarse a interfaces compatibles con modelos de Hugging Face una vez desempaquetado a bf16.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media vs BF16 | 1,162884 |
| Corpus de evaluacion | 16.192 posiciones (WikiText-2 test en inglés y Wikipedia en coreano) |
| Tamano empaquetado | 4,689 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card remite a BENCHMARKS.md del repositorio para la comparación completa con variantes rivales, pero esos datos no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo está pensado para NPUs Tenstorrent, no para GPU. El tamaño empaquetado es de 4,689 GB.
- GPU recomendadas: no disponible; esta variante no está orientada a GPU. Para uso en GPU sería necesario desempaquetar a bf16 y disponer de memoria suficiente para el checkpoint resultante.
- ¿Cabe en GPU de consumo? No disponible para esta variante Tensix. Tras desempaquetar a bf16, el requisito depende del tamaño del modelo base, que no se especifica en la información proporcionada.
- Opciones de despliegue: tensix-runner (build e4361257 o posterior) para ejecución nativa en Tensix; `tensix_bfp.packed` de tensix-bfp-gptq para desempaquetar a bf16 y usar con Transformers.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-Tensix-BFP4-MLP (este) | no disponible | no disponible | Tiles Tensix BFP4 empaquetados | MIT | Hugging Face, 136 descargas |
| microsoft/Phi-4-mini-reasoning (base) | no disponible en esta ficha | no disponible en esta ficha | safetensors bf16 | MIT | Hugging Face |
| Otras variantes Tensix de Xylolabs | no disponible | no disponible | Tiles Tensix | MIT | Hugging Face (referenciadas en BENCHMARKS.md) |

La comparación con alternativas de la misma categoría (modelos de razonamiento compactos) no está disponible en la información proporcionada, ya que no se aportan datos de rendimiento del modelo base ni de competidores.

## Limitaciones y advertencias

- La cuantización BFP4 introduce degradación medible: la divergencia KL media de 1,162884 frente a BF16 implica pérdida de fidelidad en la distribución de salida, que puede afectar a tareas sensibles a la precisión.
- El tag de idioma declara únicamente inglés; el uso en otros idiomas, incluido el castellano, no está validado y puede degradar la calidad.
- La evaluación KL se realizó sobre inglés y coreano; no hay evidencia publicada sobre otros dominios o idiomas.
- El modelo está acoplado al ecosistema Tenstorrent: requiere tensix-runner e4361257 o posterior y no se carga directamente con Transformers sin desempaquetar.
- No se han publicado benchmarks de tareas, por lo que no es posible estimar el rendimiento en MMLU, HumanEval, GSM8K u otras pruebas sin ejecutar evaluaciones propias.
- Riesgo de alucinación: inherente al modelo base; no se han publicado evaluaciones específicas de factualidad para esta variante.
- Sesgos conocidos: no disponible en la información proporcionada.
- La licencia MIT permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio para conocer los cambios respecto al modelo base.
- El recuento de parámetros del Hub no está verificado; no debe usarse para inferir tamaño de pesos ni requisitos de memoria.
- La carpeta desempaquetada `bfp4/` se eliminó el 2026-12-12; solo permanece `bfp4-packed/`, lo que obliga a desempaquetar para su uso fuera de Tensix.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (referenciados en la model card): BENCHMARKS.md dentro del repositorio del modelo
