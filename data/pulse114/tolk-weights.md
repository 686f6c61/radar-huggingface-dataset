# Pulse114/tolk-weights

## Resumen

Tolk Neural Keyboard Weights es un conjunto de pesos de redes neuronales entrenadas a medida para Tolk, un teclado neuronal 100 % local para ruso e inglés que no envía ningún byte a la red (0 bytes to network). El repositorio lo publica el usuario Pulse114 bajo licencia MIT e incluye varios modelos especializados: correctores de caracteres y de frases para ruso, un modelo "Pro" de corrección de frases, un clasificador de tono, un corrector para inglés y una serie de léxicos de apoyo.

La arquitectura es de transformers ligeros con SwiGLU y RoPE (RuCore v3 con 8 capas y RuPhrase v3 con 6 capas), además de un modelo Tolk Pro v5 con tokenización BPE de 24K y cuantización Q6-QAT. Los tamaños son muy reducidos (desde 545 KB hasta 17,66 MB), lo que permite ejecutar la inferencia en el propio dispositivo, incluso en WebAssembly, sin depender de servidores ni de APIs externas.

Es relevante ahora porque demuestra que la corrección ortográfica y la predicción de texto de calidad pueden resolverse con modelos de unos pocos megabytes cuantizados a INT8, con entrenamiento mediante cuantización (QAT) y despliegue local en Rust/WASM, un patrón cada vez más habitual para privacidad y latencia en teclados móviles y de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers ligeros con SwiGLU + RoPE (RuCore v3: 8 capas; RuPhrase v3: 6 capas; Tolk Pro v5: Transformer BPE 24K) |
| Parametros totales | No disponible en número de parámetros; tamaños de fichero: RuCore v3 3,54 MB, RuPhrase v3 15,8 MB, Tolk Pro v5 17,66 MB, RuGuard 512 KiB, EnCore v1 545 KB |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 y Q6-QAT (cuantización durante el entrenamiento) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | Ficheros binarios propios (.bin), incluido formato NRP3 para Tolk Pro v5 |

## Arquitectura y entrenamiento

El repositorio agrupa varios modelos de distinta naturaleza. RuCore v3 es un Transformer a nivel de carácter de 8 capas con bloques SwiGLU y RoPE, cuantizado a INT8 (3,54 MB). RuPhrase v3 es un Transformer a nivel de palabra de 6 capas, también SwiGLU+RoPE, con un vocabulario de 42K palabras y 15,8 MB en INT8. Tolk Pro v5 es un Transformer con tokenización BPE de 24K, formato NRP3 y cuantización Q6-QAT, con 17,66 MB; la model card indica 0 % de tokens `<UNK>` y un 97,70 % de recall de contexto derecho. RuGuard es un clasificador de tono de 512 KiB en INT8 y EnCore v1 es un Transformer de caracteres para inglés de 545 KB en INT8.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La innovación técnica destacable es el uso de cuantización consciente del entrenamiento (QAT) en el modelo Pro y el empaquetado de todos los pesos en binarios compactos orientados a inferencia local en Rust y WebAssembly. El repositorio incluye además léxicos auxiliares: `ru_valid_hash.bin` con 1.469.896 formas, `ru_dict_nat.bin` con 260K palabras, `ru_eyo_nat.bin`, `en_dict_nat.bin` y `en_50k.txt`.

## Capacidades

- Corrección ortográfica y autocorrección en ruso a nivel de carácter (RuCore v3) y de frase (RuPhrase v3, Tolk Pro v5).
- Predicción y completado de palabras y frases en ruso con contexto derecho (97,70 % de recall declarado en Tolk Pro v5).
- Corrección ortográfica en inglés a nivel de carácter (EnCore v1).
- Clasificación de tono mediante RuGuard, un clasificador de 512 KiB.
- Validación léxica con diccionarios integrados (1,47 millones de formas en ruso, 260K palabras, 50K palabras en inglés).
- Ejecución 100 % local sin conexión de red, con soporte de despliegue en Rust y WebAssembly.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Teclado móvil o de escritorio con autocorrección sin conexión: los modelos de 545 KB a 17,66 MB se ejecutan en el dispositivo en Rust/WASM, de modo que la corrección de pulsaciones y la predicción de palabras funcionan sin enviar texto a ningún servidor.
- Aplicaciones de mensajería con requisitos de privacidad: al no transmitir datos (0 bytes to network), encaja en entornos donde el contenido del usuario no puede salir del dispositivo, como apps de mensajería cifrada o herramientas internas.
- Corrección de texto en ruso en procesadores de texto o formularios web: RuPhrase v3 y Tolk Pro v5 permiten sugerir correcciones a nivel de frase y reducir errores tipográficos en entradas de usuario.
- Detección de tono en comunicaciones: RuGuard puede clasificar el tono de un mensaje antes de enviarlo, útil en clientes de correo o chats para avisar al usuario de un tono inadecuado.
- Procesamiento de texto en entornos con recursos muy limitados: los modelos en INT8 y Q6-QAT caben en memoria de dispositivos embebidos o navegadores, lo que permite integrar corrección ortográfica en extensiones o aplicaciones web sin backend.
- Normalización y validación léxica de corpus en ruso e inglés: los léxicos incluidos (1.469.896 formas rusas, 260K palabras, 50K palabras inglesas) sirven para filtrar y validar tokens en pipelines de datos o en correctores de diccionario.
- Soporte bilingüe ru/en en herramientas de escritura: EnCore v1 y los modelos rusos cubren ambos idiomas en una misma aplicación, útil para usuarios que alternan entre ruso e inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo declara dos métricas internas para Tolk Pro v5: 0 % de tokens `<UNK>` y 97,70 % de recall de contexto derecho. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de benchmarks de corrección ortográfica comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en todos los modelos; Tolk Pro v5 ocupa 17,66 MB y el conjunto completo del repositorio pesa 0,1 GB.
- GPU recomendadas: no requiere GPU; está diseñado para CPU y para ejecución en WebAssembly.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada (móviles, navegadores, sistemas embebidos).
- Opciones de despliegue: inferencia nativa en Rust y compilación a WebAssembly; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de parámetros comparables para establecer una comparativa con alternativas de la misma categoría (correctores ortográficos neuronales locales). La información disponible no permite comparar parámetros, contexto ni rendimiento con otros modelos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tolk Neural Keyboard Weights | No disponible (tamaños de 545 KB a 17,66 MB) | No disponible | No disponible | MIT | Hugging Face (0 descargas) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo cubre ruso e inglés; no hay soporte documentado para otros idiomas.
- No se han publicado benchmarks externos ni evaluaciones independientes, por lo que las métricas declaradas (0 % `<UNK>`, 97,70 % de recall) provienen únicamente del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No se documentan sesgos conocidos ni tasas de alucinación; al tratarse de modelos de corrección y clasificación, el riesgo principal es sugerir correcciones erróneas en nombres propios, jerga o dominios especializados.
- La licencia MIT permite uso comercial, pero no se especifican condiciones adicionales sobre atribución ni sobre el uso de los léxicos incluidos.
- Los formatos de pesos son binarios propios (.bin, NRP3) y no son compatibles directamente con frameworks estándar como transformers, lo que limita su integración a la implementación de Tolk en Rust/WASM.
- No se detalla la longitud de contexto ni el comportamiento en textos largos.

## Enlaces

- Hugging Face: https://huggingface.co/Pulse114/tolk-weights
- Repositorio de Tolk: https://github.com/Oxyg1/tolk
