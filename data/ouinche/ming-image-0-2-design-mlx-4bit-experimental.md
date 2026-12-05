# Ouinche/Ming-Image-0.2-Design-MLX-4bit-experimental

## Resumen

Ming-Image-0.2-Design MLX 4-bit experimental es una conversión independiente a MLX con cuantización weight-only del modelo de difusión text-to-image inclusionAI/Ming-Image-0.2-Design, publicada por el usuario Ouinche. No se trata de un lanzamiento oficial de inclusionAI ni de una conversión validada en paridad, sino de un snapshot experimental pensado para ejecutarse en Apple Silicon dentro de la aplicación DiffusionBear v0.5.2 (MIT, MLX puro, sin PyTorch). Su relevancia radica en que permite correr localmente en Macs con 16 GB de memoria unificada un modelo cuyo release completo ronda los 24,9B de parámetros y que, según la model card, ocupa el primer puesto open-weight en Artificial Analysis con 1.095 Elo.

El modelo base es un sistema compuesto: un DiT de 6,15B parámetros (la cifra de "6B" que se cita habitualmente se refiere solo a esta parte), una pila de condicionamiento de texto de unos 17,8B (16,3B de Bailing-MoE más 1,5B de conector), un Qwen2.5-ViT de 0,7B para entradas de imagen y un VAE Qwen-Image RGBA de 4 canales. La conversión reduce el peso en disco de 49,24 GiB a 19,08 GiB mediante cuantización afín de 4 bits en el MoE y de 8 bits en el DiT y el conector.

La ficha describe exclusivamente la información disponible en la model card del repositorio; los datos sobre arquitectura interna, dataset de entrenamiento y benchmarks del modelo original no se detallan en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema compuesto: DiT (6,15B) + Bailing-MoE (16,3B) + conector (1,5B) + Qwen2.5-ViT (0,7B) + VAE RGBA Qwen-Image; pipeline text-to-image |
| Parametros totales | ~24,9B (modelo base); repo cuantizado con pesos de 19,08 GiB |
| Parametros activos | No disponible (el componente de texto es un MoE de 16,3B; no se detalla el número de expertos activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX weight-only: mllm 4-bit afín (group size 64), transformer 8-bit afín (g64), connector 8-bit afín (g64), VAE y MLP sin cuantizar; cómputo BF16 obligatorio |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina un transformer de difusión (DiT) de 6,15B parámetros con una pila de condicionamiento de texto basada en un modelo de lenguaje Bailing-MoE de 16,3B parámetros y un conector de 1,5B. Para entradas de imagen incorpora un Qwen2.5-ViT de 0,7B, y el decodificador final es un VAE Qwen-Image de 4 canales con soporte RGBA. El pipeline declarado es text-to-image, orientado a generación de diseño gráfico y renderizado de texto.

La conversión de este repositorio aplica cuantización afín por grupos (group size 64) siguiendo el esquema `q4` del port xocialize/ming-image-swift: 4 bits en el mllm (atención del decoder, MLP denso, expertos compartidos y expertos enrutados) y 8 bits en el transformer y el conector, con el VAE y el MLP sin cuantizar. El cómputo se fuerza en BF16 porque, según el autor, el cómputo en FP16 del DiT produce latentes no finitos en Apple Silicon. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de imágenes text-to-image a resoluciones de 1024×1024 y 2048×2048 (esta última verificada en la model card).
- Generación orientada a diseño gráfico: la model card muestra comparativas en categorías de cabaña, dashboard SaaS de KPIs, landing page, portfolio editorial, diseño espacial, e-commerce y diseño web.
- Renderizado de texto en imagen (text-rendering), incluyendo etiquetas de estaciones exactas en el prompt oficial "Four Seasons".
- Salida con canal alfa (RGBA) gracias al VAE Qwen-Image de 4 canales.
- Entrada de imagen a través del Qwen2.5-ViT de 0,7B (el pipeline declarado es text-to-image; el uso concreto de la vía de imagen no se detalla).
- Ejecución local en Apple Silicon con MLX puro, sin dependencia de PyTorch.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Generación de mockups de interfaz: el modelo puede producir dashboards SaaS y landing pages a 1024×1024, útiles para prototipado rápido de UI antes de pasar a diseño final, como muestran las comparativas de la model card.
- Diseño editorial y portfolios: generación de composiciones tipo portfolio editorial con jerarquía tipográfica, aprovechando la capacidad de text-rendering del modelo.
- Material de e-commerce: creación de imágenes de producto y escenas comerciales en local, sin enviar datos a servicios en la nube, gracias a la ejecución MLX en un Mac de 16 GB.
- Diseño espacial y arquitectura: renderizado de interiores y escenas tipo "Four Seasons Cabin" a 2048×2048, útil para previsualización conceptual.
- Generación de assets con transparencia: el canal alfa del VAE RGBA permite producir elementos gráficos recortables para composición posterior en herramientas de diseño.
- Prototipado en equipos con hardware Apple: un estudio pequeño puede ejecutar el modelo en un MacBook Pro M1 de 16 GB (614 s por imagen de 1024 px, mediana de 11 ejecuciones) o en un M4 Pro (129–166 s), sin GPU dedicada.
- Pruebas de concepto de investigación en cuantización: el repo sirve como referencia para evaluar el impacto de 4/8 bits afines en un sistema de difusión grande frente al release oficial en BF16 sobre CUDA de 80 GB.

## Benchmarks y rendimiento

La model card no incluye benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) del modelo original ni de la conversión. Sí aporta mediciones de tiempo y memoria en Apple Silicon:

