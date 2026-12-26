# peonist-ai/ace-music-v1-flash-loom

## Resumen

ACE Music V1 Flash Loom es un paquete de pesos del modelo ACE Music V1 Flash de TimeDomain, Inc., empaquetado por peonist-ai en formato Loom para ejecutarse en hardware AMD Strix Halo (gfx1151) mediante halogen. El modelo genera música estéreo a 48 kHz, en versiones instrumentales o con letra, a partir de una descripción de estilo en texto y, opcionalmente, una letra con etiquetas de sección.

No es un modelo nuevo: es un empaquetado optimizado del modelo base ACE-Music/ACE-Music-V1-Flash (revisión 24af681c6be59f85cca8213a898de2e0b854ea04). Los cambios se limitan a la conversión a 16 bits de los pesos del decodificador de audio y a un cambio de diseño de memoria en las convoluciones. El paquete pesa 10,2 GB e incluye pesos ya preparados, sin necesidad de PyTorch ni de conversión previa. Es relevante porque permite generación de música en streaming a velocidad superior al tiempo real sobre GPU integradas AMD Strix Halo, un escenario habitualmente fuera del alcance de los modelos de música de gran tamaño.

La pieza clave de la arquitectura es un LM de planificación más un DiT bidireccional de 2B parámetros (256 frames, 16 pasos NFE AB3) y un decodificador de audio en fp16. El modelo no está publicado para otros aceleradores en este repositorio y su licencia es la ACE Music v1 Flash Community License, con restricciones específicas para servicios de generación musical y uso comercial por encima de 500.000 USD anuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM planificador + DiT bidireccional (2B) + decodificador de audio SpecDecoder en fp16 |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (duración de generación controlada por segundos) |
| Tipos de cuantizacion | Pesos del decodificador convertidos a 16 bits; cuantizacion adicional no disponible |
| Idiomas soportados | Vocales mediante codigo de idioma (por defecto `en` / `zxx`); lista completa no disponible |
| Licencia | ace-music-v1-flash-community-license (con política de uso aceptable) |
| Formato de pesos | Safetensors (`parameter/decoder_f16.safetensors`, carpeta `weights/`), empaquetado Loom |

## Arquitectura y entrenamiento

El modelo combina un modelo de lenguaje de planificación y un generador de difusión bidireccional (DiT) de 2B parámetros que procesa 256 frames con 16 pasos NFE en modo AB3. La salida del DiT se decodifica a audio estéreo de 48 kHz mediante un SpecDecoder. El paquete Loom que nos ocupa convierte las convoluciones y matrices del decodificador a 16 bits y reordena la memoria de las convoluciones mediante `prepare_weights.py`; los pesos de `weights/` son idénticos a la revisión upstream citada.

El servidor halogen permite pasar parámetros musicales al LM (duración, BPM, compás, tonalidad, idioma vocal) o dejarlos a decisión del propio LM. Los controles de muestreo del LM (`temperature`, `top_k`, `top_p`, `penalty`, `window`, `repeat_limit`) son ajustables, y la generación usa una RNG de 64 bits Threefry con semilla configurable. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de audio musical estéreo a 48 kHz, instrumental o con letra etiquetada por secciones.
- Control musical explícito: duración en segundos, BPM, compás, tonalidad (por ejemplo `D major`, `A minor`) y código de idioma vocal.
- Generación en streaming: salida PCM con `"stream": true` y respuesta por fragmentos.
- Semilla reproducible mediante RNG Threefry de 64 bits.
- Parámetros de muestreo del LM ajustables para controlar diversidad y repetición.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de generación de audio, no de texto general.

## Casos de uso

