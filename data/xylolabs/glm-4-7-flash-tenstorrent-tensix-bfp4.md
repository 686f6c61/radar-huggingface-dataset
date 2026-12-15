# Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix-BFP4

## Resumen

GLM-4.7-Flash-Tenstorrent-Tensix-BFP4 es una cuantización en formato block floating point de 4 bits (bfloat4_b) del modelo GLM-4.7-Flash de zai-org, publicada por Xylolabs y orientada específicamente a aceleradores NPU Tenstorrent Tensix (tt-metal, ttnn, tt-forge). El modelo base es de tipo GLM-4 MoE Lite, con arquitectura Mixture of Experts, y esta variante cuantizada reduce los pesos a un repositorio empaquetado de 17,764 GB frente a los 62,5 GB del repositorio completo.

La cuantización aplica bfloat4_b a las proyecciones MLA, dense, routed y shared MLP, manteniendo el resto en bf16/float32. La model card reporta una divergencia media de KL de 0,093059 frente a BF16 sobre 16.288 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con plantilla de chat. La licencia es MIT, heredada del modelo base.

Su relevancia radica en habilitar la ejecución de un modelo MoE grande sobre hardware Tenstorrent (Tensix, Blackhole, Wormhole) mediante un pipeline de empaquetado propio (pack_tensix.py y verify_grid.py), lo que permite desplegar inferencia de texto en inglés y chino fuera del ecosistema GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GLM-4 MoE Lite) con Multi-head Latent Attention (MLA) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat4_b (block floating point 4 bits) en MLA, dense, routed y shared MLP; bf16/float32 en el resto |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT (código de empaquetado bajo Apache-2.0) |
| Formato de pesos | safetensors empaquetados para Tensix (carpeta `bfp4/`) |
| Tamaño del repo | 62,5 GB (pesos empaquetados BFP4: 17,764 GB) |
| Modelo base | zai-org/GLM-4.7-Flash |
| Librería | transformers (requiere Transformers 5.22.2 o superior para el quickstart del decoder) |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash emplea una arquitectura Mixture of Experts de tipo GLM-4 MoE Lite con Multi-head Latent Attention (MLA), según se desprende de las capas mencionadas en la model card (q_b_proj, kv_a_proj_with_mqa en 47 capas de decoder). Esta variante no entrena desde cero: es una cuantización post-entrenamiento del modelo de zai-org, con un proceso de cuantización GPTQ-like (el repositorio de código se denomina tensix-bfp-gptq) que convierte las proyecciones MLA, dense, routed y shared MLP a bfloat4_b.

La innovación técnica principal es el formato block floating point bfloat4_b adaptado al hardware Tensix de Tenstorrent, junto con un esquema de empaquetado específico que requiere reordenar q_b_proj y kv_a_proj_with_mqa antes del empaquetado: para cada cabeza de q_b_proj se conservan las primeras 192 filas y se reordenan las últimas 64 a filas pares seguidas de impares; para kv_a_proj_with_mqa se conservan las primeras 512 filas y se aplica la misma permutación par/impar a las últimas 64. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y conversación multi-turno (soporte de plantilla de chat, evaluado en la métrica KL).
- Arquitectura MoE con proyecciones MLA para atención eficiente en memoria.
- Ejecución sobre NPU Tenstorrent Tensix mediante tt-metal, ttnn y tt-forge.
- Cuantización block floating point bfloat4_b para reducir huella de memoria.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Inferencia de texto en aceleradores Tenstorrent: el modelo está empaquetado para NPU Tensix (Blackhole, Wormhole) y permite desplegar un MoE grande en hardware no-GPU mediante el pipeline pack_tensix.py y verify_grid.py.
- Evaluación de cuantización BFP4: sirve como referencia para medir la degradación de calidad (KL media de 0,093059 frente a BF16) al aplicar bfloat4_b a proyecciones MLA y MLP en un MoE.
- Despliegue en entornos con restricciones de memoria: los pesos empaquetados ocupan 17,764 GB frente a 62,5 GB del repo completo, lo que facilita la carga en dispositivos con memoria limitada.
- Generación de texto bilingüe inglés-chino: adecuado para aplicaciones que requieran ambos idiomas, ya que la evaluación KL cubre WikiText-2 y Wikipedia en coreano (aunque el modelo declara solo en y zh).
- Investigación en formatos block floating point: útil para estudiar la interacción entre el formato bfloat4_b y las capas MLA de un transformer MoE.
- Integración en pipelines con Transformers: el quickstart del decoder requiere Transformers 5.22.2 o superior, lo que permite integrarlo en flujos de inferencia basados en esa librería.
- Prototipado en TT-QuietBox 2: aunque no hay resultados headline en Blackhole todavía, el repo incluye instrucciones para ejecutar en TT-QuietBox 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es la divergencia KL media frente a BF16:

| Metrica | Valor |
|---|---|
| Mean KL to BF16 (BFP4) | 0,093059 |
| Posiciones evaluadas | 16.288 (WikiText-2 test, Wikipedia coreana; texto plano y plantilla de chat) |
| Tamaño empaquetado | 17,764 GB |
| Resultado headline en Blackhole (TT-QuietBox 2) | No disponible |

## Requisitos de hardware

- VRAM/RAM estimada: los pesos empaquetados BFP4 ocupan 17,764 GB; el repo completo 62,5 GB. No se dispone de estimación oficial de VRAM para inferencia.
- GPU recomendadas: no aplica; el modelo está orientado a NPU Tenstorrent Tensix (Blackhole, Wormhole, TT-QuietBox 2). No se documentan GPUs NVIDIA/AMD.
- Cabe en consumer GPU: no disponible (el formato está pensado para Tensix, no para CUDA).
- Opciones de despliegue: tt-metal, ttnn, tt-forge; empaquetado con pack_tensix.py y verificación con verify_grid.py; quickstart con Transformers 5.22.2 o superior.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Tenstorrent-Tensix-BFP4 | No disponible | No disponible | MIT | Tenstorrent Tensix | Hugging Face (141 descargas) |
| zai-org/GLM-4.7-Flash (base) | No disponible | No disponible | MIT | GPU convencional | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos alternativos de la misma categoría (MoE cuantizado para NPU Tenstorrent) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no evaluado en la model card; la cuantización BFP4 introduce una divergencia KL media de 0,093059 frente a BF16, lo que puede degradar la fidelidad de las respuestas.
- Limitaciones de idioma: solo se declaran inglés y chino; la evaluación KL incluye coreano, pero el modelo no lo lista como idioma soportado.
- Restricciones de licencia: MIT para los pesos; el código de empaquetado (pack_tensix.py, verify_grid.py) es Apache-2.0. Es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- Caveats para producción: no hay resultados headline en Blackhole (TT-QuietBox 2); el empaquetado requiere reordenar q_b_proj y kv_a_proj_with_mqa manualmente antes de ejecutar; se necesita Transformers 5.22.2 o superior; el recuento de parámetros no está verificado.
- El modelo está empaquetado para Tensix, por lo que no es directamente ejecutable en GPU CUDA sin reconversión.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repositorio de código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, ruta relativa del repo)
