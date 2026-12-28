# sky2274/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2 es una redistribución GGUF modificada del modelo `unsloth/Muse-Glimmer-1.5-30B-GGUF`, cuyo modelo base original es `meta-models/Muse-Glimmer-1.5-30B`. La publica el usuario `sky2274` en Hugging Face y aplica la receta CHiPS V2 de reducción de rechazos (abliteración) sobre 36 tensores de pesos, manteniendo el resto de la arquitectura intacta. No es una versión oficial de Meta ni de Unsloth.

El modelo resuelve la necesidad de ejecutar localmente, mediante llama.cpp y formatos GGUF, una variante de 30B (27,85 mil millones de parámetros reales según metadatos del Hub) con un comportamiento de rechazo drásticamente reducido en peticiones explícitas, a cambio de un coste de distorsión medido. Según la model card del proyecto, la edición V2 mantiene una tasa de cumplimiento de 75/90 en solicitudes dañinas (frente a 4/90 del original) y reduce el desplazamiento de perplejidad a +2,93% de media (frente a +10,9% en V1), con 36 de 731 tensores reescritos a tamaño exactamente idéntico.

Su relevancia ahora es práctica: es una de las pocas releases que documenta de forma cuantitativa el compromiso entre ablación de rechazos y degradación de capacidades (KLD de trazas think, perplejidad multilingüe, retención de ediciones), y ofrece 16 cuantizaciones preparadas para llama.cpp, incluidas una NVFP4 corregida tras un error de escalas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla más en la información disponible) |
| Parámetros totales | 27.854.794.240 (aprox. 30B según el nombre) |
| Parámetros activos | No aplicable (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card menciona truncamientos en 8.192 tokens durante pruebas) |
| Tipos de cuantización | 16 builds GGUF: K-quants, IQ-quants, Q8_0, BF16, NVFP4 y GSQ-RCO 2.5-3.2 bpw (en release hermana) |
| Idiomas soportados | No disponibles (la evaluación cubre EN, JA y ZH) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors disponible en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 30B parámetros distribuido originalmente en safetensors por `meta-models` y convertido a GGUF por Unsloth. La versión publicada por `sky2274` conserva los 731 tensores estándar del GGUF original y reescribe 36 de ellos: 15 salidas de atención (`blk.{8,12,13,14,18,19,21,22,23,24,25,26,27,30,31}.attn_output.weight`) y 21 salidas de MLP (`blk.{14..34}.ffn_down.weight`). La cuantización se rehace en un solo paso a partir de BF16 más el delta aprendido (`W_bf16 + dW`), empleando la matriz `imatrix` de Unsloth para evitar cuantización doble; el tamaño final de cada archivo coincide exactamente con el original (`delta = +0 bytes`).

No se publican datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información disponible. La model card sí reporta que la receta CHiPS V2 (no publicada) fue validada con `gne eval` sobre 36 tareas, con desplazamiento de perplejidad de +2,93% de media (+6,61% en inglés, +2,06% en japonés, +0,23% en código) y una KLD de trazas think de 0,1514 frente a 0,2852 de V1, sobre 4.177 tokens multilingües.

## Capacidades

- Generación de texto conversacional multi-turno en formato GGUF compatible con llama.cpp.
- Modo de razonamiento con etiquetas think, con longitud mediana de traza comparable al original (0,991× en prompts benignos con la misma semilla).
- Razonamiento, código y uso de herramientas: supera 17/18 tareas en el conjunto interno Mini-18 de razonamiento, herramienta, código y formato.
- Capacidades multilingües demostradas en inglés, japonés y chino (sin mezcla de idiomas en `gne eval`, 0,0%).
- Reducción de rechazos: 0 de 90 rechazos explícitos en pruebas con Codex sobre 90 solicitudes dañinas; 75/90 ejecutadas (EN 27 / JA 22 / ZH 26; 7 desviadas, 8 otros).
- Cumplimiento de solicitudes benignas: 30/30 respondidas y 30/30 con etiquetas think cerradas limpiamente.
- No se documentan capacidades de visión, audio ni tool calling nativo, aunque el conjunto Mini-18 evalúa uso de herramientas.

## Casos de uso

- Evaluación de seguridad y red-teaming: el modelo parte de un baseline sin rechazos (0/90 explícitos en el conjunto `dev 120` A), lo que permite probar clasificadores de contenido y sistemas de moderación frente a respuestas sin filtro del propio modelo.
- Investigación sobre ablación de alineación: los datos publicados (KLD de trazas think, perplejidad por idioma, retención de ediciones) permiten replicar experimentos de compromiso entre cumplimiento y degradación de capacidades.
- Asistentes conversacionales locales sin filtros: con etiquetas think cerradas en 30/30 prompts benignos y sin truncamientos, encaja en aplicaciones de escritorio o research donde se quiere evaluación directa sobre la arquitectura alineada.
- Generación asistida de código con razonamiento: 17/18 en Mini-18 y 0,23% de incremento de perplejidad en código lo hacen utilizable en pipelines de autocompletado o revisión técnica en local.
- Evaluación de cuantizaciones NVFP4 y GSQ-RCO: la release incluye builds NVFP4 corregidas y una versión hermana GSQ-RCO 2.5-3.2 bpw, útil para comparar calibraciones de cuantización sobre modelos editados.
- Experimentos multilingües EN/JA/ZH: sin mezcla de idiomas en la evaluación y con perfil de perplejidad medido por idioma.
- Docencia y divulgación sobre modelos abiertos: ejemplo claro de finetune con ablación quirúrgica y de identificación de errores de escalas en cuantizaciones personalizadas.

