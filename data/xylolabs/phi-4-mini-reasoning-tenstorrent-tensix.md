# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix es una versión cuantizada del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs y optimizada para su ejecución sobre aceleradores Tenstorrent Tensix mediante el stack tt-metal/ttnn. No se trata de un modelo nuevo, sino de una redistribución de pesos con cuantización de bloque en coma flotante (block floating point, BFP) pensada para NPUs de Tenstorrent, manteniendo la licencia MIT del modelo base.

El problema que resuelve es el de llevar un modelo de razonamiento compacto a hardware no-GPU con un coste de memoria reducido: la carpeta `bfp4/` ocupa 3,444 GB empaquetada frente a los aproximadamente 7-8 GB de un checkpoint bf16 equivalente, aplicando bfloat4_b a las capas MLP y bfloat8_b a la atención, dejando el resto en bf16. La carpeta `bfp4-packed/` contiene los mismos valores almacenados como tiles de Tensix y ocupa 4,689 GB.

Es relevante para desarrolladores que trabajan con Tenstorrent (Wormhole, Blackhole) y quieren desplegar un modelo de razonamiento pequeño con etiquetas think sin reentrenar ni recalibrar. El modelo base es un transformer denso de la familia Phi-4-mini, orientado a razonamiento y con soporte únicamente de inglés según la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de microsoft/Phi-4-mini-reasoning) |
| Parámetros totales | no disponible en la información proporcionada |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | bfloat4_b (MLP), bfloat8_b (atención), bf16 (resto); formatos BFP4/BFP8 de bloque |
| Idiomas soportados | inglés (según la model card; la evaluación KL incluye texto coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp4-packed/` con tiles de Tensix) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Phi-4-mini, entrenado por Microsoft para tareas de razonamiento con etiquetas think. Xylolabs no reentrena el modelo: aplica una cuantización post-entrenamiento de tipo block floating point (BFP) mediante su herramienta tensix-bfp-gptq, asignando bfloat4_b a las proyecciones MLP y bfloat8_b a las proyecciones de atención, y conservando el resto de tensores en bf16. La cuantización se materializa en dos variantes: `bfp4/` con los tensores en formato de rejilla estándar y `bfp4-packed/` con los mismos valores empaquetados como bytes de tile de Tensix.

La fidelidad de la cuantización se mide con divergencia KL frente al modelo en BF16 sobre 16.192 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un valor medio de 1,162884 para ambas carpetas. El autor indica que `bfp4-packed/` es idéntico tensor a tensor a `bfp4/` salvo el signo del cero (-0.0 se carga como +0.0), por lo que las cifras de precisión de la carpeta de rejilla son aplicables. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento multi-paso con etiquetas think, heredadas del modelo base Phi-4-mini-reasoning.
- Razonamiento matemático y resolución de problemas de varios pasos.
- Generación de código, en la medida en que lo soporte el modelo base.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Ejecución en dos rutas: inferencia estándar con transformers en bf16 y despliegue nativo en Tensix con ttnn usando dtypes bfloat4_b y bfloat8_b.
- Carga de pesos empaquetados como tiles mediante tensix-runner (commit 1cd8d64 o posterior).
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni function calling específicas de esta versión.

## Casos de uso

- Despliegue en NPUs Tenstorrent: cargar `bfp4-packed/` con tensix-runner para ejecutar el modelo directamente sobre hardware Wormhole o Blackhole, aprovechando el formato de tile nativo y evitando la conversión en tiempo de ejecución.
- Razonamiento en el borde con memoria limitada: usar `bfp4/` (3,444 GB empaquetada) en entornos donde un checkpoint bf16 no cabe, manteniendo las etiquetas think para tareas de matemáticas y lógica.
- Prototipado con transformers: cargar la carpeta `bfp4/` con `AutoModelForCausalLM` en bfloat16 y `device_map="auto"` para validar prompts y plantillas de chat antes de pasar al hardware Tensix.
- Evaluación de precisión de cuantización: reproducir la métrica de KL frente a BF16 sobre WikiText-2 y Wikipedia en coreano para comparar variantes de cuantización con las cifras publicadas (1,162884).
- Verificación de integridad de pesos: ejecutar `pack_tensix.py` y `verify_grid.py` para comprobar que los tiles empaquetados coinciden tensor a tensor con la carpeta de rejilla, incluyendo el round-trip con `--device`.
- Investigación en cuantización BFP: usar el repositorio tensix-bfp-gptq como referencia para aplicar el mismo esquema bfloat4_b/bfloat8_b a otros modelos de la familia Phi o de tamaño similar.
- Asistente técnico en inglés: al ser un modelo solo en inglés según la model card, encaja en herramientas internas de documentación, explicación de código y resolución de dudas técnicas en ese idioma.

## Benchmarks y rendimiento

| Métrica | bfp4/ | bfp4-packed/ |
|---|---|---|
| Tamaño empaquetado (GB) | 3,444 | 4,689 |
| KL media frente a BF16 | 1,162884 | 1,162884 (idéntica a bfp4/) |
| Cobertura de la KL | 16.192 posiciones (WikiText-2 test + Wikipedia coreano) | ídem |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor remite a BENCHMARKS.md del repositorio para la comparación completa con modelos rivales, pero su contenido no está incluido en los datos proporcionados.

## Requisitos de hardware

- VRAM/RAM estimada: 3,444 GB para `bfp4/` y 4,689 GB para `bfp4-packed/` en disco; en ejecución con transformers sobre GPU se carga en bfloat16, por lo que el consumo de memoria será el del modelo base en bf16, no el del checkpoint cuantizado.
- GPU recomendadas para la ruta transformers: cualquier GPU con memoria suficiente para el modelo en bf16; no se especifican modelos concretos en la información disponible.
- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal/ttnn y tt-forge.
- Despliegue: transformers (`AutoModelForCausalLM`, `dtype="bfloat16"`, `device_map="auto"`) para la ruta estándar; ttnn (`ttnn.open_device`, `ttnn.as_tensor` con `ttnn.bfloat4_b`/`ttnn.bfloat8_b`, `ttnn.TILE_LAYOUT`, `ttnn.DRAM_MEMORY_CONFIG`) y tensix-runner para la ruta Tensix.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix | no disponible | no disponible | BFP4/BFP8 + bf16 | MIT | Tenstorrent Tensix |
| microsoft/Phi-4-mini-reasoning (base) | no disponible | no disponible | bf16 | MIT | GPU/CPU |
| Otras cuantizaciones de Phi-4-mini-reasoning (GPTQ, AWQ, GGUF) | no disponible | no disponible | 4/8 bits enteros | MIT | GPU/CPU |

No se dispone de datos de rendimiento de tareas para establecer una comparación cuantitativa con alternativas; la información proporcionada solo permite comparar tamaño de checkpoint y fidelidad KL frente a BF16.

## Limitaciones y advertencias

- La model card declara únicamente inglés como idioma soportado, aunque la evaluación de KL incluye coreano; el rendimiento en otros idiomas no está garantizado.
- La cuantización BFP4 en las capas MLP introduce una divergencia KL media de 1,162884 frente a BF16, lo que puede degradar la calidad en tareas sensibles a la precisión numérica, especialmente en razonamiento matemático de varios pasos.
- La ruta de ejecución con transformers carga el modelo en bfloat16, de modo que la ventaja de tamaño solo se materializa en el hardware Tensix o al almacenar el checkpoint.
- `bfp4-packed/` requiere tensix-runner en el commit 1cd8d64 o posterior; versiones anteriores pueden no cargar los tiles correctamente.
- El signo del cero no se preserva al cargar los tiles empaquetados (-0.0 se convierte en +0.0), según el propio autor.
- No se documentan sesgos específicos del modelo base ni evaluaciones de alucinación en la información disponible; al ser un derivado cuantizado, hereda los sesgos y riesgos del modelo original de Microsoft.
- Licencia MIT, igual que el modelo base, lo que permite uso comercial; los scripts `pack_tensix.py` y `verify_grid.py` son de Xylolabs bajo Apache-2.0 y las modificaciones se detallan en NOTICE.
- El repositorio tiene 210 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner (commit referenciado): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Comparativa completa de benchmarks: BENCHMARKS.md en el repositorio del modelo (https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix/blob/main/BENCHMARKS.md)
- Licencia: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix/blob/main/LICENSE
