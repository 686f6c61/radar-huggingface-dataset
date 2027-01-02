# zooai/zen-translator

## Resumen

Zen Translator (edición Zoo) es una distribución de pesos de traducción hablada (speech-to-speech / speech translation) publicada por Zoo Labs Foundation y derivada del modelo canónico `zenlm/zen-translator`, desarrollado por Hanzo AI y la propia Zoo Labs Foundation. El repositorio `zooai/zen-translator` es un finetune de la edición canónica orientado a investigación abierta (DeAI y DeSci) y evolución federada sobre la plataforma zoo.network.

A diferencia de un modelo de traducción de texto, este paquete contiene pesos de un sistema de traducción de voz compuesto por tres artefactos (`flow.pt`, `hift.pt`, `llm.pt`) más los ficheros de tokenizador y configuración. La arquitectura declarada es "Zen Speech Translation", una combinación de flujo CosyVoice2, HiFT (vocoder neuronal) y un componente LLM. Según la model card, el modelo soporta más de 100 pares de idiomas.

Es relevante porque ofrece pesos abiertos bajo licencia Apache 2.0 para un pipeline completo de traducción de voz (transcripción, traducción y síntesis) con acceso también mediante API compatible con endpoints de Hanzo. La model card advierte explícitamente de que se trata de pesos experimentales y que, para traducción de texto puro, debe usarse el preset "Translate" de `zenlm/zen-pro`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen Speech Translation (CosyVoice2 flow + HiFT + LLM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `.pt`, sin variantes GGUF/quantizadas publicadas) |
| Idiomas soportados | más de 100 pares de idiomas según la model card; metadatos declaran `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`: `flow.pt`, `hift.pt`, `llm.pt`) + tokenizer y configuración |
| Modelo base | `zenlm/zen-translator` (relación: finetune) |
| Librería | transformers |
| Pipeline | translation |
| Tamaño del repositorio | 2,6 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura declarada es "Zen Speech Translation", que combina tres componentes: un flujo de tipo CosyVoice2 (`flow.pt`), un vocoder neuronal HiFT (`hift.pt`) y un componente LLM (`llm.pt`). Este esquema es típico de los sistemas de traducción de voz en cascada o semiextremo: el LLM procesa la representación del habla o su transcripción y genera la señal traducida, el flujo modela la distribución acústica (por ejemplo, mediante flow matching) y HiFT convierte las representaciones en audio.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del finetune respecto al modelo base. Tampoco se detallan los datos del proceso de finetuning que da lugar a la edición Zoo. La model card únicamente indica que este repositorio contiene pesos experimentales de traducción de voz y que el modelo deriva del maestro canónico `zenlm/zen-translator`.

## Capacidades

- Traducción de voz a voz y/o voz a texto en más de 100 pares de idiomas, según la model card.
- Generación de audio mediante vocoder HiFT integrado en el pipeline.
- Acceso mediante API compatible con OpenAI Chat Completions a través de `api.hanzo.ai` (modelo `zen-translator`).
- Compatibilidad declarada con `endpoints_compatible` en los metadatos del repositorio.
- Carga con la librería `transformers`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión ni modo de razonamiento extendido.

## Casos de uso

- Traducción simultánea de reuniones internacionales: el pipeline de voz permite tomar audio en un idioma origen y emitir audio traducido en el idioma destino, útil en conferencias multiparte donde se quiere voz sintetizada en tiempo real.
- Subtitulado y doblaje automatizado de vídeo: integrando el modelo en un pipeline de postproducción se pueden generar pistas de audio dobladas a partir de la locución original, apoyándose en el vocoder HiFT incluido.
- Atención al cliente por voz multilingüe: el modelo puede traducir intervenciones de usuario y agente en centros de contacto que atienden en más de 100 pares de idiomas, evitando contratar intérpretes por incidencia.
- Evaluación e investigación en traducción hablada: al publicarse los pesos bajo Apache 2.0, grupos de investigación pueden reproducir experimentos de speech translation y comparar con modelos comerciales cerrados.
- Distribución federada DeAI/DeSci: el repositorio está pensado para la evolución federada en zoo.network, por lo que encaja en proyectos que requieren redistribución abierta de pesos y participación colectiva en el ciclo de mejora.
- Prototipado rápido vía API: con la API de Hanzo (crédito inicial de 5 USD en el registro) se puede validar el comportamiento del modelo en un prototipo antes de desplegar pesos localmente.
- Traducción de contenidos de audio educativos o accesibles: cursos, pódcasts o material divulgativo pueden traducirse a otros idiomas manteniendo la locución sintética.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas BLEU, COMET, WER, MMLU ni de latencia, ni comparativas con otros sistemas de traducción hablada.

