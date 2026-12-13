# shbv/lfm3-groundedqa-cpt-model

## Resumen

El modelo `shbv/lfm3-groundedqa-cpt-model` es un checkpoint de generación de texto publicado en Hugging Face por el usuario shbv, construido sobre la familia LFM3 (Liquid Foundation Models) y afinado mediante SFT con la librería TRL. El nombre del repositorio sugiere un ajuste orientado a tareas de *grounded question answering* (respuesta a preguntas con contexto documental) mediante continuación de preentrenamiento (CPT) y posterior supervisión. El modelo cuenta con 1.728.801.536 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de ~1,7 mil millones de parámetros, un tamaño manejable en GPU de consumo.

La relevancia de este checkpoint es limitada y fundamentalmente experimental: la model card es la plantilla autogenerada por Hugging Face y no contiene información sustantiva sobre datos de entrenamiento, licencia, idiomas, arquitectura interna ni evaluación. A fecha de creación (13 de diciembre de 2026) no registra descargas ni likes, y el autor no ha documentado el proceso de ajuste más allá de la etiqueta `sft`. Por tanto, debe tratarse como un artefacto de investigación sin garantías de producción.

A pesar de la escasez de documentación, la ficha recoge los datos verificables (tamaño de parámetros, formato de pesos, tags del repositorio) y marca explícitamente como "no disponible" todo aquello que el autor no ha publicado, para que el lector pueda evaluar el modelo con expectativas realistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3, según tags; detalles internos no disponibles) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,5 GB |
| Libreria | transformers (con `custom_code`) |
| Pipeline | text-generation |
| Tipo de ajuste | SFT (TRL) + continuación de preentrenamiento (según nombre del repo) |

## Arquitectura y entrenamiento

El repositorio declara la etiqueta `lfm3`, lo que vincula el checkpoint a la familia de modelos Liquid Foundation Models. Sin embargo, el autor no publica la arquitectura exacta (número de capas, dimensión oculta, cabezas de atención, tipo de atención o si incorpora componentes híbridos). El tag `custom_code` indica que la carga requiere código personalizado incluido en el repositorio, no solo la implementación estándar de `transformers`, lo que sugiere posibles modificaciones en la arquitectura o en el tokenizador respecto a un transformer convencional.

En cuanto al entrenamiento, el nombre del repositorio (`groundedqa-cpt-model`) y los tags `sft` y `trl` apuntan a un pipeline en dos fases: continuación de preentrenamiento (CPT) sobre datos de question answering con grounding y posterior ajuste supervisado (SFT) con TRL. No se especifican el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO, hiperparámetros ni infraestructura de cómputo. La model card no documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional, según el pipeline declarado (`text-generation`) y el tag `conversational`.
- Respuesta a preguntas con contexto documental (*grounded QA*), inferido del nombre del repositorio; no verificado con evaluación pública.
- Ajuste supervisado (SFT) documentado mediante TRL, lo que sugiere formato de instrucciones, aunque no se detalla la plantilla de chat.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- **Prototipado de sistemas de question answering sobre documentos**: el nombre del checkpoint sugiere que fue ajustado para responder preguntas condicionadas a un contexto (grounding). Se usaría pasando un contexto documental y una pregunta en el prompt, y generando la respuesta con el modelo; adecuado para validar pipelines de RAG en fase de experimentación, no en producción.
- **Investigación sobre continuación de preentrenamiento**: al ser un checkpoint CPT + SFT, sirve como punto de partida para estudiar cómo el CPT sobre dominios específicos afecta al comportamiento conversacional de un modelo de ~1,7 B de parámetros.
- **Experimentos de ajuste fino con TRL**: al estar entrenado con TRL, es un candidato natural para reproducir o extender el pipeline SFT con nuevos datasets y comparar resultados.
- **Evaluación de la familia LFM3 en tamaño pequeño**: permite a investigadores probar variantes de la familia LFM3 en una GPU de consumo, comparando con otros modelos de ~1,7 B.
- **Generación de texto asistida en local**: con 1,7 B de parámetros y pesos safetensors de 3,5 GB, puede ejecutarse en GPUs de consumo para tareas de generación de texto de baja latencia, siempre que se valide su calidad previamente.
- **Base para destilación o adaptación a dominio**: su tamaño compacto lo hace útil como estudiante en procesos de destilación desde modelos mayores o como base para adaptaciones LoRA en dominios verticales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en fp16/bf16, los pesos de 1,73 B ocupan aproximadamente 3,5 GB; con overhead de activaciones y caché KV, se recomienda contar con 6-8 GB de VRAM para contextos moderados. En cuantización de 8 bits, ~2 GB de pesos; en 4 bits, ~1 GB.
- **GPU recomendadas**: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para uso en consumo; A10G, L4 o A100 para despliegue en servidor.
- **Cabe en GPU de consumo**: sí, en la mayoría de GPUs con 8 GB o más de VRAM en fp16, y en GPUs de 4-6 GB con cuantización.
- **Opciones de despliegue**: `transformers` (requiere `trust_remote_code=True` por el tag `custom_code`), vLLM y TGI si la arquitectura es compatible con sus kernels, llama.cpp/Ollama solo si se generan pesos GGUF (no publicados). El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- **Latencia y throughput**: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| shbv/lfm3-groundedqa-cpt-model | 1,73 B | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint experimental sin documentación |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens | Apache 2.0 | Ampliamente disponible | Modelo instruct documentado y evaluado |
| Llama 3.2-1B-Instruct | 1,24 B | 131 072 tokens | Llama 3.2 Community License | Ampliamente disponible | Modelo instruct con evaluación pública |
| SmolLM2-1.7B-Instruct | 1,71 B | 8 192 tokens | Apache 2.0 | Ampliamente disponible | Tamaño casi idéntico, con benchmarks publicados |

La comparación es orientativa: el checkpoint de shbv no publica benchmarks ni licencia, por lo que no es posible establecer una comparación de rendimiento rigurosa con las alternativas.

## Limitaciones y advertencias

- **Documentación inexistente**: la model card es la plantilla autogenerada; no hay información sobre datos, sesgos, evaluación ni uso previsto.
- **Licencia no especificada**: sin licencia declarada, el uso comercial es jurídicamente incierto y no recomendable sin aclaración del autor.
- **Riesgo de alucinación**: no evaluado; al ser un modelo pequeño de ~1,7 B y sin benchmarks, la fiabilidad factual es desconocida.
- **Idiomas no declarados**: no se puede asumir soporte multilingüe ni calidad en castellano.
- **Contexto desconocido**: se desconoce la ventana máxima, lo que impide planificar tareas de contexto largo.
- **Código personalizado**: el tag `custom_code` obliga a ejecutar código del repositorio con `trust_remote_code=True`, lo que introduce un riesgo de seguridad que debe revisarse antes de cargar el modelo.
- **Madurez**: 0 descargas y 0 likes en el momento de la consulta; sin señales de validación por la comunidad.
- **Uso en producción desaconsejado**: sin evaluación, licencia ni documentación, no cumple los mínimos para un despliegue en producción.

## Enlaces

- [Hugging Face: shbv/lfm3-groundedqa-cpt-model](https://huggingface.co/shbv/lfm3-groundedqa-cpt-model)
- [Paper de referencia citado en la model card (Lacoste et al., 2019)](https://arxiv.org/abs/1910.09700)
- [Calculadora ML Impact](https://mlco2.github.io/impact#compute)
