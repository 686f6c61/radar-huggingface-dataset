# netprojects/Inkling-2-Mini-LayerFit-MLX-3bit

## Resumen

Inkling-2-Mini-LayerFit-MLX-3bit es una cuantización de precisión mixta en formato MLX del modelo Thinking Machines Inkling-2-Mini, preparada por NetProjects para su ejecución en Apple Silicon. El modelo base es un mixture-of-experts en bucle de 26.4B de parámetros totales con aproximadamente 3.4B activos por token, 24 capas de las cuales las doce centrales se ejecutan tres veces (48 pasadas por token), entrada de texto e imagen y hasta 1M de tokens de contexto.

El trabajo de this build se centra en el algoritmo LayerFit: en lugar de aplicar una cuantización uniforme, cada grupo de capas (y cada proyección dentro de ellas) recibe un formato y un número de bits distinto, elegido midiendo cuánto altera esa decisión a la salida del modelo. El resultado ocupa 14.1 GB más 0.64 GB del borrador de decodificación especulativa DSpark, y se posiciona como el build de cabecera para Macs de 32 GB de memoria unificada.

La relevancia práctica es que permite ejecutar en local un MoE multimodal de 26.4B con 1M de contexto y soporte de tool calling en una máquina de 32 GB, con un registro de fidelidad medido frente a la implementación original de Thinking Machines (95.9% de mismo siguiente token, KL medio de 0.0157, frente al 0.0424 de una cuantización 3-bit estándar del mismo tamaño).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts en bucle (inkling2_loop): 24 capas, las doce centrales repetidas tres veces; 48 pasadas de capa por token |
| Parametros totales | 26.4B (modelo base) |
| Parametros activos | Aproximadamente 3.4B por token |
| Longitud de contexto | Hasta 1M de tokens |
| Tipos de cuantizacion | Precisión mixta por capa (LayerFit): 3-bit afín grupo 128 en expertos enrutados de capas 18-23, NVFP4 nativo en expertos de capas 0-17 (salvo tres proyecciones), atención 8-bit (grupo 64) en capas 6, 8 y 12, 5-bit en capas 19-22, 6-bit en el resto; embeddings y capa de salida 5-bit; codificador de visión 4-bit; todo afín grupo 64 salvo indicación |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); borrador `mtp.safetensors` incluido; receta completa en `quant-recipe.json` |
| Tamaño del repositorio | 14.8 GB (14.1 GB de pesos + 0.64 GB de borrador) |
| Librería compatible | MLX-VLM 0.8.1 o superior desde PyPI; runtime opcional `inkling2-mlx` v0.2.9 |
| Revision del modelo base | `6e7c824` de `thinkingmachines/Inkling-2-Mini` |

## Arquitectura y entrenamiento

Inkling-2-Mini es un modelo mixture-of-experts con una estructura de bucle: cuenta con 24 capas de las cuales las doce intermedias se recorren tres veces, lo que suma 48 pasadas de capa por cada token generado. Sobre 26.4B de parámetros totales, el enrutado activa aproximadamente 3.4B por token. El modelo acepta tanto texto como imagen (pipeline `image-text-to-text`) e incluye un codificador de visión, que en esta build se cuantiza a 4 bits con grupo 64 en formato afín.

Un aspecto destacable de esta distribución es que incorpora el borrador de decodificación especulativa DSpark (`mtp.safetensors`, 0.64 GB), lo que permite acelerar la decodificación sin cargar un modelo auxiliar externo. La cuantización no es uniforme: el algoritmo LayerFit mide individualmente cada proyección de cada capa para determinar cuánto afecta el recorte de bits a la salida del modelo, y busca la receta que minimiza la divergencia respecto al original a un tamaño fijo. Los expertos enrutados de las capas 0-17 se conservan en NVFP4 nativo de MLX sin modificar (salvo la puerta y la proyección `down` de la capa 14 y la proyección `up` de la capa 15, pasadas a 3-bit afín grupo 64), por lo que no añaden error de cuantización. En las capas 18-23 los expertos se comprimen a 3-bit afín grupo 128.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF, DPO) del modelo base. La build no modifica el modelo: solo redistribuye la precisión de sus tensoras.

