# Z3NN001/VoxCPM2-Castilian-Spanish

## Resumen

VoxCPM2-Castilian-Spanish es un ajuste fino (fine-tune) del modelo de síntesis de voz VoxCPM2 de OpenBMB/ModelBest, orientado a producir español de España con pronunciación diferenciada de /θ/ (zetas) y vibrante múltiple correcta en lugar del acento latinoamericano o inglés hacia el que tiende el modelo base. Lo publica el usuario independiente Z3NN001 y se distribuye en dos formatos: pesos fusionados en MLX (bfloat16) para Apple Silicon y un adaptador LoRA para el paquete PyTorch `voxcpm` original.

Se trata de un sistema de text-to-speech con clonación de voz por referencia: el timbre y el acento se derivan de un audio de referencia, y la versión 2 (diciembre de 2026) añade etiquetas de ritmo en paréntesis, como `(speaking slowly, calm)` o `(speaking fast)`, que modifican la velocidad pero no la energía de la locución. No se dispone de datos sobre número de parámetros, arquitectura interna más allá de la librería `mlx-audio` y el modelo base, ni longitud de contexto: la model card no los declara.

Es relevante ahora porque cubre un nicho poco atendido —TTS en castellano con acento peninsular fiable y clonación de voz— y porque la versión 2 documenta una mejora cuantificada en porcentaje de realizaciones correctas de /θ/ (de 164/292 a 231/292), con métricas públicas y código de uso reproducible. El repositorio ocupa 10,1 GB y acumula 62 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz; librería `mlx-audio`, base `openbmb/VoxCPM2`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (pesos MLX fusionados); adaptador LoRA para PyTorch; no se declaran cuantizaciones GGUF o 4/8 bits |
| Idiomas soportados | es (solo español evaluado; acento es-ES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (bfloat16) en la raíz; `lora/` con adaptador LoRA para `voxcpm` (PyTorch) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base VoxCPM2 en la información disponible: la ficha del fine-tune solo indica que se carga mediante `mlx_audio.tts.models.voxcpm2`, que emplea un módulo `audio_vae` con capas convolucionales causales (`CausalConv1d`), y que existe un paquete PyTorch `voxcpm` que acepta pesos LoRA. Esto apunta a un sistema neural de TTS con un codificador/decodificador de audio de tipo VAE, pero no se especifican capas, dimensiones, tokens de entrenamiento ni si hubo RLHF o DPO.

El entrenamiento de este fine-tune consiste en un ajuste LoRA sobre `openbmb/VoxCPM2`, con los datos de voz procedentes de CML-TTS (CC BY 4.0) y VoxPopuli (grabaciones del Parlamento Europeo), ambos filtrados y procesados. La evaluación publicada por el autor mide la proporción de realizaciones correctas de /θ/ mediante un reconocedor fonético automático sobre cuatro voces no vistas en entrenamiento, 73 frases cortas y largas por voz, con y sin etiquetas y un intento por frase: la versión 1 obtiene 164/292 (56,2 %) y la versión 2, 231/292 (79,1 %). También se documenta la velocidad en caracteres por segundo: 15,9 sin etiqueta, 12,9 con `(speaking slowly, calm)` y 19,8 con `(speaking fast)`.

Destaca un detalle técnico de compatibilidad: `mlx-audio` 0.6.13 rellena de forma distinta las capas del codificador de stride impar respecto al código original de VoxCPM2, lo que distorsiona la percepción de la voz de referencia; la model card incluye un parche que restaura el comportamiento original.

## Capacidades

- Síntesis de voz (text-to-speech) en español peninsular con pronunciación de /θ/ y vibrante múltiple.
- Clonación de voz zero-shot a partir de un audio de referencia (`ref_audio` / `reference_wav_path`), ajustando el acento al de la referencia.
- Control de ritmo mediante etiquetas en paréntesis antepuestas al texto: `(speaking slowly, calm)`, `(speaking fast)`, etc.
- Generación por lotes de múltiples intentos con distintas semillas para seleccionar la mejor salida (`max_tokens` configurable).
- Ejecución en Apple Silicon mediante `mlx-audio` y en PyTorch mediante `voxcpm` con el adaptador LoRA.
- No se declara tool calling, razonamiento, visión, audio de entrada más allá de la referencia, ni capacidades agénticas; el pipeline es exclusivamente `text-to-speech`.

## Casos de uso

- Doblaje y locución en castellano: clonar la voz de un actor con permiso y generar locuciones con acento de España, usando el audio original como referencia para heredar timbre y ritmo.
- Audiolibros y narración larga: aplicar `(speaking slowly, calm)` para pasajes descriptivos y `(speaking fast)` para diálogo, con la velocidad medida de 12,9 y 19,8 caracteres por segundo respectivamente.
- Prototipado en macOS con Apple Silicon: los pesos MLX en bfloat16 permiten integrar TTS en una app local sin GPU NVIDIA, cargando el modelo con `mlx_audio.tts.utils.load`.
- Sistemas de atención al cliente con voz corporativa: generar un banco de locuciones a partir de una grabación de referencia autorizada y servir audio en es-ES.
- Accesibilidad y lectura de contenidos: convertir artículos o avisos en audio con voz personalizada, generando varios intentos con semillas distintas y seleccionando el que pronuncie correctamente las zetas.
- Investigación en fonética computacional: usar el reconocedor fonético del autor y la métrica de /θ/ correctas sobre 73 frases como protocolo reproducible para comparar variantes de acento.
- Integración en pipelines PyTorch existentes: cargar solo `lora/*` con `snapshot_download` y aplicarlo sobre `openbmb/VoxCPM2` sin migrar a MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor publica, en cambio, dos evaluaciones propias:

| Metrica | Version 1 | Version 2 |
|---|---|---|
| Voz sintetica, castellano (/θ/ correcta) | 53 de 73 | 61 de 73 |
| Voz masculina, ingles (/θ/ correcta) | 52 de 73 | 59 de 73 |
| Voz femenina sintetica, ingles (/θ/ correcta) | 36 de 73 | 59 de 73 |
| Voz masculina grave, ingles (/θ/ correcta) | 23 de 73 | 52 de 73 |
| Total | 164 de 292 | 231 de 292 |

| Ritmo (caracteres por segundo) | Version 1 | Version 2 |
|---|---|---|
| Sin etiqueta | 19,0 | 15,9 |
| `(speaking slowly, calm)` | 13,3 | 12,9 |
| `(speaking fast)` | 18,2 | 19,8 |

La similitud con la voz de referencia se mantiene sin cambios entre versiones, según la model card.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible. El repositorio ocupa 10,1 GB, de los cuales el adaptador LoRA es una fracción; no se declara el tamaño exacto de los pesos fusionados en bfloat16.
- GPU recomendadas: no disponible. Los pesos de la raíz están en formato MLX, pensados para Apple Silicon; la ruta PyTorch con LoRA se apoya en `openbmb/VoxCPM2`, cuyos requisitos no se detallan en esta ficha.
- Cabe en GPU de consumo: no disponible; el autor no publica cifras de memoria.
- Opciones de despliegue: `mlx-audio` (versión 0.6.13 documentada, con el parche de `CausalConv1d`), paquete PyTorch `voxcpm` con `lora_weights_path`, y descarga selectiva con `huggingface_hub.snapshot_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia indirecta, el ejemplo de código usa `max_tokens=250` por generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxCPM2-Castilian-Spanish (este) | no disponible | no disponible | 231/292 en /θ/ correcta (metrica propia) | Apache 2.0 | HF, MLX y LoRA |
| openbmb/VoxCPM2 (base) | no disponible | no disponible | tendencia a acento latinoamericano o ingles | Apache 2.0 | HF |
| Version 1 del mismo fine-tune (revision `35375ac`) | no disponible | no disponible | 164/292 en /θ/ correcta | Apache 2.0 | historial de commits |

No se dispone de datos de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- El acento depende de la referencia: con una referencia en inglés muchas generaciones salen sin /θ/, sobre todo en frases cortas (23/73 en la voz masculina grave en la versión 1, 52/73 en la versión 2).
- Solo se evaluó español tras el fine-tune; el comportamiento en otros idiomas no está verificado.
- Las etiquetas cambian el ritmo, no la energía: pedir una voz calmada o vehemente tiene poco efecto y conviene usar una referencia con la energía deseada.
- La energía de la referencia se traslada al resultado y la interpretación fina solo se conserva en parte.
- Aparecen ocasionalmente clics breves separados por silencio al principio o al final del audio, que deben recortarse.
- La similitud con la voz de referencia no mejora respecto a la versión 1; la mejora se limita al acento y al ritmo.
- Riesgo de alucinación en el sentido de pronunciaciones incorrectas o artefactos: el autor recomienda generar varios intentos con semillas distintas y quedarse con el mejor.
- Licencia Apache 2.0, permisiva para uso comercial; los créditos de datos (CML-TTS CC BY 4.0 y VoxPopuli, grabaciones del Parlamento Europeo) deben respetarse.
- Uso responsable: clonar solo voces con permiso y declarar que el audio es generado por IA; no emplearlo para suplantación, fraude o desinformación.
- El proyecto es independiente y no está afiliado a OpenBMB/ModelBest.
- `mlx-audio` 0.6.13 presenta la discrepancia de relleno en capas de stride impar; sin el parche documentado la voz de referencia se percibe mal.

## Enlaces

- Hugging Face: https://huggingface.co/Z3NN001/VoxCPM2-Castilian-Spanish
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Dataset CML-TTS: https://huggingface.co/datasets/ylacombe/cml-tts
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