- Generación instrumental para bibliotecas de producción musical: a partir de un prompt de estilo (por ejemplo "warm lo-fi hip hop with soft piano") se generan pistas de 30 segundos a 48 kHz estéreo, ajustando BPM y tonalidad para encajar en un catálogo existente.
- Maquetas con letra: pasando letras etiquetadas por sección en el campo `lyrics` se obtiene una demo cantada con el idioma vocal elegido, útil para validar estribillos y estructura antes de entrar a estudio.
- Música adaptativa para videojuegos: gracias a la generación en streaming PCM a velocidad superior al tiempo real (≈1,23–1,48x), se pueden crear bucles y variaciones bajo demanda en una máquina con GPU integrada AMD Strix Halo, sin depender de la nube.
- Sintonías y cortinillas para vídeo o podcast: la duración controlable en segundos y la selección de tonalidad permiten generar piezas cortas alineadas con la duración exacta del montaje.
- Prototipado de bandas sonoras por compositores: la semilla reproducible permite regenerar una misma idea musical y explorar variaciones cambiando solo los parámetros de muestreo del LM.
- Despliegue local en portátiles o mini-PC con AMD Strix Halo: el paquete incluye pesos en fp16 listos para el servidor halogen-flash-server (podman), sin instalar PyTorch ni ejecutar conversiones, lo que simplifica entornos offline o con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad musical (evaluaciones subjetivas o métricas tipo FAD) en la informacion disponible. El autor sí publica mediciones de rendimiento en AMD Strix Halo (gfx1151):

| Componente / prueba | Resultado | Nota |
|---|---|---|
| SpecDecoder | ~338 ms por fragmento estéreo de 5,12 s (~15,1x tiempo real) | coseno 0,99997 frente a FP32 |
| DiT bidireccional 2B (256 frames, 16 NFE AB3) | ~1,97 s en caliente | coseno 0,99985 frente a referencia PyTorch |
| Generación de canción extremo a extremo en streaming | ~1,23–1,48x tiempo real | 25 s de pista en ~37 s; 158 s de pista en ~194 s |

## Requisitos de hardware

- Hardware específico: máquina AMD Strix Halo con arquitectura gfx1151. No se documenta soporte para NVIDIA, Apple Silicon ni otras GPU.
- VRAM: no disponible de forma explícita; el paquete pesa 10,2 GB y los pesos del decodificador están en fp16, por lo que se requiere memoria unificada de la iGPU suficiente para cargar el paquete completo.
- GPU recomendadas: AMD Strix Halo (iGPU gfx1151). No hay datos para A100, H100 o RTX 4090.
- Desplegabilidad en GPU de consumo: sí, en equipos Strix Halo con memoria unificada; no hay paquetes alternativos documentados.
- Opciones de despliegue: `ghcr.io/peonist-ai/halogen-flash-server:latest` mediante podman (imagen posterior a 0.24.2, que respondía 404 en `/v1/audio/speech`), con `HALOGEN_CHECKPOINT` apuntando al directorio del paquete. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: según las medidas del autor, SpecDecoder a ~15x tiempo real, DiT ~1,97 s en caliente y generación completa a ~1,23–1,48x tiempo real.

## Comparativa con modelos similares

No hay datos de modelos comparables en la información proporcionada (ni de otros modelos de generación de música ni de otros empaquetados Loom). Se indica "no disponible" para la comparativa.

## Limitaciones y advertencias

- Restricción de licencia para servicios: ofrecer un servicio cuyo propósito principal sea generar música requiere una licencia separada de TimeDomain, Inc.
- Restricción comercial: el uso comercial por encima de 500.000 USD de ingresos anuales requiere también licencia separada.
- Obligación de atribución: cualquier producto que use el modelo debe mostrar un enlace a https://acemusic.ai.
- Existe una política de uso aceptable asociada; debe leerse antes de cualquier despliegue.
- Hardware muy limitado: solo funciona en AMD Strix Halo (gfx1151) con el servidor halogen; no hay soporte documentado en otras plataformas.
- No se dispone de información sobre sesgos, tasas de alucinación musical, calidad objetiva ni evaluación de letras generadas.
- El repositorio no registra descargas ni likes y no se indica un pipeline de Hugging Face, por lo que la madurez del empaquetado es baja y el ecosistema de usuarios es mínimo.
- Requiere una versión posterior a 0.24.2 de halogen-flash-server; versiones anteriores devuelven 404 en el endpoint de generación.
- Los pesos de `weights/` son idénticos a los upstream; cualquier corrección o problema de calidad debe reportarse contra el modelo base ACE-Music/ACE-Music-V1-Flash.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/peonist-ai/ace-music-v1-flash-loom
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Código del programa (textiles, Apache-2.0): https://github.com/peonist-ai/textiles/tree/main/programs/wenis/ace-music-v1-flash
- Sitio del modelo: https://acemusic.ai
- Imagen del servidor: ghcr.io/peonist-ai/halogen-flash-server:latest
- Licencia: archivo LICENSE en el repositorio de Hugging Face (ACE Music v1 Flash Community License Agreement)
