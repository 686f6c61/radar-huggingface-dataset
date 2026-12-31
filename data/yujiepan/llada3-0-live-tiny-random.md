# yujiepan/llada3.0-live-tiny-random

## Resumen

`yujiepan/llada3.0-live-tiny-random` es un checkpoint diminuto inicializado de forma aleatoria, derivado de `inclusionAI/LLaDA3.0-Live`, publicado para pruebas y depuración de la arquitectura. No es un modelo entrenado: su propósito es validar que la estructura completa (Thinker, Talker, codificador de audio, decodificador Code2Wav y protocolo dúplex) carga y ejecuta correctamente en `transformers` con `trust_remote_code=True`.

El repo reproduce la topología del modelo base a escala mínima: 10,14 M de elementos BF16 y 644,66 K F32 frente a los 10,80 B BF16 y 114,70 M F32 del original. Conserva las rutas KDA/MLA, los expertos MoE, el codificador de audio, el Talker con MTP y el decodificador de audio, pero con anchuras ocultas de 8 (Thinker) y 32 (Talker).

Su relevancia es puramente de ingeniería: permite a desarrolladores probar pipelines de audio-texto, el protocolo de respuesta dúplex y las rutas de inferencia sin descargar 22 GB de pesos. El modelo base emplea una arquitectura híbrida KDA + MLA con MoE y un subsistema de voz en tiempo real (Talker + Code2Wav).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Thinker (KDA + MLA con MoE) + Talker (MTP temporal) + codificador de audio + decodificador Code2Wav |
| Parametros totales | 10,14 M BF16 + 644,66 K F32 (checkpoint tiny); el base declara 10,80 B BF16 + 114,70 M F32 |
| Parametros activos | No aplica de forma directa; 1 capa densa + 7 MoE, 16 expertos enrutados, top-k 4, 1 compartido |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16 y F32) |
| Idiomas soportados | No disponibles (el ejemplo de uso sintetiza texto en chino) |
| Licencia | No disponible |
| Formato de pesos | safetensors (2 archivos, 22,99 MB) |

## Arquitectura y entrenamiento

El checkpoint replica la estructura del modelo base con dimensiones reducidas. El Thinker tiene 8 capas (6 KDA + 2 MLA, con MLA cada cuarta capa), 1 capa densa y 7 MoE, 16 expertos enrutados con top-k 4 y 1 compartido, anchura oculta 8, anchura densa 64 y anchura de experto 64. Las cabezas KDA son 2 con dimensión 32; MLA usa LoRA Q/KV de 16/32, nope+RoPE de 32+32 y V de 32. El vocabulario del Thinker es de 157.248 entradas sin atar (untied), idéntico al base.

El Talker tiene 4 capas, anchura 32 y 2 cabezas Q / 1 KV; incluye 19 capas MTP (4 compartidas + 15 residuales) de dimensión 16 y un decodificador Code2Wav de 2 capas, anchura 32, latente 32 y 16 codebooks. El codificador de audio tiene 4 capas, anchura 32 y 4 cabezas. El decodificador de forma de onda del Talker se inicializa con una normal de semilla fija (0,1) porque en el modelo original está inicializado a cero y atenúa la señal hasta ~1e-10.

No hay entrenamiento: todos los pesos son aleatorios. Las filas de embedding y de cabeza correspondientes a `<response>`, `<|im_end|>` y la cabecera de rol se inicializan para que los chunks del protocolo dúplex sean válidos. El repo se generó con DeepSeek-V4.1-Flash según la model card.

## Capacidades

- Generación de texto autoregresiva en el Thinker mediante `AutoModelForCausalLM`.
- Protocolo dúplex de audio en tiempo real con estados `silence`, `response`, `backchannel` y `listen`, y detección de errores de protocolo.
- Procesamiento de audio de entrada en chunks de 400 ms (16 kHz mono, 6.400 muestras).
- Síntesis de voz a 24 kHz mediante el Talker y el decodificador Code2Wav, con 16 codebooks.
- Soporte de modo autoregresivo (`mode="ar"`) en `new_duplex_session`.
- Generación de audio con control de idioma, semilla y número máximo de frames.
- No dispone de capacidades reales de razonamiento, código, matemáticas ni multilingüismo: al ser pesos aleatorios, las salidas son sintácticamente válidas pero sin contenido semántico.

