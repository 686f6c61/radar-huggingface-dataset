# nnopt-dev/Bonsai-Image-Ternary-4B-OpenCL

## Resumen

Bonsai-Image-Ternary-4B-OpenCL es un port de inferencia para Android del modelo de generación de imágenes texto-a-imagen Bonsai Image, desarrollado originalmente por Prism ML a partir de `prism-ml/bonsai-image-ternary-4B-unpacked`. El repositorio, publicado por nnopt-dev, no contiene un modelo nuevo entrenado desde cero, sino el runtime propio de nnopt (C++ y kernels OpenCL, con código fuente y binario precompilado para Android) junto con los pesos convertidos a un formato propietario (ficheros `.bin` con índices `.idx`) que ejecutan el modelo en la GPU Adreno 840 del Samsung Galaxy S26+.

El objetivo es claro: llevar un modelo de difusión texto-a-imagen de aproximadamente 4.000 millones de parámetros a un teléfono de consumo, sin servidores ni motores de inferencia de terceros. Para ello se emplea cuantización ternaria (2 bits más escala bf16 por cada 128 pesos) en las capas lineales de los bloques del DiT, manteniendo el codificador de texto Qwen3, el VAE y el resto de pesos en bf16, con activaciones y acumulación en fp32.

La relevancia actual reside en la verificación sobre hardware real: nnopt publica métricas medidas en un Galaxy S26+ (35,2 s por imagen a 512x512, 5.728 MB de pico de memoria, tiempo de carga de 1,13 s) y una comprobación de determinismo byte a byte de la conversión de pesos. Es un caso práctico de despliegue on-device con licencia Apache 2.0, aunque limitado a una arquitectura de GPU concreta y sin datos publicados de calidad de generación más allá de la coincidencia numérica con el código de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión texto-a-imagen: codificador de texto Qwen3, transformer DiT con lineales ternarias y decodificador VAE |
| Parametros totales | Aproximadamente 4.000 millones (denominación "4B"); desglose exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de prompt en el codificador de texto (según la verificación publicada) |
| Tipos de cuantizacion | Ternaria 2 bits + escala bf16 por cada 128 pesos en lineales del DiT; bf16 en codificador de texto, VAE y resto de pesos; activaciones y acumulación fp32 |
| Idiomas soportados | No disponible (el prompt de ejemplo está en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bin` con índices `.idx` (formato propio de nnopt), `tokenizer.json`; no se distribuyen safetensors ni GGUF en este repo |
| Resolución de salida | 512x512 (verificada) |
| Tamaño del repositorio | 7,7 GB |
| Dispositivo verificado | Samsung Galaxy S26+, Android 16, Snapdragon 8 Elite Gen 5 (SM8850), GPU Adreno 840 |
| Runtime | Runtime C++ con kernels OpenCL propio de nnopt (sin otros motores) |
| Memoria pico | 5.728 MB |
| Tiempo por imagen | 35.181 ms (transformer 10,0 s; decodificador VAE 4,0 s; codificador de texto y resto del cómputo el resto) |
| Tiempo de carga | 1,13 s |

## Arquitectura y entrenamiento

La arquitectura subyacente es un pipeline de difusión texto-a-imagen compuesto por tres piezas: un codificador de texto Qwen3 que procesa el prompt (hasta 512 tokens), un transformer de difusión (DiT) que realiza los pasos de denoising y un decodificador VAE que convierte la representación latente en imagen RGB de 512x512. El port de nnopt mantiene las lineales de los bloques DiT en formato ternario empaquetado (2 bits con escala bf16 cada 128 pesos) y deja el codificador de texto, el VAE y el resto de pesos en bf16, con activaciones y acumulación en fp32.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si hubo etapas de RLHF o DPO; esos detalles pertenecen a la model card del modelo base de Prism ML y no se incluyen en la información proporcionada. La innovación técnica destacable de este repositorio no es el entrenamiento, sino la conversión determinista de pesos (`tools/convert.py` y `tools/tokjson.py` producen ficheros byte a byte idénticos sobre los pesos originales fijados por revisión) y la verificación numérica contra el código de referencia del modelo, con un error absoluto máximo de 0,062 frente a una tolerancia de rtol 0,01 y atol 0,01xrms en 2 de 2 casos.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (texto a imagen) a resolución 512x512.
- Control de semilla (`--seed`) para reproducibilidad de la generación.
- Exportación de la imagen resultante a PNG y de métricas de ejecución a JSON.
- Ejecución completamente local en GPU móvil, sin conexión a servicios externos.
- Codificador de texto Qwen3 con ventana de 512 tokens para prompts.
- Precisión mixta con lineales ternarias, orientada a reducir huella de memoria en dispositivos móviles.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking.

## Casos de uso

- Generación de imágenes en el propio dispositivo: la aplicación usa el runtime OpenCL para producir una imagen de 512x512 en unos 35 s sin enviar el prompt a ningún servidor, lo que resulta adecuado para escenarios de privacidad en los que el texto no debe salir del teléfono.
- Prototipado de funciones creativas en apps Android: un equipo puede integrar el binario precompilado y el script `run.sh` para validar la calidad de generación antes de comprometerse con infraestructura en la nube.
- Demostraciones y ferias sin conectividad: al necesitar solo unos 6 GB de RAM libre y 7 GB de almacenamiento, el modelo cabe en un teléfono de gama alta y permite demostrar generación de imágenes en entornos con red limitada.
- Evaluación de cuantización ternaria en producción: investigadores pueden comparar las salidas del port con las del modelo base para estudiar el impacto de las lineales de 2 bits en la calidad visual, usando el error máximo de 0,062 como referencia numérica.
- Automatización de pruebas de regresión de hardware: el script de despliegue y el kit de verificación permiten comprobar que una nueva versión del runtime o del driver Adreno sigue coincidiendo con el código de referencia.
- Base para ports a otros dispositivos: el código C++ y los kernels OpenCL publicados sirven como punto de partida para adaptar el pipeline a otras GPU móviles, aunque el binario incluido está verificado únicamente en el Galaxy S26+.
- Generación de recursos gráficos de baja resolución en flujos offline: con salida de 512x512 y control de semilla, encaja en la creación de borradores o variaciones que después se refinan en un equipo de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de generación (FID, CLIP score u otros) en la información disponible. Los únicos datos de rendimiento publicados son las métricas de ejecución y la verificación numérica frente al código de referencia:

| Metrica | Valor |
|---|---|
| Casos de verificación superados | 2 de 2 |
| Error absoluto máximo | 0,062 (tolerancia rtol 0,01, atol 0,01xrms) |
| Tiempo por llamada | 35.181 ms (35,2 s) |
| Tiempo del transformer | 10,0 s |
| Tiempo del decodificador VAE | 4,0 s |
| Tiempo de carga | 1,13 s |
| Memoria pico | 5.728 MB |
| Resolución | 512x512 |
| Tokens de prompt | 512 |

## Requisitos de hardware

- GPU: Adreno 840 (verificada en Samsung Galaxy S26+ con Snapdragon 8 Elite Gen 5 y Android 16). No se garantiza funcionamiento en otras GPU Adreno.
- Memoria: aproximadamente 6 GB de RAM libre en el dispositivo; pico medido de 5.728 MB.
- Almacenamiento: aproximadamente 7 GB libres para los pesos y el runtime.
- Herramientas en el host: `adb` para el despliegue; para reconstruir desde los pesos originales, Linux x86-64 o macOS arm64 con git, curl, python3 (venv), unzip y la CLI `hf`, además de NDK r27d y numpy.
- Despliegue: runtime propio de nnopt (C++ y OpenCL) mediante `fetch.sh`, `deploy.sh` y `run.sh`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 35,2 s por imagen de 512x512 en el dispositivo verificado; tiempo de carga de 1,13 s.
- Throughput: no disponible más allá del tiempo por llamada.
- No cabe en GPU de escritorio de consumo mediante este runtime, ya que está compilado para Android y OpenCL móvil; no se publican requisitos de VRAM para A100, H100 o RTX 4090.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparación se limita a lo que puede contrastarse con el modelo base:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai-Image-Ternary-4B-OpenCL (este repo) | ~4B | 512 tokens de prompt | `.bin` + `.idx` (runtime nnopt) | Apache 2.0 | Hugging Face, verificado en Galaxy S26+ |
| prism-ml/bonsai-image-ternary-4B-unpacked (base) | ~4B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |

No se conocen otros modelos de la misma categoría con datos verificables en la información disponible; cualquier comparación con alternativas de texto-a-imagen on-device requeriría benchmarks que aquí no se aportan.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado por nnopt: los pesos y la arquitectura son de Prism ML; el trabajo de nnopt es el port y la optimización para hardware concreto.
- Verificación limitada a una sola GPU y un solo dispositivo (Adreno 840 en Galaxy S26+); no hay garantías de funcionamiento en otros teléfonos, versiones de Android o drivers.
- Resolución fija de 512x512 y prompts de hasta 512 tokens; no se documenta soporte para resoluciones mayores ni prompts más largos.
- Tiempo de generación de 35,2 s por imagen, adecuado para uso interactivo pausado pero no para generación en tiempo real.
- La cuantización ternaria de las lineales del DiT puede degradar la calidad visual frente al modelo en bf16; no se publican métricas de calidad (FID, CLIP) que permitan cuantificar esa pérdida.
- No se dispone de información sobre sesgos del modelo base, idiomas soportados ni riesgo de alucinación visual; la model card del modelo original no se incluye en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio y del modelo base por si hubiera atribuciones adicionales.
- El formato de pesos es propietario (`.bin` + `.idx`); no se distribuyen safetensors ni GGUF, lo que dificulta reutilizar los pesos en otros motores sin pasar por las herramientas de conversión.
- La reconstrucción desde los pesos originales exige fijar una revisión concreta del modelo base y un entorno de compilación específico (NDK r27d); cambios en dependencias pueden romper la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nnopt-dev/Bonsai-Image-Ternary-4B-OpenCL
- Carpeta del port: https://huggingface.co/nnopt-dev/Bonsai-Image-Ternary-4B-OpenCL/tree/main/sm8850-gpu-ternary
- Modelo base: https://huggingface.co/prism-ml/bonsai-image-ternary-4B-unpacked
- Plataforma nnopt: https://nnopt.dev
