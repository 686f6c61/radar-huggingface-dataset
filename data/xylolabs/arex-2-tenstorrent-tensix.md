# Xylolabs/AREX-2-Tenstorrent-Tensix

## Resumen

AREX-2-Tenstorrent-Tensix es una versión cuantizada del modelo multimodal BAAI/AREX-2, desarrollada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (NPUs). AREX-2 es, a su vez, un fine-tune orientado a agentes del modelo Qwen/Qwen3.8-27B, desarrollado por el Beijing Academy of Artificial Intelligence (BAAI). Este repositorio no contiene un modelo nuevo, sino los pesos de AREX-2 reempaquetados en formatos de bloque de coma flotante (block floating point, BFP) propios de la arquitectura Tensix, con el objetivo de reducir el espacio en memoria y hacer viable su despliegue en hardware Tenstorrent.

El modelo base AREX-2 se presenta en el paper asociado como un avance en agentes auto-mejorables mediante tareas reflexivas de horizonte largo ("Advancing Self-Improving Agents through Long-Horizon Reflective Tasks"). Al derivar de Qwen3.8-27B, conserva la pipeline image-text-to-text, lo que indica capacidades multimodales de entrada (imagen y texto) además de generación de texto.

La relevancia de esta ficha radica en que ejemplifica el ecosistema emergente de cuantización específica para NPUs: Xylolabs ofrece dos variantes (BFP4 y BFP8) con métricas de divergencia KL frente a BF16, scripts de empaquetado y verificación, y una demo de inferencia sobre tt-metal. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial, aunque con las cautelas propias de un modelo cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); deriva de Qwen3.8-27B con atención, DeltaNet y MLP cuantizados en bloque |
| Parametros totales | no disponible (el modelo base es Qwen3.8-27B, 27 mil millones según su denominación) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención, DeltaNet y MLP; LM head en bfloat8_b; resto en bf16 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con empaquetado Tensix (ttnn, tt-metal); no GGUF |

Tamaños de los artefactos publicados:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---|---|---|
| `bfp4/` | bfloat4_b en atención, DeltaNet y MLP; LM head bfloat8_b; resto bf16 | 17,596 | 0,03640 |
| `bfp8/` | bfloat8_b en atención, DeltaNet y MLP; resto bf16 | 30,963 | 0,00082 |

La métrica KL se calcula sobre 16.240 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat.

## Arquitectura y entrenamiento

El modelo base AREX-2 es un fine-tune de Qwen/Qwen3.8-27B orientado a agentes auto-mejorables mediante tareas reflexivas de horizonte largo, según el título del paper arXiv:2609.38288. La model card de este repositorio no detalla la composición del dataset de entrenamiento, el número de tokens ni si se emplearon técnicas de RLHF o DPO; esa información correspondería a la model card de BAAI/AREX-2, no incluida aquí. La arquitectura subyacente es un transformer multimodal con pipeline image-text-to-text, e incorpora capas denominadas DeltaNet junto a atención y MLP, lo que sugiere una arquitectura híbrida con mecanismos de atención lineal o recurrentes.

La innovación técnica de este repositorio es la cuantización en formatos de bloque de coma flotante (BFP4 y BFP8) compatibles con la unidad Tensix de Tenstorrent. A diferencia de una cuantización entera clásica, BFP comparte un exponente por bloque, lo que encaja con el layout TILE de ttnn. El repositorio incluye `pack_tensix.py` (empaquetado de matrices, con opción `--device` para verificar el round-trip por DRAM del dispositivo) y `verify_grid.py` (verificación de la rejilla de cuantización). La inferencia sobre hardware se realiza mediante la demo `models/demos/qwen38_27b_qb2/demo/text_demo.py` de un checkout de tt-metal v0.81.1.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Qwen3.8-27B, incluyendo conversación multi-turno mediante plantilla de chat.
- Procesamiento multimodal de entrada: la pipeline es image-text-to-text, por lo que acepta imágenes junto a texto (la model card solo demuestra generación de texto).
- Capacidades de agente: el modelo base está fine-tuneado para tareas reflexivas de horizonte largo y agentes auto-mejorables.
- Ejecución en NPU Tenstorrent: los pesos están empaquetados para ttnn/tt-metal con dtypes bfloat4_b y bfloat8_b.
- Dos niveles de precisión: BFP8 para máxima fidelidad (KL 0,00082) y BFP4 para menor huella (KL 0,03640).
- Idiomas: no disponible en la información proporcionada; la evaluación de calidad cubre inglés y coreano.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Se descarga la carpeta `bfp4/` o `bfp8/`, se empaqueta con `pack_tensix.py` y se ejecuta la demo de tt-metal para inferencia de texto sobre NPU Tensix, evitando GPUs convencionales.
- Investigación en cuantización BFP: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y verificar la fidelidad numérica frente a BF16, útil para estudiar el impacto de BFP4/BFP8 en modelos de 27B.
- Evaluación de agentes de horizonte largo: al derivar de AREX-2, el modelo es adecuado para experimentos con tareas reflexivas multi-paso, siempre que se ejecute en el hardware objetivo o en emulación.
- Prototipado multimodal en entornos con restricciones de memoria: la variante BFP4 (17,6 GB empaquetados) reduce la huella frente a BFP8 (31,0 GB), lo que facilita pruebas en nodos con DRAM limitada.
- Generación de texto asistida en inglés y coreano: la métrica KL se midió sobre estos idiomas, por lo que son los mejor caracterizados para control de calidad.
- Integración en pipelines de CI para validación de cuantización: la verificación de round-trip por DRAM del dispositivo permite automatizar comprobaciones de regresión numérica antes de desplegar nuevos empaquetados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El único dato de rendimiento disponible es la divergencia KL frente a BF16:

