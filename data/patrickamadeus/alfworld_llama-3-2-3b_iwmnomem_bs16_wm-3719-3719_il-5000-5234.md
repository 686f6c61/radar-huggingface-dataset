# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.5000.5234

## Resumen

`alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.5000.5234` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus`. No se trata de un modelo de propósito general nuevo, sino de un checkpoint de investigación: los pesos corresponden al paso 5.000 de un entrenamiento planificado a 5.234 pasos, dentro de un experimento denominado `imagined-experience` (repositorio `github.com/patrickamadeus/imagined-experience`, rama `repro/srreal`, ejecución `NR_RUN=srralfabnomem`, brazo `IWM`).

El nombre del checkpoint sugiere un entrenamiento orientado a tareas de agente en el entorno ALFWorld (razonamiento encadenado sobre objetos y acciones en un mundo textual), con un tamaño de lote de 16 (`bs16`) y una variante sin memoria (`nomem`). La información pública disponible es mínima: no hay model card descriptiva, no se declaran idiomas ni pipeline, y el repositorio no registra descargas ni valoraciones.

Por tanto, esta ficha debe leerse como documentación de un artefacto de investigación reproducible más que de un modelo listo para producción. Su relevancia es acotada: sirve para reproducir un experimento concreto de ajuste fino sobre Llama 3.2 3B Instruct, no como alternativa generalista a modelos instructivos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero el fine-tune no lo declara) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantización a GGUF/AWQ no publicada) |
| Idiomas soportados | no disponibles en la model card (heredados del modelo base, no verificados) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA por su sigla en inglés) y tokenizador de Llama 3. El checkpoint no modifica la topología, solo los pesos. El tamaño real del repositorio (7,2 GB) es coherente con pesos en precisión fp32/bf16 de 3.600 millones de parámetros más los ficheros de configuración y el directorio `resume/`.

El entrenamiento se describe únicamente como un ajuste fino supervisado sobre el modelo base, con tamaño de lote 16, ejecutado en el marco del proyecto `imagined-experience`. El nombre del checkpoint indica el brazo `IWM` y la variante `nomem`, lo que apunta a un experimento de aprendizaje por experiencia imaginada (probablemente generación de trayectorias sintéticas o currículo autogenerado) sin memoria persistente entre episodios. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o preferencias. El directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git, pero esa información no está expuesta en la model card. No se declaran innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento de propósito general heredados del modelo base Llama 3.2 3B Instruct.
- Razonamiento encadenado orientado a entornos de agente, presumiblemente ALFWorld, según el nombre del checkpoint.
- Soporte de tool calling y function calling heredado del modelo base (no verificado tras el fine-tune).
- Capacidades multilingües heredadas del modelo base, no documentadas ni evaluadas en este checkpoint.
- No se declaran capacidades de visión, audio ni modo de pensamiento explícito (etiquetas think) en la información disponible.
- No se documenta soporte de agentes multi-paso más allá del propósito inferido del experimento.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reproducir el paso 5.000 del entrenamiento `imagined-experience` usando la configuración de `resume/` y comparar curvas de aprendizaje con otros brazos del mismo proyecto.
- Evaluación de ajuste fino sobre Llama 3.2 3B: sirve como punto de comparación frente al modelo base en tareas de razonamiento de agente, midiendo la degradación o mejora introducida por el fine-tune.
- Estudio de entornos ALFWorld: el nombre sugiere utilidad para tareas de manipulación de objetos en mundos textuales, donde el modelo debe decidir acciones a partir de observaciones en lenguaje natural.
- Docencia y experimentación con modelos pequeños: al ser un modelo de 3.600 millones de parámetros, cabe en GPUs de consumo y permite experimentar con ajuste fino y despliegue local sin infraestructura grande.
- Base para nuevos fine-tunes: puede servir como punto de partida para experimentos de razonamiento encadenado o agentes, aunque su licencia llama3.2 impone condiciones.
- Análisis de robustez y alucinación: útil para estudiar cómo un fine-tune corto (5.000 pasos) afecta a la coherencia y a la fidelidad factual del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7-8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB de pesos; en 4 bits, en torno a 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB o más, especialmente con cuantización a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al ser safetensors estándar, es compatible con el ecosistema habitual de Llama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (fine-tune de Llama 3.2 3B Instruct) | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones (aprox.) | 128.000 tokens | llama3.2 | Hugging Face, ampliamente utilizado |
| Qwen2.5-3B-Instruct | 3.090 millones (aprox.) | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente utilizado |
| Phi-3.5-mini-instruct | 3.820 millones (aprox.) | 128.000 tokens | MIT | Hugging Face, ampliamente utilizado |

La comparación con alternativas es limitada porque el checkpoint no declara contexto, idiomas ni rendimiento. Frente al modelo base, la diferencia es únicamente el ajuste fino; frente a Qwen2.5-3B y Phi-3.5-mini, la licencia llama3.2 es más restrictiva que Apache 2.0 o MIT.

## Limitaciones y advertencias

- Modelo de investigación sin model card descriptiva: no hay información sobre datos de entrenamiento, evaluación ni sesgos.
- Riesgo de alucinación heredado del modelo base, potencialmente alterado por el fine-tune sin evaluación pública.
- No se declaran idiomas soportados; el comportamiento multilingüe no está verificado.
- La licencia llama3.2 impone condiciones de uso comercial y requiere aceptar los términos de Meta; no es una licencia permisiva tipo Apache o MIT.
- El checkpoint corresponde al paso 5.000 de 5.234, por lo que no es el estado final del entrenamiento.
- No se publican métricas de calidad, por lo que no debe usarse en producción sin una evaluación propia.
- El directorio `resume/` contiene configuración y hashes, pero esa información no está documentada en la model card.
- Cero descargas y cero valoraciones: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.5000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
