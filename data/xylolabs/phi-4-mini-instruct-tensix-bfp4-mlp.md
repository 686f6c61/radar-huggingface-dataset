# Xylolabs/Phi-4-mini-instruct-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-instruct-Tensix-BFP4-MLP es una versión cuantizada del modelo microsoft/Phi-4-mini-instruct, adaptada específicamente para su ejecución sobre aceleradores Tensix de Tenstorrent (NPUs). El trabajo lo firma Xylolabs, que aplica su pipeline de cuantización block-floating-point (BFP) para reducir el peso del modelo de aproximadamente 8,9 GB en precisión nativa a unos 3,44 GB empaquetados, manteniendo las capas de atención en bfloat8_b y el resto de componentes en bf16.

El modelo base Phi-4-mini-instruct es un transformer decoder-only denso de 4.450.618.368 parámetros (unos 3.800 millones efectivos según el recuento habitual de Microsoft, dado que el tensor de embeddings de salida no se duplica). Está orientado a generación de texto, razonamiento, código y matemáticas, con una ventana de contexto de 128.000 tokens en su versión original y soporte de tool calling.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue: permite ejecutar un modelo de la familia Phi-4 sobre hardware Tenstorrent con un coste de memoria reducido y una degradación medida (KL medio de 0,0503 frente a BF16 sobre 16.312 posiciones de referencia). Es útil para quien quiera evaluar inferencia en NPUs Tenstorrent sin partir de pesos en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base: Phi-4-mini-instruct) |
| Parametros totales | 4.450.618.368 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; la model card menciona reconstrucción de prefijo al cruzar 4.096 tokens en generación con caché |
| Tipos de cuantizacion | MLP en bfloat4_b; atención en bfloat8_b; resto en bf16 (block-floating-point) |
| Idiomas soportados | en (según la model card; el modelo base declara multilingüe, pero esta ficha solo documenta inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (carpeta `bfp4/`), con metadatos `quant4.json` e índice de shards |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de la familia Phi-4-mini, entrenado por Microsoft con un pipeline que combina datos web filtrados, datos sintéticos de razonamiento y ajuste supervisado, además de optimización por preferencias. La model card de esta versión no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, por lo que esos datos deben consultarse en la ficha del modelo original.

La contribución de Xylolabs es la cuantización para Tensix. Se aplica block-floating-point con formato bfloat4_b en las capas MLP y bfloat8_b en las capas de atención, dejando el resto en bf16. El artefacto incluye un adaptador `phi3_longrope_generation` que reconstruye el prefijo cuando la generación cruza los 4.096 tokens, necesario para generación con caché larga. También se incluyen utilidades `pack_tensix.py` y `verify_grid.py` para empaquetar matrices en `ttnn` y verificar el round-trip de los valores empaquetados contra los originales.

## Capacidades

- Generación de texto en inglés con calidad cercana al modelo base en precisión completa, según la métrica KL reportada.
- Razonamiento multi-paso y matemáticas, heredadas del modelo base Phi-4-mini-instruct.
- Generación de código y soporte de tool calling / function calling, según las capacidades del modelo original.
- Conversación multi-turno con plantilla de chat (`apply_chat_template`).
- Ejecución sobre NPUs Tensix mediante `ttnn` y `tt-metal`, con empaquetado de pesos en `TILE_LAYOUT`.
- Generación con caché larga gracias al adaptador de reconstrucción de prefijo al superar 4.096 tokens.
- Capacidades multilingües del modelo base no verificadas en esta versión; la model card solo declara inglés.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo está pensado para ejecutarse en NPUs Tensix, por lo que encaja en entornos que ya usan `tt-metal` y quieren un modelo de 4B con contexto amplio sin depender de GPUs.
- Evaluación de cuantización BFP: sirve para medir la degradación real de bfloat4_b/bfloat8_b frente a BF16 en tareas de generación, usando la métrica KL publicada como referencia.
- Prototipado de asistentes conversacionales en inglés: la plantilla de chat y el soporte multi-turno permiten montar un asistente básico con pocas líneas de código.
- Generación de código asistida: al heredar las capacidades de Phi-4-mini-instruct, puede integrarse en flujos de autocompletado o revisión de código en inglés.
- Razonamiento y matemáticas en entornos con memoria limitada: los 3,44 GB empaquetados permiten cargar el modelo en dispositivos con DRAM reducida frente a los 8,9 GB del repo completo.
- Investigación en inferencia sobre NPUs: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y validar la fidelidad de los pesos en Tensix.
- Pruebas de generación con contexto largo: el adaptador de reconstrucción de prefijo habilita experimentos con caché más allá de 4.096 tokens.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (GB) | 3,444 |
| KL medio frente a BF16 | 0,0502733368136 |
| Cobertura de la metrica KL | 16.312 posiciones en 16 secuencias de referencia inglés/coreano |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta versión cuantizada. La model card remite a `BENCHMARKS.md` para la comparación completa con otras variantes.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo está pensado para NPUs Tensix, no para GPU. El tamaño empaquetado es de 3,44 GB, pero el adaptador carga el modelo en bfloat16 (`dtype="bfloat16"`), por lo que en memoria de host se aproxima a los 8,9 GB del repo.
- GPU recomendadas: no disponible para esta variante; el flujo documentado usa `device_map="auto"` en Transformers, pero el destino real es Tensix.
- Cabe en GPU de consumo: no está documentado; el modelo base de 4B sí cabría en GPUs de 8-16 GB en precisión reducida, pero esta variante está orientada a NPUs.
- Opciones de despliegue: Transformers 5.23.0 con el adaptador `phi3_longrope_generation`; `ttnn` y `tt-metal` para ejecución en Tensix; scripts `pack_tensix.py` y `verify_grid.py`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-Tensix-BFP4-MLP | 4,45B | 128k (base) | MIT | safetensors BFP4/BFP8 | Cuantizado para Tensix, KL 0,0503 |
| microsoft/Phi-4-mini-instruct | ~3,8B | 128k | MIT | safetensors bf16 | Modelo base en precisión completa |
| Otras variantes Phi-4-mini cuantizadas (GGUF, AWQ, GPTQ) | ~3,8B | 128k | MIT | GGUF, safetensors | Orientadas a GPU/CPU, no a Tensix |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card solo declara inglés; el modelo base es multilingüe, pero esta variante no documenta otros idiomas.
- La cuantización introduce degradación: KL medio de 0,0503 frente a BF16, medido sobre un conjunto limitado de 16 secuencias.
- El adaptador de reconstrucción de prefijo es necesario para generación con caché larga; omitirlo puede producir resultados incorrectos al superar 4.096 tokens.
- La versión documentada requiere Transformers 5.23.0; versiones anteriores pueden no cargar el modelo correctamente.
- El modelo está empaquetado para Tensix; ejecutarlo en GPU requiere el flujo de Transformers con `dtype="bfloat16"`, lo que anula parte del ahorro de memoria.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- Licencia MIT para los pesos; el adaptador y los scripts son Apache 2.0. Se debe citar el modelo original de Microsoft.
- El repositorio tiene pocas descargas (173) y ningún like, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
