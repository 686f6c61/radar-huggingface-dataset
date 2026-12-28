# ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-DoryDistilled-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-DoryDistilled-GGUF es una cuantización en formato GGUF (`Q4_K_M`) del modelo Cascade-3-30B-A3B destilado por ZedHez a partir del checkpoint original de NVIDIA. El modelo base es un MoE híbrido de arquitectura `NemotronH` (Mamba-2, GQA sin RoPE y capas MoE) con 31,58 mil millones de parámetros totales y aproximadamente 3 mil millones activos. La versión destilada emplea como profesor a Dory2.0-4B en configuración de 4 bucles recurrentes y se afina sobre problemas verificados de matemáticas de olimpiada y nivel universitario.

La relevancia de esta ficha radica en que ofrece un paquete listo para `llama.cpp` (22,83 GiB en disco para el `Q4_K_M`) que preserva precisión alta en los tensores Mamba-2 y de expertos mediante fallbacks `Q5_0`/`Q8_0`, lo que se traduce en resultados medidos de HumanEval del 81,71 % y MBPP del 75,61 % ejecutados en sandbox. Además, los pesos destilados muestran una mejora de 15,70 puntos en `pass@1` sobre problemas duros de olimpiada respecto al modelo original en la misma cuantización Basalt, y eliminan por completo los cortes por truncamiento por sobrepensamiento (del 26,9 % al 0 %).

El modelo está publicado bajo licencia OpenMDW 1.1 y su uso está orientado a generación de texto con razonamiento matemático y programación agéntica, aunque no se dispone de datos declarados sobre idiomas soportados ni de benchmarks adicionales más allá de los reportados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH híbrida: 52 capas (23 Mamba-2, 6 GQA NoPE, 23 MoE) |
| Parametros totales | 31,58 B (31.577.940.288 según metadatos del Hub) |
| Parametros activos | Aproximadamente 3 B (MoE con 128 expertos enrutados, top-6, ReLU², más 1 compartido) |
| Longitud de contexto | Hasta 131.072 tokens (configuración medida con `-c 131072`) |
| Tipos de cuantizacion | GGUF `Q4_K_M` con fallbacks `Q5_0` y `Q8_0` (6,21 BPW); `ssm_out` en `Q4_K`, `ffn_up_exps` en `Q5_0`, `ffn_down_exps` en `Q8_0`, normas y router en `F32` |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (campo `license: other`) |
| Formato de pesos | GGUF (safetensors y NVFP4/MXFP8 disponibles en el paquete Basalt del mismo autor) |

## Arquitectura y entrenamiento

El modelo base es `NemotronHForCausalLM`, un transformer híbrido con 52 capas compuestas por 23 capas Mamba-2, 6 capas de atención GQA sin RoPE (NoPE) y 23 capas MoE con 128 expertos enrutados, selección top-6 con activación ReLU² y un experto compartido adicional. Los parámetros totales son 31,58 B y los activos rondan los 3 B, lo que reduce el coste computacional por token en inferencia. El archivo GGUF resultante ocupa 22,83 GiB y utiliza una política de cuantización mixta porque las dimensiones de Mamba-2 y MoE no son múltiplos de 256, lo que obliga a `llama-quantize` a aplicar fallbacks de mayor precisión en `ssm_out`, `ffn_up_exps` y `ffn_down_exps`.

El proceso de destilación utilizó como profesor a `NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` en modo de 4 bucles recurrentes (`k=4`), servido a través del paquete Basalt NVFP4. El entrenamiento se realizó sobre 240 problemas duros de Olimpiada, nivel universitario y competición procedentes de `nvidia/OpenMathReasoning`. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset más allá de esa muestra ni si se aplicó RLHF o DPO. La comparación con el modelo original (sin destilar) se hizo en cuantización Basalt equivalente para aislar el efecto puro de la destilación: `pass@1` sube del 44,72 % al 60,42 %, el techo `pass@N` pasa del 71,67 % (`pass@6`) al 83,33 % (`pass@4`) y la tasa de truncamiento cae del 26,9 % al 0 %, con una reducción del 8,2 % en tokens de salida medios (de 6.949 a 6.380).

