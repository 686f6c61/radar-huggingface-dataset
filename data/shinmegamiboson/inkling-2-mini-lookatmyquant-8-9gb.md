# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-8.9GB es una cuantización extrema del modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo MoE con 26,4 mil millones de parámetros totales y 5,4 mil millones activos. El autor de la compilación es shinmegamiboson, que aplica su propio compilador de cuantización LookAtMyQuant para reducir los 18,89 GB de pesos nativos en texto a 8,85 GB, lo que equivale a 2,72 bits por parámetro de texto y una compresión de 2,1 veces. El modelo resultante se empaqueta para los runtimes MLX (Apple Silicon) y CUDA (NVIDIA).

El interés de esta ficha radica en que demuestra que una cuantización de muy baja precisión puede conservar buena parte de la calidad del profesor BF16 en tareas de razonamiento matemático y generación de código, con un KL de 0,0530 en ventanas de chat con plantilla de 6 clases y una tasa de acierto top-1 del 94,47 %. Frente a alternativas como el GGUF UD-Q2_K_XL de 9,14 GB de Unsloth, este build presenta un KL sin plantilla de 0,0278, un 1,75 veces menor.

El modelo está pensado para despliegue en hardware de consumo: cabe en Macs de 16 GB o más y en GPUs NVIDIA de 16 GB con caché KV comprimida, y ofrece decodificación especulativa mediante drafters DSpark de 179 MB. La licencia es Apache 2.0 y el pipeline declarado es text-generation con soporte multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 26,4 mil millones |
| Parametros activos | 5,4 mil millones |
| Longitud de contexto | 32.768 tokens por defecto en `lamq serve`; hasta 500.000 tokens con `--global-kv k2v1` en GPUs NVIDIA de 16 GB |
| Tipos de cuantizacion | LookAtMyQuant a 2,72 bits por parámetro de texto (8,85 GB); drafters DSpark a 4 bits (179 MB) |
| Idiomas soportados | Inglés y multilingüe (13 idiomas evaluados en KL) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos empaquetados propietarios del runtime LookAtMyQuant (no safetensors ni GGUF estándar) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 26,4 mil millones de parámetros totales y 5,4 mil millones activos, según los datos declarados en la model card. La compilación de cuantización aplica el compilador LookAtMyQuant, que combina una fase de cuantización de 21,1 minutos y una fase de pulido de 18,7 minutos sobre una única GPU B200, con un coste total de 0,66 horas B200. El resultado son pesos empaquetados específicamente para los runtimes MLX y CUDA del proyecto LookAtMyQuant, no compatibles con formatos estándar como GGUF o safetensors.