## Capacidades

- Generación de texto y razonamiento en la gestión de conversaciones multi-turno.
- Entrada multimodal de texto e imagen mediante el codificador de visión incluido.
- Soporte de tool calling / function calling, confirmado por el autor con MLX-VLM 0.8.1 y superiores.
- Contexto de hasta 1M de tokens, apto para documentos largos y sesiones extendidas.
- Decodificación especulativa mediante el borrador DSpark incluido (`mtp.safetensors`), con el runtime opcional `inkling2-mlx` v0.2.9.
- Compatibilidad directa con LM Studio y con el ecosistema MLX en Apple Silicon.
- Enrutado de mezcla de expertos con ~3.4B de parámetros activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño total.
- Capacidad multilingüe: no disponible (el autor no declara la lista de idiomas).

## Casos de uso

- Asistentes locales de conversación en Mac de 32 GB: el modelo mantiene diálogos multi-turno con contexto de hasta 1M de tokens y cabe en 14.1 GB de pesos, de modo que el usuario puede ejecutarlo sin depender de una API externa.
- Análisis de documentos largos e informes técnicos: la ventana de un millón de tokens permite procesar contratos, expedientes o bases de código extensas en una sola pasada, con la ventaja de que la cuantización 3-bit mantiene un 95.9% de coincidencia con el siguiente token respecto al original.
- Atención al cliente automatizada con herramientas: el modelo soporta function calling con MLX-VLM 0.8.1, lo que permite integrar consultas a sistemas internos, bases de datos o calendarios en flujos de atención.
- Procesamiento de documentos con imagen: su pipeline `image-text-to-text` lo habilita para tareas como extracción de datos de capturas de pantalla, lectura de facturas o análisis de diagramas.
- Investigación y prototipado en Apple Silicon: el borrador DSpark y el runtime `inkling2-mlx` v0.2.9 facilitan la evaluación de modelos MoE de gran tamaño sin servidores GPU dedicados.
- Asistencia en código y automatización de pipelines locales: aunque no es un modelo específico de código, el soporte de tool calling permite insertarlo en flujos de compilación o de revisión de cambios ejecutados en el propio Mac.
- Evaluación de modelos en entornos con restricciones de privacidad: al ejecutarse íntegramente en local bajo licencia Apache-2.0, se evita el envío de datos sensibles a servicios en la nube.

## Benchmarks y rendimiento

El autor publica métricas comparativas de fidelidad respecto a la implementación de Thinking Machines (Transformers) sobre los pesos liberados, no resultados de benchmarks estándar tipo MMLU o HumanEval:

| Build | Tamaño | Mismo siguiente token vs. código original | KL vs. código original | GSM8K (50 preguntas) | Memoria pico con prompt de 8K tokens |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-4-8bit | 19.5 GB + 0.64 GB | 98.4% | 0.0018 | 47/50 | 27.8 GB |
| **LayerFit 3-bit (esta build)** | **14.1 GB + 0.64 GB** | **95.9%** | **0.0157** | **48/50** | **21.4 GB** |
| LayerFit 2.5-bit | 10.8 GB + 0.64 GB | 91.0% | 0.0656 | 46/50 | 18.25 GB |
| LayerFit 2-bit | 9.5 GB + 0.64 GB | 90.2% | 0.1066 | 47/50 | 17.05 GB |
| LayerFit 4-bit (recomendado) | 16.5 GB + 0.64 GB | 98.6% | 0.0023 | 48/50 | 23.6 GB |
| Cuantización 3-bit estándar | 14.1 GB | 95.5% | 0.0424 | no disponible | no disponible |

El build LayerFit 3-bit reduce el KL medio un 63% respecto a una cuantización 3-bit estándar del mismo tamaño (0.0157 frente a 0.0424) y mejora la coincidencia de siguiente token (95.9% frente a 95.5%).

## Requisitos de hardware