## Capacidades

- Generación de texto con razonamiento extendido y modo de pensamiento (con etiquetas think) sin restricción de presupuesto en las pruebas reportadas.
- Resolución de problemas matemáticos de nivel olimpiada y universitario: 60,42 % `pass@1` en 60 problemas duros; 98,00 % en 100 problemas estándar (greedy).
- Programación con ejecución en sandbox: HumanEval 81,71 % y MBPP 75,61 % en modo greedy.
- Soporte de codificación agéntica (tag `agentic-coding`), orientado a pipelines multi-paso.
- Tool calling y razonamiento multi-paso: no se documenta explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.
- No se reportan capacidades de visión ni audio.

## Casos de uso

- Resolución automática de problemas matemáticos de competición: el modelo está afinado con 240 problemas de Olimpiada/College y elimina el truncamiento por sobrepensamiento (0 % de corte en pruebas), por lo que es adecuado para pipelines de evaluación o tutoría matemática con ejecución desatendida.
- Generación y verificación de código en producción: HumanEval 81,71 % y MBPP 75,61 % en sandbox lo hacen viable para integrar en CI/CD como generador de funciones o corrección de bugs con tests ejecutados automáticamente.
- Asistente de razonamiento de contexto largo: con ventana de hasta 131.072 tokens y 25,6 GiB de VRAM en RTX 5090, puede gestionar casos de análisis de documentos largos o historiales extensos de conversación.
- Servicio de inferencia de bajo coste por token: al tener ~3 B de parámetros activos en un MoE y decodificación de 230–240 tok/s por slot en una sola RTX 5090, es apto para despliegues autogestionados con concurrencia (`-np 2`, ~465–470 tok/s agregados).
- Prototipado local en `llama.cpp`/`llama-server`: el paquete GGUF listo para `llama.cpp` permite levantar una API compatible con OpenAI sin necesidad de reconvertir pesos.
- Evaluación comparativa de técnicas de destilación: al existir la versión original y la destilada, sirve como banco de pruebas para medir el impacto de la destilación sobre modelos MoE híbridos.
- Investigación sobre eficiencia de modelos híbridos Mamba-2 + MoE: los fallbacks de cuantización en tensores de estado y expertos permiten estudiar su efecto en la calidad final.

## Benchmarks y rendimiento

Los datos corresponden a los reportados por el autor en la model card, ejecutados en `llama-server` con una única RTX 5090, `-fa on -ctk q8_0 -ctv q8_0`, `temperature=0.0`, `max_tokens=4096` y presupuesto de razonamiento ilimitado (`--reasoning-budget -1`).

| Benchmark | Modelo | Resultado |
|---|---|---|
| HumanEval `pass@1` (greedy, sandbox) | DoryDistilled GGUF `Q4_K_M` | 81,71 % (134/164) |
| MBPP clean `pass@1` (greedy, sandbox) | DoryDistilled GGUF `Q4_K_M` | 75,61 % (124/164) |
| Matemáticas estándar `pass@1` (100 problemas) | DoryDistilled GGUF `Q4_K_M` | 98,00 % (98,98 % sin truncamiento) |
| Olimpiada `pass@1` (60 problemas, en Basalt) | Original Cascade-3 | 44,72 % |
| Olimpiada `pass@1` (60 problemas, en Basalt) | DoryDistilled | 60,42 % |
| Techo `pass@N` (60 problemas, en Basalt) | Original Cascade-3 | 71,67 % (`pass@6`) |
| Techo `pass@N` (60 problemas, en Basalt) | DoryDistilled | 83,33 % (`pass@4`) |
| Tasa de truncamiento (60 problemas) | Original Cascade-3 | 26,9 % |
| Tasa de truncamiento (60 problemas) | DoryDistilled | 0,0 % |
| Tokens de salida medios | Original Cascade-3 / DoryDistilled | 6.949 / 6.380 (−8,2 %) |

