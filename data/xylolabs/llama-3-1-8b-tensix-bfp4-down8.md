# Xylolabs/Llama-3.1-8B-Tensix-BFP4-Down8

## Resumen

Llama-3.1-8B-Tensix-BFP4-Down8 es una versión cuantizada del modelo Llama-3.1-8B de Meta, publicada por Xylolabs y optimizada específicamente para su ejecución sobre aceleradores NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El problema que resuelve es la falta de pesos preempaquetados en formatos de coma flotante por bloques (block floating point, BFP) nativos de tt-metal/ttnn, de modo que el despliegue en hardware Tenstorrent no requiere una conversión previa costosa en tiempo ni en ingeniería.

La variante Down8 aplica una cuantización mixta: las matrices de atención y las proyecciones gate y up del MLP se almacenan en bfloat4_b, mientras que la proyección down del MLP se mantiene en bfloat8_b (de ahí el sufijo "Down8"), y el resto de parámetros permanece en bf16. El resultado empaquetado ocupa 6,967 GB y presenta una divergencia media de KL de 0,03860 frente a bf16 sobre 8.184 posiciones de texto en inglés y coreano. Es un modelo base de 8.030.261.248 parámetros, sin plantilla de chat, pensado para continuación de texto y como punto de partida para fine-tuning.

La relevancia actual radica en que permite ejecutar un modelo de 8B en NPUs Tenstorrent con una huella de memoria notablemente reducida y una degradación de calidad medida y documentada, algo poco habitual en el ecosistema de cuantización, dominado por formatos GGUF/AWQ/GPTQ orientados a GPU. La licencia es la Llama 3.1 Community License.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos en coma flotante por bloques (BFP) para Tensix |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Llama-3.1-8B: 128.000 tokens) |
| Tipos de cuantización | bfloat4_b, bfloat8_b (BFP), bf16 para el resto; variantes BFP4 (Down8) y BFP8 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (según model card); etiqueta de idioma en HF: en |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (índice `model.safetensors.index.json`, metadatos en `quant4.json`) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del Llama-3.1-8B original, que es un transformer decoder-only denso con 32 capas, atención multi-cabeza con GQA y RoPE. No se ha reentrenado ni ajustado: la model card indica explícitamente que es el modelo preentrenado, que continúa texto y no dispone de plantilla de chat. La innovación técnica reside en el esquema de cuantización BFP propio de Tenstorrent: cada tensor se divide en bloques y se comparte un exponente por bloque, lo que permite representar valores en bfloat4_b y bfloat8_b con hardware Tensix nativo.

La asignación de precisión es selectiva: atención y MLP gate/up en bfloat4_b, MLP down en bfloat8_b, y el resto en bf16. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` (Apache-2.0) para empaquetar matrices en el layout TILE_LAYOUT de ttnn y verificar el round-trip en dispositivo. La calidad se evalúa mediante KL divergence sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano, con un límite de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto y continuación de texto (modelo base, sin instrucciones).
- Razonamiento y conocimiento general heredados de Llama-3.1-8B.
- Generación de código y matemáticas (capacidades del modelo base).
- Capacidades multilingües: la model card declara en, de, fr, it, pt, hi, es, th; la etiqueta de HF solo lista en.
- No incluye tool calling ni function calling de serie (modelo base).
- No incluye modo thinking ni visión ni audio.
- Ejecución nativa en NPU Tensix (Wormhole, Blackhole) mediante ttnn/tt-metal.

## Casos de uso

- Despliegue en NPUs Tenstorrent: cargar los pesos BFP4 directamente en Wormhole o Blackhole sin conversión previa, usando el script de empaquetado incluido, para inferencia de texto en entornos con aceleradores Tenstorrent.
- Prototipado de pipelines de cuantización BFP: usar el par BFP4/BFP8 como referencia para medir el impacto de la precisión en la calidad (KL 0,03860 frente a 0,00095) antes de decidir el formato de producción.
- Generación de texto a gran escala con memoria reducida: los 6,967 GB empaquetados permiten servir el modelo en dispositivos con DRAM limitada frente a los ~16 GB en bf16.
- Base para fine-tuning: al ser un modelo preentrenado, sirve como punto de partida para adaptar Llama-3.1-8B a dominios concretos y posteriormente recuantizar a BFP.
- Investigación en eficiencia de hardware: comparar latencia y throughput entre BFP4 y BFP8 en el mismo silicio Tensix para estudiar el compromiso precisión/rendimiento.
- Evaluación de robustez multilingüe: medir la degradación de KL en inglés y coreano (y potencialmente en los demás idiomas declarados) para validar el uso en aplicaciones multilingües.
- Continuación de texto en asistentes de documentación: usar el modelo para autocompletar o expandir texto técnico en inglés dentro de herramientas internas.

## Benchmarks y rendimiento

| Métrica | BFP4 (Down8) | BFP8 |
|---|---|---|
| Tamaño empaquetado (GB) | 6,967 | 9,517 |
| KL media a BF16 | 0,03860 | 0,00095 |
| Posiciones evaluadas | 8.184 (WikiText-2 test + Wikipedia coreano) | 8.184 (WikiText-2 test + Wikipedia coreano) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El límite de KL aceptado es 1,5 veces la referencia Q4_K_M.

## Requisitos de hardware

- VRAM/DRAM estimada: 6,967 GB empaquetados para BFP4 y 9,517 GB para BFP8; en bf16 el modelo ronda los 16 GB.
- GPU recomendadas: no aplica de forma nativa; el destino son NPUs Tenstorrent Wormhole y Blackhole.
- GPU de consumo: no está pensado para GPU consumer; la carga en `transformers` con `device_map="auto"` requiere memoria suficiente para bf16.
- Opciones de despliegue: ttnn/tt-metal en Tensix; `transformers` para inspección y ejecución en bf16; scripts `pack_tensix.py` y `verify_grid.py`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Tensix-BFP4-Down8 | 8,03B | no disponible | BFP4/BFP8 (safetensors) | llama3.1 | HF (157 descargas) |
| meta-llama/Llama-3.1-8B | 8,03B | 128.000 | bf16 (safetensors) | llama3.1 | HF |
| Llama-3.1-8B cuantizado Q4_K_M (GGUF) | 8,03B | 128.000 | GGUF Q4_K_M | llama3.1 | HF (múltiples) |

La comparativa con alternativas BFP para Tensix no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni tiene plantilla de chat; requiere prompting de continuación o fine-tuning.
- Degradación de calidad medible en BFP4 (KL 0,03860), superior a la de BFP8 (0,00095); para tareas sensibles a la precisión conviene BFP8.
- La evaluación de KL solo cubre inglés y coreano; el comportamiento en los demás idiomas declarados no está verificado.
- Riesgo de alucinación inherente al modelo base Llama-3.1-8B.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y la Acceptable Use Policy; revisar `LICENSE` y `USE_POLICY.md` antes de producción.
- Dependencia del ecosistema Tenstorrent (tt-metal/ttnn); fuera de ese hardware el modelo solo funciona en bf16 vía `transformers`.
- El repositorio ocupa 30 GB por incluir ambas variantes y artefactos; descargar solo la carpeta necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tensix-BFP4-Down8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE dentro del repositorio de Hugging Face
