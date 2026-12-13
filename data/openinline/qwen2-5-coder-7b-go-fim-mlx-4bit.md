# OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit

## Resumen

OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit es una cuantizacion de 4 bits en formato MLX de un modelo especializado en autocompletado de codigo Go mediante fill-in-the-middle (FIM). Lo desarrolla OpenInline, un proyecto que construye herramientas de edicion asistida, y parte de Qwen2.5-Coder-7B Base de Alibaba, sobre el que se aplico un adaptador LoRA entrenado especificamente para rellenar huecos de codigo Go a partir del dataset Go Fix SFT.

El modelo resuelve un problema concreto: los editores que muestran texto a ambos lados del cursor necesitan generar la insercion exacta entre prefijo y sufijo, no una continuacion generica. Para ello emplea los tokens especiales de FIM de la familia Qwen y se distribuye en una version cuantizada con cuantizacion afin de 4 bits en grupos de 64 pesos, pensada para Apple Silicon con memoria limitada.

Esta es una version experimental (v0.1.0-rc1) de 7.615.616.512 parametros y 4,3 GB de pesos. Su relevancia radica en que ofrece una alternativa ligera y ejecutable en local para asistentes de codigo Go, con evaluacion publicada sobre huecos reales de proyectos Go y comparacion contra la base Qwen2.5-Coder-7B en 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), adaptador LoRA fusionado y cuantizado |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits afin, grupos de 64 pesos (MLX); existen variantes BF16, MLX-8bit, GGUF y LoRA |
| Idiomas soportados | no disponible (especializado en codigo Go; el texto natural hereda del base Qwen2.5-Coder) |
| Licencia | Apache 2.0 (con aviso de licencia original Qwen y NOTICE de atribucion) |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only Qwen2.5-Coder-7B. Sobre el se entreno un adaptador LoRA de 4.325.376 parametros en FP32 con la base BF16 congelada, dirigido a las proyecciones query, key, value y output de las capas 16 a 27, con rango 16 y alpha 32. El entrenamiento consistio en una pasada sobre 20.000 huecos seleccionados del dataset sumpterc/go-fix-sft, con atencion eager, microbatches de dos y semilla 702; la validacion sobre 453 huecos selecciono el paso 320.

Posteriormente OpenInline fusiono el adaptador en FP32, redondeo a BF16 y aplico cuantizacion afin de 4 bits en grupos de 64 pesos mediante MLX-LM. La innovacion principal no es arquitectonica sino de especializacion: el modelo aprende a insertar codigo Go exacto entre un prefijo y un sufijo usando los tokens de FIM de Qwen, con enfasis en preservar espacios en blanco y evitar duplicar caracteres del sufijo.

## Capacidades

- Relleno de huecos (fill-in-the-middle) en codigo Go: genera la expresion o sentencia que falta entre prefijo y sufijo usando los tokens especiales de FIM.
- Generacion de texto y codigo conversacional, heredada del base Qwen2.5-Coder-7B.
- Especializacion en correccion y completado de fragmentos Go a partir de huecos reales de proyectos.
- Preservacion de espacios en blanco y control de duplicacion de caracteres del sufijo (documentado en la model card).
- Decodificacion greedy sin plantilla de chat para el caso FIM.
- Soporte de tool calling y agentes: no documentado especificamente para esta variante.
- Capacidades multilingues: no documentadas para esta variante.

## Casos de uso

- Autocompletado en editores con contexto a ambos lados del cursor: el modelo recibe prefijo y sufijo mediante tokens FIM y devuelve la insercion exacta, que es su proposito principal y para lo que fue entrenado.
- Asistentes de codigo Go en local sobre Apple Silicon: al ocupar 4,3 GB y usar MLX, puede ejecutarse en portatiles y equipos con memoria unificada limitada sin depender de la nube.
- Correccion de huecos en pipelines de refactorizacion: util para rellenar fragmentos eliminados o incompletos en proyectos Go de forma automatizada.
- Generacion de tests y fragmentos de codigo Go en flujos de desarrollo, aprovechando la base Qwen2.5-Coder.
- Prototipado de herramientas de edicion (como OpenInline) que necesitan un modelo ligero y especializado para sugerencias contextuales.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia para medir la perdida de exactitud de 4 bits frente a 8 bits y BF16 en tareas FIM.