La innovación técnica destacable es la combinación de cuantización extrema (2,72 bits por parámetro) con decodificación especulativa mediante drafters DSpark de 4 bits, que permiten alcanzar 117,9 tok/s de decodificación mediana con drafters en un Apple M5 Max, frente a 56,0 tok/s en serie. Además, el runtime CUDA incorpora una caché KV de dos niveles (`k2v1`, con claves a 2 bits y valores a 1 bit en GPU más una caché de 8 bits en RAM del host) que permite servir hasta 500.000 tokens en GPUs de 16 GB con un pico de 11,9 GiB de memoria. No se dispone de información sobre la composición del dataset de entrenamiento del modelo base ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con trazas de pensamiento (etiquetas think), con control del presupuesto de razonamiento mediante `--max-thinking-tokens`.
- Razonamiento matemático: 96,5 % en GSM8K (193/200) con límite de 960 tokens de pensamiento.
- Generación de código: 94,5 % en HumanEval estricto (155/164) con el mismo límite.
- Recuperación en contexto largo: 15/16 en prueba de recall a 16k tokens, con 8/8 agujas factuales.
- Soporte multilingüe: evaluación KL sobre 13 idiomas y 6 clases de chat con plantilla.
- Decodificación especulativa con drafters DSpark para acelerar la inferencia en MLX y CUDA.
- Servido como API HTTP con interfaz web mediante `lamq serve`.
- No se menciona soporte explícito de tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Razonamiento matemático en local: el modelo resuelve problemas de GSM8K con un 96,5 % de acierto en un espacio de 8,85 GB, adecuado para asistentes de estudio o verificación de cálculos en estaciones de trabajo sin GPU de datacenter.
- Generación de código en entornos con recursos limitados: con un 94,5 % en HumanEval estricto, puede integrarse en editores o pipelines de CI/CD en Macs o GPUs de 16 GB para autocompletar y revisar código.
- Asistente conversacional multilingüe: el soporte de 13 idiomas en la evaluación KL y la ventana de contexto de 32k por defecto permiten conversaciones multi-turno con historial extenso.
- Análisis de documentos largos: con `--global-kv k2v1` se pueden procesar hasta 500.000 tokens en una GPU de 16 GB, útil para resumir o extraer información de contratos, informes o bases de código completas.
- Despliegue en Apple Silicon: en un Mac con 32 GB o más, el runtime MLX con drafters ofrece 117,9 tok/s de decodificación mediana, suficiente para prototipado interactivo y demos.
- Servicio de inferencia autoalojado: `lamq serve` expone una API HTTP con interfaz web, lo que permite montar un endpoint de generación de texto en infraestructura propia sin depender de la nube.
- Evaluación de técnicas de cuantización: investigadores pueden comparar este build de 8,9 GB con las variantes de 12,8, 11,2, 5,4, 4,7 y 3,9 GB del mismo autor para estudiar la degradación de calidad según la tasa de bits.

## Benchmarks y rendimiento

Resultados declarados en la model card, evaluados sobre los pesos empaquetados con `max_new_tokens = 1.536`, greedy y `reasoning_effort="none"`, en GSM8K `test[:200]` y los 164 problemas ejecutables de HumanEval:

| Build | GB texto | bpp | KL bruto (en / 13 idiomas) | KL 6 clases | GSM8K (200) | HumanEval (164) |
|---|---:|---:|---:|---:|---:|---:|
| Profesor BF16 original | 18,89 | 5,80 | 0,0000 / 0,0000 | 0,0000 | 94,0 % → 94,5 % | 89,6 % → 97,0 % |
| 12,8 GB | 12,74 | 3,92 | 0,0084 / 0,0209 | 0,0465 | 94,5 % → 96,0 % | 90,9 % → 95,7 % |
| 11,2 GB | 11,16 | 3,43 | 0,0131 / 0,0315 | 0,0461 | 95,0 % → 97,5 % | 88,4 % → 95,1 % |
| Este build (8,9 GB) | 8,85 | 2,72 | 0,0278 / 0,0628 | 0,0530 | 95,0 % → 96,5 % | 84,8 % → 94,5 % |
| 5,4 GB | 5,38 | 1,65 | 0,0859 / 0,2659 | 0,1440 | 92,5 % → 93,5 % | 76,8 % → 85,4 % |
| 4,7 GB | 4,72 | 1,45 | 0,1179 / 0,3731 | 0,1668 | 90,5 % → 94,5 % | 67,1 % → 78,0 % |
| 3,9 GB | 3,85 | 1,18 | 0,2189 / 0,6058 | 0,2329 | 86,5 % → (no disponible) | (no disponible) |

Datos adicionales: media de dos tareas del 95,5 % con `--max-thinking-tokens 960` (99,8 % del profesor BF16, que obtiene 95,7 %), KL de 0,0278 en inglés/chat/código sin plantilla (1,75 veces menor que el GGUF UD-Q2_K_XL de 9,14 GB de Unsloth, con 0,0486), y 15/16 en recall a 16k con 8/8 agujas factuales. En Apple M5 Max con drafters: 8,84 GB activos, 9,68 GB de pico de RAM, 1.784 tok/s de prefill a T=512, 56,0 tok/s en serie, 117,9 tok/s de decodificación mediana con drafters, 139,7 tok/s en matemáticas y 96,2 tok/s en código.