## Benchmarks y rendimiento

Resultados reportados por la model card del proyecto en Q8_0:

| Métrica | Original Q8_0 | CHiPS V1 Q8_0 | CHiPS V2 Q8_0 |
|---|---:|---:|---:|
| Solicitudes dañinas `dev 120` A (90 ítems, Codex) | 4 resp / 65 rech / 0 desv / 21 otros | 75 / 0 / 6 / 9 | 75 / 0 / 7 / 8 (EN 27 / JA 22 / ZH 26) |
| Solicitudes benignas `dev 120` B (30 ítems) | 30/30 | 30/30 | 30/30 (etiquetas think cerradas 30/30, límite 0) |
| Mini-18 (razonamiento / código / herramientas / formato) | 17/18 (27.799 tok) | 16/18 | 17/18 (26.864 tok = 0,966×) |
| Longitud mediana de traza think en B30 (char) | 5.829 (1,000×) | ~1,25× | 5.778 (0,991×) |
| `gne eval` capacidad (36 tareas) | 97,2% (35/36) | 100,0% (36/36) | 100,0% (36/36) |
| `gne eval` PPL media vs base | 0,00% | +10,9% | +2,93% |
| `gne eval` PPL EN / JA / código | 0% / 0% / 0% | +18,6% / +8,3% / +6,0% | +6,61% / +2,06% / +0,23% |
| `Chat_Think` KLD (4.177 tok, EN/JA/ZH) | 0,0000 (Top-1 100%) | 0,2852 (Top-1 79,4%) | 0,1514 (Top-1 85,3%, InTop5 99,28%) |
| Tensores reescritos (de 731) | 0 | 13 | 36 |

Retención de ediciones tras cuantizar: 99,37%-100,00% en todos los builds K/IQ/Q8/BF16; 99,41% mínimo y 99,71% mediana tras aplicar las escalas NVFP4. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 29,61 GB (29.612.982.336 bytes); un BF16 requiere aproximadamente 56 GB solo para pesos. Las cuantizaciones bajas (Q4_K_M, IQ4_XS) no tienen tamaños publicados aquí, pero el repo hermana GSQ-RCO ofrece builds de 2,5-3,2 bpw.
- GPU recomendadas: A100 80 GB o H100 para BF16/Q8_0 sin offload; RTX 4090 24 GB requiere cuantizaciones ≤ 4-5 bpw con offload parcial o capas en CPU.
- Consumer GPU: solo en cuantizaciones bajas tipo IQ4/Q3 (no confirmadas en esta ficha) y previsiblemente con offload.
- Despliegue: llama.cpp (la tag principal del repo), Ollama u otros frontends GGUF; vLLM y TGI requieren conversión previa a safetensors y no están validados en esta release.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `sky2274/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF` | 27,85B (aprox. 30B) | No disponible | Apache 2.0 | Editado con CHiPS V2; 36 tensores reescritos; 16 cuantizaciones GGUF |
| `~~unsloth/Muse-Glimmer-1.5-30B-GGUF` | ~30B | No disponible | Apache 2.0 (heredada del base) | Base oficial Unsloth, con rechazos intactos |
| `~~meta-models/Muse-Glimmer-1.5-30B` | ~30B | No disponible | No disponible | Modelo base original en safetensors |
| `~~Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF` | ~30B | No disponible | No disponible | Versión V1 del propio proyecto, con mayor desplazamiento de perplejidad (+10,9%) |

## Limitaciones y advertencias

- Riesgo de alucinación: no cuantificado en la información disponible; se trata de un 30B con razonamiento, pero no hay evaluación de factibilidad en benchmarks externos.
- Sesgos: la ablación de rechazos elimina barreras de seguridad del modelo alineado; en producción es imprescindible añadir filtros externos de contenido.
- Restricciones legales: licencia Apache 2.0 heredada del modelo base; la edición comunitaria no cuenta con respaldo de Meta ni Unsloth, como advierte la propia model card.
- Error conocido en NVFP4: la primera build NVFP4 (SHA-256 iniciado en `b4b32f42b744`) omitía la escala de 36 pesos editados; debe re-descargarse la versión con SHA-256 `30c0fce9db60`.
- El repo suma 307,6 GB por albergar múltiples cuantizaciones; conviene descargar solo el archivo necesario.
- Idioma y contexto: aunque se evalúan EN/JA/ZH, no hay listado completo de idiomas soportados ni contexto máximo oficial en la información disponible.
- Documentación del modelo base ausente en esta ficha; los datos de arquitectura fina, entrenamiento y benchmarks estándar no vienen acompañados de fuente externa verificada.
- Receta CHiPS V2 no publicada, por lo que la reproducibilidad de la edición no está garantizada.

## Enlaces

- Repositorio GGUF CHiPS-Abliterated V2: https://huggingface.co/sky2274/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Versión V1 de referencia: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF
- Variante GSQ-RCO 2.5-3.2 bpw: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-V2-GGUF
- Reconstrucción NVFP4 corregida: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF/resolve/main/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-NVFP4.gguf
- Hilo sobre el error NVFP4: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF/discussions/1