| Variante | KL medio vs BF16 | Tamano empaquetado (GB) |
|---|---|---|
| BFP4 | 0,03640 | 17,596 |
| BFP8 | 0,00082 | 30,963 |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, con la pila tt-metal (versión de referencia v0.81.1) y ttnn. No es un formato para GPU convencional.
- Memoria: BFP4 requiere 17,596 GB de pesos empaquetados; BFP8, 30,963 GB. A ello hay que sumar activaciones y buffers del runtime en DRAM del dispositivo.
- GPU de consumo: no aplica como destino principal; el formato safetensors empaquetado está pensado para ttnn. La model card muestra un ejemplo de carga con `transformers` y `dtype="bfloat16"` para generación solo texto, pero no garantiza que los tensores BFP se carguen correctamente en GPU sin el empaquetado Tensix.
- Despliegue: tt-metal + ttnn (demo `qwen38_27b_qb2`), scripts `pack_tensix.py` y `verify_grid.py`; también se documenta un ejemplo con `transformers` para texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AREX-2-Tenstorrent-Tensix (BFP4/BFP8) | base 27B (Qwen3.8-27B) | no disponible | safetensors Tensix (BFP) | Apache 2.0 | Hugging Face, 198 descargas |
| BAAI/AREX-2 (BF16) | base 27B | no disponible | safetensors | Apache 2.0 | Hugging Face (modelo base) |
| Qwen/Qwen3.8-27B | 27B | no disponible | safetensors | no disponible en esta ficha | Hugging Face |

La comparativa se limita a la cadena de derivación del propio modelo, ya que la información proporcionada no incluye datos de rendimiento de alternativas de la misma categoría. No disponible para modelos comparables externos.

## Limitaciones y advertencias

- Modelo cuantizado: BFP4 introduce una divergencia KL media de 0,03640 frente a BF16, lo que puede degradar tareas sensibles a la precisión numérica; BFP8 es más fiel (0,00082) pero ocupa casi el doble.
- Dependencia de hardware: los pesos están empaquetados para Tensix/ttnn; su uso en GPU o CPU requiere verificación adicional y no está garantizado por la model card.
- Idiomas: no se declaran idiomas soportados; la evaluación de calidad solo cubre inglés y coreano, por lo que el comportamiento en castellano no está caracterizado.
- Sesgos y alucinaciones: no se documentan en la información disponible; al derivar de Qwen3.8-27B y de un fine-tune de agentes, pueden persistir sesgos del modelo base.
- Contexto: la longitud de contexto no se especifica en esta ficha; conviene consultar la model card de BAAI/AREX-2.
- Licencia: Apache 2.0, con cambios listados en `NOTICE`; los scripts `pack_tensix.py` y `verify_grid.py` son de Xylolabs bajo la misma licencia. Verificar obligaciones de atribución al redistribuir.
- Producción: la model card no documenta latencia, throughput ni estabilidad en cargas prolongadas; la demo es de referencia, no un servidor de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Modelo antecesor: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper: https://arxiv.org/abs/2609.38288
- Código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix/blob/main/LICENSE