| Maquina (16 GB unificada) | Resolucion | Tiempo medido | Memoria pico | Notas |
|---|---|---:|---:|---|
| MacBook Pro M1 base (16 GB) | 1024 px (bucket interno) | 614,32 s (mediana de 11 ejecuciones) | cabe en 16 GB (por etapas) | Suite completa v0.5.2, cero OOM; 1 h 55 min 04 s para 11 prompts |
| VM Apple M4 Pro (16 GB) | 1024×1024 (en caliente) | 129–166 s (media 144,7 s) | 13,90 GB | Prompts oficiales y reconstruidos |
| VM Apple M4 Pro (16 GB) | 2048×2048 (oficial) | 720 s | 15,97 GB (+4,37 GB de swap) | Prompt oficial Four Seasons |

Además, la model card cita para el modelo base el puesto n.º 1 open-weight en Artificial Analysis con 1.095 Elo, dato que no se puede verificar con la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 16 GB de memoria unificada en Apple Silicon son suficientes según las mediciones (pico de 13,90 GB a 1024×1024 en M4 Pro; 15,97 GB más swap a 2048×2048).
- GPU recomendadas: Apple M1 base, M4 Pro y, en general, chips Apple Silicon con 16 GB o más. Para el release oficial en BF16 se requiere una GPU CUDA de 80 GB según las comparativas de la model card.
- Cabe en GPU de consumo: sí, en Macs con 16 GB unificadas; no se documenta ejecución en GPUs NVIDIA de consumo (RTX 4090, etc.) para esta conversión MLX.
- Opciones de despliegue: DiffusionBear v0.5.2 (macOS Apple Silicon, MIT, MLX puro). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 129–166 s por imagen de 1024×1024 en M4 Pro y 614 s de mediana en M1 base, con 12 pasos, CFG 1.0 y BF16. El cómputo en FP16 del DiT está rechazado por producir latentes no finitos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design MLX 4-bit (este repo) | Pesos de 19,08 GiB (base ~24,9B) | No disponible | 129–720 s por imagen en Apple Silicon 16 GB; calidad no validada en paridad | MIT | Hugging Face, ejecución local en DiffusionBear |
| inclusionAI/Ming-Image-0.2-Design (oficial) | ~24,9B | No disponible | Referencia oficial en CUDA 80 GB; n.º 1 open-weight en Artificial Analysis (1.095 Elo, según la model card) | No disponible en la información | Hugging Face |
| xocialize/ming-image-swift (port) | No disponible | No disponible | Esquema `q4` de referencia para esta conversión | MIT | GitHub |
| Otros modelos text-to-image de diseño gráfico | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (por ejemplo, otros modelos de difusión con text-rendering); la información proporcionada solo cubre el ecosistema Ming-Image.

## Limitaciones y advertencias

- Conversión experimental y no validada en paridad: el propio autor indica que no es un release upstream, no está afiliada a inclusionAI y no ha sido validada contra el modelo original.
- Estado `inference: false` en los metadatos del repo: la inferencia solo está soportada a través de DiffusionBear v0.5.2, no de la librería estándar de Hugging Face.
- Cómputo BF16 obligatorio: FP16 del DiT genera latentes no finitos en Apple Silicon, lo que limita opciones de optimización.
- Rendimiento lento en hardware base: más de 10 minutos por imagen de 1024 px en un M1 de 16 GB; a 2048×2048 en M4 Pro se recurre a swap (4,37 GB), con riesgo de degradación.
- Calidad no garantizada: las comparativas visuales de la model card muestran diferencias frente al release oficial en CUDA 80 GB; no hay métricas objetivas de fidelidad.
- Sin datos de sesgos, alucinación o cobertura idiomática del modelo base en la información disponible.
- Licencia MIT declarada, lo que en principio permite uso comercial, pero al ser una conversión no oficial conviene verificar la licencia del modelo base inclusionAI/Ming-Image-0.2-Design antes de producción.
- Solo macOS Apple Silicon: no hay soporte documentado para CUDA, ROCm ni CPU genérica en esta conversión.
- El repositorio tiene 186 descargas y 1 like, con actualización el 27 de noviembre de 2026; se trata de un artefacto de nicho con mantenimiento incierto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ouinche/Ming-Image-0.2-Design-MLX-4bit-experimental
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- DiffusionBear v0.5.2 (release): https://github.com/OuincheWinch/DiffusionBear/releases/tag/v0.5.2
- DiffusionBear (web): https://www.diffusionbear.com/
- Benchmark completo en Apple Silicon: https://www.diffusionbear.com/benchmark.html
- Port de referencia xocialize/ming-image-swift: https://github.com/xocialize/ming-image-swift
