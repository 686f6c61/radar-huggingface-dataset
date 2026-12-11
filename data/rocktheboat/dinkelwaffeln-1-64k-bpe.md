# RockTheBoat/dinkelwaffeln-1-64k-bpe

## Resumen

dinkelwaffeln-1-64k-bpe es un modelo de lenguaje base de investigación desarrollado por RockTheBoat, diseñado específicamente como punto de comparación controlada entre tokenización BPE y SuperBPE. No es un modelo orientado a producción ni a uso general, sino un checkpoint experimental que forma parte de un estudio sobre el impacto del tokenizador en el entrenamiento y el rendimiento de modelos pequeños. El modelo emplea un tokenizador BPE con un vocabulario de 65.536 tokens y cuenta con 63.578.624 parámetros totales, de los cuales 30.024.192 son no relacionados con embeddings.

El modelo está entrenado sobre un corpus multilingüe que combina polaco, inglés, código y matemáticas, con el objetivo de medir bits por byte (BPB) de validación de forma equilibrada entre dominios. Con solo 601 actualizaciones y 2.404.000.000 bytes procesados, se trata de un modelo de escala muy reducida y entrenamiento corto, pensado para aislar el efecto del tokenizador más que para competir en capacidades generales. Su relevancia actual es metodológica: sirve como referencia reproducible para investigadores que estudian tokenización y eficiencia en modelos pequeños.

La arquitectura es un transformer tipo Llama, con pesos en formato safetensors y compatibilidad con la librería transformers y text-generation-inference. El modelo solo soporta polaco e inglés y no dispone de información pública sobre licencia, lo que limita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tags del repo) |
| Parametros totales | 63.578.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el nombre indica 64k en el tokenizador, no en el contexto) |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | polaco (pl), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer tipo Llama, con 63,6 millones de parámetros totales y 30,0 millones de parámetros no relacionados con embeddings. El tokenizador es un BPE con 65.536 tokens, derivado del tokenizador original `DarioSL/aciciapla-pl-en-code-64k-ns`. El entrenamiento utilizó el optimizador Muon con Adam auxiliar, una tasa de aprendizaje constante de 0,001 y 4.000.000 de bytes de origen por actualización.

El entrenamiento se extendió durante 601 actualizaciones, lo que supone un total de 2.404.000.000 bytes procesados. La evaluación se realizó con una ventana de 1024 bytes y un paso de 512 bytes, obteniendo un BPB de validación medio de 1,29876 sobre los dominios de polaco, inglés, código y matemáticas, ponderados por igual. No se menciona el uso de RLHF, DPO ni técnicas de alineación; se trata de un modelo base sin ajuste instructivo. La innovación principal es metodológica: el checkpoint forma parte de una comparación controlada entre BPE y SuperBPE, con el objetivo de medir el efecto del tokenizador en el rendimiento.

## Capacidades

- Generación de texto autoregresiva en polaco e inglés.
- Modelado de lenguaje base: no está ajustado para instrucciones ni diálogo.
- Cobertura de dominios de código y matemáticas en el corpus de entrenamiento, aunque sin capacidades especializadas demostradas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas a polaco e inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre tokenización: el modelo sirve como referencia BPE para comparar con su contraparte SuperBPE en experimentos controlados, midiendo BPB por dominio.
- Estudio de eficiencia en modelos pequeños: permite analizar cómo afecta el tamaño del vocabulario (65.536 tokens) al rendimiento con un presupuesto de entrenamiento fijo de 2.404 millones de bytes.
- Reproducción de experimentos académicos: su configuración de entrenamiento documentada (Muon con Adam auxiliar, LR constante 0,001) facilita la replicación en laboratorios.
- Evaluación de tokenizadores para polaco e inglés: útil para medir la calidad de la tokenización en corpus bilingües con código y matemáticas.
- Pruebas de pipelines de inferencia: al ser un modelo pequeño (0,3 GB en safetensors), sirve para validar integraciones con transformers y text-generation-inference sin coste elevado.
- Docencia y formación: adecuado para demostrar el funcionamiento de un transformer pequeño y el impacto del tokenizador en un entorno controlado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BPB de validación medio (pl, en, código, matemáticas) | 1,29876 |
| Ventana de evaluación | 1024 bytes |
| Paso de evaluación | 512 bytes |
| Actualizaciones de entrenamiento | 601 |
| Bytes procesados | 2.404.000.000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,25 GB solo para pesos; en la práctica, menos de 1 GB contando activaciones y tokenizador.
- VRAM estimada en fp16/bf16: aproximadamente 0,13 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag endpoints_compatible), llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput: no disponibles; por el tamaño del modelo, se espera latencia muy baja en GPU consumer, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| dinkelwaffeln-1-64k-bpe | 63,6 M | no disponible | pl, en | no disponible | Base de investigación BPE |
| dinkelwaffeln-1-64k-superbpe (contraparte del estudio) | no disponible | no disponible | pl, en | no disponible | Base de investigación SuperBPE |
| Modelos pequeños tipo GPT-2 small | 124 M | 1024 tokens | en | MIT | Base generalista |

La comparación directa con modelos de producción no es significativa: dinkelwaffeln-1-64k-bpe es un checkpoint experimental de escala muy reducida y entrenamiento corto, sin ajuste instructivo ni benchmarks estándar publicados. Su valor comparativo reside en la comparación interna con la variante SuperBPE del mismo estudio.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo: no sigue instrucciones ni mantiene diálogos de forma fiable.
- Entrenamiento muy corto (601 actualizaciones, 2.404 millones de bytes): capacidades generales muy limitadas.
- Riesgo elevado de alucinación y de generar texto incoherente fuera de los dominios de entrenamiento.
- Solo soporta polaco e inglés; no hay soporte documentado de otros idiomas.
- Licencia no disponible: no se puede asumir uso comercial permitido; es necesario contactar con el autor.
- Sin datos publicados de benchmarks estándar, lo que impide evaluar su calidad frente a alternativas.
- No apto para producción: su propósito es la investigación sobre tokenización.
- El contexto real del modelo no está documentado; el "64k" del nombre hace referencia al vocabulario del tokenizador, no a la ventana de contexto.

## Enlaces

- [Hugging Face: RockTheBoat/dinkelwaffeln-1-64k-bpe](https://huggingface.co/RockTheBoat/dinkelwaffeln-1-64k-bpe)
- [Implementación del entrenamiento (GitHub)](https://github.com/adamo1139/tokenizer-pl-en-4b)
- [Tokenizador original: DarioSL/aciciapla-pl-en-code-64k-ns](https://huggingface.co/DarioSL/aciciapla-pl-en-code-64k-ns)
