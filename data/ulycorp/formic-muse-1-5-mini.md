# Ulycorp/Formic-Muse-1.5-Mini

## Resumen

Formic Muse 1.5 Mini es una cuantización del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` en BF16, publicada por Ulycorp bajo licencia Apache-2.0. No implica entrenamiento alguno: transforma los pesos originales a una representación de precisión mixta (etiquetada como LDLQ por el autor) que reduce los pesos de texto a 8,91 GB de memoria gráfica, con una media de 2,69 bits por peso. El modelo procesa texto e imágenes (pipeline `image-text-to-text`) y se distribuye junto a un drafter DFlash2 comprimido para acelerar la decodificación.

La propuesta resulta relevante porque permite ejecutar un modelo de 30.000 millones de parámetros en tarjetas gráficas de consumo de 10-12 GB (por ejemplo, una RTX 3060) manteniendo una ventana de contexto de 131.072 tokens. El autor reporta una divergencia KL media de 0,079 frente al modelo BF16 original y un acuerdo top-1 del 91,2 % en su conjunto de evaluación general.

La principal limitación práctica es el soporte: los pesos están en su propio formato dentro de archivos `.safetensors`, no son cargables por Transformers, llama.cpp, vLLM ni MLX, y la versión pública 0.5.8 del motor Formic Nest todavía no los lee. El modelo solo puede ejecutarse con una versión posterior de dicho motor, sobre GPU NVIDIA RTX 20 o superior en Linux x86-64 o Windows de 64 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa, 52 capas (39 con ventana local de 2.048 tokens y 13 globales), codificador de visión; arquitectura del modelo original sin modificar |
| Parametros totales | No disponible de forma explícita; el modelo base se denomina Muse-Glimmer-1.5-30B (30.000 millones) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 131.072 tokens (configuración medida por el autor con `--ctx 131072`) |
| Tipos de cuantizacion | Cuantización LDLQ de precisión mixta, 2,69 bits por peso en media (pesos de texto); existe también una versión Formic Muse 1.5 de 12,85 GB de pesos de texto |
| Idiomas soportados | No disponible (la evaluación del autor incluye dominios de conversación y multilingüe, pero no se enumeran idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.safetensors` con formato propio de Formic; no compatible con cargadores estándar |

## Arquitectura y entrenamiento

Formic Muse 1.5 Mini conserva sin cambios la arquitectura densa del modelo base Muse-Glimmer-1.5-30B: 52 capas de transformer, de las cuales 39 usan una ventana de atención local de 2.048 tokens y 13 emplean atención global, más un codificador de visión que habilita la entrada conjunta de imagen y texto. El autor no modifica la arquitectura en absoluto; el proceso de cuantización actúa únicamente sobre los pesos.

No hay entrenamiento, ajuste fino, RLHF ni DPO asociados a esta publicación: se declara expresamente que la cuantización se realizó "sin entrenamiento". La técnica destacada es LDLQ (etiqueta declarada por el autor), aplicada para comprimir los pesos de texto a 2,69 bits por peso de media, lo que deja los pesos de texto en 8,91 GB de memoria gráfica sin contar la tabla de embeddings ni el codificador de visión. Además se incluye un drafter DFlash2 comprimido para decodificación especulativa, que el autor describe como la causa de parte de la aceleración en generación: las pasadas de texto repetido y código, según su medición, retienen más tokens borrador y alcanzan mayores velocidades.

## Capacidades

- Generación de texto y razonamiento conversacional de dominio general; la evaluación de fidelidad del autor cubre ocho dominios: agéntico, razonamiento, código, matemáticas, conversación, multilingüe, enciclopedia y textos largos.
- Entrada multimodal de imagen y texto (`image-text-to-text`): lectura conjunta de imágenes y prompts textuales mediante el codificador de visión heredado.
- Contexto largo: ventana medida de 131.072 tokens, con ventana local de 2.048 tokens en 39 de las 52 capas y atención global en las 13 restantes.
- Decodificación especulativa interna con drafter DFlash2 comprimido, orientada a reducir latencia de generación de texto.
- Servicio de API compatible con el formato OpenAI (`/v1/chat/completions`) a través del motor Formic Nest.
- No se dispone de información sobre soporte de tool calling, function calling, uso de agentes o visión en audio; la evaluación del autor incluye un subconjunto "agentic" y otro de "software" orientado a sesiones de corrección de errores y llamadas a herramientas, pero la model card no documenta estas capacidades como manualidades de uso explícitas.

## Casos de uso

