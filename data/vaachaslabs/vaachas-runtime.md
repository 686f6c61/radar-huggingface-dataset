# VaachasLabs/vaachas-runtime

## Resumen

Vaachas Runtime es un runtime de inferencia binario distribuido por VaachasLabs en el repositorio `VaachasLabs/vaachas-runtime`. No es un modelo de lenguaje propiamente dicho, sino el ejecutable necesario para cargar y servir el modelo Ternary Vaachas 1.0 30B, que emplea un formato GGUF comprimido propietario incompatible con llama.cpp estándar, LM Studio, Ollama y otros runners GGUF genéricos.

El repositorio (6,9 GB, actualizado el 28 de diciembre de 2026) publica paquetes autocontenidos para CUDA, CPU x86-64, CPU aarch64, Apple Silicon con Metal y Vulkan, todos con binarios `llama-server` derivados de llama.cpp bajo licencia MIT y con atestaciones de procedencia sigstore generadas en CI público. Incluye además decodificación especulativa mediante presets (`--spec none`, `--spec ngram`, `--spec dflash`) con coberturas de plataforma y ganancias medidas explícitamente documentadas.

Su relevancia radica en que permite ejecutar un modelo ternario de 30B en hardware de consumo sin recompilar nada y con un único binario, pero introduce una dependencia de proveedor clara: el formato comprimido solo lo entiende este runtime, lo que condiciona portabilidad, auditoría y despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de inferencia binario derivado de llama.cpp (no aplica al runtime como modelo; el modelo objetivo es Ternary Vaachas 1.0 30B, arquitectura no disponible) |
| Parametros totales | No aplica (runtime); 30B en el modelo objetivo |
| Parametros activos | No disponible |
| Longitud de contexto | Configurable por flag `-c`; ejemplos de la documentación: 16384 en CUDA y macOS, 8192 en CPU |
| Tipos de cuantizacion | Runtime compatible con GGUF comprimido propietario (formato vaachas); variable de entorno `VAACHAS_V2_Q8=1` activa la ruta rápida de decodificación en AVX2. El modelo objetivo es ternario. Detalle completo de tipos no disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT (binarios y código fuente); bibliotecas OpenSSL empaquetadas bajo Apache 2.0; CUDA runtime, cuBLAS y NCCL bajo términos propietarios de NVIDIA |
| Formato de pesos | GGUF comprimido propietario para el modelo; binarios tar.gz autocontenidos para el runtime |

## Arquitectura y entrenamiento

El runtime se deriva de llama.cpp y su código fuente es publicable y diffable contra el upstream, con builds reproducibles generados por CI público y atestaciones sigstore. Los paquetes son autocontenidos: los binarios localizan sus bibliotecas mediante `rpath` (`$ORIGIN` / `@loader_path`), y el paquete CUDA incluye cudart, cuBLAS, NCCL y OpenSSL, de modo que solo requiere un driver NVIDIA en Ubuntu 22.04 o superior, sin toolkit CUDA ni ruedas de pip.

La innovación principal es el soporte de un tipo de peso comprimido específico del formato vaachas, junto con decodificación especulativa unificada mediante `--spec`. Para `dflash` se necesita el modelo borrador `dflash-Muse-Glimmer-1.5-30B-Q8_0.gguf`, verificado por sha256, que añade aproximadamente 3,4 GB de memoria GPU. No hay información sobre datos de entrenamiento ni sobre el proceso de alineación, ya que se trata de un runtime y no de un modelo entrenado.

## Capacidades

- Servidor HTTP compatible con la interfaz de `llama-server` de llama.cpp, con parámetros `-m`, `-ngl`, `-c`, `-np`, `--host` y `--port`.
- Carga modelos con layout GGUF comprimido propietario que los runners GGUF genéricos no pueden leer.
- Decodificación especulativa con tres presets: `none` (por defecto), `ngram` y `dflash`.
- Ejecución en CUDA (sm_80, sm_86, sm_89 y sm_90 con cubins y fallback PTX sm_80), CPU x86-64 con AVX2 mínimo y AVX-512 automático, CPU aarch64, Apple Silicon con Metal (experimental) y Vulkan (kernels validados solo en NVIDIA).
- Scripts de inicio rápido `vaachas-quickstart.sh` y `vaachas-quickstart.ps1` (ruta WSL2 en Windows) que detectan hardware, descargan, verifican checksum y lanzan el servidor.
- Repacking de pesos en carga en el runtime de CPU, orientado a la ruta rápida de decodificación.
- No dispone de capacidades de visión, audio, tool calling ni razonamiento multi-paso propias: dependen del modelo cargado, no del runtime.

## Casos de uso

- Ejecutar Ternary Vaachas 1.0 30B en un equipo con GPU NVIDIA de consumo: el paquete CUDA permite lanzar el servidor con un solo comando (`-ngl 99 -c 16384`) sin instalar toolkits ni entornos Python, gracias a que el paquete incluye todas las bibliotecas en userspace.
- Despliegue en servidores sin GPU con AVX2 o AVX-512: el runtime de CPU x86-64 con `VAACHAS_V2_Q8=1` ofrece una ruta de decodificación rápida en máquinas con 24 GB de RAM como mínimo (32 GB recomendado), útil cuando no hay acelerador disponible.
- Inferencia en Apple Silicon: el paquete macOS con Metal permite probar el modelo en M1-M4 con 32 GB o más de memoria unificada, aunque la ruta está marcada como experimental y sin validación en hardware físico.
- Aceleración de un solo usuario con decodificación especulativa: activar `--spec ngram` en CUDA ofrece aproximadamente 1,4x de mejora medida sin memoria adicional, adecuado para asistentes interactivos de un único stream (no usar con batching continuo de varios slots).
- Exploración de decodificación especulativa agresiva: `--spec dflash` alcanza 2,3x de velocidad de decode frente a denso en CUDA, útil en experimentación con modelos borrador, aunque la validación de calidad está pendiente.
- Verificación de cadena de suministro en producción: los binarios publicados incluyen atestaciones sigstore y sha256 verificables, lo que permite integrar el runtime en pipelines con controles de integridad y trazabilidad del código fuente.
- Evaluación de portabilidad multiplataforma: los paquetes Vulkan y aarch64 permiten distribuir una misma interfaz de servidor en distintos entornos, aunque con las limitaciones de validación documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentación del runtime sí aporta mediciones de velocidad relativa para decodificación especulativa:

