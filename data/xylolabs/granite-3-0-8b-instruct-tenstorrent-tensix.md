# Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix

## Resumen

Este repositorio contiene los pesos de `ibm-granite/granite-3.0-8b-instruct` cuantizados específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo publica Xylolabs y no modifica la arquitectura ni el entrenamiento del modelo original de IBM: se trata de una conversión de formato orientada al hardware, empleando el esquema de block floating point propietario de Tensix (`bfloat8_b` y `bfloat4_b`) junto con una técnica de plegado de escalas residuales (residual folding) para preservar precisión.

El modelo base Granite 3.0 8B Instruct es un transformer decoder-only denso de 8 mil millones de parámetros, afinado por instrucciones, con soporte para generación de texto, razonamiento, código y tool calling, y una ventana de contexto de 128 000 tokens según la documentación de IBM. Esta versión de Xylolabs no altera esas capacidades: su relevancia radica en permitir ejecutar el modelo en aceleradores Tensix con huellas de memoria reducidas (desde 4,886 GB empaquetados en BFP4) y con una degradación de calidad medida mediante divergencia KL frente a BF16.

El repositorio se actualizó el 27 de noviembre de 2026 para unificar en un solo espacio los antiguos repositorios separados de BF16, BFP4 y BFP8, y el 5 de diciembre de 2026 se trasladó la comparativa completa a `BENCHMARKS.md`. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Granite 3.0 8B Instruct), pesos reempaquetados para NPU Tensix |
| Parámetros totales | 8 mil millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base declara 128 000 tokens según IBM) |
| Tipos de cuantización | BF16 con escala residual plegada; BFP8 (`bfloat8_b` en atención y MLP); BFP4 (`bfloat4_b` en atención y MLP); resto de capas en BF16 |
| Idiomas soportados | no disponible en la model card; la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado Tensix), con `quant4.json`, `model.safetensors.index.json`, `pack_tensix.py` y `verify_grid.py` |

Tamaños empaquetados por carpeta:

| Carpeta | Formatos | Tamaño (GB, empaquetado) | KL media frente a BF16 |
|---|---|---|---|
| `bf16/` | bf16 con escala residual plegada | 16,34 | 0,000832725213 |
| `bfp8/` | `bfloat8_b` en atención y MLP; resto bf16 | 8,871 | 0,00120 |
| `bfp4/` | `bfloat4_b` en atención y MLP; resto bf16 | 4,886 | 0,06716 |

## Arquitectura y entrenamiento

El modelo subyacente es Granite 3.0 8B Instruct de IBM, un transformer decoder-only denso de 8B parámetros entrenado y afinado por instrucciones por IBM Research. Este repositorio no incluye información sobre el dataset de entrenamiento, el número de tokens, ni las etapas de RLHF o DPO del modelo base; esos detalles deben consultarse en la model card de `ibm-granite/granite-3.0-8b-instruct`.