Rendimiento medido en `llama-server` sobre una RTX 5090 con KV `q8_0` y flash attention activo:

| Métrica | Valor |
|---|---|
| Velocidad de decodificación por slot (`-np 2`) | ~230–240 tok/s |
| Rendimiento agregado (2 solicitudes concurrentes) | ~465–470 tok/s |
| VRAM total con contexto de 131.072 tokens | ~25,6 GiB |

El autor advierte de que hay reejecuciones baseline y pruebas de contexto largo (multi-needle) en curso que ampliarán la matriz de comparación.

## Requisitos de hardware

- VRAM estimada en `Q4_K_M`: 22,83 GiB en disco; en la medición del autor con contexto de 131.072 tokens y KV en `q8_0` consume ~25,6 GiB, dejando ~7 GB libres en una RTX 5090 de 32 GB.
- GPU recomendadas: RTX 5090 (32 GB) es la tarjeta validada por el autor. No hay mediciones publicadas para A100, H100, RTX 4090 u otras.
- Cabe en GPU de consumo de 32 GB con `-c 131072`; para GPUs de 24 GB (como RTX 4090) no se ha verificado, el archivo de 22,83 GiB deja margen muy ajustado y se desconoce si el contexto completo cabe.
- Opciones de despliegue: `llama-server`/`llama.cpp` (formato nativo del paquete); el paquete Basalt del mismo autor está orientado a Blackwell con NVFP4/MXFP8 y decodificación especulativa DFlash 2.
- Latencia y throughput: 230–240 tok/s por slot en decodificación y 465–470 tok/s agregados con dos slots en una RTX 5090, KV `q8_0` y flash attention activado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Estado | Licencia |
|---|---|---|---|---|
| Cascade-3-30B-A3B-DoryDistilled-GGUF (`Q4_K_M`) | 31,58 B totales / ~3 B activos | Hasta 131.072 medido | Disponible en este repo | OpenMDW 1.1 |
| NVIDIA Cascade-3-30B-A3B (original) | 31,58 B totales / ~3 B activos | No especificado en la información | Disponible en `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | No especificada en la información |
| Dory2.0-4B (profesor) | 4 B | No especificado | Disponible en `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` | No especificada en la información |
| Cascade-3-30B-A3B-DoryDistilled-Basalt (mismo autor) | 31,58 B totales / ~3 B activos | Igual que GGUF | Disponible | OpenMDW 1.1 |

No se dispone en la información de modelos comparables adicionales en esta categoría de MoE híbrido Mamba-2 de ~30 B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos en la información.
- Riesgo de alucinación: inherente a modelos generativos; las métricas presentadas son sobre pruebas aisladas de matemáticas y código, no sobre generación libre.
- Limitaciones de idioma: los idiomas soportados no están declarados; el entrenamiento descrito se centra en problemas matemáticos y de programación, predominantemente en inglés.
- Restricciones de licencia: OpenMDW 1.1 (`license: other`); deben revisarse los términos del enlace de licencia antes de uso comercial.
- Cuantización: el `Q4_K_M` de 22,83 GiB es una cuantización mixta no estándar (fallbacks `Q5_0`/`Q8_0`); el rendimiento comparativo frente a BF16 no está medido en la información disponible.
- Longitud de contexto real: los 131.072 tokens se han medido como configuración de servidor, pero no se han publicado resultados completos de estrés multi-needle (el autor indica que están en curso).
- Edad y tracción del repo: creado y actualizado el 28 de diciembre de 2026, con 0 descargas y 0 likes; no es un modelo ampliamente validado por la comunidad.
- Los datos de benchmark proceden del propio autor; no hay verificación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-DoryDistilled-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo profesor: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Versión Basalt del mismo autor: https://huggingface.co/ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-DoryDistilled-Basalt
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Gráficos de benchmarks del repo: https://huggingface.co/ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-DoryDistilled-GGUF/resolve/main/charts/01_overview_hero.png
