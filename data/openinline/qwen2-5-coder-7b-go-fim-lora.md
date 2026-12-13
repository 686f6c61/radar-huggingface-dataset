# OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA

## Resumen

OpenInline Go FIM 7B LoRA es un adaptador PEFT (LoRA) publicado por OpenInline sobre el modelo base Qwen2.5-Coder-7B. Su propósito es especializar el modelo base en la tarea de fill-in-the-middle (FIM) para código Go, es decir, completar el hueco entre un prefijo y un sufijo de código que un editor envía al modelo. El adaptador no modifica los pesos del modelo base: se acopla sobre Qwen2.5-Coder-7B congelado y activa la capacidad de autocompletado Go.

El modelo resuelve un problema muy concreto: los editores de código necesitan sugerencias de continuación en el cursor con texto a ambos lados, y el modelo base generalista no está específicamente ajustado para Go. El adaptador añade 4.325.376 parámetros FP32 entrenados sobre 20.000 huecos seleccionados del dataset Go Fix SFT, con LoRA de rango 16 y alpha 32 aplicado a las proyecciones query, key, value y output de las capas 16 a 27.

Es relevante porque demuestra una estrategia de especialización barata (17,3 MB de adaptador) sobre un modelo de 7B ya competente en código, manteniendo la licencia Apache 2.0 y permitiendo activar o desactivar la especialización Go sin tocar los pesos base. La versión publicada es experimental (v0.1.0-rc1) y está pensada para el editor OpenInline y otros editores que proporcionen contexto a ambos lados del cursor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA sobre el modelo base |
| Parametros totales | 4.325.376 parametros entrenables del adaptador (modelo base Qwen2.5-Coder-7B de 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-Coder-7B; no especificada en la informacion) |
| Tipos de cuantizacion | Adaptador en FP32; variantes publicadas: BF16, MLX-8bit, MLX-4bit, GGUF |
| Idiomas soportados | No disponible (especializado en codigo Go; el modelo base es multilingue) |
| Licencia | Apache 2.0 (con licencia original Qwen para el modelo base) |
| Formato de pesos | safetensors (adaptador PEFT); variantes MLX y GGUF disponibles |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-Coder-7B Base congelado en BF16, añadiendo factores de atención FP32 mediante LoRA. El entrenamiento apunta a las proyecciones query, key, value y output de las capas 16 a 27, con rango 16 y alpha 32. Se realizó una pasada sobre 20.000 huecos seleccionados del dataset Go Fix SFT, generando 4.325.376 parámetros FP32 entrenables. La validación sobre 453 huecos seleccionó el paso 320 como checkpoint final.

El proceso usó atención eager, microbatches de dos, semilla 702 y validación en los pasos 0, 160 y 320. El adaptador requiere la revisión concreta del modelo base (0396a76181e127dfc13e5c5ec48a8cee09938b02) y no es compatible con pesos Instruct ni con la variante de 1.5B. La innovación principal es la especialización FIM para Go mediante un adaptador ligero que se activa o desactiva sin alterar los pesos base, evitando duplicar la especialización si se aplica sobre un checkpoint ya fusionado.

## Capacidades

- Completado de código Go en modo fill-in-the-middle: recibe prefijo y sufijo mediante los tokens FIM de Qwen y genera la inserción intermedia.
- Generación de expresiones y fragmentos de código Go con preservación de espacios en blanco.
- Especialización en corrección y completado de huecos en proyectos Go reales (dataset Go Fix SFT).
- Compatible con decodificación greedy sin plantilla de chat.
- Soporte de integración en editores que proporcionan texto a ambos lados del cursor (OpenInline y otros).
- Capacidad multilingüe heredada del modelo base Qwen2.5-Coder-7B (no evaluada específicamente en esta ficha).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Autocompletado en editores de código Go: el adaptador recibe el prefijo y el sufijo del cursor mediante tokens FIM y genera la inserción exacta, integrándose en el flujo de peticiones serie del editor OpenInline.
- Corrección de huecos en proyectos Go existentes: entrenado sobre huecos de Go Fix SFT, puede rellenar fragmentos faltantes en funciones y expresiones con contexto a ambos lados.
- Asistencia en refactorización guiada por cursor: al conocer el sufijo, el modelo puede proponer continuaciones coherentes con el código que viene después del punto de inserción.
- Generación de operandos y expresiones en línea: el ejemplo de la model card muestra cómo completar el segundo operando de una suma preservando el espacio tras el signo más.
- Integración en pipelines de desarrollo con cuantización ligera: las variantes MLX-8bit, MLX-4bit y GGUF permiten desplegar el adaptador en entornos con recursos limitados (Mac Studio, llama.cpp).
- Evaluación y regresión de completados Go: los conjuntos de 200 huecos cortos y 582 huecos fijos de regresión permiten medir inserciones exactas en CI.
- Especialización desactivable: al ser un adaptador PEFT, permite alternar entre completado Go especializado y comportamiento general del modelo base sin recargar pesos.