La contribución técnica de Xylolabs es la conversión al formato nativo de Tensix. Tensix emplea block floating point, donde un bloque de valores comparte un exponente y cada elemento mantiene una mantisa corta; de ahí los tipos `bfloat8_b` (8 bits por elemento) y `bfloat4_b` (4 bits por elemento). La técnica de residual folding pliega escalas residuales para reducir el error de cuantización, y se aplica de forma selectiva: solo las matrices de atención y MLP se convierten a BFP, mientras el resto de tensores permanece en BF16. El repositorio incluye scripts (`pack_tensix.py`, `verify_grid.py`) para empaquetar matrices y verificar el round-trip en dispositivo, además de un fichero `quant4.json` que describe el formato asignado a cada capa.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento, respuesta a preguntas y resumen, heredados del modelo base Granite 3.0 Instruct.
- Generación de código y tareas de instrucción general (el modelo base está orientado a instrucciones).
- Soporte de tool calling y function calling según las capacidades declaradas por IBM para Granite 3.0 Instruct.
- Capacidades multilingües: la model card no las enumera, pero la evaluación KL incluye texto en inglés y coreano.
- Ejecución en NPU Tensix (Wormhole, Blackhole) mediante `ttnn` y el stack `tt-metal`/`tt-forge`.
- Tres perfiles de precisión intercambiables (BF16, BFP8, BFP4) para ajustar memoria y calidad.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp8/` o `bfp4/` en una NPU Wormhole o Blackhole para servir generación de texto con menor huella de DRAM que BF16, usando `ttnn.as_tensor` con `TILE_LAYOUT` y `DRAM_MEMORY_CONFIG`.
- Servicio de chat con contexto conversacional: usar la plantilla de chat del tokenizer y el perfil BFP8, que mantiene una KL media de 0,00120 frente a BF16, adecuado para asistentes multi-turno donde la fidelidad es prioritaria.
- Evaluación de precisión en pipelines de cuantización: comparar la KL media de cada carpeta (0,00083 en BF16, 0,00120 en BFP8, 0,06716 en BFP4) frente a la referencia Q4_K_M para decidir el perfil según la tolerancia del caso de uso.
- Experimentación en investigación de hardware: usar `pack_tensix.py` y `verify_grid.py` para validar el empaquetado de matrices y el round-trip en dispositivo antes de integrar el modelo en un grafo mayor de `tt-forge`.
- Generación de código asistida en entornos con NPU: el modelo base soporta instrucciones y tool calling, por lo que puede integrarse en asistentes de desarrollo que se ejecuten sobre Tensix en lugar de GPU.
- Prototipado con presupuesto de memoria ajustado: la carpeta `bfp4/` ocupa 4,886 GB empaquetados, lo que permite cargar el modelo en configuraciones de DRAM reducidas aceptando una KL media de 0,06716.
- Evaluación comparativa de precisión multilingüe: el conjunto de evaluación KL cubre WikiText-2 (inglés) y Wikipedia en coreano, útil para validar el comportamiento del modelo en ambos idiomas antes de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo aporta métricas de divergencia KL frente a BF16 y frente a la referencia Q4_K_M:

| Carpeta | Posiciones evaluadas | KL media frente a BF16 | Límite de KL |
|---|---|---|---|
| `bf16/` | 16 248 posiciones (16 secuencias, inglés/coreano, raw y chat) | 0,000832725213 | 1,5 × Q4_K_M |
| `bfp8/` | 16 248 posiciones (WikiText-2 test, Wikipedia coreano, plano y con plantilla de chat) | 0,00120 | 1,5 × Q4_K_M |
| `bfp4/` | 16 248 posiciones (WikiText-2 test, Wikipedia coreano, plano y con plantilla de chat) | 0,06716 | 1,5 × Q4_K_M |

La comparativa completa con modelos rivales está en `BENCHMARKS.md`, no incluido en la información proporcionada.

## Requisitos de hardware

- Aceleradores objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole, a través del stack `tt-metal`/`ttnn` y `tt-forge`.
- Huella de pesos empaquetados: 16,34 GB (BF16), 8,871 GB (BFP8) y 4,886 GB (BFP4).
- VRAM/DRAM estimada para inferencia: no disponible; depende de la memoria de la NPU y del grafo de ejecución, no solo del tamaño de los pesos.
- GPU consumer: no aplicable como objetivo principal; el repositorio está pensado para Tensix. La model card muestra un ejemplo con `transformers` y `device_map="auto"` que sugiere compatibilidad de carga en otros backends, pero no se documentan requisitos de VRAM para GPU.
- Opciones de despliegue: `ttnn` (carga directa de tensores en dispositivo), `tt-forge`, y `transformers` con `AutoModelForCausalLM` para el ejemplo de referencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-3.0-8b-instruct-Tenstorrent-Tensix | 8B | no disponible | BF16, BFP8, BFP4 para Tensix | Apache 2.0 | Hugging Face (184 descargas) |
| ibm-granite/granite-3.0-8b-instruct | 8B | 128 000 tokens (según IBM) | BF16 original | Apache 2.0 | Hugging Face |
| Referencia Q4_K_M (mencionada en la model card) | no disponible | no disponible | Q4_K_M | no disponible | no disponible |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoría; la única comparación disponible es la KL frente a Q4_K_M usada como umbral de aceptación.

## Limitaciones y advertencias

- El repositorio es una conversión de formato, no un modelo nuevo: hereda todos los sesgos y limitaciones del modelo base Granite 3.0 8B Instruct.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones adicionales en esta versión.
- La cuantización BFP4 introduce una divergencia KL media de 0,06716 frente a BF16, muy superior a la de BFP8 (0,00120); no es adecuada para tareas que exijan alta fidelidad.
- La evaluación de calidad se limita a inglés y coreano; no hay datos para otros idiomas.
- El repositorio está orientado a NPU Tensix; el rendimiento en GPU u otros aceleradores no está documentado.
- El tamaño del repo (49,0 GB) incluye las tres carpetas; conviene descargar solo la variante necesaria con `--include`.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso `NOTICE` con los cambios realizados.
- No se han publicado benchmarks de tareas estándar en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Comparativa completa: `BENCHMARKS.md` dentro del repositorio
- Licencia: `LICENSE` dentro del repositorio
