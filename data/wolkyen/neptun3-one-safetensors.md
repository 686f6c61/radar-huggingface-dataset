# Wolkyen/Neptun3-One-Safetensors

## Resumen

Neptun3 One es un modelo de lenguaje compacto de 354.483.968 parametros (~354M) desarrollado por Wolkyen, distribuido en formato safetensors y publicado bajo licencia Apache-2.0. Emplea la arquitectura `Lfm2ForCausalLM`, un diseno hibrido de 16 capas que intercala 10 bloques de convolucion corta con 6 bloques de atencion completa con grouped-query attention (GQA). Esta construccion hibrida reduce el coste computacional frente a un transformer denso equivalente, lo que lo hace especialmente adecuado para CPU y dispositivos de borde.

El modelo se presenta como una solucion de generacion de texto para entornos con recursos limitados, con una ventana de contexto declarada de 128.000 tokens y soporte nativo de tool calling. Su huella de memoria es notablemente baja: aproximadamente 900 MB de RAM/VRAM con contexto de 2k y unos 1.1 GB con 8k, lo que permite ejecutarlo en hardware de consumo e incluso en moviles o sistemas embebidos.

Es relevante ahora porque cubre el nicho de modelos pequenos con contexto largo y capacidades conversacionales, un segmento donde la mayoria de alternativas o bien sacrifican contexto o bien requieren GPU. No obstante, al tratarse de un modelo de ~354M parametros, su profundidad de razonamiento y conocimiento factual son limitados, y el autor lo orienta a tareas generales y de seguridad mas que a razonamiento complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (hibrida: 10 capas conv + 6 capas full_attention) |
| Parametros totales | 354.483.968 (~354M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (`max_position_embeddings: 128000`) |
| Tipos de cuantizacion | BF16, FP16, Q8_0, Q4_K_M, Q4_0, IQ3_M, IQ3_XS, IQ3_XXS, IQ2_M, IQ2_XS (en el repo GGUF `Wolkyen/Neptun3-One`) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido de 16 capas que combina bloques de convolucion corta (10 capas) con bloques de atencion completa (6 capas). Emplea hidden size de 1024, FFN de 6656 con activacion SwiGLU, 16 cabezas de consulta y 8 cabezas KV (GQA), y un vocabulario de 65.536 tokens con embeddings ligados. Esta intercalacion de convoluciones y atencion reduce el coste de la atencion cuadratica en la mayoria de capas, lo que explica su bajo consumo de memoria y su idoneidad para CPU y edge.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card no detalla el proceso de entrenamiento mas alla de la arquitectura y las especificaciones de pesos. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion linear mas alla del propio diseno hibrido conv/attention.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat (`apply_chat_template`).
- Soporte nativo de tool calling / function calling.
- Ventana de contexto larga de hasta 128.000 tokens.
- Capacidades generales de texto y etiquetado orientado a seguridad (tags `safety`, `general`).
- Ejecucion en CPU y dispositivos de borde (tags `cpu`, `edge`, `edge-devices`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: con ~900 MB de RAM a contexto 2k, puede desplegarse en moviles o Raspberry Pi para chatbots basicos sin conexion.
- Clasificacion y etiquetado de texto en pipelines de bajo coste: su tamano permite procesar grandes volumenes en CPU sin GPU dedicada.
- Filtrado de seguridad y moderacion de contenido: los tags `safety` y su baja latencia lo hacen util como primera capa de cribado en sistemas de moderacion.
- Tool calling en agentes ligeros: la plantilla de chat y el soporte nativo de funciones permiten integrarlo en flujos de automatizacion que invocan APIs externas.
- Procesamiento de documentos largos en local: la ventana de 128k tokens permite resumir o extraer informacion de contratos y articulos sin truncar, aunque con precision limitada.
- Prototipado rapido y educacion: su licencia Apache-2.0 y su facilidad de ejecucion en portatiles lo hacen adecuado para ensenar conceptos de LLM y para experimentacion academica.
- Generacion de texto en entornos con restricciones de privacidad: al ejecutarse localmente, evita enviar datos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM/VRAM minima: ~900 MB con contexto de 2k; ~1.1 GB con contexto de 8k (segun la model card).
- Pesos en BF16: ~677 MiB / 710 MB (`model.safetensors`).
- Cabe en GPU de consumo: si, en cualquier GPU con 2 GB o mas (GTX 1050, RTX 3050, RTX 4090, etc.), y en CPU sin GPU.
- GPU recomendadas: no requiere GPU dedicada; para mayor throughput, A100/H100 no aportan ventaja significativa dado el tamano, y una RTX 4090 o incluso una iGPU es suficiente.
- Opciones de despliegue: `transformers` (referencia), llama.cpp y Ollama mediante los GGUF del repo `Wolkyen/Neptun3-One`; vLLM y TGI no estan documentados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor enfatiza velocidad en edge pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Neptun3 One | ~354M | 128k | Apache-2.0 | Hibrido conv/attention, tool calling, orientado a edge |
| SmolLM2-360M (HuggingFace) | ~360M | 8k | Apache-2.0 | Transformer denso, sin contexto largo |
| Qwen2.5-0.5B | ~500M | 32k | Apache-2.0 | Mayor tamano, contexto menor, sin hibrido conv |
| Llama 3.2 1B | ~1.2B | 128k | Llama 3.2 Community | Mayor capacidad pero licencia restrictiva y mas recursos |

La comparativa se basa en caracteristicas publicas de modelos de la misma categoria; no se dispone de resultados de benchmarks comparativos para Neptun3 One.

## Limitaciones y advertencias

- Modelo de ~354M parametros: puede fallar en razonamiento multi-paso complejo, matematicas avanzadas, recuerdo factual de nicho y tareas de horizonte largo, segun reconoce el autor.
- Riesgo de alucinacion elevado en consultas factuales; se recomienda verificar salidas cuando la precision sea critica.
- Solo soporta ingles; no se documentan capacidades multilingues.
- La ventana de 128k es declarada, pero la calidad en contextos muy largos con un modelo de este tamano no esta validada con benchmarks.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se documentan sesgos especificos; al entrenarse presumiblemente con datos en ingles, cabe esperar sesgos culturales y linguisticos de ese corpus.
- La fecha de creacion (2026-12-05) y el bajo numero de descargas (58) sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face (safetensors): https://huggingface.co/Wolkyen/Neptun3-One-Safetensors
- Hugging Face (GGUF): https://huggingface.co/Wolkyen/Neptun3-One
- Web del autor: https://wolkyen.grok.me
