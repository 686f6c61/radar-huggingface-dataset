# Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix

## Resumen

Llama-3.2-1B-Instruct-Tenstorrent-Tensix es un paquete de pesos cuantizados de meta-llama/Llama-3.2-1B-Instruct, publicado por Xylolabs, preparado para ejecutarse sobre los NPU Tensix de Tenstorrent (Blackhole y Wormhole). No es un modelo nuevo: es una reempaquetado en formato de tiles Tensix (tt-metal/ttnn) con precisión de bloque (block floating point) específica por capa, de modo que el modelo de 1.23B parámetros pueda ejecutarse en aceleradores de Tenstorrent mediante el runner tensix-runner.

El repositorio ofrece dos variantes de precisión: una BFP4 (atención en `bfloat8_b` y MLP en `bfloat4_b`, con embeddings, norms y cabeza en `bf16`, 1.575 GB empaquetados) y otra BFP8 (atención y MLP en `bfloat8_b`, 1.95 GB). El modelo base es un transformer auto-regresivo con GQA y embeddings compartidos, entrenado con hasta 9T tokens y ajustado con SFT y RLHF; la versión cuantizada de Meta declara 8k de contexto, mientras que la versión no cuantizada declara 128k.

Es relevante ahora porque permite desplegar Llama 3.2 en hardware Tenstorrent con una degradación controlada y medida: el autor publica KL frente al modelo original y métricas de throughput en Blackhole, así como una comparación de precisión (top-1 84.59% en BFP4 frente a 97.86% en BFP8), lo que facilita evaluar el compromiso precisión/rendimiento antes de adoptar este paquete en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (Llama 3.2) con Grouped-Query Attention y embeddings compartidos |
| Parametros totales | 1.23B (según model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128k en el modelo base no cuantizado; 8k en la versión cuantizada de Meta (tabla de la model card) |
| Tipos de cuantizacion | BFP4 (atención `bfloat8_b`, MLP `bfloat4_b`; embeddings, norms y cabeza en `bf16`) y BFP8 (atención y MLP en `bfloat8_b`) |
| Idiomas soportados | Inglés, alemán, francés, italiano, portugués, hindi, español y tailandés (oficialmente soportados por Llama 3.2); el repo no lista idiomas específicos |
| Licencia | Llama 3.2 Community License y Acceptable Use Policy |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`); safetensors listado en tags del repo; 2.7 GB de tamaño total del repositorio |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 1B Instruct: transformer autorregresivo con atención de consultas agrupadas (GQA) y embeddings compartidos entre la capa de entrada y la cabeza de salida. Fue entrenado por Meta con una mezcla nueva de datos públicos en línea hasta 9T tokens, con corte de conocimiento en diciembre de 2023, y las versiones instruct se ajustaron con SFT y RLHF para alineamiento con preferencias humanas.

El trabajo de Xylolabs no altera la arquitectura, sino la representación numérica y el empaquetado: convierte los pesos en tiles Tensix con una precisión de bloque por carpeta, usando `bfloat4_b` y `bfloat8_b` (block floating point) para atención y MLP y manteniendo `bf16` en embeddings, normalizaciones y cabeza. El autor mide el impacto con KL divergencia sobre 8,188 posiciones de WikiText-2 y Wikipedia en coreano con chat template: 0.07910 de KL media y 84.59% de top-1 en BFP4, frente a 0.00119 y 97.86% en BFP8. En Blackhole, la decodificación codiciosa de 32 tokens coincide 32/32 con transformers en todas las filas medidas, con PCC mínimo por capa de 0.999986.

## Capacidades

- Generación de texto en modalidad texto a texto, orientada a diálogo multilingüe.
- Soporte de tareas de recuperación agéntica (agentic retrieval) y resumen, según la model card del modelo base.
- Generación de código, al estar el modelo base entrenado sobre texto multilingüe y código.
- Capacidad multilingüe oficial en inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Ejecución sobre NPU Tenstorrent (Blackhole y Wormhole) mediante `tensix-runner`, con trazas y kernels Tensix.
- No se documentan en la información disponible capacidades de tool calling, vision, audio ni modo de razonamiento extendido para este paquete.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta `bfp4-packed/` o `bfp8-packed/` con `tensix-runner` para ejecutar inferencia en placas Blackhole (TT-QuietBox 2) sin depender de CUDA, aprovechando el soporte nativo de tiles Tensix.
- Prototipado de cadenas de chat ligeras: el modelo base está ajustado con instrucciones y plantilla de chat, por lo que sirve para asistentes conversacionales de baja latencia en entornos con NPU dedicado.
- Evaluación de cuantización en producción propia: el autor publica KL y top-1 y el script de trazas permite reproducir la comparación BFP4 frente a BFP8 sobre datos propios antes de fijar una precisión.
- Aplicaciones de bajo consumo energético: las métricas publicadas indican 0.205 J/token en BFP4 con una Blackhole (65.6 W en modo estable), útil para despliegues con límite térmico o de vatios por tarjeta.
- Servicio multiusuario con tensor parallel: con 2 chips Blackhole en BFP4 se alcanzan 19,007.13 tokens/s en prefill de 512 y 382.47 tokens/s en generación de 128, adecuado para el backend de un pequeño asistente interno.
- Resumen y recuperación sobre documentos en los idiomas soportados: la model card de Llama 3.2 apunta explícitamente a casos de resumen y recuperación agéntica, y aquí se ejecutarían sobre NPU con la cuantización elegida.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decode trazado sin MTP, TT-NN 0.83.0):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 10,724.73 | 279.54 | 239.09 | 320.48 | 65.6 | 0.205 |
| `bfp4-packed/` | 2 | 19,007.13 | 382.47 | 325.38 | 427.12 | 111.9 | 0.262 |
| `bfp4-packed/` | 4 | 13,003.27 | 346.24 | 289.36 | 381.37 | 181.6 | 0.476 |
| `bfp8-packed/` | 1 | 13,300.56 | 243.77 | 212.08 | 264.82 | 67.5 | 0.255 |
| `bfp8-packed/` | 2 | 19,729.80 | 353.80 | 300.50 | 382.60 | 125.1 | 0.327 |
| `bfp8-packed/` | 4 | 18,677.63 | 350.56 | 300.34 | 381.81 | 190.6 | 0.499 |

Calidad frente al modelo original:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media | Top-1 |
|---|---|---:|---:|---:|
| BFP4 | Atención `bfloat8_b`, MLP `bfloat4_b`, resto `bf16` | 1.575 | 0.07910 | 84.59% |
| BFP8 | Atención y MLP `bfloat8_b`, resto `bf16` | 1.950 | 0.00119 | 97.86% |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible para este paquete; los datos de rendimiento son los anteriores.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Blackhole (TT-QuietBox 2, p300c) y Wormhole. No se documenta ejecución en GPU CUDA en el repositorio.
- Tamaño en disco: 1.575 GB para `bfp4-packed/` y 1.95 GB para `bfp8-packed/`; el repo completo ocupa 2.7 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole. El mejor throughput de prefill es con 2 chips (19,007.13 en BFP4 y 19,729.80 en BFP8 para pp512); con 4 chips el rendimiento baja respecto a 2 en varias métricas mientras el consumo sube a 181.6-190.6 W.
- Consumo y eficiencia: en una sola Blackhole, 65.6 W y 0.205 J/token en BFP4; 67.5 W y 0.255 J/token en BFP8.
- No se proporciona VRAM ni requisitos de GPU consumer en la información disponible.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) y la guía de Model Zoo de Xylolabs; se necesitan kernels Tensix (`--kernels /path/to/tensix-kernels`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-1B-Instruct-Tenstorrent-Tensix | 1.23B | 8k (versión cuantizada; 128k base) | Tiles Tensix BFP4/BFP8; NPU Tenstorrent | Llama 3.2 Community | Objetivo: Blackhole/Wormhole; KL 0.00119 en BFP8 |
| meta-llama/Llama-3.2-1B-Instruct | 1.23B | 128k | Safetensors BF16; GPU/CPU | Llama 3.2 Community | Modelo base de referencia; mayor contexto y precisión nominal |
| Llama-3.2-3B-Instruct | 3.21B | 128k | Safetensors; GPU/CPU | Llama 3.2 Community | Alternativa de mayor tamaño, sin empaquetado Tensix documentado aquí |

No se dispone en la información disponible de otros paquetes Tensix con los que comparar métricas directas.

## Limitaciones y advertencias

- La variante BFP4 reduce apreciablemente la fidelidad respecto al original: KL 0.07910 y top-1 84.59% frente a 0.00119 y 97.86% en BFP8. Para tareas sensibles conviene la carpeta BFP8.
- La versión cuantizada de Llama 3.2 declara 8k de contexto, no los 128k del modelo completo; no asumir ventanas largas.
- El paquete está atado a NPU Tenstorrent y a `tensix-runner` con kernels Tensix; no hay evidencia de ejecución directa en GPU CUDA.
- El repositorio no lista idiomas propios; la lista de idiomas proviene del modelo base y no se han medido tasas de error por idioma tras la cuantización.
- Los datos de rendimiento se midieron con batch 1 y decode trazado sin MTP en TT-NN 0.83.0 y una versión concreta de `tensix-runner`; los resultados pueden variar con otras versiones de driver o firmware.
- Licencia Llama 3.2 Community con Acceptable Use Policy: uso comercial permitido con condiciones, incluidas obligaciones de atribución ("Built with Llama") y política de nombres; revisar `LICENSE`, `USE_POLICY.md` y `NOTICE`.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de sus titulares.
- Repositorio recién publicado (0 descargas y 0 likes a fecha de la ficha): no hay evidencia de uso en producción ni histórico de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Runner: https://github.com/XylolabsInc/tensix-runner
- Guía de Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-1b-instruct-tenstorrent-tensix/
- Repositorio de referencia citado en la card (BFP GPTQ): https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencias arXiv citadas en tags: arxiv:2204.05149, arxiv:2405.16406