## Requisitos de hardware

- Tamaño del repositorio: 2,6 GB, lo que da una cota inferior de memoria para pesos en precisión nativa (sin contar activaciones ni cachés).
- VRAM estimada para inferencia: no disponible de forma precisa; por el tamaño de los pesos (2,6 GB) y el componente vocoder, se requiere al menos una GPU con 6-8 GB de VRAM en FP16 para carga completa, aunque las necesidades reales de memoria durante la generación de audio no están documentadas.
- GPU recomendadas: no disponible. Al no haber datos de latencia ni de throughput, no es posible recomendar A100, H100, RTX 4090 ni otra familia con justificación técnica.
- Cabe en GPU de consumo: previsiblemente sí en GPUs consumer con 8 GB o más, siempre que el soporte para la arquitectura CosyVoice2+HiFT esté implementado en el runtime utilizado; no hay confirmación oficial.
- Opciones de despliegue: `transformers` (declarado en la model card), API de Hanzo y, presumiblemente, runtimes de la familia CosyVoice2. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| zooai/zen-translator | CosyVoice2 flow + HiFT + LLM | más de 100 pares (model card) | Apache 2.0 | Hugging Face + API Hanzo | no disponible |
| zenlm/zen-translator (canónico) | CosyVoice2 flow + HiFT + LLM | más de 100 pares | Apache 2.0 | Hugging Face | no disponible |
| zenlm/zen-pro (preset Translate) | LLM de texto (no detallado) | no disponible | no disponible en la información | Hugging Face | no disponible |
| Sistemas comerciales de speech translation (p. ej. Whisper + NMT) | cascada ASR + MT + TTS | variable | variable | varios | no comparado en la información |

No se dispone de datos de rendimiento ni de especificaciones comparables más allá de los modelos citados dentro de la propia familia Zen LM.

## Limitaciones y advertencias

- Modelo experimental: la model card lo etiqueta explícitamente como pesos experimentales de traducción de voz, no aptos como solución de producción lista para usar sin validación previa.
- Metadatos contradictorios: el campo `language` declara únicamente `en`, mientras el texto de la card afirma soporte para más de 100 pares de idiomas; la cobertura real de idiomas no está verificada.
- No es un modelo de traducción de texto: la card remite a `zenlm/zen-pro` (preset Translate) para ese caso de uso.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2027-01-01, con lo que no existe validación de la comunidad ni evidencia pública de funcionamiento.
- No se documentan sesgos conocidos, pero al no haber información sobre el dataset de entrenamiento, tampoco se puede descartar el sesgo típico de modelos multilingües en idiomas de bajos recursos.
- Riesgo de alucinación en traducción y en síntesis de voz no cuantificado.
- La combinación CosyVoice2 + HiFT puede no estar soportada por runtimes estándar (`transformers` es el único declarado), lo que complica el despliegue fuera del ecosistema propio.
- Licencia Apache 2.0 permite uso comercial, pero la card no documenta términos adicionales de uso responsable ni limitaciones de utilización de la voz sintetizada.
- La información de marca incluye datos personales del equipo (CEO, CTO) que no son relevantes técnicamente; no se han incluido en las secciones técnicas.

## Enlaces

- Repositorio objetivo: https://huggingface.co/zooai/zen-translator
- Modelo base canónico: https://huggingface.co/zenlm/zen-translator
- Modelo de texto recomendado (preset Translate): https://huggingface.co/zenlm/zen-pro
- Colección Zen Translator: https://huggingface.co/collections/zenlm/zen-translator-spoken-translation
- Sitio Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Consola de API: https://console.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Plataforma Zoo Network: https://zoo.network
