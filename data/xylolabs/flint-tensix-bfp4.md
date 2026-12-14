# Xylolabs/flint-Tensix-BFP4

## Resumen

flint-Tensix-BFP4 es una versión cuantizada del modelo base RecursiveSI/flint, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: los pesos originales en bf16 se han reempaquetado en formato block floating point de 4 bits (bfloat4_b) para las capas de atención, MLP y expertos (enrutados y compartidos), mientras que el resto de tensores permanece en bf16.

El interés de esta ficha radica en que ejemplifica una tendencia creciente en el ecosistema open source: la publicación de checkpoints cuantizados para hardware de inferencia alternativo a las GPU de NVIDIA y AMD. En lugar de optimizar para CUDA, el autor apunta a tt-metal y ttnn, la pila de software de Tenstorrent, lo que permite ejecutar el modelo sobre aceleradores de bajo consumo energético.

La model card no proporciona detalles sobre la arquitectura del modelo base (parámetros, contexto, datos de entrenamiento), por lo que los apartados correspondientes se marcan como "no disponible" cuando no hay información verificable. El tamaño del repositorio es de 79,6 GB, aunque el conjunto empaquetado en bfp4 ocupa 23,299 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base RecursiveSI/flint; pesos cuantizados para Tensix) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point 4 bits (bfloat4_b) en atención, MLP y expertos enrutados/compartidos; bf16 en el resto |
| Idiomas soportados | no disponible (la evaluación KL usa inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con índice `model.safetensors.index.json` y metadatos `quant4.json`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base RecursiveSI/flint. Los tags del repositorio incluyen "flint" y la mención a "expertos enrutados y compartidos" sugiere un diseño de mezcla de expertos (MoE), pero no se confirma el número de parámetros, el número de expertos ni la ventana de contexto. Tampoco se detallan los datos de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización. Los pesos se convierten a bfloat4_b mediante una herramienta propia del autor (repositorio `XylolabsInc/tensix-bfp-gptq`), y se incluyen scripts `pack_tensix.py` y `verify_grid.py` para empaquetar las matrices en el formato que espera ttnn y verificar la ida y vuelta de los valores. La evaluación de calidad se mide con divergencia KL frente a BF16 sobre 16.320 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de KL media de 1,5 veces la referencia Q4_K_M. El valor reportado para este checkpoint es 0,374 de KL media.

## Capacidades

- Generación de texto autoregresiva, según el pipeline declarado (`text-generation`).
- Compatibilidad con la plantilla de chat del modelo base (`apply_chat_template`), lo que permite conversaciones multi-turno.
- Ejecución sobre NPU Tensix mediante ttnn, con conversión directa de tensores a `ttnn.bfloat4_b` y `ttnn.bfloat8_b`.
- Capacidad de ejecutarse también en Transformers estándar (versión 5.22.2 o superior) con `dtype="bfloat16"` y `device_map="auto"`, aunque en ese caso no se aprovecha la aceleración específica de Tensix.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el caso principal es servir el modelo sobre NPU Wormhole o Blackhole usando tt-metal y ttnn, aprovechando el formato bfloat4_b para reducir el espacio en DRAM y el ancho de banda necesario.
- Evaluación de hardware alternativo: útil para equipos que quieren comparar latencia y throughput de un LLM en NPU frente a GPU, con un checkpoint ya empaquetado y verificado.
- Investigación en cuantización block floating point: el repositorio incluye scripts de empaquetado y verificación que permiten reproducir el proceso y medir la degradación KL frente a BF16.
- Prototipado de asistentes conversacionales: al conservar la plantilla de chat del modelo base, se puede usar para construir demos de atención al cliente o asistentes internos, siempre que el hardware objetivo sea Tensix o se acepte la ruta Transformers.
- Inferencia en entornos con restricciones energéticas: las NPU Tensix están pensadas para eficiencia energética, por lo que este checkpoint encaja en despliegues donde el consumo por token es un criterio relevante.
- Integración en pipelines de CI/CD para validación de modelos cuantizados: los scripts `pack_tensix.py` y `verify_grid.py` permiten automatizar la comprobación de que los pesos empaquetados coinciden con los originales antes de promover un artefacto a producción.

## Benchmarks y rendimiento

La model card solo reporta una métrica de fidelidad de cuantización, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| KL media frente a BF16 (16.320 posiciones, inglés y coreano) | 0,374 |
| Limite de KL media aceptado (1,5x Q4_K_M) | no disponible el valor absoluto de la referencia |
| Tamano empaquetado (bfp4) | 23,299 GB |
| Tamano del repositorio | 79,6 GB |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable, ya que se desconoce el número de parámetros del modelo base. El conjunto empaquetado en bfp4 ocupa 23,299 GB, cifra que sirve como cota inferior del espacio de pesos en memoria.
- GPU recomendadas: no aplica de forma nativa; el checkpoint está pensado para NPU Tensix (Wormhole, Blackhole). Para la ruta Transformers se necesitaría una GPU con memoria suficiente para los pesos en bf16, pero el tamaño exacto no está documentado.
- ¿Cabe en GPU de consumo? No disponible; depende del tamaño real del modelo base, que no se especifica.
- Opciones de despliegue: ttnn/tt-metal (ruta nativa), Transformers 5.22.2 o superior (ruta genérica), y scripts propios `pack_tensix.py` y `verify_grid.py`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (cuantizaciones para NPU Tensix) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base; se desconoce su comportamiento fuera del inglés y el coreano, que son los idiomas usados en la evaluación KL.
- La cuantización a bfloat4_b introduce una degradación medible (KL media 0,374 frente a BF16); en tareas sensibles a la precisión numérica (matemáticas, código) conviene validar el comportamiento antes de usarlo en producción.
- El checkpoint está optimizado para hardware Tensix; fuera de esa ruta, la ventaja de formato se pierde y el modelo se ejecuta como un bf16 convencional en Transformers.
- El autor indica que se requiere Transformers 5.22.2 o superior para el quickstart; versiones anteriores pueden no cargar correctamente los metadatos de cuantización.
- Licencia Apache 2.0, igual que el modelo base, lo que permite uso comercial, pero se recomienda revisar el fichero `NOTICE` para conocer los cambios introducidos por Xylolabs.
- El repositorio ha sido renombrado (de `flint-Tenstorrent-Tensix-BFP4` a la estructura actual con carpeta `bfp4/`), lo que puede romper scripts antiguos que apunten a rutas previas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/flint-Tensix-BFP4
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Documentación de Tenstorrent tt-metal: no disponible en la información proporcionada