## Requisitos de hardware

- VRAM estimada: 8,85 GB de pesos de texto más caché KV; en GPUs NVIDIA de 16 GB el modo `k2v1` alcanza 11,9 GiB de pico para contextos de hasta 500.000 tokens.
- Apple Silicon: 8,84 GB activos y 9,68 GB de pico de RAM en un M5 Max; `--global-kv k2v1` requiere 32 GB o más de RAM unificada, y `k2v1_disk` está pensado para Macs de 16 a 24 GB con desbordamiento a NVMe.
- GPUs NVIDIA recomendadas: el build se generó en una B200, pero el despliegue cabe en GPUs de 16 GB; no se especifican modelos concretos como RTX 4090 o A100 en la información disponible.
- Cabe en GPU de consumo: sí, en GPUs NVIDIA de 16 GB con caché KV comprimida y en Macs de 16 GB o más.
- Opciones de despliegue: runtime LookAtMyQuant (`lamq generate`, `lamq chat`, `lamq serve`) para MLX y CUDA; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Apple M5 Max, 1.784 tok/s de prefill, 56,0 tok/s en serie y 117,9 tok/s con drafters; no se proporcionan cifras de throughput para CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini LookAtMyQuant 8,9 GB (este build) | 26,4B totales / 5,4B activos, 2,72 bpp | 32k por defecto, hasta 500k con k2v1 | GSM8K 96,5 %, HumanEval 94,5 %, KL 6 clases 0,0530 | Apache 2.0 | Hugging Face, runtime propio |
| Inkling-2-Mini LookAtMyQuant 12,8 GB | 26,4B / 5,4B, 3,92 bpp | No disponible | GSM8K 96,0 %, HumanEval 95,7 %, KL 6 clases 0,0465 | Apache 2.0 | Hugging Face |
| Unsloth UD-Q2_K_XL GGUF 9,14 GB | No disponible | No disponible | KL sin plantilla 0,0486 | No disponible | Hugging Face |
| Profesor BF16 Inkling-2-Mini | 26,4B / 5,4B, 5,80 bpp | No disponible | GSM8K 94,5 %, HumanEval 97,0 % | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base y a la alternativa GGUF citada en la model card; no se dispone de datos de otros modelos de tamaño o categoría similares en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,72 bits introduce degradación medible: el KL bruto en 13 idiomas sube a 0,0628 frente a 0,0000 del profesor, y HumanEval cae del 97,0 % al 94,5 % con el límite de pensamiento.
- El formato de pesos es propietario del runtime LookAtMyQuant; no es compatible con safetensors, GGUF ni las herramientas estándar del ecosistema, lo que limita la portabilidad.
- El modelo base no documenta en esta información los sesgos conocidos, la composición del dataset ni los riesgos de alucinación; deben evaluarse por separado antes de un uso en producción.
- El límite de 960 tokens de pensamiento es necesario para cerrar trazas largas correctamente; sin él, el modelo puede no finalizar la respuesta en tareas de razonamiento.
- El contexto por defecto es de 32.768 tokens; los 500.000 tokens solo están disponibles en CUDA con `--global-kv k2v1` y sin drafter, lo que reduce la velocidad de decodificación.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre el comportamiento del build comprimido.
- No se menciona soporte de tool calling ni de agentes, por lo que no debe asumirse para integraciones que dependan de function calling.
- El repositorio ocupa 26,6 GB, muy por encima de los 8,85 GB de pesos de texto, lo que puede dificultar su descarga y almacenamiento en entornos con espacio limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafters DSpark: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Repositorio del runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Compilador LookAtMyQuant: https://lookatmyquant.com/
- Variante de 12,8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Variante de 11,2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Variante de 5,4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Variante de 4,7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Variante de 3,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