## Benchmarks y rendimiento

Resultados publicados en la model card (inserciones exactas y casos superados):

| Modelo | Exacto /200 | Exacto /582 | Behavioral /107 | HumanEval-X /146 |
|---|---:|---:|---:|---:|
| Q8 base | 115 | 303 | 61 | 138 |
| Q8 base + LoRA | 130 | 345 | 69 | 139 |
| MLX 4-bit | 126 | 326 | 65 | 138 |

La primera columna cubre dos huecos cortos de cada uno de 100 proyectos Go; la segunda, 582 huecos de regresion fijos. Ambas miden inserciones exactas incluyendo espacios en blanco. Las comparaciones entre runtimes reflejan diferencias de servicio y decodificacion ademas de precision, y los ejemplos se usaron durante el desarrollo; las puntuaciones no miden la aceptacion por parte de desarrolladores.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 4,3 GB de pesos en 4 bits, mas overhead de ejecucion; en Apple Silicon se usa memoria unificada.
- GPU recomendadas: Apple Silicon (Mac Studio usado en las pruebas del autor); no esta pensado para GPU NVIDIA por su formato MLX.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; para NVIDIA existen las variantes GGUF y BF16.
- Opciones de despliegue: mlx-lm (libreria principal), llama.cpp para la variante GGUF, y build local oMLX para BF16/MLX segun la model card.
- Latencia y throughput: no disponibles de forma numerica; las pruebas se hicieron con peticiones seriales en un Mac Studio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM MLX-4bit | 7,6 B | no disponible | FIM en Go, 4 bits MLX | Apache 2.0 | Hugging Face (experimental) |
| OpenInline Go FIM BF16 / MLX-8bit | 7,6 B | no disponible | FIM en Go, mayor precision | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B Base | 7,6 B | no disponible | Codigo general | Apache 2.0 (Qwen) | Hugging Face |

## Limitaciones y advertencias

- Version experimental (v0.1.0-rc1): no recomendada como sustituto estable en produccion sin validacion propia.
- Riesgo de alucinacion: puede inventar APIs o comportamiento incorrecto; la model card pide revisar sugerencias por texto duplicado y APIs inventadas.
- Posible memorizacion: el analisis del autor detecta coincidencias con ventanas de entrenamiento en algunos casos; las cribas no descartan memorizacion.
- Atribucion: el codigo generado puede reproducir material de terceros y requerir atribucion.
- Limitaciones de idioma: especializado en Go; el rendimiento en otros lenguajes no esta documentado.
- Restricciones de licencia: Apache 2.0 con aviso de licencia original Qwen y NOTICE de cambios; revisar antes de uso comercial.
- Detalle de decodificacion: en las pruebas el streaming por defecto perdio el espacio inicial, por lo que hay que decodificar los IDs de token juntos y preservar espacios en blanco.
- No adjuntar el adaptador LoRA a este checkpoint fusionado: aplicaria la especializacion dos veces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF
- Modelo base Qwen2.5-Coder-7B: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Dataset Go Fix SFT: https://huggingface.co/datasets/sumpterc/go-fix-sft
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Guia de entrenamiento: https://github.com/OpenInline/training/blob/06e350060dd1091a928d5b307e56606481af6dc6/TRAINING.md
- Seleccion de datos: https://github.com/OpenInline/training/blob/06e350060dd1091a928d5b307e56606481af6dc6/DATASETS.md
- Herramientas de benchmark: https://github.com/OpenInline/training/blob/06e350060dd1091a928d5b307e56606481af6dc6/benchmarks/README.md