- Despliegue de un modelo de 30.000 millones de parámetros en GPU de consumo: el modelo ocupa 8,91 GB de pesos de texto y cabe completo, con 131.072 tokens de contexto, en una tarjeta de 12 GB; es adecuado para entornos con una sola RTX 3060 o superior.
- Asistentes de lectura de imagen y texto en local: sirve para descripción de capturas y preguntas sobre documentos escaneados en entornos donde no se puede enviar información a servicios externos, gracias a la entrada image-text-to-text.
- Atención al cliente multilingüe de contexto largo: el modelo puede mantener conversaciones multi-turno con hasta 131.072 tokens de contexto (historial extenso, numerosos documentos adjuntos), aunque el autor no enumera los idiomas concretos soportados.
- Análisis de documentos extensos sobre GPU de gama media: el modelo cabe en 12 GB con el contexto máximo, a costa de transferir a la CPU las matrices que no caben si la VRAM es menor (por ejemplo, 8 o 10 GB), con penalización de latencia.
- Prototipado de API compatible con OpenAI: el motor Formic Nest expone `/v1/chat/completions` en `http://127.0.0.1:8000/v1`, lo que permite integrar el modelo en clientes existentes sin reescribir la capa de acceso.
- Generación de código y sesiones de depuración: el autor evalúa dominios "software" y "agentic" (sesiones de corrección de errores y llamadas a herramientas) con una divergencia KL de 0,011 y 0,041 respectivamente, y los pasajes de código se generan más rápido por la decodificación especulativa.
- Chat interactivo en terminal: `formic chat -m formic-muse-1.5-mini` abre una conversación local, útil para uso personal con contexto largo en una única GPU.

## Benchmarks y rendimiento

El autor indica expresamente que no se ha ejecutado ningún benchmark de tareas sobre este modelo; los resultados oficiales corresponden al modelo BF16 original y están en su model card. Tampoco se compara con las versiones cuantizadas publicadas por Meta (NVFP4 e INT4). Los datos disponibles son de fidelidad (divergencia KL y acuerdo top-1) frente al BF16 original, no de capacidad:

| Modelo | Tamano (GB) | KL general [IC 95 %] | KL software | KL agéntico | Top-1 general |
|---|---:|---:|---:|---:|---:|
| Formic Muse 1.5 Mini | 8,91 | 0,079 [0,071; 0,087] | 0,011 | 0,041 | 91,2 % |
| ISTA IQ3_XXS (GGUF) | 9,92 | 0,099 [0,090; 0,108] | 0,019 | 0,048 | 90,2 % |
| ISTA IQ3_S (GGUF) | 10,73 | 0,063 [0,057; 0,069] | 0,010 | 0,033 | 92,2 % |
| Unsloth UD-IQ3_XXS (GGUF) | 12,35 | 0,034 [0,031; 0,037] | 0,004 | 0,020 | 94,1 % |
| Formic Muse 1.5 | 12,85 | 0,019 [0,017; 0,021] | 0,002 | 0,013 | 95,7 % |
| Unsloth UD-Q4_K_XL (GGUF) | 14,91 | 0,043 [0,039; 0,047] | 0,008 | 0,033 | 93,5 % |
| Unsloth UD-Q5_K_M (GGUF) | 18,07 | 0,005 [0,004; 0,005] | 0,001 | 0,004 | 97,9 % |

Metodología declarada: conjunto general de dos tandas de 89 ventanas (289.381 posiciones evaluadas) sobre ocho dominios; la primera tanda se usó para ajustar y la segunda no (en esa segunda, Formic Muse 1.5 obtiene 0,018 y la Mini 0,077). Las tandas de software y agéntico suman 140 ventanas (47.863 posiciones). El archivo Unsloth UD-Q4_K_XL medido se elaboró sin matriz de importancia.

Velocidad medida por el autor con el motor Formic Nest en una RTX 3060 (Windows, PCIe 3.0, Ryzen 9 5900X), `formic serve --ctx 131072`, con muestreo y drafter activado, una petición cada vez:

| Memoria gráfica | Escritura, conversación corta |
|---|---:|
| 12 GB (RTX 3060) | hasta 77 tokens/s |
| 10 GB (limitado con `--vram-gb`) | 44 tokens/s |
| 8 GB (limitado con `--vram-gb`) | 22 tokens/s |

Con 12 GB y unos 90.000 tokens de contexto la velocidad es de 53 a 68 tokens/s, y la lectura de prompts es de 829 tokens/s con 11.500 tokens. Cuatro respuestas de 400 tokens (código, una explicación, un relato y una comparación) se generaron a 43-72 tokens/s, con media de 55.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,91 GB de pesos de texto, sin contar la tabla de embeddings ni el codificador de visión. El autor indica que 12 GB contienen el modelo completo con 131.072 tokens de contexto; con menos memoria, parte de las matrices permanece en RAM y cruza a la GPU en cada pasada, con la consiguiente penalización de velocidad.
- GPU recomendadas: NVIDIA RTX 20 o posterior (requisito del motor Formic Nest). El autor solo ha medido una RTX 3060 de 12 GB; no hay datos de otras tarjetas.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB (hasta 77 tokens/s); con 10 GB limitados, 44 tokens/s; con 8 GB limitados, 22 tokens/s.
- Opciones de despliegue: exclusivamente el motor Ulycorp/Formic-Nest (renovación posterior a la versión pública 0.5.8, que todavía no lee estos pesos). Los pesos `.safetensors` en formato propio no son cargables por Transformers, llama.cpp, vLLM ni MLX; por tanto TGI, Ollama y similares no están soportados.
- Sistemas operativos soportados: Linux x86-64 y Windows de 64 bits.
- Latencia y rendimiento: lectura de prompts a 829 tokens/s con 11.500 tokens; generación entre 22 y 77 tokens/s según VRAM disponible y contexto, con media de 55 tokens/s en cuatro respuestas ordinarias de 400 tokens.
- Extra: el motor expone una API compatible con OpenAI en `http://127.0.0.1:8000/v1`; almacenamiento en disco necesario no disponible (el repositorio ocupa 12,1 GB).