## Benchmarks y rendimiento

| Modelo | Exact /200 | Exact /582 | Behavioral /107 | HumanEval-X /146 |
|---|---:|---:|---:|---:|
| Q8 base | 115 | 303 | 61 | 138 |
| Q8 base + LoRA | 130 | 345 | 69 | 139 |

Las dos primeras columnas miden inserciones exactas (incluyendo espacios en blanco) sobre huecos cortos de 100 proyectos Go y sobre 582 huecos fijos de regresión. Las columnas Behavioral y HumanEval-X cuentan pases confirmados. El baseline Q8 tuvo 2 casos behavioral sin resolver y 0 en HumanEval-X. Las 146 tareas elegibles de HumanEval-X Go provienen de un conjunto de 164. Las evaluaciones se realizaron con peticiones serie de OpenInline en un Mac Studio, con el mismo base MLX de 8 bits sin modificar para baseline y adaptador. Las comparaciones entre runtimes reflejan diferencias de serving y decodificación además de precisión.

## Requisitos de hardware

- El adaptador en sí ocupa 17,3 MB; los requisitos reales vienen del modelo base Qwen2.5-Coder-7B.
- VRAM estimada para inferencia del base en BF16: alrededor de 14-16 GB; en cuantización de 8 bits, aproximadamente 8 GB; en 4 bits, alrededor de 4-5 GB.
- GPU recomendadas: A100, H100 o RTX 4090 para BF16; GPUs consumer con 8-12 GB para cuantizaciones de 8 y 4 bits.
- Cabe en GPU consumer: sí, en modelos con al menos 8 GB de VRAM usando cuantización MLX-8bit o GGUF; con 4 bits en GPUs de 4-5 GB.
- Opciones de despliegue: transformers + peft (ejemplo de la model card), llama.cpp (GGUF, versión 1.1.1 usada en la evaluación), MLX (8bit y 4bit), y potencialmente vLLM/TGI con soporte de adaptadores PEFT (no confirmado en la información).
- Latencia y throughput: no disponibles de forma numérica; la evaluación se realizó con peticiones serie en un Mac Studio sin métricas de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 7B LoRA | 7B base + 4,3M adaptador | No disponible | FIM en Go | Apache 2.0 | Hugging Face (experimental) |
| Qwen2.5-Coder-7B Base | 7B | No disponible | Codigo general | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | No disponible | Codigo + instrucciones | Apache 2.0 | Hugging Face |

La comparativa directa con otros adaptadores FIM para Go no está disponible en la información proporcionada. Frente al base, el adaptador mejora las inserciones exactas (130 vs 115 en /200; 345 vs 303 en /582) y los pases behavioral (69 vs 61), con una mejora marginal en HumanEval-X (139 vs 138).

## Limitaciones y advertencias

- Modelo experimental (v0.1.0-rc1): no debe considerarse estable para producción sin validación adicional.
- Riesgo de alucinación: puede inventar APIs o comportamiento incorrecto en las sugerencias; la model card recomienda revisar duplicados de texto, APIs inventadas y comportamiento incorrecto.
- Riesgo de memorización: en una comparación BF16 separada, 79 de 1.818 salidas del adaptador y 93 del base coincidieron con una ventana de entrenamiento; las pantallas aplicadas no pueden descartar memorización por completo.
- El código generado puede reproducir material de terceros y requerir atribución.
- Compatibilidad estricta: requiere la revisión concreta del base Qwen2.5-Coder-7B; no es compatible con pesos Instruct ni con la variante de 1.5B.
- No aplicar el adaptador sobre un checkpoint ya fusionado: duplicaría la especialización.
- Preservar espacios en blanco al insertar la respuesta y comprobar caracteres de sufijo duplicados.
- Idiomas soportados no documentados; la especialización es exclusivamente para Go.
- Restricciones de licencia: Apache 2.0 para las contribuciones de OpenInline, con la licencia original de Qwen aplicable al modelo base; revisar ambas para uso comercial.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B/tree/0396a76181e127dfc13e5c5ec48a8cee09938b02
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF
- Dataset Go Fix SFT: https://huggingface.co/datasets/sumpterc/go-fix-sft/tree/2437eac046ed6318d9b42d332b54ca516bdb5959
- Repositorio de entrenamiento: https://github.com/OpenInline/training/tree/06e350060dd1091a928d5b307e56606481af6dc6
- Selección de fuentes: https://github.com/OpenInline/training/blob/06e350060dd1091a928d5b307e56606481af6dc6/DATASETS.md
- Guía de entrenamiento: https://github.com/OpenInline/training/blob/06e350060dd1091a928d5b307e56606481af6dc6/TRAINING.md
- Herramientas de benchmark: https://github.com/OpenInline/training/blob/06e350060dd1091a928d5b307e56606481af6dc6/benchmarks/README.md
- Editor OpenInline: https://github.com/OpenInline/OpenInline