| Preset | CUDA GPU | Apple Silicon Metal | CPU |
|---|---|---|---|
| `--spec ngram` | ~1,4x en velocidad de usuario único, sin memoria extra | No probado | Casi neutro (+6% en el mejor caso) |
| `--spec dflash` | 2,3x en decode de un solo stream frente a denso; experimental y sin validación de calidad | No probado en alpha; nunca ejecutar en Metal (puede no inicializar) | Más lento que denso: 1,6 frente a 2,8 tok/s en Xeon AVX-512 |

## Requisitos de hardware

- GPU CUDA: cubins para sm_80, sm_86, sm_89 y sm_90 con fallback PTX sm_80, es decir, A100, RTX 30/40 y H100, entre otras.
- Memoria GPU adicional para especulación: `dflash` añade aproximadamente 3,4 GB medidos.
- CPU x86-64: AVX2 como mínimo, AVX-512 aprovechado automáticamente; repacking de pesos en carga.
- RAM en CPU: aproximadamente 15-16 GB en ejecución, sobre una máquina con 24 GB mínimo y 32 GB recomendado; el swap no sirve porque la decodificación recorre todos los pesos en cada token.
- Apple Silicon: macOS 15 o superior con Metal, 32 GB o más de memoria unificada recomendados; experimental y sin validación en hardware físico.
- Vulkan: paquete para Linux x86-64 con kernels validados únicamente en NVIDIA y nunca ejecutados en drivers AMD o Intel.
- aarch64: paquete solo CPU para Linux aarch64.
- Opciones de despliegue: el propio `llama-server` incluido en cada paquete, servido vía HTTP en localhost (por ejemplo, puerto 8080). No hay soporte de vLLM, Ollama ni TGI documentado.
- Latencia y throughput: la única cifra publicada es 2,8 tok/s (denso) frente a 1,6 tok/s con `dflash` en un Xeon AVX-512; para CUDA solo se publican ratios relativos, no tokens por segundo absolutos.

## Comparativa con modelos similares

| Runtime | Tipos de peso propietarios | Plataformas | Decodificación especulativa | Licencia | Despliegue estándar |
|---|---|---|---|---|---|
| Vaachas Runtime | Sí (GGUF comprimido vaachas) | CUDA, CPU x86-64/aarch64, Metal (experimental), Vulkan (parcial) | `ngram` y `dflash` con cobertura desigual | MIT, con bibliotecas NVIDIA propietarias en el paquete CUDA | Binario `llama-server` propio |
| llama.cpp | No | Muy amplia, incluida AMD e Intel | Upstream con decodificación especulativa genérica | MIT | Ampliamente integrado |
| LM Studio | No | Desktop Windows, macOS, Linux | Limitada | Proprietaria | Aplicación de escritorio |
| Ollama | No | macOS, Linux, Windows | Limitada | MIT | CLI y servidor gestionado |

La comparativa con modelos concretos de 30B no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de proveedor: el modelo ternario usa un layout GGUF comprimido que llama.cpp estándar, LM Studio, Ollama y runners GGUF genéricos no pueden cargar; migrar a otro stack obliga a reconvertir pesos o a mantener este runtime.
- Cobertura de plataformas desigual: Metal es experimental y no está validado en M1-M4 físicos; Vulkan solo se ha probado en NVIDIA; la ruta dflash nunca debe ejecutarse en Metal y puede no inicializar.
- Decodificación especulativa restringida a un único usuario: no debe activarse con batching continuo de varios slots.
- `dflash` no garantiza estabilidad bit a bit en modo greedy y la validación de calidad está pendiente; en CPU resulta más lento que la decodificación densa.
- En CPU el cuello de botella es el cómputo, por lo que el swap no sustituye a la RAM: sin 24 GB reales el rendimiento cae de forma crítica.
- Licencia y redistribución: los binarios son MIT, pero el paquete CUDA redistribuye cudart, cuBLAS y NCCL bajo términos propietarios de NVIDIA, lo que condiciona su redistribución comercial.
- El repositorio tiene 0 descargas y 1 like, y se creó el 25 de diciembre de 2026: la madurez y el soporte de la comunidad son mínimos.
- No se especifican idiomas soportados, ni datos de sesgo o alucinación; esas propiedades dependen del modelo objetivo, no del runtime.
- La documentación del propio autor advierte de que los informes de fallos en rutas no probadas son bienvenidos como issues, señal de que partes del soporte multiplataforma no están validadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VaachasLabs/vaachas-runtime
- Modelo objetivo: https://huggingface.co/VaachasLabs/Ternary-Vaachas-1.0-30B-GGUF
- Código fuente del runtime: https://github.com/VaachasLabs/vaachas-runtime
- Upstream llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación de estabilidad de salida de DFlash (ruta en el repositorio del runtime): `docs/DFLASH-OUTPUT-STABILITY-v1.md`
- Documentación de decodificación especulativa (ruta en el repositorio del runtime): `docs/speculative.md`