## Comparativa con modelos similares

| Modelo | Tamano de pesos (GB) | KL general | Top-1 general | Licencia / origen | Disponibilidad de ejecución |
|---|---:|---:|---:|---|---|
| Formic Muse 1.5 Mini | 8,91 | 0,079 | 91,2 % | Apache-2.0, Ulycorp | Solo Formic Nest (versión posterior a 0.5.8) |
| Formic Muse 1.5 | 12,85 | 0,019 | 95,7 % | Apache-2.0, Ulycorp | Solo Formic Nest (versión posterior a 0.5.8) |
| ISTA IQ3_XXS (GGUF) | 9,92 | 0,099 | 90,2 % | No disponible | GGUF estándar |
| ISTA IQ3_S (GGUF) | 10,73 | 0,063 | 92,2 % | No disponible | GGUF estándar |
| Unsloth UD-IQ3_XXS (GGUF) | 12,35 | 0,034 | 94,1 % | No disponible | GGUF estándar |
| Unsloth UD-Q4_K_XL (GGUF) | 14,91 | 0,043 | 93,5 % | No disponible | GGUF estándar |
| Unsloth UD-Q5_K_M (GGUF) | 18,07 | 0,005 | 97,9 % | No disponible | GGUF estándar |

Formic Muse 1.5 Mini es la variante más pequeña de la tabla: ocupa 1 GB menos que ISTA IQ3_XXS con una divergencia KL un 20 % inferior, pero todos los modelos mayores desde 10,73 GB obtienen una fidelidad mejor (ISTA IQ3_S, con 1,8 GB más, queda en 0,063). El compromiso a favor de Formic Muse 1.5 Mini es la fidelidad reducida frente a la comodidad de ejecución: los GGUF comparados se cargan con llama.cpp y herramientas afines, mientras que esta versión exige un motor propietario.

## Limitaciones y advertencias

- Compatibilidad bloqueada: los pesos están en formato propio dentro de `.safetensors`; Transformers, llama.cpp, vLLM y MLX no pueden cargarlos. La versión pública 0.5.8 del motor Formic Nest no los lee; se requiere una versión posterior.
- Dependencia de hardware concreto: requiere GPU NVIDIA RTX 20 o superior, en Linux x86-64 o Windows de 64 bits; no hay soporte documentado para macOS/MLX ni para CPU.
- Fidelidad reducida: la divergencia KL general es de 0,079 y el acuerdo top-1 del 91,2 % frente al BF16; pierde capacidad respecto a Formic Muse 1.5 (0,019 y 95,7 %) y a cuantizaciones GGUF de mayor tamaño. El propio autor advierte que la KL no es una puntuación de capacidad.
- Sin benchmarks de tareas: no hay resultados de MMLU, HumanEval, GSM8K ni equivalentes para este modelo, y los del modelo original corresponden al BF16, no a esta cuantización. Tampoco se ha comparado con las cuantizaciones NVFP4 e INT4 de Meta.
- Riesgo de alucinación y sesgos: no hay información documentada ni evaluación de sesgos; al tratarse de una cuantización agresiva (2,69 bits por peso de media), la degradación puede concentrarse en dominios sensibles no cubiertos por las ventanas de evaluación del autor.
- Idiomas no documentados: la model card no enumera los idiomas soportados, por lo que no se puede garantizar el rendimiento en castellano ni en otras lenguas más allá de las pruebas del autor.
- Rendimiento dependiente de la VRAM: por debajo de 12 GB las matrices se reparten entre CPU y GPU y la generación cae a 22-44 tokens/s.
- Verificación de integridad: en la primera ejecución el motor descarga el repositorio y verifica el archivo contra `SHA256SUMS.txt`; conviene realizarlo antes de usar los pesos.
- Licencia Apache-2.0: permite uso comercial, pero hereda cualquier condición del modelo base que se aplique (el original se declara Apache-2.0).
- Medición única de velocidad: solo se ha medido una RTX 3060 en Windows con PCIe 3.0; no hay datos de otras tarjetas ni de servidores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ulycorp/Formic-Muse-1.5-Mini
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante de mayor tamaño: https://huggingface.co/Ulycorp/Formic-Muse-1.5
- Motor Formic Nest: https://github.com/Ulycorp/Formic-Nest
- Instalación del motor: https://github.com/Ulycorp/Formic-Nest#installation
- Sitio web: https://formic.ulycorp.com