- Memoria unificada: el autor posiciona este build para Macs de 32 GB. La descarga de 14.8 GB representa aproximadamente el 46% de la memoria del sistema.
- Memoria pico medida: 21.4 GB con un prompt de 8K tokens, lo que deja margen para macOS y prompts largos en una máquina de 32 GB.
- GPU compatibles: Apple Silicon (M1/M2/M3/M4 con 32 GB o más). No se declaran GPU NVIDIA o AMD, ya que el formato es MLX nativo.
- ¿Cabe en GPU de consumo? Sí, en Mac de 32 GB con Apple Silicon. Para Macs de 24 GB el autor recomienda el build de 2.5 bits (10.8 GB) y para 16 GB el de 2 bits (9.5 GB).
- Opciones de despliegue: MLX-VLM 0.8.1 o superior desde PyPI; runtime opcional `inkling2-mlx` v0.2.9; LM Studio.
- Latencia y throughput: no disponible. El autor menciona que `inkling2-mlx` ofrece una decodificación más rápida, pero no publica cifras concretas de tokens por segundo.
- Truco de memoria del autor: `sudo sysctl iogpu.wired_limit_mb=12800` para que la GPU pueda usar más memoria en Macs de 16 GB (se mantiene hasta reiniciar).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-LayerFit-MLX-3bit (esta build) | 26.4B totales / ~3.4B activos | Hasta 1M | Apache-2.0 | Hugging Face, MLX-VLM 0.8.1+, LM Studio | 14.1 GB, GSM8K 48/50, KL 0.0157 |
| Inkling-2-Mini-LayerFit-MLX-4bit | 26.4B totales / ~3.4B activos | Hasta 1M | Apache-2.0 | Hugging Face | 16.5 GB, GSM8K 48/50, KL 0.0023, recomendado para 32/48 GB |
| Inkling-2-Mini-MLX-4-8bit | 26.4B totales / ~3.4B activos | Hasta 1M | Apache-2.0 | Hugging Face | 19.5 GB, el de menor error, para 64 GB o más |
| Qwen3.8-27B-LayerFit-MLX-4bit | No disponible en la información | No disponible | No disponible | Hugging Face | Mencionado por el autor como otro build LayerFit; sin datos comparativos |

## Limitaciones y advertencias

- La cuantización introduce pérdida: el 4.1% de tokens siguientes no coincide con la implementación original y el KL medio frente a ella es de 0.0157. En tareas sensibles a la precisión, el build 4/8-bit (19.5 GB) ofrece un KL de 0.0018, más de ocho veces menor.
- En Macs de 32 GB la memoria pico con prompts de 8K tokens es de 21.4 GB, por lo que prompts de 1M de tokens (el máximo del modelo) no caben en esta configuración: la ventana completa solo es aprovechable en máquinas de 64 GB o más con builds de mayor tamaño.
- No hay resultados de MMLU, HumanEval, GSM8K extendido ni benchmarks multilingües publicados para esta build más allá de GSM8K con 50 preguntas.
- El modelo base no declara idiomas soportados, por lo que no se puede asumir cobertura de castellano sin verificación.
- El modelo base no detalla su composición de datos de entrenamiento ni sus etapas de alineación, lo que limita el análisis de sesgos y riesgos de alucinación.
- La cuantización NVFP4 nativa de MLX en capas 0-17 es específica del ecosistema MLX: estos pesos no son portables a otros runtimes (llama.cpp, vLLM, TGI) sin reconversión.
- El autor recomienda para 32 GB el build de 4 bits en caso de querer la máxima velocidad, y el de 3 bits como equilibrio con memoria. Verifica tu caso de uso frente a ambos.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales; los derechos de uso están limitados por las condiciones de la licencia sobre atribución y aviso de cambios.

## Enlaces

- Repositorio de la build: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime opcional inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Build 2-bit (16 GB): https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Build 2.5-bit (24 GB): https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build 4-bit (32/48 GB): https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build 4/8-bit (64 GB+): https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Qwen3.8-27B LayerFit: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-4bit
- Perfil del autor: https://huggingface.co/netprojects
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