## Casos de uso

- Pruebas de integración de pipelines de audio-texto: validar que `AutoProcessor` y `AutoModelForCausalLM` cargan el Thinker y procesan chunks de 400 ms sin errores de protocolo antes de pasar al modelo base.
- Depuración del protocolo dúplex: comprobar que los estados `silence`, `response`, `backchannel` y `listen` se emiten correctamente y que `protocol_errors` está vacío en cada `step`.
- Validación de la ruta de síntesis de voz: verificar que `talker.generate_audio` devuelve audio finito, no constante y con la longitud esperada (`frames * samples_per_frame`) a 24 kHz.
- Pruebas de CI/CD sin requisitos de GPU: al ocupar 22,99 MB, el checkpoint se puede descargar y ejecutar en cualquier runner para detectar regresiones en el código de modelado.
- Desarrollo de software cliente del protocolo dúplex: usar el modelo como servidor de pruebas para implementar clientes WebSocket o streaming que consuman eventos de audio en tiempo real.
- Evaluación de infraestructura de despliegue: medir tiempos de carga, consumo de memoria y compatibilidad de `trust_remote_code` en entornos `transformers` antes de desplegar el modelo de 22 GB.
- Referencia de estructura para reimplementaciones: el repo incluye `.meta/create_model.py` y `.meta/model.log` para inspeccionar cómo se construye cada submódulo (KDA, MLA, MoE, MTP, Code2Wav).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB. El checkpoint ocupa 22,99 MB en disco (10,14 M BF16 + 644,66 K F32); en inferencia se añaden activaciones mínimas por las anchuras de 8 y 32.
- GPU recomendadas: cualquier GPU con soporte BF16 (A100, H100, RTX 4090, L4) o incluso CPU, dado el tamaño.
- Cabe en cualquier GPU de consumo, incluidas integradas, y en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (verificado según la model card); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo de uso procesa cinco chunks de 400 ms y sintetiza hasta 40 frames de audio a 24 kHz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| `yujiepan/llada3.0-live-tiny-random` | 10,14 M BF16 + 644,66 K F32 | No disponible | No disponible | Pruebas y depuracion |
| `inclusionAI/LLaDA3.0-Live` (base) | 10,80 B BF16 + 114,70 M F32 | No disponible | No disponible | Modelo real de audio-texto duplex |
| Otros modelos tiny-random de HF | Variable | No disponible | Variable | Pruebas de carga |

El único comparable directo es el modelo base `inclusionAI/LLaDA3.0-Live`, del que este repo es una versión reducida para pruebas. No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Los pesos son aleatorios: las salidas no tienen calidad semántica ni utilidad en producción. No debe emplearse para tareas reales de generación de texto, audio o diálogo.
- No se ha entrenado con datos, por lo que no se puede evaluar sesgo, alucinación ni calidad multilingüe.
- La licencia no está disponible; antes de cualquier uso, incluso de pruebas redistribuidas, debe verificarse la licencia del modelo base `inclusionAI/LLaDA3.0-Live`.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar `.meta/create_model.py` y el código de modelado antes de usarlo en entornos restringidos.
- El decodificador de forma de onda se inicializa con una normal de semilla fija (0,1) en lugar de ceros, por lo que la señal de audio es finita pero no representa voz real.
- Algunas filas de embedding y de cabeza se inicializan específicamente para el protocolo dúplex; no deben interpretarse como capacidades aprendidas.
- No hay información sobre longitud de contexto, idiomas soportados ni cuantizaciones disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/yujiepan/llada3.0-live-tiny-random
- Modelo base: https://huggingface.co/inclusionAI/LLaDA3.0-Live
- Script de creación: `.meta/create_model.py` (dentro del repo)
- Log de estructura: `.meta/model.log` (dentro del repo)
- Entorno: `.meta/env.json` (dentro del repo)
