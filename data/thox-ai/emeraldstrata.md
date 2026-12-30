# Thox-ai/EmeraldStrata

## Resumen

EmeraldStrata es, a pesar del identificador con el que se distribuye en Hugging Face, un motor de inferencia de GGUF y no un modelo de lenguaje. Lo desarrolla THOX.ai como reescritura en el lenguaje Emerald del motor RustingStrata de Vasyl Trefilov, con el objetivo de ejecutar modelos GGUF de forma local y «local-first» sobre CPU, sin dependencia de GPU.

La versión publicada es la 0.1.0, una vista previa solo para CPU, en estado de reescritura en curso. Ejecuta modelos de las familias Qwen3, Qwen3.5, sus variantes mixture-of-experts y Qwen3-Next, además de MiniCPM5 y «Recursive Flint», con paridad bit a bit verificada frente al motor original en 10.288.896 bits de logits comparados y cero diferencias.

Es relevante ahora porque documenta con números reales de validación (702 pruebas en Linux y Apple silicon) el estado de una reescritura de bajo nivel, y porque su rendimiento actual es explícitamente bajo: entre 2,2 y 4,7 tokens por segundo en dos núcleos compartidos, al no estar portados los kernels rápidos de CPU. No es apto para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia GGUF (no es un modelo); reescritura en Emerald de RustingStrata |
| Parametros totales | No aplica (motor, no modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (la comparación más larga validada fue de unos 24 tokens) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, IQ4_XS, UD-IQ1_S verificados; 20 de los 38 formatos de pesos no comprobados |
| Idiomas soportados | Inglés (según la etiqueta de idioma de la ficha) |
| Licencia | RustingStrata License 1.0 |
| Formato de pesos | GGUF (entrada); binarios `tar.gz` para Linux x86-64 y macOS arm64 |

## Arquitectura y entrenamiento

No hay entrenamiento: EmeraldStrata es un runtime de inferencia. Su arquitectura funcional consiste en un binario nativo por plataforma que carga ficheros GGUF y expone un subcomando `generate` con modo `--chat` y la opción `--no-think` para desactivar las etiquetas think de los modelos Qwen3. El subcomando `info MODEL.gguf` informa de si un fichero puede ejecutarse.

En cuanto a la cobertura de arquitecturas, el motor reconoce las etiquetas `qwen3`, `qwen35`, `qwen3moe`, `qwen35moe`, `qwen3next`, `minicpm5_moe` y `flint`. De 138 módulos Rust, 35 están completos, 81 tienen la lógica central y 22 no han empezado. La validación se hizo comparando bit a bit cada logit producido por el motor Emerald frente al motor Rust con el mismo fichero y los mismos tokens.

| Modelo validado | Logits comparados | Bits distintos |
|---|---:|---:|
| Qwen3-0.6B Q8_0 | 1.823.232 | 0 |
| Qwen3-0.6B Q4_K_M | 1.823.232 | 0 |
| Qwen3-0.6B IQ4_XS | 1.823.232 | 0 |
| Qwen3-0.6B UD-IQ1_S | 1.823.232 | 0 |
| Qwen3.5-0.8B Q4_K_M | 2.979.840 | 0 |
| Siete modelos sintéticos pequeños | 16.128 | 0 |
| Total | 10.288.896 | 0 |

El informe de validación reconoce además qué no se ha comprobado: contextos largos, modelos mixture-of-experts reales (solo ficheros sintéticos pequeños), muestreo con temperatura, 20 de los 38 formatos de pesos, Windows y Linux sobre ARM.

## Capacidades

- Carga y ejecución de ficheros GGUF de Qwen3 y Qwen3.5 (solo texto) con paridad bit a bit frente al motor Rust.
- Inspección de compatibilidad de un fichero mediante `./emeraldstrata info MODEL.gguf`.
- Generación de texto por línea de comandos con `generate --model ... --prompt ...`.
- Modo conversacional con `--chat` y desactivación de las etiquetas think con `--no-think`.
- Soporte declarado, aunque solo con ficheros sintéticos pequeños, de `qwen3moe`, `qwen35moe`, `qwen3next`, `minicpm5_moe` y `flint`.
- No soporta todavía: CUDA, Vulkan, HIP, servidor, página de chat, visión, herramientas (tool calling) y doce familias de modelos adicionales, entre ellas DeepSeek, Gemma 4 y GLM.
- No hay capacidades de agentes, razonamiento multi-paso gestionado ni multilingüismo más allá del inglés declarado.

## Casos de uso

- Evaluación de portes de motores de inferencia: comparar logits bit a bit entre dos implementaciones sobre el mismo GGUF permite detectar regresiones numéricas en kernels, como las dos faltas que las primeras 690 pruebas no detectaron.
- Inferencia local en CPU sin GPU: el binario Linux x86-64 solo exige AVX2 y glibc 2.34 o superior, lo que permite ejecutar Qwen3-0.6B en equipos sin acelerador dedicado.
- Desarrollo y pruebas en Apple silicon: la compilación macOS arm64 (macOS 15 o superior) permite validar el motor en portátiles con chip Apple.
- Prototipado de cuantizaciones GGUF: al haber verificado Q8_0, Q4_K_M, IQ4_XS y UD-IQ1_S con cero diferencias de bits, sirve para comprobar la decodificación de bloques de cuantización en entornos de ingeniería.
- Estudio de lenguajes de sistemas: el proyecto ejemplifica una reescritura de 138 módulos de Rust a Emerald y sirve de referencia metodológica para migraciones con validación numérica.
- Pruebas de integración en CI: las 702 pruebas pasan en Linux y Apple silicon y se ejecutan sobre un binario con SHA-256 publicado, lo que encaja en pipelines de verificación reproducibles.
- No es adecuado para atención al cliente, generación de código en producción ni cargas con contexto largo: no hay servidor, ni herramientas, ni validación por encima de unos 24 tokens de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos en la información disponible. Los únicos datos de rendimiento son del motor:

| Modelo y cuantización | Velocidad | Entorno |
|---|---|---|
| Qwen3-0.6B Q8_0 | 4,5 a 4,7 tokens/s | Dos núcleos de servidor compartidos |
| Qwen3.5-0.8B Q4_K_M | 2,2 a 2,3 tokens/s | Dos núcleos de servidor compartidos |

Se trata de una sola ejecución por configuración y el propio autor pide leerlas como aproximadas, ya que los kernels rápidos de CPU no están portados.

## Requisitos de hardware

- VRAM: no aplica en la versión 0.1.0; es una vista previa solo para CPU y las rutas CUDA, Vulkan y HIP no están implementadas.
- CPU Linux x86-64: requiere AVX2 y glibc 2.34 o superior (por ejemplo, Ubuntu 22.04). No existe compilación para Linux ARM.
- macOS: requiere Apple silicon y macOS 15 o superior; el binario no está notarizado por Apple y el sistema bloquea la copia guardada desde el navegador, por lo que debe descargarse con `curl`.
- Cabe en cualquier GPU de consumo en la práctica porque no usa GPU; los modelos probados son de 0,6B y 0,8B de parámetros.
- Opciones de despliegue: binario `emeraldstrata` desde la release de GitHub; no hay integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,5 a 4,7 tokens/s con Qwen3-0.6B Q8_0 y 2,2 a 2,3 tokens/s con Qwen3.5-0.8B Q4_K_M en dos núcleos compartidos. Ningún dispositivo THOX ha ejecutado el motor.

## Comparativa con modelos similares

| Aspecto | EmeraldStrata 0.1.0 | RustingStrata (original) | llama.cpp |
|---|---|---|---|
| Tipo | Motor GGUF en Emerald | Motor GGUF en Rust | Motor GGUF en C/C++ |
| Aceleración por GPU | No (solo CPU) | No disponible | Sí, amplia |
| Paridad numérica | Bit a bit frente a RustingStrata | Referencia | No disponible |
| Cuantizaciones verificadas | 4 de 38 formatos | No disponible | No disponible |
| Servidor, chat y herramientas | No | No disponible | Sí |
| Licencia | RustingStrata 1.0 | RustingStrata 1.0 | No disponible |
| Estado | Vista previa de ingeniería, reescritura en curso | Original del que deriva | Maduro |

## Limitaciones y advertencias

- Es un motor, no un modelo: no debe evaluarse por parámetros ni por calidad generativa, sino como runtime.
- Estado de vista previa de ingeniería: el propio autor pide no usarlo en producción.
- Rendimiento bajo por la ausencia de kernels rápidos de CPU, con una única medición por configuración.
- Sin soporte de GPU (CUDA, Vulkan, HIP) ni de servidor, página de chat, visión o herramientas.
- Doce familias de modelos sin implementar, entre ellas DeepSeek, Gemma 4 y GLM.
- Los modelos mixture-of-experts y Qwen3-Next solo se han validado con ficheros sintéticos pequeños, no con pesos reales.
- Contexto sin validar: la comparación más larga fue de unos 24 tokens.
- Sin validación de muestreo con temperatura; 20 de los 38 formatos de pesos no comprobados.
- Plataformas sin cubrir: Windows y Linux sobre ARM; ningún dispositivo THOX lo ha ejecutado.
- Licencia RustingStrata License 1.0: permite uso en productos y servicios comerciales, pero prohíbe vender el motor o el acceso a él como servicio de inferencia.
- Riesgo de alucinación: no evaluado, ya que el proyecto no publica medidas de calidad de los modelos que ejecuta.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/EmeraldStrata
- Código fuente: https://github.com/Thox-ai/EmeraldStrata
- Release v0.1.0: https://github.com/Thox-ai/EmeraldStrata/releases/tag/v0.1.0
- Guía rápida: https://github.com/Thox-ai/EmeraldStrata/blob/main/docs/QUICKSTART.md
- Guía de usuario: https://github.com/Thox-ai/EmeraldStrata/blob/main/docs/USER_GUIDE.md
- Informe de validación: https://github.com/Thox-ai/EmeraldStrata/blob/v0.1.0/docs/VALIDATION.md
- Trabajo pendiente (cola): https://github.com/Thox-ai/EmeraldStrata/blob/main/docs/QUEUE.md
- Licencia: https://huggingface.co/Thox-ai/EmeraldStrata/blob/main/LICENSE.md
- Anuncio en THOX.ai: https://www.thox.ai/news/emeraldstrata
- Proyecto original RustingStrata: https://github.com/RustingStudio/RustingStrata
- Lenguaje Emerald: https://github.com/ttracx/emerald
- Modelo de ejemplo Qwen3-0.6B-GGUF: https://huggingface.co/Qwen/Qwen3-0.6B-GGUF
